"""CP206 focused exact head-retention necessary-condition screen, no model calls."""
from pathlib import Path
import time,json,hashlib
from fractions import Fraction as F
s=Path('TRIA_K3_ACS_SHARED_HEAD_EXACT_NECESSARY_CERTIFICATE_V02.py')
raw=s.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3dd049961959b7b16ee7f6b476b1206017c2eb90f575ff9acdcad61de1721eac'
exec(compile(raw.decode().split("R=dict(operation=audit['operation']",1)[0],str(s),'exec'))
C2=json.loads(pin(O/'exact_certificate.json','7b0961bb6f6b8b55b435fc50a7933b979c5505241a3fac0ff6825f704e6c2502'))
C4=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION_V01/dominant_mass_refinement.json'),'f58f6bfa21915b10e9951ea7e176c1fc19d076374d079f4d4d4d6e9c310fcf67'))
C5=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_ANISOTROPIC_DISPLACEMENT_NECESSARY_CONDITION_ADJUDICATION_V01/terminal.json'),'1767a2bc8584a85186e4960b60eaf316a11dd0f393c12dc0e3ffdf5666ce14cc'))
pin(Path('TRIA_K3_ACS_ANISOTROPIC_DISPLACEMENT_NECESSARY_CONDITION_ADJUDICATION_V01.py'),'d11d0a95251ae54c4674b3b3219262fb4473c9129242fe485ba1395c9a0afdd3')
pin(Path('TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02.py'),'aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c')
pin(Path('TRIA_KNOWLEDGE_TRANSFER_K3_V01.py'),'2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
pin(Path('diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py'),'78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5')
eps=F(1,10**12);delta=F(1,10**6);guard=f(.04999+1e-10)
ref=np.frombuffer(mem(Q,t,'reference.bin'),dtype='<f8').reshape(768,16)
refs=[]
for n,v in enumerate(ref):
 x=tuple(map(f,v[:4]));q,i,j=[int(np.argmax(v[s:s+4])) for s in (4,8,12)]
 req(i!=j and all(np.array_equal(v[s:s+4],np.eye(4)[k]) for s,k in zip((4,8,12),(q,i,j))),'reference schema')
 bits=tuple(int(z>=F(1,2)) for z in x)
 req(all((1-F(5,2**22)<=z<=1-F(1,2**22)) if b else (F(1,2**22)<=z<=F(5,2**22)) for z,b in zip(x,bits)),'reference membership')
 yy=int(('0010','0111','1101','0001')[q][2*bits[i]+bits[j]])
 refs.append((n,x,q,i,j,bits,yy))
req(len({(q,i,j,bits) for _,x,q,i,j,bits,yy in refs})==768,'reference uniqueness')
out=dict(operation='TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION',parent=205,scope='focused source-defined same-role reference pairs, six adjacent rectangles; no full joint feasibility inference',LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,actual_cap_changed=False,results={})
def clip(a,l,h):
 z=max(l,a[0]),min(h,a[1]);req(z[0]<=z[1],'clip');return z
def vertices_with_axes(poly):
 v=list(poly)
 for a,b in zip(poly,poly[1:]+poly[:1]):
  for k in (0,1):
   if a[k]*b[k]<0:
    lam=-a[k]/(b[k]-a[k]);v.append(tuple(x+lam*(y-x) for x,y in zip(a,b)))
 if all(cross(sub(b,a),sub((F(0),F(0)),a))>=0 for a,b in zip(poly,poly[1:]+poly[:1])):v.append((F(0),F(0)))
 return v
for seed in ('227','349'):
 old=C2['results'][seed];target=old['target'];roles=target[1:3];xA=tuple(map(F,old['target_x']));xB=tuple(map(F,old['positive_y']))
 req(xB==tuple((1023*a+b)/1024 for a,b in zip(map(F,old['boundary_y']),map(F,old['positive_vertex_y']))),'strict construction')
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')));k=next(v for v in roster if v['main_row']==old['row'])
 req(k['key'][:3]==target[:3] and label(k['key'])==0 and label(target)==1,'labels')
 lo,hi=box(target,0);req(all(v in (a,b) for v,a,b in zip(xA,lo,hi)),'target corner')
 lo,hi=box(k['key'],k['component']);req(all(a<=v<=b for a,v,b in zip(lo,xB,hi)),'protected membership')
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<eps for row,(l,h) in zip(pp,en)),'exact anchor softmax')
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 def nominal(x,q):return [dot(pr[role],x) for role in roles]+[F(int(q==h)) for h in range(4)]
 def anchor(x,q):
  p0=[[around(v,eps) for v in row] for row in pr]
  u=[sm(mul(I(v),p) for v,p in zip(x,p0[role])) for role in roles]+[I(F(int(q==h))) for h in range(4)]
  return add(I(d0),sm(mul(I(c),relu(add(sm(mul(I(m),v) for m,v in zip(row,u)),I(b)))) for row,b,c in zip(M0,b0,c0)))
 req(anchor(xA,3)==tuple(map(F,old['strictly_correct']['anchor_target_logit_interval'])) and anchor(xB,3)==tuple(map(F,old['strictly_correct']['anchor_protected_logit_interval'])) and anchor(xB,3)[1]<0,'CP202 exact anchor parity')
 same=[(n,x,q,yy) for n,x,q,i,j,bits,yy in refs if [i,j]==roles]
 req(len(same)==64,'same-role coverage')
 for n,x,q,yy in same:
  a=anchor(x,q);req((a[0] if yy else -a[1])>=guard,'reference anchor margin')
 cases={}
 for name in ('fixed','original','CP204'):
  adj=C5['results'][seed]['cases'][name]['adjacent_test_not_excluded'];ur=F(adj['U_R']);uh=F(adj['U_H'])
  req(ur<=F(C4['results'][seed]['radius']),'routing subset')
  # CP204 dominant mass refinement. Anchor L1 approximation error < eps.
  rates=[]
  for row in pr:
   ell=max(row)-eps-ur/2
   rates.append(2*ur*ell*(1-ell) if ell>F(1,2) else ur/2)
  def uerr(x,role):
   return eps*max(map(abs,x))+rates[role]*(max(x)-min(x))
  def feat(x,q):
   return [clip(around(dot(pr[role],x),uerr(x,role)),min(x),max(x)) for role in roles]+[I(F(int(q==h))) for h in range(4)]
  M=[[around(v,uh) for v in row] for row in M0];b=[around(v,uh) for v in b0];c=[around(v,2*uh) for v in c0]
  def pre(ff):return [add(sm(mul(v,a) for v,a in zip(ff,row)),bb) for row,bb in zip(M,b)]
  def coupled(x,q,y,qq):
   fa,fb=feat(x,q),feat(y,qq);a,bb=pre(fa),pre(fb);dx=tuple(v-z for v,z in zip(x,y))
   df=[around(dot(pr[role],dx),uerr(dx,role)) for role in roles]+[I(F(int(q==h)-int(qq==h))) for h in range(4)]
   dh=[]
   for u,v,m in zip(a,bb,M):
    d=sm(mul(z,h) for z,h in zip(df,m));h=diff(relu(u),relu(v));h=max(h[0],min(0,d[0])),min(h[1],max(0,d[1]))
    if masks(u)==masks(v)==[1]:h=d
    req(h[0]<=h[1],'coupled hidden enclosure');dh.append(h)
   return sm(mul(v,h) for v,h in zip(c,dh))[1]
  # Tight pair bound for sealed K3 witnesses via shared affine 2D zonotope.
  def polygon_bound(x,q,y,qq):
   fa,fb=nominal(x,q),nominal(y,qq)
   terms=[]
   for m,bb,cc in zip(M0,b0,c):
    center=(dot(m,fa)+bb,dot(m,fb)+bb)
    g=[(uh*a,uh*b) for a,b in zip(fa+[F(1)],fb+[F(1)])]
    e1=sum((abs(m[h])+uh)*uerr(x,role) for h,role in enumerate(roles))
    e2=sum((abs(m[h])+uh)*uerr(y,role) for h,role in enumerate(roles))
    g.extend([(e1,F(0)),(F(0),e2)])
    poly=[center]
    for a,b in g:
     if a or b:poly=list(hull([(x+sg*a,y+sg*b) for x,y in poly for sg in (-1,1)]))
    v=vertices_with_axes(poly);h=[max(0,a)-max(0,b) for a,b in v]
    terms.append(mul(cc,(min(h),max(h)))[1])
   return sum(terms)
  pb=polygon_bound(xA,3,xB,3);db=coupled(xA,3,xB,3)
  inherited=F(adj['combined_upper']);best=min(pb,db,inherited)
  rr=[]
  for n,x,q,yy in same:
   # Native G floor; output bias cancels across any q. Strict B yields strict G.
   ub=coupled(x,q,xB,3) if yy else coupled(xA,3,x,q)
   threshold=guard if yy else guard+delta
   rr.append(dict(row=n,q=q,label=yy,upper=str(ub),required=str(threshold),strict=bool(yy),contradiction=ub<=threshold if yy else ub<threshold))
  worst=min(rr,key=lambda v:F(v['upper'])-F(v['required']))
  # Tighten weakest-margin source pair, without changing selection or any model state.
  n,x,q,yy=next(v for v in same if v[0]==worst['row'])
  pbr=polygon_bound(x,q,xB,3) if yy else polygon_bound(xA,3,x,q)
  tw=min(F(worst['upper']),pbr);threshold=F(worst['required'])
  tightened=dict(row=n,q=q,label=yy,polygon_upper=str(pbr),combined_upper=str(tw),required=str(threshold),contradiction=tw<=threshold if yy else tw<threshold)
  cases[name]=dict(U_R=str(ur),U_H=str(uh),K3=dict(inherited_upper=str(inherited),refined_direct_upper=str(db),shared_zonotope_upper=str(pb),combined_upper=str(best),excluded=best<=delta),K12_pairs=rr,K12_tightened=tightened)
  print(seed,name,json.dumps(dict(ur=float(ur),uh=float(uh),K3_upper=float(best),K3_polygon=float(pb),K3_excluded=best<=delta,K12_pairs=len(rr),K12_contradictions=sum(v['contradiction'] for v in rr),K12_tightened_row=n,K12_tightened_upper=float(tw),K12_tightened_threshold=float(threshold),K12_tightened_contradiction=tightened['contradiction'])),flush=True)
 out['results'][seed]=dict(target=target,protected_row=k['main_row'],anchor_parity=True,reference_membership=64,cases=cases)
out['status']='FOCUSED_NECESSARY_ADJUDICATION_COMPLETE_SCOPED'
out['self_qa']=dict(anchor_parity=2,reference_schema=768,same_role_reference_margin=128,source_membership=4,rectangles=6,pair_bounds=384,zonotope_bounds=12,limitations='No exhaustive K1/K2 cross-role, all K3 regions, or multi-witness joint support. Each exclusion proves only its own rectangle. Nonexclusion not feasibility.')
dest=Path('diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_V01')
dest.mkdir(exist_ok=False)
data=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
(dest/'terminal.json').write_bytes(data)
print('TERMINAL_SHA256='+hashlib.sha256(data).hexdigest()+' BYTES='+str(len(data)),flush=True)
