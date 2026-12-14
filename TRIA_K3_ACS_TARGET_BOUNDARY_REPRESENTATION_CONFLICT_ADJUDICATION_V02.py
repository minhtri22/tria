"""Exact source-only routing geometry. No solver, no model forward, no updates."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS'):os.environ[k]='1'
import json,hashlib,gzip,time
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import numpy as np
P=Path('diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_V01')
Q=Path('diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02')
C=Path('diagnostics/TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION')
O=Path('diagnostics/TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V01')
START=time.monotonic()
def req(x,m):
 if not bool(x):raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h,n=None):
 b=p.read_bytes();req(sha(b)==h and (n is None or len(b)==n),'pin '+str(p));return b
def f(x):return F(float(x))
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def area(p):return sum(cross(p[i],p[(i+1)%len(p)]) for i in range(len(p)))/2 if len(p)>=3 else F(0)
def hull(pts):
 a=sorted(set(pts))
 def side(a):
  h=[]
  for v in a:
   while len(h)>=2 and cross(sub(h[-1],h[-2]),sub(v,h[-1]))<=0:h.pop()
   h.append(v)
  return h
 return tuple(side(a)[:-1]+side(a[::-1])[:-1]) if len(a)>=3 else tuple(a)
def proj(P,x):return tuple(dot(r,x) for r in P)
def label(k):return int(('0010','0111','1101','0001')[k[0]][2*int(k[3]>=2)+int(k[4]>=2)])
def box(k,s):
 q,i,j,a,b=k;lo=[.10]*4;hi=[.90]*4
 for k,v in ((i,(.22,.55,.65,.82)[a]),(j,(.18,.35,.45,.77)[b])):
  lo[k]=v+(-.016,.008)[s];hi[k]=v+(-.008,.016)[s]
 return tuple(map(f,lo)),tuple(map(f,hi))
def expbounds(x):
 req(x>=0 and x<20,'exp range')
 term=F(1);s=term
 for i in range(1,96):term*=x/i;s+=term
 tail=term*x/96/(1-x/97)
 return s,s+tail
def softmax_enclosure(w):
 eps=[]
 for row in w:
  r=list(map(f,row));mx=max(r);eb=[expbounds(mx-x) for x in r]
  elo=[1/b for a,b in eb];ehi=[1/a for a,b in eb]
  low=[a/sum(ehi) for a in elo];high=[b/sum(elo) for b in ehi]
  eps.append((low,high))
 return eps
def axes(p):
 if len(p)<2:return []
 return [(-(p[(i+1)%len(p)][1]-p[i][1]),p[(i+1)%len(p)][0]-p[i][0]) for i in range(len(p))]
def sep(A,B):
 best=None
 for n in axes(A)+axes(B):
  d=sum(map(abs,n))
  if not d:continue
  a=[dot(n,x) for x in A];b=[dot(n,x) for x in B]
  g1=min(b)-max(a);g2=min(a)-max(b)
  g=max(g1,g2)/d
  if best is None or g>best[0]:best=(g,n if g1>=g2 else tuple(-x for x in n))
 req(best is not None,'axes')
 return best
def mix(a,b,t):return tuple(x+t*(y-x) for x,y in zip(a,b))
def clip(poly,n,b):
 if not poly:return ()
 if len(poly)==1:return poly if dot(n,poly[0])>=b else ()
 res=[]
 for i,x in enumerate(poly):
  y=poly[(i+1)%len(poly)];a=dot(n,x)-b;d=dot(n,y)-b
  if a>=0:res.append(x)
  if a*d<0:res.append(mix(x,y,a/(a-d)))
 return hull(res)
def intersect(A,B):
 p=B
 for i,u in enumerate(A):
  e=sub(A[(i+1)%len(A)],u);n=(-e[1],e[0]);p=clip(p,n,dot(n,u))
  if not p:break
 return p
def clearance(A,u):
 return min(cross(sub(A[(i+1)%len(A)],v),sub(u,v))/sum(map(abs,sub(A[(i+1)%len(A)],v))) for i,v in enumerate(A))
def fiber(P,lo,hi,u):
 for h,k in combinations(range(4),2):
  det=P[0][h]*P[1][k]-P[0][k]*P[1][h]
  if not det:continue
  fixed=[z for z in range(4) if z not in (h,k)]
  for vals in product(*[(lo[z],hi[z]) for z in fixed]):
   x=[F(0)]*4
   for z,v in zip(fixed,vals):x[z]=v
   a,b=sub(u,proj(P,x));x[h]=(a*P[1][k]-b*P[0][k])/det;x[k]=(b*P[0][h]-a*P[1][h])/det
   if lo[h]<=x[h]<=hi[h] and lo[k]<=x[k]<=hi[k]:
    req(proj(P,x)==u,'fiber identity');return tuple(x)
 raise RuntimeError('fiber absent')
def fs(a):return str(a)
t=json.loads(pin(P/'preflight_terminal.json','2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d'))
h=json.loads(pin(Q/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
c=json.loads(pin(C/'exact_conflict_certificate.json','2ec82206234f71fa6762aa096c6569495d2fdbe117da467a9aab2294afb07225'))
pin(Path('diagnostics/TRIA_K3_ACS_POINTWISE_SIGN_PRESERVATION_ENVELOPE_DESIGN_V01/terminal.json'),'48ec52d3d46490d89c0f5f1790c2ae15bd456ee27f373a2f7f4e338655d248ac')
pin(Path('TRIA_KNOWLEDGE_TRANSFER_K3_V01.py'),'2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
model=Path('diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py');raw=model.read_bytes();req(b'f = np.concatenate((u, q), axis=1)' in raw and b'if arm == "A":' in raw,'B306 representation identity')
R=dict(operation='TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION',parent=200,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,model_source_sha256=sha(raw),results={})
def mem(p,t,n):
 v=t['members'][n];return pin(p/n,v['sha256'],v['bytes'])
for seed in ('227','349'):
 r=json.loads(gzip.decompress(mem(P,t,seed+'_region_roster.json.gz')));by={k['main_row']:k for k in r}
 w=np.frombuffer(mem(Q,h,seed+'_anchor.bin'),dtype='<f8');M=w[16:208].reshape(32,6);V=w[240:304].reshape(2,32)
 Rw=w[:16].reshape(4,4);p=np.exp(Rw-Rw.max(1,keepdims=True));p/=p.sum(1,keepdims=True)
 pr=[tuple(map(f,row)) for row in p];mr=[tuple(map(f,row)) for row in M];b=tuple(map(f,w[208:240]));vr=tuple(f(V[1,k])-f(V[0,k]) for k in range(32));dr=f(w[305])-f(w[304])
 en=softmax_enclosure(Rw);eps=max(sum(max(abs(x-a),abs(x-b)) for x,a,b in zip(row,l,u)) for row,(l,u) in zip(pr,en));req(eps<F(1,10**12),'softmax enclosure');eps=F(1,10**12)
 U=F(*map(int,h['qualification'][seed]['exact_caps'][0]));req(0<U<=F(1,100),'cap')
 # Along logit segment, ||dp/dt||_1 <= U by Cauchy-Schwarz + variance <= U^2.
 # Since sum dp=0, |delta p*x| <= U*(max x-min x)/2 <= U/2.
 # Effective FP64 anchor P differs from exact softmax by <= eps in L1.
 e=U/2+eps;pairerr=2*e;anchorerr=2*eps
 target=c['results'][seed]['target_key'];req(label(target)==1,'target label')
 lock=json.loads(mem(Q,h,seed+'_target_lock.json'));req(lock['target_key']==target,'target lock')
 i,j=target[1:3];Pt=(pr[i],pr[j]);TA=[]
 for comp in range(2):
  lo,hi=box(target,comp);A=hull([proj(Pt,x) for x in product(*zip(lo,hi))]);req(area(A)>0,'target full rank')
  TA.append((lo,hi,A))
 hits=c['results'][seed]['hits'];req(len(hits)=={'227':12,'349':24}[seed],'hit count')
 rows=[]
 for hit in hits:
  k=by[hit['row']];key=k['key'];req(k['boundary'] and key[0]==target[0] and label(key)==0,'opposite label same q')
  lo,hi=box(key,k['component']);Pb=(pr[key[1]],pr[key[2]]);poly=tuple(tuple(map(F,v)) for v in k['polygon']);req(area(poly)>0,'positive region')
  s=-1;bits=[x=='1' for x in k['activation']]
  def margin(u):
   ff=(*u,*[F(int(key[0]==v)) for v in range(4)]);a=[dot(m,ff)+b[v] for v,m in enumerate(mr)]
   req(all(a[v]>=0 if bits[v] else a[v]<=0 for v in range(32)),'activation')
   return s*(dr+dot(vr,[max(F(0),x) for x in a]))
  mm=[margin(u) for u in poly];req(min(mm)==0 and max(mm)>0,'boundary margin')
  face=hull([u for u,m in zip(poly,mm) if m==0]);req(len(face) in (1,2),'zero face')
  for comp,(al,ah,A) in enumerate(TA):
   rec=dict(row=k['main_row'],key=key,component=k['component'],target_component=comp,same_roles=key[1:3]==target[1:3])
   for name,B in [('boundary',face),('correct_closure',poly)]:
    gap,n=sep(A,B);intr=intersect(A,B);req((gap>0)==(not intr),'SAT/clip parity')
    out=dict(anchor_effective_gap=float(gap),gap_exact=fs(gap),normal=list(map(fs,n)),intersection_vertices=len(intr))
    if gap>pairerr:out['verdict']='SEPARATED_ALL_ADMISSIBLE_ROUTING'
    elif gap>anchorerr:out['verdict']='SEPARATED_AT_ZERO_ROUTING_EXISTENCE'
    elif intr:
     u=tuple(sum(v[j] for v in intr)/len(intr) for j in range(2))
     slack=clearance(A,u);req(slack>=0,'intersection interior');out['intersection_clearance']=float(slack)
     # fixed protected x, target image may move; strict support surplus gives membership for all routing.
     if slack>pairerr:
      x=fiber(Pb,lo,hi,u)
      out.update(verdict='COLLISION_ALL_ADMISSIBLE_ROUTING',protected_x=list(map(fs,x)),anchor_margin=fs(margin(u)),robust_surplus=fs(slack-pairerr))
     elif slack>anchorerr:
      x=fiber(Pb,lo,hi,u)
      out.update(verdict='COLLISION_AT_ZERO_ROUTING_ONLY_WITNESS',protected_x=list(map(fs,x)),anchor_margin=fs(margin(u)))
     else:out['verdict']='UNRESOLVED_TOUCH_OR_SMALL_CLEARANCE'
    else:out['verdict']='UNRESOLVED_SMALL_SEPARATION'
    rec[name]=out
   rows.append(rec)
  req(time.monotonic()-START<120,'bounded')
 def summary(rows):
  from collections import Counter
  return {n:dict(Counter(x[n]['verdict'] for x in rows)) for n in ('boundary','correct_closure')}
 R['results'][seed]=dict(target=target,cap=fs(U),softmax_error_upper=float(eps),pair_error_upper=fs(pairerr),pair_error_float=float(pairerr),all=summary(rows),same_roles=summary([x for x in rows if x['same_roles']]),rows=rows)
 print(seed,json.dumps({k:v for k,v in R['results'][seed].items() if k!='rows'},sort_keys=True),flush=True)
 print(seed,'same roles',json.dumps([x for x in rows if x['same_roles']],sort_keys=True),flush=True)
R['status']='REPRESENTATION_GEOMETRY_ADJUDICATION_COMPLETE_SCOPED'
R['limits']='Real arithmetic candidate routing; exact binary-rational effective anchor correct roster. Exact softmax anchor enclosure; cap perturbation uniform. Robust collision witness sufficient only if found; zero routing separation disproves forced overlap of tested pair, not full functional feasibility. Scope 36 prior conflict regions, target F/O separately, not all protected domains. No model evaluation.'
R['elapsed']=time.monotonic()-START
O.mkdir(exist_ok=False);raw=(json.dumps(R,indent=2,sort_keys=True,allow_nan=False)+'\n').encode();(O/'terminal.json').write_bytes(raw);print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
