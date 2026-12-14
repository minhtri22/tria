"""JC01 bounded, exclusive workspace writer and observed resource accounting."""
from pathlib import Path
import os,stat,shutil,hashlib,json,time,sys,ctypes
ROOT=Path(__file__).absolute().parent
EVIDENCE=ROOT/"evidence"/"PR05"/"JC01"
ATTEMPT=EVIDENCE/"JC01_A001"
QUAL=EVIDENCE/"QUALIFICATION_V01"
CAP=8388608; PRIMARY_CAP=3944640; CPU=60; WALL=120; RSS=268435456
def need(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def data(obj): return (json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode("utf-8")
def no_escape(p):
    p=Path(p).absolute()
    need(p==ROOT or ROOT in p.parents,"outside managed root")
    for x in (p,*p.parents):
        if x.exists() or x.is_symlink():
            s=x.lstat()
            need(not x.is_symlink() and not (getattr(s,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",1024)),"reparse/symlink")
    need(p.resolve()==p,"resolved path mismatch")
    return p
def create_root(p):
    p=no_escape(p)
    need(not p.exists(),"exclusive root already exists")
    need(shutil.disk_usage(ROOT).free>=CAP,"insufficient space")
    p.mkdir(parents=True,exist_ok=False)
    no_escape(p)
    return p
def write(p,b):
    p=no_escape(p);p.parent.mkdir(parents=True,exist_ok=True);no_escape(p.parent)
    with p.open("xb") as f:
        f.write(b);f.flush();os.fsync(f.fileno())
    need(p.read_bytes()==b,"durable byte readback mismatch")
    return {"path":str(p.relative_to(ROOT)),"bytes":len(b),"sha256":sha(b)}
def peak_rss():
    if os.name=="nt":
        from ctypes import wintypes as W
        class PMC(ctypes.Structure):
            _fields_=[("cb",W.DWORD),("PageFaultCount",W.DWORD)]+[(k,ctypes.c_size_t) for k in ("PeakWorkingSetSize","WorkingSetSize","QuotaPeakPagedPoolUsage","QuotaPagedPoolUsage","QuotaPeakNonPagedPoolUsage","QuotaNonPagedPoolUsage","PagefileUsage","PeakPagefileUsage")]
        k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=W.HANDLE
        p=PMC();p.cb=ctypes.sizeof(p)
        f=ctypes.windll.psapi.GetProcessMemoryInfo;f.argtypes=[W.HANDLE,ctypes.POINTER(PMC),W.DWORD]
        need(bool(f(k.GetCurrentProcess(),ctypes.byref(p),p.cb)),"RSS unavailable")
        return p.PeakWorkingSetSize
    import resource
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=="darwin" else 1024)
class Meter:
    def __init__(self):self.cpu=time.process_time();self.wall=time.monotonic()
    def sample(self):
        r={"cpu_s":time.process_time()-self.cpu,"wall_s":time.monotonic()-self.wall,"peak_rss_bytes":peak_rss()}
        need(r["cpu_s"]<=CPU and r["wall_s"]<=WALL and r["peak_rss_bytes"]<=RSS,"observed resource cap")
        return r
def inventory(root):
    return [{"path":p.relative_to(root).as_posix(),"bytes":p.stat().st_size,"sha256":sha(p.read_bytes())}
            for p in sorted(root.rglob("*")) if p.is_file() and p.relative_to(root).as_posix() not in ("manifest.json","terminal.json")]
def seal(root):
    rows=inventory(root)
    need(sum(x["bytes"] for x in rows)<=PRIMARY_CAP,"primary evidence cap")
    b=data(rows);write(root/"manifest.json",b)
    need(json.loads((root/"manifest.json").read_bytes())==inventory(root),"manifest readback")
    need(sum(p.stat().st_size for p in root.rglob("*") if p.is_file())<=PRIMARY_CAP,"primary total cap")
    return sha(b)
