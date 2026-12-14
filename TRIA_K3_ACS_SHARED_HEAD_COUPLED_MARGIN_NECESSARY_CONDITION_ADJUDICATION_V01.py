"""Necessary coupled logit-change bound, outward binary64 intervals. No optimization."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS'):os.environ[k]='1'
import numpy as np,json,hashlib,time
from fractions import Fraction as F
from pathlib import Path
from itertools import product
START=time.monotonic()
def req(x,m):
 if not bool(x):raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h,n=None):
 b=p.read_bytes();req(sha(b)==h and (n is None or len(b)==n),'pin '+str(p));return b
src=Path('TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V02.py')
raw=pin(src,'80eb2919c3590c56516de4a7d1985b0a920f26c7cff41e246e69866d6e69bfc2')
# Pure source geometry and exact softmax enclosure, no preceding execution.
exec(compile(raw.decode().split("t=json.loads(pin(P/'preflight_terminal.json'",1)[0],str(src),'exec'))
O=Path('diagnostics/TRIA_K3_ACS_SHARED_HEAD_COUPLED_MARGIN_NECESSARY_CONDITION_ADJUDICATION_V01')
Q=Path('diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02')
C=Path('diagnostics/TRIA_K3_ACS_POINTWISE_SIGN_PRESERVATION_ENVELOPE_DESIGN_V01')
t=json.loads(pin(Q/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
p=json.loads(pin(C/'terminal.json','48ec52d3d46490d89c0f5f1790c2ae15bd456ee27f373a2f7f4e338655d248ac'))
pin(Path('diagnostics/TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V01/full_opposite_q3_terminal.json'),'1e64cef126e607e2f1f23736529a409b680eeece75a05cc4bf2ac88d0d682a43')
pin(Path('diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py'),'78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5')
def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def I(x):
 x=np.asarray(x,dtype=float);return (x,x)
def rational(x):
 z=float(x);return (dn(z) if F(z)>x else z,up(z) if F(z)<x else z)
def add(a,b):return dn(a[0]+b[0]),up(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def subI(a,b):return add(a,neg(b))
def mul(a,b):
 z=np.broadcast_arrays(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]);return dn(np.minimum.reduce(z)),up(np.maximum.reduce(z))
def absup(a):return np.maximum(abs(a[0]),abs(a[1]))
def clipI(a,l,h):return np.maximum(a[0],l),np.minimum(a[1],h)
def relu(a):return np.maximum(0,a[0]),np.maximum(0,a[1])
def ix(a,k):return a[0][k],a[1][k]
def expand(a,axis):return np.expand_dims(a[0],axis),np.expand_dims(a[1],axis)
def sumI(a,axis):
 aa=np.moveaxis(a[0],axis,-1);bb=np.moveaxis(a[1],axis,-1);r=I(np.zeros(aa.shape[:-1]))
 for j in range(aa.shape[-1]):r=add(r,(aa[...,j],bb[...,j]))
 return r
def pack(vals,axis=-1):return np.stack([v[0] for v in vals],axis),np.stack([v[1] for v in vals],axis)
def mask(a):return (np.asarray(a[0]>0,dtype=float),np.asarray(a[1]>=0,dtype=float))
def combine_masks(a,b,va,vb,diff):
 # enumerate the four possible shared activation states; exact zero permitted either state.
 al,ah=a;bl,bh=b;shape=np.broadcast_shapes(al.shape,bl.shape,va[0].shape,vb[0].shape)
 lo=np.full(shape,np.inf);hi=np.full(shape,-np.inf)
 for ma,mb,z in ((0,0,I(0)),(1,0,va),(0,1,neg(vb)),(1,1,diff)):
  ok=(al<=ma)&(ma<=ah)&(bl<=mb)&(mb<=bh)
  lo=np.minimum(lo,np.where(ok,z[0],np.inf));hi=np.maximum(hi,np.where(ok,z[1],-np.inf))
 req(np.all(lo<=hi),'mask cases');return lo,hi
def mem(n):
 v=t['members'][n];return pin(Q/n,v['sha256'],v['bytes'])
def cap_upper(g,U,L):
 # Nonnegative coordinate gradient suprema; descending fractional-knapsack bound.
 g=np.sort(g,axis=1)[:,::-1];uf=rational(U)[1]
 k=min(g.shape[1],int(L//U));res=I(np.zeros(g.shape[0]))
 for j in range(k):res=add(res,mul(I(g[:,j]),I(uf)))
 if k<g.shape[1]:res=add(res,mul(I(g[:,k]),I(rational(L-k*U)[1])))
 return res[1]
R=dict(operation='TRIA_K3_ACS_SHARED_HEAD_COUPLED_MARGIN_NECESSARY_CONDITION_ADJUDICATION',parent=201,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,results={})
for seed,target in [('227',[3,2,0,3,2]),('349',[3,3,0,2,3])]:
 w=np.frombuffer(mem(seed+'_anchor.bin'),dtype='<f8');lock=json.loads(mem(seed+'_target_lock.json'));req(lock['target_key']==target,'target')
 U,L=map(lambda v:F(*map(int,v)),t['qualification'][seed]['exact_caps']);uf=rational(U)[1]
 Rw=w[:16].reshape(4,4);pp=np.exp(Rw-Rw.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True)
 en=softmax_enclosure(Rw)
 eps=max(sum(max(abs(f(x)-a),abs(f(x)-b)) for x,a,b in zip(row,l,h)) for row,(l,h) in zip(pp,en));req(eps<F(1,10**12),'softmax error')
 p0=(np.array([[rational(x)[0] for x in lo] for lo,hi in en]),np.array([[rational(x)[1] for x in hi] for lo,hi in en]))
 # p coordinate drift <= U/2; use outward addition.
 pI=clipI(add(p0,(-rational(U/2)[1],rational(U/2)[1])),0,1)
 M0=w[16:208].reshape(32,6);b0=w[208:240];V0=w[240:304].reshape(2,32)
 c0=subI(I(V0[1]),I(V0[0]));M=add(I(M0),(-uf,uf));b=add(I(b0),(-uf,uf));c=add(c0,(-up(2*uf),up(2*uf)))
 # exact fixed source witnesses (CP200 zero margin vertices), no selection by output.
 pairs=[];XX=[];YY=[];roles=[]
 for d in p['results'][seed]['detail']:
  for v in d['remaining']:
   if F(v['margin'])!=0:continue
   y=tuple(map(F,v['vertex']))
   for comp in range(2):
    lo,hi=box(target,comp)
    for x in product(*zip(lo,hi)):
     pairs.append(dict(row=d['old_row'],key=d['key'],protected_component=d['component'],target_component=comp,x=list(map(str,x)),y=list(map(str,y))))
     XX.append(x);YY.append(y);roles.append(d['key'][1:3])
 req(len(pairs)=={'227':3264,'349':6912}[seed],'pair count')
 roles=np.array(roles);n=len(pairs)
 def points(xs):
  return (np.array([[rational(v)[0] for v in x] for x in xs]),np.array([[rational(v)[1] for v in x] for x in xs]))
 X=points(XX);Y=points(YY)
 def routed(x,roles,P):
  pr=(P[0][roles],P[1][roles]);return sumI(mul(expand(x,1),pr),2)
 ra=np.tile(target[1:3],(n,1));rb=roles
 ua=routed(X,ra,pI);ub=routed(Y,rb,pI)
 ua0=routed(X,ra,p0);ub0=routed(Y,rb,p0)
 one=np.tile([0.,0.,0.,1.],(n,1))
 def features(u):return np.concatenate((u[0],one),axis=1),np.concatenate((u[1],one),axis=1)
 fa=features(ua);fb=features(ub);fa0=features(ua0);fb0=features(ub0)
 def pre(fa,M,b):return add(sumI(mul(expand(fa,1),M),2),b)
 aa=pre(fa,M,b);ab=pre(fb,M,b);ma=mask(aa);mb=mask(ab)
 # exact correlation for same routing row, otherwise independent intervals.
 dx=subI(X,Y);same=ra==rb
 duf=routed(dx,ra,pI);du=subI(ua,ub)
 du=(np.where(same,duf[0],du[0]),np.where(same,duf[1],du[1]))
 df=pack([ix(du,(slice(None),j)) for j in range(2)]+[I(np.zeros(n)) for _ in range(4)])
 da=sumI(mul(expand(df,1),M),2)
 # ReLU difference: if both active, exact pre difference. In general monotone 1-Lipschitz implies diff between min(0,da) and max(0,da).
 dh=subI(relu(aa),relu(ab));dh=(np.maximum(dh[0],np.minimum(0,da[0])),np.minimum(dh[1],np.maximum(0,da[1])))
 both=(ma[0]==1)&(mb[0]==1);dh=(np.where(both,da[0],dh[0]),np.where(both,da[1],dh[1]))
 req(np.all(dh[0]<=dh[1]),'hidden interval')
 direct=sumI(mul(c,dh),1)[1]
 # Derivatives of g_A-g_B along the entire parameter segment. Output biases cancel.
 gm=mul(expand(c,-1),combine_masks(expand(ma,-1),expand(mb,-1),expand(fa,1),expand(fb,1),expand(df,1)))
 gb=mul(c,subI(ma,mb))
 # Readout gradients +/- hidden difference.
 gv=absup(dh)
 gr=[I(np.zeros((n,4))) for _ in range(4)]
 for slot in range(2):
  pa=(pI[0][ra[:,slot]],pI[1][ra[:,slot]])
  pb=(pI[0][rb[:,slot]],pI[1][rb[:,slot]])
  ja=mul(pa,subI(X,expand(ix(ua,(slice(None),slot)),-1)))
  jb=mul(pb,subI(Y,expand(ix(ub,(slice(None),slot)),-1)))
  jd=mul(pa,subI(dx,expand(ix(du,(slice(None),slot)),-1)))
  # For same slot/role, use shared routing Jacobian difference; for distinct roles keep separate contributions.
  co=expand(mul(c,ix(M,(slice(None),slot))),-1)
  jdiff=combine_masks(expand(ma,-1),expand(mb,-1),expand(ja,1),expand(jb,1),expand(jd,1))
  together=sumI(mul(co,jdiff),1)
  onlya=sumI(mul(co,mul(expand(ma,-1),expand(ja,1))),1)
  onlyb=neg(sumI(mul(co,mul(expand(mb,-1),expand(jb,1))),1))
  for role in range(4):
   sa=(ra[:,slot]==role)&(rb[:,slot]==role);oa=(ra[:,slot]==role)&~sa;ob=(rb[:,slot]==role)&~sa
   v=tuple(np.where(sa[:,None],t,np.where(oa[:,None],a,np.where(ob[:,None],b,0))) for t,a,b in zip(together,onlya,onlyb))
   gr[role]=add(gr[role],v)
 g=np.concatenate([absup(x) for x in gr]+[absup(gm).reshape(n,192),absup(gb),gv,gv,np.zeros((n,2))],axis=1);req(g.shape==(n,306) and np.isfinite(g).all(),'gradient shape')
 a0=pre(fa0,I(M0),I(b0));b00=pre(fb0,I(M0),I(b0))
 anchor=sumI(mul(c0,subI(relu(a0),relu(b00))),1)
 budget=cap_upper(g,U,L);upper=np.minimum(direct,up(anchor[1]+budget))
 delta=rational(F(1,1000000))[0];gap=dn(delta-upper)
 # Independent simple direct endpoint upper and path upper are both valid. Necessary gap positive proves pair contradiction.
 req(np.isfinite(upper).all(),'finite bounds')
 order=np.argsort(upper);top=[]
 for j in order[:12]:
  top.append(pairs[int(j)]|dict(anchor_difference_lower=float(anchor[0][j]),anchor_difference_upper=float(anchor[1][j]),gradient_change_upper=float(budget[j]),direct_difference_upper=float(direct[j]),coupled_difference_upper=float(upper[j]),necessary_shortfall_lower=float(gap[j])))
 samepairs=np.all(ra==rb,axis=1)
 result=dict(pairs=n,same_roles=int(samepairs.sum()),target_corners_per_boundary=32,zero_boundary_vertices=n//32,contradictions=int((gap>0).sum()),same_role_contradictions=int(((gap>0)&samepairs).sum()),min_upper=float(upper.min()),max_upper=float(upper.max()),min_direct_upper=float(direct.min()),min_path_upper=float(up(anchor[1]+budget).min()),min_gap=float(gap.min()),max_gap=float(gap.max()),top=top,cap_U=str(U),cap_L=str(L),anchor_difference_range=[float(anchor[0].min()),float(anchor[1].max())],max_gradient=float(g.max()))
 R['results'][seed]=result
 print(seed,json.dumps({k:v for k,v in result.items() if k!='top'},sort_keys=True),flush=True)
 print(seed,'strongest',json.dumps(top[0],sort_keys=True),flush=True)
 req(time.monotonic()-START<120,'time bound')
R['status']='COUPLED_NECESSARY_CONDITION_AUDIT_COMPLETE_SCOPED'
R['limits']='Real arithmetic softmax/ReLU model; exact rational softmax enclosure, directed binary64 interval primitives; finite fixed CP200 boundary vertex and target corner pairs only. No optimizer. Algebraic logit and derivative interval evaluations, no native forward. Positive shortfall proves necessary-condition contradiction; nonpositive shortfall is not feasibility. Other retention constraints not used, relaxation of total cap to path gradient support only.'
R['elapsed']=time.monotonic()-START
O.mkdir(exist_ok=False);raw=(json.dumps(R,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();(O/'terminal.json').write_bytes(raw);print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
