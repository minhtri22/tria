"""Anisotropic necessary displacement bounds for the sealed CP202 strict witnesses.
Exact interval algebra, no optimizer, candidate, forward, observer, or cap change."""
from pathlib import Path
import json,hashlib,time
from fractions import Fraction as F
from collections import Counter
src=Path('TRIA_K3_ACS_SHARED_HEAD_EXACT_NECESSARY_CERTIFICATE_V02.py')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3dd049961959b7b16ee7f6b476b1206017c2eb90f575ff9acdcad61de1721eac'
exec(compile(raw.decode('utf-8').split("R=dict(operation=audit['operation']",1)[0],str(src),'exec'))
C2=json.loads(pin(O/'exact_certificate.json','7b0961bb6f6b8b55b435fc50a7933b979c5505241a3fac0ff6825f704e6c2502'))
C3=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_NECESSARY_DISPLACEMENT_RADIUS_ADJUDICATION_V01/terminal.json'),'5c383c0e75694c2490c7dfb4084a868ebf8af07861222594eabc53fc68589ff9'))
C4=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION_V01/dominant_mass_refinement.json'),'f58f6bfa21915b10e9951ea7e176c1fc19d076374d079f4d4d4d6e9c310fcf67'))
pin(Path('TRIA_K3_ACS_NECESSARY_DISPLACEMENT_RADIUS_ADJUDICATION_V01.py'),'7d47d0328d66a4ed33c977de4b0516ba3aec74c6c788aefde491e76d8a8f45c4')
pin(Path('diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py'),'78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5')
OUT=Path('diagnostics/TRIA_K3_ACS_ANISOTROPIC_DISPLACEMENT_NECESSARY_CONDITION_ADJUDICATION_V01')
req(not OUT.exists(),'new output only')
DELTA=F(1,10**6);EPS=F(1,10**12);GRID=F(1,10000);N=32;MAX=F(1,10)
R=dict(operation='TRIA_K3_ACS_ANISOTROPIC_DISPLACEMENT_NECESSARY_CONDITION_ADJUDICATION',parent=204,knowledge_ids=95,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,actual_cap_changed=False,results={})
for seed,target in [('227',[3,2,0,3,2]),('349',[3,3,0,2,3])]:
 start=time.monotonic();old=C2['results'][seed];z=old['strictly_correct'];req(old['target']==target,'target identity')
 x=tuple(map(F,old['target_x']));y=tuple(map(F,old['positive_y']))
 req(y==tuple((1023*a+b)/1024 for a,b in zip(map(F,old['boundary_y']),map(F,old['positive_vertex_y']))),'strict witness identity')
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')))
 k=next(v for v in roster if v['main_row']==old['row']);req(k['key'][:3]==target[:3] and label(k['key'])==0 and label(target)==1,'obligation')
 lo,hi=box(target,0);req(all(v in (a,b) for v,a,b in zip(x,lo,hi)),'target corner')
 lo,hi=box(k['key'],k['component']);req(all(a<=v<=b for a,v,b in zip(lo,y,hi)),'protected source')
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<EPS for row,(l,h) in zip(pp,en)),'softmax anchor')
 p0=[[around(v,EPS) for v in row] for row in pr]
 U0,L=map(lambda v:F(*map(int,v)),t['qualification'][seed]['exact_caps']);req(U0==F(z['cap_U']) and L==F(z['cap_L']),'caps')
 U4=F(C3['results'][seed]['first_not_excluded_by_test']['radius']);req(U4==F(C4['results'][seed]['radius']),'CP204 radius')
 req(all(v['certified']==v['pairs'] for v in C4['results'][seed]['summary'].values()),'CP204 separation')
 req(C4['results'][seed]['prior_stats']['K12']['robust_route_coordinates']==1536,'CP204 routing')
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 roles=target[1:3];dx=[a-b for a,b in zip(x,y)]
 def route(x,p):return [sm(mul(I(v),a) for v,a in zip(x,p[j])) for j in roles]
 def feat(u):return u+[I(F(0))]*3+[I(F(1))]
 def pre(ff,M,b):return [add(sm(mul(v,a) for v,a in zip(ff,row)),bb) for row,bb in zip(M,b)]
 def logit0(x):
  a=pre(feat(route(x,p0)),[[I(v) for v in m] for m in M0],[I(v) for v in b0])
  return add(I(d0),sm(mul(I(v),relu(a)) for v,a in zip(c0,a)))
 A0,B0=logit0(x),logit0(y);req(tuple(map(F,z['anchor_target_logit_interval']))==A0 and tuple(map(F,z['anchor_protected_logit_interval']))==B0 and B0[1]<0,'exact CP202 anchor parity')
 anch=diff(A0,B0)[1];cache={}
 def calc(ur,uh):
  key=(ur,uh)
  if key in cache:return cache[key]
  req(0<=ur<=MAX and 0<=uh<=MAX,'analysis cap only')
  p1=[[(max(F(0),v-EPS-ur/2),min(F(1),v+EPS+ur/2)) for v in row] for row in pr]
  M=[[around(v,uh) for v in row] for row in M0];b=[around(v,uh) for v in b0];c=[around(v,2*uh) for v in c0]
  ua,ub=route(x,p1),route(y,p1);du=route(dx,p1)
  fa,fb=feat(ua),feat(ub);df=du+[I(F(0))]*4
  aa,bb=pre(fa,M,b),pre(fb,M,b)
  da=[sm(mul(v,a) for v,a in zip(df,row)) for row in M]
  dh=[]
  for a,bj,d in zip(aa,bb,da):
   h=diff(relu(a),relu(bj));h=(max(h[0],min(0,d[0])),min(h[1],max(0,d[1])))
   if masks(a)==masks(bj)==[1]:h=d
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
  req(all(v>=0 for v in g) and g[-2:]==[0,0],'gradient')
  sr,sh=sum(g[:16]),sum(g[16:]);direct=sm(mul(v,h) for v,h in zip(c,dh))[1]
  out=dict(g=g,sr=sr,sh=sh,box=anch+ur*sr+uh*sh,direct=direct,uncertain_A=sum(len(masks(a))==2 for a in aa),uncertain_B=sum(len(masks(bj))==2 for bj in bb),nonzero_R=sum(v>0 for v in g[:16]),nonzero_H=sum(v>0 for v in g[16:]))
  cache[key]=out;return out
 base=calc(U0,U0);req(base['g']==list(map(F,z['gradient_abs_upper_exact'])) and base['box']==F(z['coupled_upper_exact']),'CP202 exact gradient and upper parity')
 def evaluate(ur,uh):
  rr=F(0);hh=F(0);segments=[]
  for i in range(1,N+1):
   a=calc(ur*i/N,uh*i/N);rr+=ur*a['sr']/N;hh+=uh*a['sh']/N
   segments.append([str(a['sr']),str(a['sh'])])
  end=calc(ur,uh);integ=anch+rr+hh;upper=min(integ,end['box'],end['direct'])
  return dict(U_R=str(ur),U_H=str(uh),integrated_R=str(rr),integrated_H=str(hh),integral_upper=str(integ),box_upper=str(end['box']),direct_upper=str(end['direct']),combined_upper=str(upper),upper_float=float(upper),excluded=upper<=DELTA,uncertain_A=end['uncertain_A'],uncertain_B=end['uncertain_B'],nonzero_R=end['nonzero_R'],nonzero_H=end['nonzero_H'],segments=segments)
 cases={}
 for name,ur in [('fixed',F(0)),('original',U0),('CP204',U4)]:
  evals={}
  def ev(uh):
   if uh not in evals:evals[uh]=evaluate(ur,uh)
   req(time.monotonic()-start<100,'bounded analysis')
   return evals[uh]
  at0=ev(F(0));atold=ev(U0);at4=ev(U4);req(at0['excluded'] or name=='CP204','routing only at restricted radius')
  # Fixed bounded binary bracket, not optimization of parameters. Every exclusion is independently valid.
  low=0;high=int(MAX/GRID)
  highrec=ev(high*GRID)
  if highrec['excluded']:
   lo=highrec;hi=None
  elif not at0['excluded']:
   lo=None;hi=at0
  else:
   while high-low>1:
    mid=(low+high)//2
    if ev(mid*GRID)['excluded']:low=mid
    else:high=mid
   lo=ev(low*GRID);hi=ev(high*GRID)
   req(lo['excluded'] and not hi['excluded'],'necessary bracket')
  cases[name]=dict(U_R=str(ur),at_head_zero=at0,at_head_original=atold,at_head_CP204=at4,last_test_excluded=lo,adjacent_test_not_excluded=hi,tests=[evals[v] for v in sorted(evals)],geometry_and_route_inherited=True,K12_functional_certificate_scope='CP204 only if head also <= CP204 analysis radius; no larger-head functional guarantee')
  def brief(q):
   if q is None:return None
   return {key:q[key] for key in ('U_R','U_H','upper_float','excluded','uncertain_A','uncertain_B','nonzero_R','nonzero_H')}
  print(seed,name,json.dumps(dict(zero=brief(at0),old=brief(atold),CP204=brief(at4),excluded=brief(lo),adjacent=brief(hi),tests=len(evals)),sort_keys=True),flush=True)
 R['results'][seed]=dict(target=target,protected_row=k['main_row'],anchor_difference_upper=str(anch),anchor_margin_lower=str(-B0[1]),original_radius=str(U0),CP204_radius=str(U4),baseline_exact_parity=True,cases=cases,interval_evaluations=len(cache),elapsed=time.monotonic()-start)
 print(seed,'EVALUATIONS',len(cache),'ELAPSED',time.monotonic()-start,flush=True)
R['status']='ANISOTROPIC_NECESSARY_REGION_ADJUDICATION_COMPLETE_SCOPED'
R['limits']='Each exclusion covers full rectangular parameter box even without L1. 32 equal radial segments; finite grid bracket does not establish minimum, monotonic numerical tightness or feasibility. No actual cap change, no optimizer, no model evaluation. CP204 geometry and route certificates inherit by subset in R; full K1/K2 function unresolved.'
R['elapsed']=time.monotonic()-START
OUT.mkdir(exist_ok=False);raw=(json.dumps(R,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
with (OUT/'terminal.json').open('xb') as out:out.write(raw)
print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
