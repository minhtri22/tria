"""Offline diagnosis from CP150 sealed panels, states and frozen roster. No learning."""
import os,sys,json,hashlib
from pathlib import Path
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from TRIA_FCP02_ASSAY_V01 import custody
ROOT=Path(__file__).resolve().parent
SRC=ROOT/"diagnostics/K2_OPERATOR_LOCAL_ACQUISITION_V01"
ICC=Path(r"D:\WORK\RESEARCH\ICC")
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes()
    if sha(b)!=h:raise RuntimeError("pin "+str(p))
    return b
def main():
    pin(Path(__file__),sys.argv[1])
    manifest=json.loads(pin(SRC/"manifest.json","39078e0a73fc366fcd052588a58ed770d9ecc40750f76a00f5d4009eeaaa4403"))
    for name,v in manifest.items():
        b=pin(SRC/name,v["sha256"])
        if len(b)!=v["bytes"]:raise RuntimeError("length")
    anchors,_=custody(ICC)
    out={}
    for key,anchor in anchors.items():
        states=np.frombuffer((SRC/(key+"_states.bin")).read_bytes(),dtype="<f8").reshape(501,306)
        panels=np.frombuffer((SRC/(key+"_panels.bin")).read_bytes(),dtype="<f8").reshape(501,512,4)
        x,y=anchor["X"],anchor["y"]
        q=x[:,4:8].argmax(1);i=x[:,8:12].argmax(1);j=x[:,12:16].argmax(1)
        u=x[np.arange(512),i].astype(int);v=x[np.arange(512),j].astype(int)
        groups=[]
        for op in range(4):
            for left in range(2):
                for right in range(2):
                    ix=np.where((q==op)&(u==left)&(v==right))[0]
                    labels=y[ix];m=(2*labels.astype(float)-1)*(panels[-1,ix,1]-panels[-1,ix,0])
                    groups.append(dict(q=int(op),bits=[left,right],label=int(labels[0]),n=len(ix),correct=int((m>0).sum()),margin_min=float(m.min()),margin_max=float(m.max())))
        theta=states[-1];M=theta[16:208].reshape(32,6);b=theta[208:240];V=theta[240:304].reshape(2,32);d=theta[304:306]
        f=np.column_stack((panels[-1,:,2:],x[:,4:8]))
        pre=f@M.T+b;h=np.maximum(pre,0);z=h@V.T+d
        if np.max(abs(z-panels[-1,:,:2]))>1e-9:raise RuntimeError("reconstruction")
        k1max=pre[:256].max(axis=0)
        cube=np.maximum(M[:,0],0)+np.maximum(M[:,1],0)+b+np.max(M[:,2:4],axis=1)
        k2err=(2*y[256:].astype(float)-1)*(z[256:,1]-z[256:,0])<=0
        units=[]
        for n in range(32):
            units.append(dict(unit=n,k1max=float(k1max[n]),cube_max=float(cube[n]),v_diff=float(V[1,n]-V[0,n]),k2_active=int((pre[256:,n]>0).sum()),k2_error_active=int((pre[256:,n][k2err]>0).sum()),k2_error_max=float(pre[256:,n][k2err].max()),operand_slopes=M[n,:2].tolist()))
        route_ok=((panels[-1,:,2]>.5)==u)&((panels[-1,:,3]>.5)==v)
        out[key]=dict(seed=anchor["seed"],groups=groups,route_correct=int(route_ok.sum()),route_ties=int((panels[-1,:,2:]==.5).sum()),k1_byte_identical=bool(np.all(panels[:,:256].view("<u8")==panels[0,:256].view("<u8"))),hidden_rank_k1=int(np.linalg.matrix_rank(h[:256])),hidden_rank_k2=int(np.linalg.matrix_rank(h[256:])),dormant_cube=[int(n) for n in np.where(cube< -1e-8)[0]],dormant_observed=[int(n) for n in np.where(k1max< -1e-8)[0]],units=units)
    raw=json.dumps({"status":"COMPLETE","no_learning":True,"data":out},sort_keys=True,allow_nan=False).encode()
    target=ROOT/"diagnostics/SSP_RESIDUAL_DIAGNOSTIC_V01.json"
    with target.open("xb") as f:f.write(raw)
    print(json.dumps({"sha256":sha(raw),"bytes":len(raw)}))
if __name__=="__main__":main()
