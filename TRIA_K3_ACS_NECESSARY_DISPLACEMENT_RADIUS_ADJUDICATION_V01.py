"""CP203 radius exclusion analysis on the exact fixed CP202 strict witnesses.
Analytic interval arithmetic only; no candidate construction, LP, forward, or weight update."""
from pathlib import Path
import json, hashlib, time
from fractions import Fraction as F
from collections import Counter
src=Path('TRIA_K3_ACS_SHARED_HEAD_EXACT_NECESSARY_CERTIFICATE_V02.py')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3dd049961959b7b16ee7f6b476b1206017c2eb90f575ff9acdcad61de1721eac'
# Reuse exact rational interval primitives and pinned inherited receipts, not certificate execution.
prefix=raw.decode('utf-8').split("R=dict(operation=audit['operation']",1)[0]
exec(compile(prefix,str(src),'exec'))
C2=json.loads(pin(O/'exact_certificate.json','7b0961bb6f6b8b55b435fc50a7933b979c5505241a3fac0ff6825f704e6c2502'))
pin(Path('diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py'),'78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5')
OUT=Path('diagnostics/TRIA_K3_ACS_NECESSARY_DISPLACEMENT_RADIUS_ADJUDICATION_V01')
req(not OUT.exists(),'output exists')
DELTA=F(1,10**6)
STEP=F(1,10000);MAX=F(1,10);COARSE=F(1,1000)
R=dict(operation='TRIA_K3_ACS_NECESSARY_DISPLACEMENT_RADIUS_ADJUDICATION',parent=202,knowledge_ids=92,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,actual_cap_changed=False,results={})
for seed,target in [('227',[3,2,0,3,2]),('349',[3,3,0,2,3])]:
 start=time.monotonic();rec=C2['results'][seed];z=rec['strictly_correct']
 req(rec['target']==target,'fixed target')
 x=tuple(map(F,rec['target_x']));y=tuple(map(F,rec['positive_y']))
 yb=tuple(map(F,rec['boundary_y']));yp=tuple(map(F,rec['positive_vertex_y']))
 req(y==tuple((1023*a+b)/1024 for a,b in zip(yb,yp)),'strict witness identity')
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')))
 k=next(v for v in roster if v['main_row']==rec['row'])
 req(k['key'][1:3]==target[1:3] and k['key'][0]==target[0] and label(k['key'])==0 and label(target)==1,'fixed roles and labels')
 lo,hi=box(target,0);req(all(v in (a,b) for v,a,b in zip(x,lo,hi)),'target corner')
 lo,hi=box(k['key'],k['component']);req(all(a<=v<=b for a,v,b in zip(lo,y,hi)),'strict witness box')
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);eps=F(1,10**12)
 req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<eps for row,(l,h) in zip(pp,en)),'anchor enclosure')
 p0=[[around(v,eps) for v in row] for row in pr]
 U0,L=map(lambda v:F(*map(int,v)),t['qualification'][seed]['exact_caps'])
 req(U0==F(z['cap_U']) and L==F(z['cap_L']),'cap identity')
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 roles=target[1:3];dx=[a-b for a,b in zip(x,y)]
 def route(x,p):return [sm(mul(I(v),a) for v,a in zip(x,p[j])) for j in roles]
 def feat(u):return u+[I(F(0))]*3+[I(F(1))]
 def pre(ff,M,b):return [add(sm(mul(v,a) for v,a in zip(ff,row)),bb) for row,bb in zip(M,b)]
 def logit0(x):
  a=pre(feat(route(x,p0)),[[I(v) for v in m] for m in M0],[I(v) for v in b0])
  return add(I(d0),sm(mul(I(v),relu(a)) for v,a in zip(c0,a)))
 A0,B0=logit0(x),logit0(y)
 req(tuple(map(F,z['anchor_target_logit_interval']))==A0 and tuple(map(F,z['anchor_protected_logit_interval']))==B0 and B0[1]<0,'CP202 exact anchor parity')
 anch=diff(A0,B0)[1];cache={}
 def calc(U):
  if U in cache:return cache[U]
  req(0<=U<=MAX,'analysis radius only')
  p1=[[(max(F(0),v-eps-U/2),min(F(1),v+eps+U/2)) for v in row] for row in pr]
  M=[[around(v,U) for v in row] for row in M0];b=[around(v,U) for v in b0];c=[around(v,2*U) for v in c0]
  ua,ub=route(x,p1),route(y,p1);du=route(dx,p1)
  fa,fb=feat(ua),feat(ub);df=du+[I(F(0))]*4
  aa,bb=pre(fa,M,b),pre(fb,M,b)
  da=[sm(mul(v,a) for v,a in zip(df,row)) for row in M]
  dh=[];mask_inventory=Counter()
  for a,bj,d in zip(aa,bb,da):
   ma,mb=masks(a),masks(bj);mask_inventory[str(ma)+'/'+str(mb)]+=1
   h=diff(relu(a),relu(bj));h=(max(h[0],min(0,d[0])),min(h[1],max(0,d[1])))
   if ma==mb==[1]:h=d
   req(h[0]<=h[1],'hidden difference');dh.append(h)
  g=[F(0)]*306
  for j in range(32):
   for h in range(6):g[16+6*j+h]=ab(mul(c[j],mixmask(aa[j],bb[j],fa[h],fb[h],df[h])))
   g[208+j]=ab(mul(c[j],mixmask(aa[j],bb[j],I(F(1)),I(F(1)),I(F(0)))))
   g[240+j]=g[272+j]=ab(dh[j])
  for slot,role in enumerate(roles):
   for h in range(4):
    ja=mul(p1[role][h],diff(I(x[h]),ua[slot]));jb=mul(p1[role][h],diff(I(y[h]),ub[slot]));jd=mul(p1[role][h],diff(I(dx[h]),du[slot]))
    g[4*role+h]=ab(sm(mul(mul(c[j],M[j][slot]),mixmask(aa[j],bb[j],ja,jb,jd)) for j in range(32)))
  req(all(v>=0 for v in g) and g[-2:]==[0,0],'gradient abs')
  order=sorted(g,reverse=True);count=min(len(order),L//U) if U else len(order)
  budget=U*sum(order[:count])+(L-count*U)*order[count] if count<len(order) else U*sum(order)
  boxbudget=U*sum(g);direct=sm(mul(v,h) for v,h in zip(c,dh))[1]
  req(budget<=boxbudget,'support inclusion')
  out=dict(radius=U,g=g,gradient_sum=sum(g),box_upper=anch+boxbudget,fixed_L_upper=anch+budget,direct_upper=direct,mask_inventory=dict(mask_inventory),uncertain_target=sum(len(masks(a))==2 for a in aa),uncertain_protected=sum(len(masks(bj))==2 for bj in bb),nonzero=sum(v>0 for v in g))
  cache[U]=out;return out
 base=calc(U0);req(base['g']==list(map(F,z['gradient_abs_upper_exact'])),'CP202 gradient exact parity')
 req(base['box_upper']==F(z['coupled_upper_exact']) and base['fixed_L_upper']==base['box_upper'],'CP202 exact upper parity')
 # Piecewise right-endpoint path integration: for every endpoint ||D||inf<=radius,
 # theta(s)=theta0+s D/radius; |D_j/radius|<=1. Bound on each subinterval
 # is valid from the complete enclosing box at the right endpoint.
 # No assumption of monotonicity needed; every segment enclosed by its own right endpoint.
 # Integrate on a fixed rational 0.0001 grid until the combined upper no longer excludes.
 # Coarse right-endpoint sums are used first to limit exact calculations.
 def enc(v):return str(v)
 def brief(a):
  return {k:(enc(v) if isinstance(v,F) else v) for k,v in a.items() if k!='g'}
 def march(step,limit,stop=True):
  acc=F(0);prev=F(0);last=None;rows=[];last_excluded=None;first_open=None
  for i in range(1,int(limit//step)+1):
   u=i*step;a=calc(u)
   acc+=(u-prev)*a['gradient_sum'];prev=u
   integ=anch+acc
   upper=min(integ,a['box_upper'],a['direct_upper'])
   row=dict(radius=enc(u),integral_upper=enc(integ),box_upper=enc(a['box_upper']),direct_upper=enc(a['direct_upper']),combined_upper=enc(upper),upper_float=float(upper),fixed_L_upper=enc(a['fixed_L_upper']),uncertain_target=a['uncertain_target'],uncertain_protected=a['uncertain_protected'],nonzero=a['nonzero'])
   rows.append(row)
   if upper<=DELTA:last_excluded=row
   elif first_open is None:
    first_open=row
    if stop:break
   req(time.monotonic()-start<100,'bounded arithmetic')
  return rows,last_excluded,first_open
 coarse,cl,ch=march(COARSE,MAX)
 req(cl is not None and ch is not None,'coarse diagnostic range')
 # Refine only the final coarse segment, while preserving all prior coarse integrals.
 # A finer sum is not assumed to dominate; combine rigorous bounds.
 prev=F(cl['radius']);acc=F(cl['integral_upper'])-anch
 fine=[];fl=cl;fh=None
 for i in range(1,11):
  u=prev+STEP;a=calc(u);acc+=STEP*a['gradient_sum'];prev=u
  integ=anch+acc;upper=min(integ,a['box_upper'],a['direct_upper'])
  row=dict(radius=enc(u),integral_upper=enc(integ),box_upper=enc(a['box_upper']),direct_upper=enc(a['direct_upper']),combined_upper=enc(upper),upper_float=float(upper),fixed_L_upper=enc(a['fixed_L_upper']),uncertain_target=a['uncertain_target'],uncertain_protected=a['uncertain_protected'],nonzero=a['nonzero'])
  fine.append(row)
  if upper<=DELTA:fl=row
  else:fh=row;break
 # If refinement clears the prior coarse open point, extend fine boundedly until open.
 for i in range(200):
  if fh is not None or prev+STEP>MAX:break
  u=prev+STEP;a=calc(u);acc+=STEP*a['gradient_sum'];prev=u
  integ=anch+acc;upper=min(integ,a['box_upper'],a['direct_upper'])
  row=dict(radius=enc(u),integral_upper=enc(integ),box_upper=enc(a['box_upper']),direct_upper=enc(a['direct_upper']),combined_upper=enc(upper),upper_float=float(upper),fixed_L_upper=enc(a['fixed_L_upper']),uncertain_target=a['uncertain_target'],uncertain_protected=a['uncertain_protected'],nonzero=a['nonzero'])
  fine.append(row)
  if upper<=DELTA:fl=row
  else:fh=row
  req(time.monotonic()-start<100,'bounded refinement')
 req(F(fl['radius'])>U0 and F(fl['combined_upper'])<=DELTA,'strict witness exclusion')
 # Additional exact box-only point bound threshold for comparison, using coarse list.
 simple=[x for x in coarse+fine if min(F(x['box_upper']),F(x['direct_upper']))<=DELTA]
 simplemax=max(simple,key=lambda x:F(x['radius'])) if simple else None
 R['results'][seed]=dict(target=target,protected_row=k['main_row'],target_x=rec['target_x'],positive_y=rec['positive_y'],anchor_margin_lower=str(-B0[1]),anchor_difference_upper=str(anch),old_cap=str(U0),old_L=str(L),baseline=brief(base),baseline_exact_parity=True,coarse_step=str(COARSE),fine_step=str(STEP),last_certified_excluded=fl,first_not_excluded_by_test=fh,coarse_last=cl,coarse_first_open=ch,simple_largest_excluded=simplemax,certified_radius_ratio=float(F(fl['radius'])/U0),coarse_rows=coarse,fine_rows=fine,eval_count=len(cache),elapsed=time.monotonic()-start)
 print(seed,json.dumps({k:v for k,v in R['results'][seed].items() if k in ('last_certified_excluded','first_not_excluded_by_test','simple_largest_excluded','certified_radius_ratio','eval_count','elapsed')},sort_keys=True),flush=True)
R['status']='NECESSARY_RADIUS_LOWER_BOUND_CERTIFIED_BOTH_SEEDS'
R['limits']='For exact fixed strict witnesses, all radii <= last excluded are impossible (strict G>delta necessary), even with L1 removed. First open grid point is not feasibility or upper bound on actual minimum. Analytic interval path integration with cap-dependent softmax and ReLU masks, real arithmetic. No actual cap change, model update, LP or candidate. No claim of architecture incapacity.'
R['elapsed']=time.monotonic()-START
OUT.mkdir(exist_ok=False);raw=(json.dumps(R,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
with (OUT/'terminal.json').open('xb') as out:out.write(raw)
print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
