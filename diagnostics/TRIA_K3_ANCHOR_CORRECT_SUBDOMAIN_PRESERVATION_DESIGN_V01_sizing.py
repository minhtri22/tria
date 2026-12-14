import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
import numpy as np, json, hashlib, time, traceback
from pathlib import Path
from itertools import product,permutations
root=Path.cwd();p=root/'diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02';out=root/'diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_DESIGN_V01'
R=dict(operation='TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_DESIGN',status='HOLD',parent=196,knowledge_ids=83,model_calls=0,LP=0,updates=0,observer_reads=0,design_only=True,pins={},results={})
TOL=1e-8;DELTA=1e-6;GEO=1e-11
def req(x,m):
 if not bool(x):raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
 b=p.read_bytes();req(sha(b)==h,'pin '+p.name);R['pins'][p.relative_to(root).as_posix()]=h;return b
def hull(pts):
 a=sorted(set(tuple(float(y) for y in x) for x in pts))
 def cross(o,p,q):return (p[0]-o[0])*(q[1]-o[1])-(p[1]-o[1])*(q[0]-o[0])
 def side(a):
  h=[]
  for v in a:
   while len(h)>=2 and cross(h[-2],h[-1],v)<=0:h.pop()
   h.append(v)
  return h
 if len(a)<3:return np.array(a)
 return np.array(side(a)[:-1]+side(a[::-1])[:-1])
def area(poly):
 if len(poly)<3:return 0.
 return float(abs(np.sum(poly[:,0]*np.roll(poly[:,1],-1)-poly[:,1]*np.roll(poly[:,0],-1)))/2)
def clip(poly,c,b):
 if len(poly)<3:return np.empty((0,2))
 z=poly@c+b;res=[]
 for i in range(len(poly)):
  j=(i+1)%len(poly);x,y=poly[i],poly[j];a,d=z[i],z[j]
  if a>=0:res.append(x)
  if (a>0 and d<0) or (a<0 and d>0):res.append(x+(y-x)*(a/(a-d)))
 if len(res)<3:return np.empty((0,2))
 v=np.array(res);return v if area(v)>0 else np.empty((0,2))
def partition(poly,M,b):
 parts=[(poly,[])]
 for j in range(32):
  nxt=[]
  for poly,bits in parts:
   v=poly@M[j]+b[j]
   if v.min()>=0:nxt.append((poly,bits+[True]))
   elif v.max()<=0:nxt.append((poly,bits+[False]))
   else:
    for sign,bit in ((1,True),(-1,False)):
     q=clip(poly,sign*M[j],sign*b[j])
     if len(q)>=3:nxt.append((q,bits+[bit]))
  parts=nxt
 return parts
