"""I01 full-evidence custodian ONLY. Do not expose to N or O.
No top-level evidence IO. Frozen CCC/FBS read-only; never generate roster.
"""
from pathlib import Path
import json
import numpy as np
from fractions import Fraction as F
from TRIA_FCP01_CORE_V01 import require, sha, vec, caps, displacement, margin, qpair, candidate

PREREG="d226a1671adfadb3efa801955738697808d657da1deab4ae766bf9e101c81fa8"
REVIEW="d57c4b0823702c748ae3b3c6743ff49f41f86f2ef4f17fdd2b0f32741b1aad8e"
KERNEL="78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5"
ADMISSION="7c0b379bd22cd98b24d17a1ff688872b907d63b47142f26b339f1a0f596c2f47"
CCC="diagnostics/CCC_A001_V02/"
FBS="diagnostics/CCC_FBS_A001_V01/"
PINS={"227/S/states.bin":{"bytes":2450448,"sha256":"c7be8ff78126b6dc65596516aecfbb82c3afe07624bd551847214e0a49c5c5dc"},"227/S/atomic_train.bin":{"bytes":16400384,"sha256":"0b172211093fa0904ddee9f64f697caba68c875478a80cc4711bbe8a1380df33"},"349/S/states.bin":{"bytes":2450448,"sha256":"4e7c9fd1f0138aed31efa8262ef5c12b7106a6274677712c0d7ab713a98f0858"},"349/S/atomic_train.bin":{"bytes":16400384,"sha256":"77bde795e7400f935e46bc873f632212717539cb2cdbe5438500c2227efe5236"},"train/k0-x.bin":{"bytes":32768,"sha256":"4c861f89beba1d41ed01768235ccf2b4c682bdc8e7614529b69872637fddb506"},"train/k0-y.bin":{"bytes":256,"sha256":"15b142298fbf3138a30997172cb48690cfe32be7f227ec79289883bca81d0fe2"},"train/k1-x.bin":{"bytes":32768,"sha256":"53bd879bda139fc5f900bfa82102a53b0bfe8b779e510478a00d341da7c5dc65"},"train/k1-y.bin":{"bytes":256,"sha256":"fc7e9cc6f7c779301f3b148d06dc343753156dccf128beb8f7d8c660ba21eeee"}}
SLICES={"227:508":["5ccf89f3eec3c34aa72a40ae1013c71e6ea57f0fb4d9f7e6a30db03b2808e702","016db562a6c8244494b7fb4d9ddd4ae1a9020c617ff4c1094f8e0b3eb3c8f825"],"227:509":["6d9c1e1dd84b0988311c1d60217bb2189135a6eaf4584d533914acc968b57210","298a27f161caa5e0ad113606867f7ab2484536536ac75740bdfb8f5f55627b86"],"349:509":["f5e40f25c80d3336138ea1edb5146241f3bbaa425d134e711334bf83c0b7e5df","02e918e6abbc1b68aa0e49b61b7f8d4415d219068c0a52a49cbe961c645aa2cc"],"349:510":["49052c60f337aea073beac80871c113dfb50717502ae78d2df01b159a8614e67","55b5668e97d517914db5f8c48a3724a0da27ac8dc68defa5fb341bc905d822a8"]}
DOCS={
    "CCC_A001_ADMISSION_V02.json":ADMISSION,
    "lc01/model.py":KERNEL,
    "AGENTS.md":"1905c9c6d5a6d41884d6c584ebea1c50a42e62712421becb7e6c1660e302595d",
    "CCC_A001_RUNNER_V02.py":"b7344db6ce3edb39b1c36d3532ee67925e34d76f00990bc4610f05553dbeb266",
    CCC+"manifest.json":"d710fa734a5ab47930404ff4aaa120a11c381fa02fe4a87e9a43547bfff631dc",
    CCC+"commitment.json":"75bda5625f6cd2ce99005ae3e085cf32e0753001775ddc30bc39ab6a8a45b609",
    CCC+"outcome.json":"8a3df1ffe3b7c280aea17b1c178b5ffc77826e51df7bc046bccba85695da6cde",
    CCC+"terminal.json":"ee18fa21fd90b2f1a8ed6348e87630975751b76da65adedfd5084a94844e7e93",
    FBS+"manifest.json":"495e873f38be484790aa2c486734d89be0cedfbb8d04a0da0a170ca540481279",
    FBS+"outcome.json":"c2633afe2fc8cd5c7fa1c6088bf0a8393513e71b3c8a101d360934b1681ed05c",
    FBS+"terminal.json":"9989d50e31dd78fefd2487f20000de7663a036511c7d78461f9afef2d6e996b3"}
WITNESSES={227:[8,9,12,13,24,26,28,30,36,37,44,45,52,54,60,62,66,67,70,71,82,83,90,91,97,99,101,103,113,115,121,123],
           349:[136,164,210,241]}

def pinned(root,name,digest,size=None):
    root=Path(root).resolve(strict=True)
    path=(root/name).resolve(strict=True)
    require(path.is_relative_to(root) and path.is_file(),"pinned path")
    raw=path.read_bytes()
    require((size is None or len(raw)==size) and sha(raw)==digest,"pin "+name)
    return raw

