"""Pointwise sign-envelope design audit. Exact binary-rational algebra, no solver."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
import json,hashlib,io,gzip,time
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from collections import defaultdict
import numpy as np
from scipy.sparse import csr_matrix
P=Path('diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_V01')
Q=Path('diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02')
C=Path('diagnostics/TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION')
O=Path('diagnostics/TRIA_K3_ACS_POINTWISE_SIGN_PRESERVATION_ENVELOPE_DESIGN_V01')
START=time.monotonic();alpha=F(1,2)
def req(x,m):
 if not bool(x):raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h,n=None):
 b=p.read_bytes();req(sha(b)==h and (n is None or len(b)==n),'pin '+str(p));return b
def f(x):return F(float(x))
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def area(p):return sum(cross(p[i],p[(i+1)%len(p)]) for i in range(len(p)))/2
def inside(p,u):return all(cross(sub(p[(i+1)%len(p)],p[i]),sub(u,p[i]))>=0 for i in range(len(p)))
def proj(P,x):return tuple(dot(r,x) for r in P)
def label(k):return int(('0010','0111','1101','0001')[k[0]][2*int(k[3]>=2)+int(k[4]>=2)])
def box(k,s):
 q,i,j,a,b=k;lo=[.10]*4;hi=[.90]*4
 for k,v in ((i,(.22,.55,.65,.82)[a]),(j,(.18,.35,.45,.77)[b])):
  lo[k]=v+(-.016,.008)[s];hi[k]=v+(-.008,.016)[s]
 return tuple(map(f,lo)),tuple(map(f,hi))
def lift(poly,P,lo,hi):
 corners=[(x,proj(P,x)) for x in product(*zip(lo,hi))]
 verts={x for x,u in corners if inside(poly,u)}
 # rank 1 active semantic constraints -> box edge intersections
 for h in range(4):
  others=[k for k in range(4) if k!=h]
  for v in product(*[(lo[k],hi[k]) for k in others]):
   x=list(lo)
   for k,z in zip(others,v):x[k]=z
   xa=tuple(x);x[h]=hi[h];xb=tuple(x);ua,ub=proj(P,xa),proj(P,xb)
   for i,u in enumerate(poly):
    e=sub(poly[(i+1)%len(poly)],u);za=cross(e,sub(ua,u));zb=cross(e,sub(ub,u))
    if za*zb<0:
     t=za/(za-zb);x=tuple(a+t*(b-a) for a,b in zip(xa,xb))
     if inside(poly,proj(P,x)):verts.add(x)
 # rank 2 active semantic constraints -> fibers of polygon vertices
 for u in poly:
  found=False
  for h,k in combinations(range(4),2):
   det=P[0][h]*P[1][k]-P[0][k]*P[1][h]
   if not det:continue
   fixed=[z for z in range(4) if z not in (h,k)]
   for vals in product(*[(lo[z],hi[z]) for z in fixed]):
    x=[F(0)]*4
    for z,v in zip(fixed,vals):x[z]=v
    a,b=sub(u,proj(P,x));x[h]=(a*P[1][k]-b*P[0][k])/det;x[k]=(b*P[0][h]-a*P[1][h])/det
    if lo[h]<=x[h]<=hi[h] and lo[k]<=x[k]<=hi[k]:
     x=tuple(x);req(proj(P,x)==u,'fiber identity');verts.add(x);found=True
  req(found,'fiber exists')
 req(verts and all(inside(poly,proj(P,x)) and all(a<=v<=b for a,v,b in zip(lo,x,hi)) for x in verts),'lift membership')
 return sorted(verts)
t=json.loads(pin(P/'preflight_terminal.json','2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d'))
h=json.loads(pin(Q/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
c=json.loads(pin(C/'exact_conflict_certificate.json','2ec82206234f71fa6762aa096c6569495d2fdbe117da467a9aab2294afb07225'))
R=dict(operation='TRIA_K3_ACS_POINTWISE_SIGN_PRESERVATION_ENVELOPE_DESIGN',parent=199,alpha='1/2',LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,results={})
def mem(p,t,n):
 v=t['members'][n];return pin(p/n,v['sha256'],v['bytes'])
for seed in ('227','349'):
 z=np.load(io.BytesIO(mem(P,t,seed+'_ACS_LP_input.npz')),allow_pickle=False);A=csr_matrix((z['data'],z['indices'],z['indptr']),shape=tuple(z['shape']));rhs=z['rhs'];lim=z['limits']
 r=json.loads(gzip.decompress(mem(P,t,seed+'_region_roster.json.gz')));by={k['main_row']:k for k in r}
 w=np.frombuffer(mem(Q,h,seed+'_anchor.bin'),dtype='<f8');M=w[16:208].reshape(32,6);V=w[240:304].reshape(2,32)
 Rw=w[:16].reshape(4,4);p=np.exp(Rw-Rw.max(1,keepdims=True));p/=p.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in p];mr=[tuple(map(f,row)) for row in M];b=tuple(map(f,w[208:240]));vr=tuple(f(V[1,k])-f(V[0,k]) for k in range(32));dr=f(w[305])-f(w[304])
 caps=h['qualification'][seed]['exact_caps'];U=F(int(caps[0][0]),int(caps[0][1]));req(f(float(U))==U,'binary cap')
 acq=c['results'][seed]['acquisition_row'];target_rhs=f(rhs[acq]);hits=c['results'][seed]['hits'];req(len(hits)=={'227':12,'349':24}[seed],'conflict count')
 def row(i):
  rr=A.getrow(i);return {int(j):f(v) for j,v in zip(rr.indices,rr.data)}
 ar=row(acq)
 # Sound lower bound on target+prospective row from only |D|<=v, |D_R|<=r, 0<=v,r<=1, hinge nonnegativity.
 def bound(a,b):
  s=defaultdict(F,a)
  for j,v in b.items():s[j]+=v
  req(all(v>=0 for j,v in s.items() if j>=613),'nonnegative hinges')
  req(all(s[j]>=0 for j in range(306,613)),'nonnegative abs coefficients')
  sl=[s[306+j]-abs(s[j]) for j in range(306)]
  rr=s[612]+sum(min(F(0),x) for x in sl[:16])
  L=sum(min(F(0),x) for x in sl[16:])+min(F(0),rr)
  return L, sum(x<0 for x in sl),rr
 def pointrow(k,x):
  q,i,j,aa,bb=k['key'];sgn=2*label(k['key'])-1;P0=(pr[i],pr[j]);u=proj(P0,x);feat=(*u,*[F(int(q==v)) for v in range(4)])
  a=[dot(m,feat)+b[v] for v,m in enumerate(mr)]
  bits=[v=='1' for v in k['activation']];req(all(a[v]>=0 if bits[v] else a[v]<=0 for v in range(32)),'activation at vertex')
  hidden=[max(F(0),v) for v in a];margin=sgn*(dr+dot(vr,hidden));req(margin>=0,'margin at vertex')
  g=defaultdict(F)
  g[304]=sgn*U;g[305]=-sgn*U
  # negative lower increment: active signed anchor readout * affine T(x), minus remainder;
  # inherited shared hinge weights/constraints are kept exactly, including inactive c<0.
  for v in range(32):
   c0=sgn*vr[v];hm=hidden[v];Hcap=(4+(abs(mr[v][0])+abs(mr[v][1]))/2)*U+U*U
   g[240+v]+=sgn*U*hm;g[272+v]-=sgn*U*hm
   g[546+v]+=U*Hcap;g[578+v]+=U*Hcap
   if bits[v] and c0:
    for slot,role in enumerate((i,j)):
     for kk in range(4):g[4*role+kk]-=c0*U*mr[v][slot]*P0[slot][kk]*(x[kk]-u[slot])
    for kk,ff in enumerate(feat):g[16+6*v+kk]-=c0*U*ff
    g[208+v]-=c0*U
    g[612]+=abs(c0)*(1+(abs(mr[v][0])+abs(mr[v][1]))/2)*U*U
  # Shared hinge terms are inherited from the sealed main row; their coefficients are abs(c) in binary64.
  # For exact rational design use exact |c|. Verify mapping in builder ordering, then round conservatively later.
  hv=[(j,v) for j,v in row(k['main_row']).items() if j>=613]
  expected=[v for v in range(32) if sgn*vr[v]<0]
  # all negative signed weights, active or inactive, have one hinge.
  req(len(hv)==len(expected)==k['hinges'],'hinge mapping')
  for (col,val),v in zip(hv,expected):
   req(val==f(float(abs(vr[v]))),'hinge weight identity');g[col]=abs(vr[v])
  return {j:v for j,v in g.items() if v},(1-alpha)*margin,margin
 stats=dict(boundary_regions=0,old_main_nnz=0,new_main_nnz=0,vertices=0,zero_margin_vertices=0,old_conflicts=len(hits),conflict_regions_with_direct_contradiction=0,conflict_regions_without_checked_direct_contradiction=0,conflict_vertices=0,conflict_vertex_direct_contradictions=0)
 detail=[]
 # reconstruct exact vertices of 36 conflict regions only; size all boundary regions using sealed vertex counts and structural nnz upper bound.
 for k in r:
  if not k['boundary']:continue
  stats['boundary_regions']+=1;stats['old_main_nnz']+=A.getrow(k['main_row']).nnz;stats['vertices']+=k['lift_vertices']
  # each vertex: 8 R + 96 M +32 b +64 V +2 d +64 vV +1 r + up to 32 shared hinges
  stats['new_main_nnz']+=267*k['lift_vertices']+k['hinges']*k['lift_vertices']
 for hit in hits:
  k=by[hit['row']];poly=[tuple(map(F,v)) for v in k['polygon']];req(area(poly)>0,'polygon orientation')
  q,i,j,aa,bb=k['key'];lo,hi=box(k['key'],k['component']);verts=lift(poly,(pr[i],pr[j]),lo,hi);req(len(verts)==k['lift_vertices'],'sealed vertex count parity')
  oldL,_,_=bound(ar,row(k['main_row']));req(oldL>target_rhs,'old pair exact contradiction')
  remain=[];bounds=[];zero=0;maxmargin=F(0);maxrhs=F(0)
  for x in verts:
   a,bb,margin=pointrow(k,x);L,neg,rr=bound(ar,a);gap=L-target_rhs-bb
   zero+=int(margin==0);maxmargin=max(maxmargin,margin);maxrhs=max(maxrhs,bb)
   req(bb>=0,'zero update feasibility')
   bounds.append(gap)
   if gap>0:remain.append(dict(vertex=[str(v) for v in x],margin=str(margin),lower=str(L),rhs=str(target_rhs+bb),gap=str(gap),negative_abs_slacks=neg,router_slack=str(rr)))
  req(zero>0 and maxmargin>0,'boundary and interior vertices')
  stats['conflict_vertices']+=len(verts);stats['zero_margin_vertices']+=zero;stats['conflict_vertex_direct_contradictions']+=len(remain)
  stats['conflict_regions_with_direct_contradiction']+=int(bool(remain));stats['conflict_regions_without_checked_direct_contradiction']+=int(not remain)
  detail.append(dict(old_row=k['main_row'],key=k['key'],component=k['component'],vertices=len(verts),zero_margin_vertices=zero,max_anchor_margin=float(maxmargin),max_rhs_slack=float(maxrhs),old_contradiction_gap=float(oldL-target_rhs),max_pair_gap=float(max(bounds)),min_pair_gap=float(min(bounds)),remaining_count=len(remain),remaining=remain))
  req(time.monotonic()-START<120,'bounded design audit')
 stats['nnz_upper_estimate']=int(A.nnz-stats['old_main_nnz']+stats['new_main_nnz'])
 R['results'][seed]=dict(stats=stats,detail=detail)
 print(seed,json.dumps(stats,sort_keys=True),flush=True)
 print(seed,'details',json.dumps([{k:v for k,v in d.items() if k!='remaining'} for d in detail],sort_keys=True),flush=True)
R['status']='POINTWISE_DESIGN_CONFLICT_AUDIT_COMPLETE_SCOPED'
R['limits']='No LP built/solved. Shared hinge rows inherited conceptually; exact rational main-row design uses frozen effective routing, not mathematical softmax. Pair lower bound is sufficient for contradiction only; absence is not feasibility. Vertex sizing uses sealed counts; no whole-roster vertex rebuild.'
R['elapsed']=time.monotonic()-START
O.mkdir(exist_ok=False);raw=(json.dumps(R,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();(O/'terminal.json').write_bytes(raw);print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
