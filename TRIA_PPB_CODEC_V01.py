"""PPB V01 immutable evidence and lossless named-array codec. No model imports."""
import hashlib,json,os,struct,stat,shutil,time,sys,math
from pathlib import Path
ROOT=Path(__file__).absolute().parent
BASE=ROOT/"evidence"/"PROTECTION_PROGRESS"
ATTEMPT=BASE/"PPB_A001"
QUAL=BASE/"QUALIFICATION_V01"
BACKUP=Path(r"D:\WORK\RESEARCH\TRIA\evidence\PROTECTION_PROGRESS\PPB_A001")
PIN="5da1033d9161825b7ea748d8bebc212f1259e2604b52fbe00e5ae3b17a5daee5"
PINS={"TRIA_PROTECTION_PROGRESS_MATCHED_FORK_PREREG_V01_VI.md":PIN,
"src/tria_stage0/graphs/common.py":"6367647320778f90e8a3811388cfc78b3145a344d9e5b2d13845cd71ad11cdf0",
"src/tria_stage0/graphs/modular.py":"91c110e352191ce894724115ea94e4feb7cec568e817bf5d492e0eb67aabded6",
"src/tria_stage0/measurement/path_primitives.py":"8724cc85bfcd3316c2e1efab56abb1e11f273f606aab559c439fa1109ad74e45",
"MSSE_R8_XOR_CONTEXT_RETENTION_V01.py":"970eacf6c9ceb06710b8c71082de060fc06874eb277ffe5a43cb607d10333d42"}
CAP=8*2**30; COPY_CAP=int(3.5*2**30); OTHER=128*2**20
LIMITS={"model":(178,4500000),"optimizer":(138,9000000),"gradient":(80,4500000),"request":(40,9000000)}
def need(v,msg):
    if not v: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def js(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def safe(p,root):
    p=Path(p).absolute();root=Path(root).absolute()
    need(p==root or root in p.parents,"outside custody root")
    for x in (p,*p.parents):
        if x.exists() or x.is_symlink():
            st=x.lstat()
            need(not x.is_symlink() and not getattr(st,"st_file_attributes",0)&1024,"reparse")
    need(p.resolve()==p,"path resolution")
    return p
def newroot(p,root=ROOT):
    p=safe(p,root);need(not p.exists(),"exclusive directory")
    p.mkdir(parents=True,exist_ok=False);return safe(p,root)
def put(p,b,root=ROOT):
    p=safe(p,root);p.parent.mkdir(parents=True,exist_ok=True);safe(p.parent,root)
    with p.open("xb") as f:
        f.write(b);f.flush();os.fsync(f.fileno())
    need(p.read_bytes()==b,"readback")
    return sha(b)
def pack(arrays,meta=None):
    # arrays name -> (dtype string, shape, raw bytes). No pickle.
    rows=[];payload=bytearray()
    sizes={"<f4":4,"<f8":8,"<i8":8,"|u1":1,"<i4":4}
    for n,(dt,shape,raw) in sorted(arrays.items()):
        need(n and dt in sizes and all(type(x)==int and x>=0 for x in shape),"tensor schema")
        need(len(raw)==math.prod(shape)*sizes[dt],"tensor bytes")
        rows.append([n,dt,list(shape),len(payload),len(raw),sha(raw)]);payload.extend(raw)
    h=js({"rows":rows,"meta":meta or {}})
    return b"PPB1"+struct.pack("<I",len(h))+h+payload
def unpack(b):
    need(b[:4]==b"PPB1" and len(b)>=8,"codec header")
    n=struct.unpack("<I",b[4:8])[0];need(8+n<=len(b),"header length")
    h=json.loads(b[8:8+n]);data=b[8+n:];a={};off=0
    for name,dt,shape,o,k,s in h["rows"]:
        need(name not in a and o==off and o+k<=len(data),"codec inventory")
        raw=data[o:o+k];need(sha(raw)==s,"tensor hash")
        a[name]=(dt,shape,raw);off+=k
    need(off==len(data) and pack(a,h["meta"])==b,"canonical codec")
    return a,h["meta"]
class Writer:
    def __init__(self,root,allowed=ROOT):
        self.root=newroot(root,allowed);self.allowed=allowed;self.count={k:0 for k in LIMITS};self.total=0;self.other=0
    def put(self,name,b,kind=None):
        if kind:
            n,m=LIMITS[kind];need(self.count[kind]<n and len(b)<=m,"snapshot cap "+kind)
        else:need(self.other+len(b)<=OTHER,"metadata cap")
        need(self.total+len(b)<=COPY_CAP,"copy cap")
        h=put(safe(self.root/name,self.root),b,self.allowed)
        self.total+=len(b)
        if kind:self.count[kind]+=1
        else:self.other+=len(b)
        return h
    def json(self,name,x):return self.put(name,js(x))
    def seal(self):
        rows=inventory(self.root)
        self.json("manifest.json",rows)
        verify(self.root)
        return digest(self.root/"manifest.json")
def inventory(root):
    rows=[]
    for p in sorted(root.rglob("*")):
        safe(p,root)
        if p.is_file() and p.relative_to(root).as_posix() not in ("manifest.json","terminal.json"):
            rows.append({"path":p.relative_to(root).as_posix(),"bytes":p.stat().st_size,"sha256":digest(p)})
    return rows
def verify(root):
    rows=json.loads((root/"manifest.json").read_bytes());need(rows==inventory(root),"manifest mismatch")
    return rows
def backup(src,dst,allowed):
    # Preserve an incomplete copy if interrupted; never overwrite.
    newroot(dst,allowed)
    for p in sorted(src.rglob("*")):
        safe(p,src)
        if p.is_file():
            q=safe(dst/p.relative_to(src),dst);q.parent.mkdir(parents=True,exist_ok=True)
            with p.open("rb") as f,q.open("xb") as g:
                shutil.copyfileobj(f,g,1024*1024);g.flush();os.fsync(g.fileno())
            need(p.stat().st_size==q.stat().st_size and digest(p)==digest(q),"backup bytes")
    need(inventory(src)==inventory(dst),"backup inventory")
    for name in ("manifest.json","terminal.json"):
        if (src/name).exists():need(digest(src/name)==digest(dst/name),"backup receipt")
def roster(split):
    need(split in ("TRAIN","PROBE"),"split")
    ctxs=((0,0),(1,1)) if split=="TRAIN" else ((0,1),(1,0))
    return [{"id":("T" if split=="TRAIN" else "Q")+f"{c}{d}-{x}{y}","y":x^y,
             "events":[(3,1),(0,128+c),(0,128+d),(3,3),(0,128+x),(0,128+y),(3,9),(3,10)]}
            for c,d in ctxs for x in (0,1) for y in (0,1)]
def lr(k):
    need(1<=k<=48,"ordinal")
    return .0005*(k/3 if k<=3 else .1+.9*(1+math.cos(math.pi*(k-3)/45))/2)
class Counts:
    caps={"updates":128,"states":130,"candidates":48,"adamw":136,"loss":1088,"gradient":64,"train":1424,"probe":1040}
    def __init__(self):self.v=dict.fromkeys(self.caps,0)
    def add(self,k,n=1):
        self.v[k]+=n;need(self.v[k]<=self.caps[k],"workload cap "+k)
def bound():
    return 2*(sum(n*m for n,m in LIMITS.values())+OTHER)+64*2**20