def load_frozen(root):
    docs={k:pinned(root,k,h) for k,h in DOCS.items()}
    admission=json.loads(docs["CCC_A001_ADMISSION_V02.json"])
    require(admission["source"]["lc01/model.py"]==KERNEL,"model admission")
    # Rehash historical source pins, never import original runner.
    require(len(admission["source"])==14,"source table")
    for name,h in admission["source"].items(): pinned(root,name,h)
    man=json.loads(docs[CCC+"manifest.json"]);commit=json.loads(docs[CCC+"commitment.json"])
    outcome=json.loads(docs[FBS+"outcome.json"])
    require(commit["admission_sha256"]==ADMISSION and commit["audit"]=="PASS" and commit["rows"]==[512,256],"commitment")
    require(len(man)==154,"CCC manifest size")
    blobs={}
    for name,item in PINS.items():
        require(man[name]==item,"manifest "+name)
        if name.startswith("train/"):require(commit["train"][name]==item,"commitment "+name)
        blobs[name]=pinned(root,CCC+name,item["sha256"],item["bytes"])
    X=np.frombuffer(blobs["train/k0-x.bin"]+blobs["train/k1-x.bin"],dtype="<f8").reshape(512,16)
    y=np.frombuffer(blobs["train/k0-y.bin"]+blobs["train/k1-y.bin"],dtype=np.uint8)
    require(np.isin(X,(0,1)).all() and np.isin(y,(0,1)).all() and len(np.unique(X,axis=0))==512,"TRAIN roster")
    for block in (X[:,4:8],X[:,8:12],X[:,12:16]): require((block.sum(axis=1)==1).all(),"onehot")
    q=X[:,4:8].argmax(1); left=X[:,8:12].argmax(1);right=X[:,12:16].argmax(1)
    require((left!=right).all() and np.array_equal(np.bincount(q,minlength=4),[128]*4)
            and (q[:256]<2).all() and (q[256:]>=2).all(),"role/group order")
    i=np.arange(512); operands=np.column_stack((X[i,left],X[i,right]))
    # Labels are authenticated by the original audited commitment. Also require
    # consistency of operator/operand mappings across contexts, not draw a new table.
    for op in range(4):
        for a in (0,1):
            for b in (0,1):
                ys=y[(q==op)&(operands[:,0]==a)&(operands[:,1]==b)]
                require(len(ys)>0 and len(set(ys.tolist()))==1,"label consistency")
    out={}
    for seed,w0,w1 in ((227,508,509),(349,509,510)):
        states=blobs[f"{seed}/S/states.bin"];panels=blobs[f"{seed}/S/atomic_train.bin"]
        theta=[];pred=[]
        for w in (w0,w1):
            raw=states[w*2448:(w+1)*2448];panel=panels[w*16384:(w+1)*16384]
            expected=SLICES[f"{seed}:{w}"]
            require([sha(raw),sha(panel)]==expected,"slice")
            vec(raw);theta.append(raw);pred.append(np.frombuffer(panel,dtype="<f8").reshape(512,4))
        o=outcome["seeds"][str(seed)]
        require(o["snapshots"]==[w0,w1] and o["snapshot_hashes"]==[sha(x) for x in theta]
                and [o["prediction_hashes"][k] for k in ("F00","F11")]==[sha(x.tobytes()) for x in pred],"FBS binding")
        m0,m1=[margin(x,y) for x in pred]
        witness=np.flatnonzero((q<2)&(m0>0)&(m1<=0)).tolist()
        require(witness==WITNESSES[seed],"HOLD_PREREG_WITNESS_IDENTITY")
        require((operands[witness]==[1,0]).all() and min(m0[:256])>=0.05001,"anchor competence")
        u,l=caps(*theta)
        out[seed]={"seed":seed,"anchor":theta[0],"successor":theta[1],
                   "baseline":pred[0],"historical_successor":pred[1],
                   "X":X,"y":y,"q":q,"operands":operands,"witness":witness,
                   "u":qpair(u),"l":qpair(l),"windows":[w0,w1]}
    return out,{"docs":DOCS,"binary_pins":PINS,"slice_pins":SLICES,"source":admission["source"]}

def role_package(anchor,group):
    """Return only approved fields; actual OS read boundary is external."""
    require(group in ("K2","K1"),"group")
    sl=slice(256,512) if group=="K2" else slice(0,256)
    return {"seed":anchor["seed"],"anchor":anchor["anchor"],"X":anchor["X"][sl].copy(),
            "y":anchor["y"][sl].copy(),"baseline":anchor["baseline"][sl].copy(),
            "u":anchor["u"],"l":anchor["l"],"rows":list(range(sl.start,sl.stop))}

def historical(anchor):
    from TRIA_FCP01_CORE_V01 import unpair
    r=displacement(anchor["anchor"],anchor["successor"])
    u,l=unpair(anchor["u"]),unpair(anchor["l"])
    return [candidate(anchor["anchor"],r,F(1),alpha,u,l) for alpha in (F(1,8),F(1,4),F(1,2))]
