"""ACS CP197 exact-rational source geometry and sparse envelope preflight. No solves."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
import numpy as np, scipy, json, hashlib, time, io, traceback, math
from fractions import Fraction as F
from pathlib import Path
from itertools import product, combinations, permutations
from scipy.sparse import csr_matrix, coo_matrix, hstack, vstack
ROOT=Path.cwd();P=ROOT/'diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02';A=ROOT/'diagnostics/TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01'
OUT=ROOT/'diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_V01'
START=time.monotonic();DEADLINE=180;DELTA=F(1,1000000);TOL=1e-8
R=dict(operation='TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_EXECUTION',status='HOLD_TECHNICAL',parent=197,knowledge_ids=83,model_calls=0,LP=0,updates=0,observer_reads=0,pins={},members={},results={},checks={})
def req(ok,m):
 if not bool(ok):raise RuntimeError(m)
def timecheck():req(time.monotonic()-START<DEADLINE,'bounded geometry/coefficient preflight deadline')
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h,n=None):
 b=p.read_bytes();req(sha(b)==h and (n is None or len(b)==n),'pin '+str(p));R['pins'][p.relative_to(ROOT).as_posix()]=h;return b
def member(p,t,n):
 v=t['members'][n];return pin(p/n,v['sha256'],v['bytes'])
def put(n,b):
 with (OUT/n).open('xb') as f:f.write(b)
 R['members'][n]=dict(bytes=len(b),sha256=sha(b))
def save(n,x):put(n,(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode())
def f(x):return F(float(x))
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def area(p):return sum((cross(p[i],p[(i+1)%len(p)]) for i in range(len(p))),F(0))/2 if len(p)>=3 else F(0)
def hull(pts):
 a=sorted(set(pts))
 def side(a):
  h=[]
  for v in a:
   while len(h)>=2 and cross(sub(h[-1],h[-2]),sub(v,h[-1]))<=0:h.pop()
   h.append(v)
  return h
 return tuple(side(a)[:-1]+side(a[::-1])[:-1]) if len(a)>=3 else tuple(a)
def clip(poly,g,b):
 if len(poly)<3:return ()
 v=[dot(g,x)+b for x in poly];q=[]
 if min(v)>=0:return poly
 if max(v)<=0:return ()
 for i,x in enumerate(poly):
  j=(i+1)%len(poly);y=poly[j];a,d=v[i],v[j]
  if a>=0:q.append(x)
  if a*d<0:
   t=a/(a-d);q.append(tuple(x[k]+t*(y[k]-x[k]) for k in range(2)))
 q=hull(q)
 return q if area(q)>0 else ()
def proj(P,x):return tuple(dot(r,x) for r in P)
def inside(p,u):return all(cross(sub(p[(i+1)%len(p)],p[i]),sub(u,p[i]))>=0 for i in range(len(p)))
def extrema(g,b,poly):
 v=[dot(g,u)+b for u in poly];return min(v),max(v)
def interval(g,L,H):
 return sum(min(a*l,a*h) for a,l,h in zip(g,L,H)),sum(max(a*l,a*h) for a,l,h in zip(g,L,H))
def lowfloat(x):
 y=float(x)
 if f(y)>x:y=np.nextafter(y,-np.inf)
 return float(y)
def highfloat(x):
 y=float(x)
 if f(y)<x:y=np.nextafter(y,np.inf)
 return float(y)
def fs(x):return str(x)
def main():
 T=json.loads(pin(P/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
 AT=json.loads(pin(A/'terminal.json','c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f'))
 pin(ROOT/'TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02.py','aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c')
 pin(ROOT/'TRIA_KNOWLEDGE_TRANSFER_K3_V01.py','2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
 pin(ROOT/'diagnostics/TRIA_K3_SOURCE_DOMAIN_CERTIFICATE_COVERAGE_LOCALIZATION_V02/terminal.json','d00bc90c858e03ad2d7112cd9c5d908da90b36f8ace6b991e23cb0504e4c9553')
 fit=np.frombuffer(member(P,T,'fit.bin'),dtype='<f8').reshape(192,16)
 specs=[];fitmap=[];tables=('0010','0111','1101','0001')
 for g,(q,(i,j)) in enumerate(product(range(4),permutations(range(4),2))):
  for aa,bb in product(range(4),repeat=2):
   key=(q,i,j,aa,bb);y=int(tables[q][2*int(aa>=2)+int(bb>=2)])
   if aa%2==(g+bb//2)%2 and bb%2==(g//2+aa//2)%2:fitmap.append((len(specs),key,y))
   for s in range(2):
    lo=[.10]*4;hi=[.90]*4
    for k,v in ((i,(.22,.55,.65,.82)[aa]),(j,(.18,.35,.45,.77)[bb])):
     lo[k]=v+(-.016,.008)[s];hi[k]=v+(-.008,.016)[s]
    req((lo[i]>=.60)==(hi[i]>=.60) and (lo[j]>=.40)==(hi[j]>=.40),'constant label')
    specs.append((key,s,y,tuple(map(f,lo)),tuple(map(f,hi))))
 req(len(specs)==1536 and len(fitmap)==192,'source roster')
 for k,(_,key,y) in enumerate(fitmap):req(tuple(fit[k,j:j+4].argmax() for j in (4,8,12))==key[:3],'fit order')
 for seed in ('227','349'):
  timecheck()
  W=np.frombuffer(member(P,T,seed+'_anchor.bin'),dtype='<f8');req(W.shape==(306,),'anchor shape')
  Rw=W[:16].reshape(4,4);M=W[16:208].reshape(32,6);bb=W[208:240];V=W[240:304].reshape(2,32);dd=W[304:]
  Q=np.exp(Rw-Rw.max(1,keepdims=True));Q/=Q.sum(1,keepdims=True);Qr=tuple(tuple(map(f,row)) for row in Q);Mr=tuple(tuple(map(f,row)) for row in M);br=tuple(map(f,bb));vr=tuple(f(V[1,j])-f(V[0,j]) for j in range(32));dr=f(dd[1])-f(dd[0])
  lock=json.loads(member(P,T,seed+'_target_lock.json'));qinfo=T['qualification'][seed];req(lock==qinfo,'target lock parity')
  target=lock['target'];req(target=={'227':171,'349':182}[seed] and tuple(lock['target_key'])==fitmap[target][1],'fixed target')
  U,L=map(lambda p:F(int(p[0]),int(p[1])),qinfo['exact_caps']);uf=float(U);lf=float(L)
  zraw=member(P,T,seed+'_LP_input.npz')
  with np.load(io.BytesIO(zraw),allow_pickle=False) as z:
   old=csr_matrix((z['data'],z['indices'],z['indptr']),shape=tuple(z['shape']));rhs0=z['rhs'];objective0=z['c'];lim0=z['limits']
  nr,nc=old.shape;req(list(old.shape)==qinfo['shape'] and old.nnz==qinfo['nnz'],'base exact sparse shape')
  # CP192 unchanged whole-box target, point, retention and CE constraints all inherited.
  # Geometry obligation construction uses no historic candidate or observer.
  rr=[];cc=[];vv=[];rhs=[];n=nc;roster=[];supports=[];stats=dict(whole=0,empty_upper=0,stable_partial=0,unstable_partial=0,partial_positive_boxes=0,exact_empty_ambiguous=0,activation_regions=0,positive_regions=0,boundary_regions=0,interior_regions=0,lift_vertices=0,near_degenerate_retained=0,max_regions=0,zero_increment_max=0.,coefficient_probe_error=0.,max_hinge_nnz=0,max_main_nnz=0)
  probe=np.sin(np.arange(306)+1)*min(uf/4,lf/306);probevec=np.r_[probe,abs(probe),max(abs(probe[:16]))]/uf
  def row(a,b):
   k=len(rhs)
   for i,v in a:
    if v:rr.append(k);cc.append(int(i));vv.append(float(v))
   rhs.append(float(b))
  def make_obligation(key,s,y,lo,hi,poly,verts,anchor_lo,pre_lo,pre_hi,bits,kind):
   nonlocal n
   timecheck()
   q,i,j,aa,bbb=key;roles=(i,j);pp=(Qr[i],Qr[j]);sign=2*y-1;cv=np.array([float(sign*x) for x in vr]);center=tuple((a+b)/2 for a,b in zip(lo,hi));u0=proj(pp,center)
   # exact affine support on lifted vertices, or the original box for whole-positive case.
   if verts is None:
    d=[];qs=[]
    for l,P0 in enumerate(pp):
     dl,dh=interval(P0,sub(lo,center),sub(hi,center));d.append(max(abs(dl),abs(dh)));qs.append([])
     for k in range(4):
      g=tuple(P0[k]*(F(int(k==h))-P0[h]) for h in range(4));a,b=interval(g,sub(lo,center),sub(hi,center));qs[l].append(max(abs(a),abs(b)))
   else:
    d=[F(0),F(0)];qs=[[F(0)]*4 for _ in range(2)]
    for x,u in verts:
     du=sub(u,u0);dx=sub(x,center)
     for l in range(2):
      d[l]=max(d[l],abs(du[l]))
      for k in range(4):qs[l][k]=max(qs[l][k],abs(pp[l][k]*(dx[k]-du[l])))
   qv=np.array([[highfloat(a) for a in z] for z in qs]);dv=np.array([highfloat(x) for x in d])
   plo=np.array([lowfloat(x) for x in pre_lo]);phi=np.array([highfloat(x) for x in pre_hi])
   if bits is not None:
    req(all((pre_lo[k]>=0 if b else pre_hi[k]<=0) for k,b in enumerate(bits)),'activation exact extrema')
   hlow=np.maximum(0,plo);hhigh=np.maximum(0,phi);hm=(hlow+hhigh)/2;hr=(hhigh-hlow)/2
   pfloat=np.array([[float(a) for a in r] for r in pp]);cx=np.array(list(map(float,center)));u=np.array(list(map(float,u0)))
   features=np.r_[u,np.eye(4)[q]]
   Ju=np.zeros((2,16))
   for l,role in enumerate(roles):Ju[l,4*role:4*role+4]=pfloat[l]*(cx-u[l])
   Hcap=(4+abs(M[:,:2]).sum(1)/2)*uf+uf**2
   increment=np.zeros(613);increment[304:306]=[-sign*uf,sign*uf];terms=[];direct=0.
   Dm=probe[16:208].reshape(32,6);vrp=abs(probe[:16]).reshape(4,4);rp=max(abs(probe[:16]));dvV=probe[272:304]-probe[240:272];avV=abs(probe[272:304])+abs(probe[240:272])
   for k,c in enumerate(cv):
    increment[[240+k,272+k]]=[-sign*uf*hm[k],sign*uf*hm[k]]
    increment[[546+k,578+k]]=-uf*(hr[k]+Hcap[k])
    direct+=sign*dvV[k]*hm[k]-avV[k]*(hr[k]+Hcap[k])
    if not c:continue
    Tj=np.zeros(613);Tj[:16]=uf*(M[k,:2]@Ju);off=16+6*k;Tj[off:off+6]=uf*features;Tj[208+k]=uf
    sp=np.zeros(613)
    for l,role in enumerate(roles):
     sp[306+4*role:310+4*role]+=uf*abs(M[k,l])*qv[l];sp[306+off+l]=uf*dv[l]
    sp[612]=(abs(M[k,:2]).sum()/2+1)*uf**2;Al=Tj-sp;Zu=Tj+sp
    active=(pre_lo[k]>=0 and pre_hi[k]>0);inactive=pre_hi[k]<=0
    tj=float(M[k,:2]@(Ju@probe[:16])+Dm[k]@features+probe[208+k])
    spread=sum(abs(M[k,l])*float(qv[l]@vrp[role])+dv[l]*abs(Dm[k,l]) for l,role in enumerate(roles))+(abs(M[k,:2]).sum()/2+1)*uf*rp
    al,zu=tj-spread,tj+spread
    if active:
     if c>0:increment+=c*Al;direct+=c*al
     else:increment+=c*Zu;terms.append((-Al,-plo[k],c));direct+=c*(zu+max(0,-plo[k]-al))
    elif inactive:
     if c<0:terms.append((Zu,phi[k],c));direct+=c*max(0,phi[k]+zu)
    elif c>0:terms.append((-Al,0.,-c));direct-=c*max(0,-al)
    else:terms.append((Zu,0.,c));direct+=c*max(0,zu)
   direct+=sign*(probe[305]-probe[304])
   val=float(increment@probevec);main=[(k,-increment[k]) for k in np.flatnonzero(increment)]
   for coef,off,c in terms:
    req(off<=0 and c<0,'minimal zero hinge')
    nz=np.flatnonzero(coef);req(len(nz)+1<=24,'hinge structural cap')
    stats['max_hinge_nnz']=max(stats['max_hinge_nnz'],len(nz)+1)
    val+=c*max(0,float(coef@probevec)+off)
    row([(k,coef[k]) for k in nz]+[(n,-1)],-off);main.append((n,-c));n+=1
   err=abs(val-direct);stats['coefficient_probe_error']=max(stats['coefficient_probe_error'],err);req(err<=TOL,'coefficient independent probe parity')
   req(len(main)<=371,'main structural cap');stats['max_main_nnz']=max(stats['max_main_nnz'],len(main))
   # Exact L-floor converted downwards. Boundary has exact zero RHS, never negative tolerance.
   if anchor_lo<=0:
    req(anchor_lo==0 and kind=='partial','boundary classification')
    rhsval=0.;stats['boundary_regions']+=1
   else:
    rhsval=lowfloat(anchor_lo-min(anchor_lo,DELTA));stats['interior_regions']+=1
   req(rhsval>=0,'zero feasibility');row(main,rhsval)
   roster.append(dict(key=list(key),component=s,kind=kind,anchor_lower=fs(anchor_lo),boundary=anchor_lo==0,polygon=[] if poly is None else [[fs(x) for x in v] for v in poly],activation=None if bits is None else ''.join('1' if v else '0' for v in bits),lift_vertices=0 if verts is None else len(verts),pre_low=[fs(x) for x in pre_lo],pre_high=[fs(x) for x in pre_hi],q=[[fs(x) for x in z] for z in qs],d=[fs(x) for x in d],rhs=rhsval,main_row=nr+len(rhs)-1,hinges=len(terms)))
  for idx,(key,s,y,lo,hi) in enumerate(specs):
   timecheck();q,i,j,aa,b=key;pp=(Qr[i],Qr[j]);sgn=2*y-1;cw=tuple(sgn*v for v in vr);d0=sgn*dr
   bias=tuple(Mr[k][2+q]+br[k] for k in range(32));g=tuple(Mr[k][:2] for k in range(32))
   preL=[];preH=[]
   for k in range(32):
    hx=tuple(g[k][0]*pp[0][h]+g[k][1]*pp[1][h] for h in range(4));a,b=interval(hx,lo,hi);preL.append(a+bias[k]);preH.append(b+bias[k])
   stable=all(a>=0 or b<=0 for a,b in zip(preL,preH));bits=tuple(a>=0 and b>0 for a,b in zip(preL,preH))
   if stable:
    gg=tuple(sum(cw[k]*g[k][h] for k in range(32) if bits[k]) for h in range(2));oo=d0+sum(cw[k]*bias[k] for k in range(32) if bits[k])
    hx=tuple(gg[0]*pp[0][h]+gg[1]*pp[1][h] for h in range(4));mn,mx=interval(hx,lo,hi);mn+=oo;mx+=oo
   else:
    mn=d0+sum(min(c*max(0,a),c*max(0,b)) for c,a,b in zip(cw,preL,preH));mx=d0+sum(max(c*max(0,a),c*max(0,b)) for c,a,b in zip(cw,preL,preH))
   if mn>0:
    stats['whole']+=1;make_obligation(key,s,y,lo,hi,None,None,mn,preL,preH,None,'whole');continue
   if mx<=0:stats['empty_upper']+=1;continue
   # exact projection from 16 vertices; rank two proved by nonzero 2x2 minor.
   corners=[(x,proj(pp,x)) for x in product(*zip(lo,hi))];poly=hull([u for x,u in corners]);a0=area(poly);req(a0>0 and len(poly)<=8,'exact rank/zonotope')
   parts=[(poly,())]
   for k in range(32):
    nxt=[]
    for p,bt in parts:
     l,h=extrema(g[k],bias[k],p)
     if l>=0:nxt.append((p,bt+(h>0,)))
     elif h<=0:nxt.append((p,bt+(False,)))
     else:
      u=clip(p,g[k],bias[k]);v=clip(p,tuple(-x for x in g[k]),-bias[k])
      req(area(u)>0 and area(v)>0 and area(u)+area(v)==area(p),'exact activation partition')
      nxt.extend(((u,bt+(True,)),(v,bt+(False,))))
    parts=nxt
   req(sum(area(p) for p,bt in parts)==a0,'exact area partition');stats['activation_regions']+=len(parts);stats['max_regions']=max(stats['max_regions'],len(parts))
   # Precompute box edges and inverse systems for fiber vertices.
   edges=[]
   for h in range(4):
    others=[k for k in range(4) if k!=h]
    for v in product(*[(lo[k],hi[k]) for k in others]):
     x=list(lo)
     for k,z in zip(others,v):x[k]=z
     xa=tuple(x);x[h]=hi[h];xb=tuple(x);edges.append((xa,xb,proj(pp,xa),proj(pp,xb)))
   inverses=[]
   for h,k in combinations(range(4),2):
    det=pp[0][h]*pp[1][k]-pp[0][k]*pp[1][h]
    if not det:continue
    fixed=[z for z in range(4) if z not in (h,k)]
    for vals in product(*[(lo[z],hi[z]) for z in fixed]):
     x=[F(0)]*4
     for z,v in zip(fixed,vals):x[z]=v
     inverses.append((h,k,det,tuple(x),proj(pp,x)))
   req(inverses,'rank proof')
   cache={}
   def fiber(u):
    if u in cache:return cache[u]
    ans=set()
    for h,k,det,x,ux in inverses:
     a,b=sub(u,ux);xx=list(x);xx[h]=(a*pp[1][k]-b*pp[0][k])/det;xx[k]=(b*pp[0][h]-a*pp[1][h])/det
     if lo[h]<=xx[h]<=hi[h] and lo[k]<=xx[k]<=hi[k]:
      xx=tuple(xx);req(proj(pp,xx)==u,'fiber exact');ans.add((xx,u))
    req(ans,'nonempty fiber vertex set');cache[u]=ans;return ans
   pos=0
   for p,bt in parts:
    timecheck()
    for k,b0 in enumerate(bt):
     l,h=extrema(g[k],bias[k],p);req(l>=0 if b0 else h<=0,'exact activation predicate')
    gm=tuple(sum(cw[k]*g[k][h] for k in range(32) if bt[k]) for h in range(2));om=d0+sum(cw[k]*bias[k] for k in range(32) if bt[k])
    l,h=extrema(gm,om,p)
    if h<=0:continue
    p2=clip(p,gm,om);req(area(p2)>0,'positive closure')
    l,h=extrema(gm,om,p2);req(l>=0 and h>0,'positive predicate')
    if area(p2)*10**11<a0:stats['near_degenerate_retained']+=1
    verts={(x,u) for x,u in corners if inside(p2,u)}
    for u in p2:verts.update(fiber(u))
    for k,u in enumerate(p2):
     v=p2[(k+1)%len(p2)];e=sub(v,u)
     for xa,xb,ua,ub in edges:
      za=cross(e,sub(ua,u));zb=cross(e,sub(ub,u))
      if za*zb<0:
       t=za/(za-zb);up=tuple(ua[z]+t*(ub[z]-ua[z]) for z in range(2))
       if inside(p2,up):
        xp=tuple(xa[z]+t*(xb[z]-xa[z]) for z in range(4));req(proj(pp,xp)==up,'edge lift equality');verts.add((xp,up))
    req(verts and all(inside(p2,u) and all(lo[k]<=x[k]<=hi[k] for k in range(4)) for x,u in verts),'lift exact membership')
    # rank argument: active semantic rank 0/1/2 -> box vertex/edge-plane intersection/fiber vertex.
    req(set(u for x,u in verts).issuperset(p2),'projected vertex completeness')
    prelo=[];prehi=[]
    for k in range(32):
     a,b=extrema(g[k],bias[k],p2);prelo.append(a);prehi.append(b)
    stats['positive_regions']+=1;stats['lift_vertices']+=len(verts);pos+=1
    make_obligation(key,s,y,lo,hi,p2,verts,l,prelo,prehi,bt,'partial')
   if pos:
    stats['partial_positive_boxes']+=1;stats['stable_partial' if stable else 'unstable_partial']+=1
   else:stats['exact_empty_ambiguous']+=1
   if idx%128==0:print(json.dumps(dict(seed=seed,box=idx,regions=len(roster),elapsed=time.monotonic()-START)),flush=True)
  req(stats['whole']+stats['empty_upper']+stats['partial_positive_boxes']+stats['exact_empty_ambiguous']==1536,'box accounting')
  req(len(roster)==stats['whole']+stats['positive_regions'],'obligation count')
  extra=coo_matrix((vv,(rr,cc)),shape=(len(rhs),n)).tocsr();extra.eliminate_zeros();mat=vstack([hstack([old,csr_matrix((nr,n-nc))],format='csr'),extra],format='csr');mat.eliminate_zeros()
  req(mat.nnz<=2500000 and extra.nnz<=1139*len(roster) and n-nc<=32*len(roster) and np.isfinite(mat.data).all(),'matrix cap')
  rhs=np.r_[rhs0,np.array(rhs)];obj=np.r_[objective0,np.zeros(n-nc)];lim=np.vstack([lim0,np.tile([0.,np.inf],(n-nc,1))])
  # Reconstruct exact CP192 preservation-only zero vector, acquisition rows are sole allowed positive residual.
  pf=np.frombuffer(member(A,AT,seed+'_fit_prediction.bin'),dtype='<f8').reshape(192,4)
  fm=(2*np.array([v[2] for v in fitmap])-1)*(pf[:,1]-pf[:,0]);nb=nc-qinfo['new_aux'];zero=np.zeros(n);zero[nb-384:nb-192]=fm;zero[nb-192:nb]=np.logaddexp(0,-fm)
  res=mat@zero-rhs;bad=np.flatnonzero(res>TOL);req(len(bad)==1 and bad[0]<nr and abs(res[bad[0]]-qinfo['zero_acquisition_residuals'][0])<=TOL,'zero residual exact inherited target')
  req((res[nr:]<=0).all() and np.all(zero>=lim[:,0]) and np.all(zero<=lim[:,1]),'ACS zero feasibility')
  stats.update(obligations=len(roster),base_nnz=old.nnz,nnz=mat.nnz,added_nnz=extra.nnz,added_aux=n-nc,shape=list(mat.shape),zero_new_max=float(res[nr:].max()),zero_acquisition_rows=bad.tolist(),zero_acquisition_residuals=res[bad].tolist(),exact_coverage=True)
  # roster contains exact rational supports; JSON compression keeps evidence budget.
  import gzip
  data=(json.dumps(roster,separators=(',',':'),sort_keys=True)+'\n').encode()
  put(seed+'_region_roster.json.gz',gzip.compress(data,mtime=0))
  buf=io.BytesIO();np.savez_compressed(buf,data=mat.data,indices=mat.indices,indptr=mat.indptr,shape=mat.shape,rhs=rhs,c=obj,limits=lim,base_shape=old.shape,zero_acquisition_rows=bad)
  put(seed+'_ACS_LP_input.npz',buf.getvalue())
  R['results'][seed]=stats;print(json.dumps(dict(seed=seed,status='PREFLIGHT_PASS_SCOPED',stats=stats,elapsed=time.monotonic()-START),sort_keys=True),flush=True)
 req(sum(v['bytes'] for v in R['members'].values())<=134217728,'artifact cap')
 R['checks']=dict(exact_binary_rational_projection='PASS',activation_partition='PASS',lift_support='PASS',zero_preservation='PASS',coefficient_probe='PASS',matrix_caps='PASS',sealed_base='PASS',no_observer='PASS')
 R['limits']='Exact geometry for frozen effective FP64 P and binary-rational weights; support extrema exact and converted outwards, coefficient construction FP64 with independent probe, not a formal outward-rounded full softmax/update certificate. Any feasible rounded result requires conservative postround certification; no solve in this preflight.'
 R['status']='ACS_PREFLIGHT_PASS_SCOPED'
req(not OUT.exists(),'output exists');OUT.mkdir()
code=1
try:main();code=0
except Exception as e:R['error']=str(e);R['traceback']=traceback.format_exc()
R['elapsed']=time.monotonic()-START
save('preflight_terminal.json',R)
print(json.dumps(dict(status=R['status'],terminal=R['members']['preflight_terminal.json'],error=R.get('error'),results=R['results'],elapsed=R['elapsed']),sort_keys=True),flush=True)
raise SystemExit(code)