def main():
 t=json.loads(pin(p/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
 pin(root/'TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02.py','aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c')
 pin(root/'TRIA_KNOWLEDGE_TRANSFER_K3_V01.py','2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
 rows=[];keys=[];L=[];U=[];Y=[];tables=('0010','0111','1101','0001')
 for q,(i,j) in product(range(4),permutations(range(4),2)):
  for aa,bb in product(range(4),repeat=2):
   keys.append((q,i,j,aa,bb));Y.append(int(tables[q][2*int(aa>=2)+int(bb>=2)]))
   lo=np.full((2,4),.10);hi=np.full((2,4),.90)
   for k,v in ((i,(.22,.55,.65,.82)[aa]),(j,(.18,.35,.45,.77)[bb])):
    lo[:,k]=v+np.array([-.016,.008]);hi[:,k]=v+np.array([-.008,.016])
   L.append(lo);U.append(hi)
 keys=np.array(keys);L=np.array(L);U=np.array(U);Y=np.array(Y)
 req(len(keys)==768,'geometry count')
 for seed,expected in (('227','806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1'),('349','6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804')):
  name=seed+'_anchor.bin';req(t['members'][name]['sha256']==expected,'anchor identity')
  w=np.frombuffer(pin(p/name,expected),dtype='<f8');req(w.shape==(306,),'weights')
  Rw=w[:16].reshape(4,4);M=w[16:208].reshape(32,6);b=w[208:240];V=w[240:304].reshape(2,32);d=w[304:]
  Q=np.exp(Rw-Rw.max(1,keepdims=True));Q/=Q.sum(1,keepdims=True)
  H=np.einsum('jt,itk->ijk',M[:,:2],Q[keys[:,1:3]])
  bias=M[:,2:][:,keys[:,0]].T+b;C=(2*Y-1)[:,None,None]*(V[1]-V[0])[None,None,:];D=(2*Y-1)*(d[1]-d[0])
  lo=bias[:,None]+np.minimum(H[:,None]*L[:,:,None,:],H[:,None]*U[:,:,None,:]).sum(-1)
  hi=bias[:,None]+np.maximum(H[:,None]*L[:,:,None,:],H[:,None]*U[:,:,None,:]).sum(-1)
  act=lo>0;stable=(act|(hi<=0)).all(2);J=np.einsum('isj,ijk->isk',act*C,H);off=D[:,None]+(act*C*bias[:,None]).sum(2)
  low=np.where(stable,off+np.minimum(J*L,J*U).sum(2),D[:,None]+np.minimum(C*np.maximum(lo,0),C*np.maximum(hi,0)).sum(2))
  high=np.where(stable,off+np.maximum(J*L,J*U).sum(2),D[:,None]+np.maximum(C*np.maximum(lo,0),C*np.maximum(hi,0)).sum(2))
  expected_counts={'227':(1166,166,48,156),'349':(1128,185,4,219)}
  n=(int((low>0).sum()),int(((low<=0)&stable).sum()),int(((low<=0)&~stable&(high<=0)).sum()),int(((low<=0)&~stable&(high>0)).sum()))
  req(n==expected_counts[seed],'CP196 aggregate continuity')
  c=dict(whole_positive=n[0],stable_nonpositive_min=n[1],unstable_nonpositive_upper=n[2],unstable_unresolved=n[3],stable_partial=0,stable_empty=0,unstable_boxes_examined=0,unstable_positive_boxes=0,unstable_empty_boxes=0,activation_regions=0,positive_regions=0,low_band_regions=0,high_band_regions=0,near_degenerate_polygons=0,area_relative_error_max=0.,projected_vertices_total=0,max_activation_regions_per_box=0)
  for i in range(768):
   q,l,r,aa,bb=keys[i];P=Q[[l,r]];s=2*Y[i]-1;bj=bias[i];cw=s*(V[1]-V[0]);dw=D[i]
   for j in range(2):
    if low[i,j]>0 or high[i,j]<=0:
     if stable[i,j] and low[i,j]<=0:c['stable_empty']+=1
     continue
    # Zonotope projection of source box. Only geometry; no model calls, no sampled points.
    z=P@L[i,j];edges=(P*(U[i,j]-L[i,j])[None,:]).T
    poly=hull([z]);poly=np.array([z])
    for e in edges:poly=hull(np.concatenate([poly,poly+e],axis=0))
    a=area(poly);req(a>0 and len(poly)<=8,'zonotope shape')
    if stable[i,j]:
     parts=[(poly,act[i,j].tolist())];c['stable_partial']+=1
    else:
     parts=partition(poly,M[:,:2],bj);c['unstable_boxes_examined']+=1
    req(len(parts)<=529,'arrangement bound')
    a2=sum(area(z) for z,_ in parts);err=abs(a-a2)/a;c['area_relative_error_max']=max(c['area_relative_error_max'],err);req(err<=1e-7,'area conservation')
    c['activation_regions']+=len(parts);c['max_activation_regions_per_box']=max(c['max_activation_regions_per_box'],len(parts));positive=0
    for pp,bbits in parts:
     if area(pp)<GEO*a:c['near_degenerate_polygons']+=1
     bbits=np.array(bbits);g=(cw*bbits)@M[:,:2];g0=dw+(cw*bbits)@bj
     v=pp@g+g0
     if v.max()<=0:continue
     positive+=1;c['positive_regions']+=1
     # min(m,delta) branches. Polygons are geometry sizing only, not certified constraints.
     for kind,zz in [('low',clip(clip(pp,g,g0),-g,DELTA-g0)),('high',clip(pp,g,g0-DELTA))]:
      if len(zz)>=3:
       c[kind+'_band_regions']+=1;c['projected_vertices_total']+=len(zz)
       if area(zz)<GEO*a:c['near_degenerate_polygons']+=1
    if not stable[i,j]:c['unstable_positive_boxes' if positive else 'unstable_empty_boxes']+=1
    rows.append(dict(seed=seed,row=i,component='FO'[j],stable=bool(stable[i,j]),activation_regions=len(parts),positive_regions=positive))
  req(c['stable_partial']+c['stable_empty']==n[1],'stable split')
  req(c['unstable_boxes_examined']==n[3],'unstable split')
  c['positive_region_obligations']=c['whole_positive']+c['positive_regions']
  c['floor_band_obligations']=c['whole_positive']+c['low_band_regions']+c['high_band_regions']
  c['conservative_hinge_count_upper']=32*c['positive_region_obligations'];c['conservative_added_nnz_upper']=c['positive_region_obligations']*(32*64+645)
  R['results'][seed]=c
  print(json.dumps(dict(seed=seed,results=c),sort_keys=True),flush=True)
 R['limits']='FP64 projected polygon sizing only; no exact lifted polytope construction, no solver, no formal coverage or numerical soundness claim; near-degenerate regions must not be discarded in future certification.'
 R['checks']=dict(anchor_pins='PASS',geometry='PASS',CP196_aggregate_continuity='PASS',projected_area_accounting='PASS',no_observer_access='PASS')
 raw=(json.dumps(rows,sort_keys=True,indent=2)+'\n').encode();(out/'geometry_sizing_rows.json').write_bytes(raw);R['members']={'geometry_sizing_rows.json':dict(sha256=sha(raw),bytes=len(raw))}
 R['status']='DESIGN_GEOMETRY_SIZING_PASS_SCOPED'
req(not out.exists(),'output exists');out.mkdir()
code=1
try:main();code=0
except Exception as e:R['error']=str(e);R['traceback']=traceback.format_exc()
raw=(json.dumps(R,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
with (out/'sizing_terminal.json').open('xb') as f:f.write(raw)
print(json.dumps(dict(status=R['status'],sha256=sha(raw),error=R.get('error'),results=R['results']),sort_keys=True),flush=True)
raise SystemExit(code)