"""Radius-dependent compatibility of frozen K3 acquisition, CP201 geometry and K1/K2 domains.
Exact rational source analysis only; no LP, candidate, forward, optimizer, observer or cap change."""
from pathlib import Path
import hashlib,json
from fractions import Fraction as F
from collections import Counter
src=Path('TRIA_K3_ACS_SHARED_HEAD_EXACT_NECESSARY_CERTIFICATE_V02.py')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3dd049961959b7b16ee7f6b476b1206017c2eb90f575ff9acdcad61de1721eac'
exec(compile(raw.decode().split("R=dict(operation=audit['operation']",1)[0],str(src),'exec'))
C2=json.loads(pin(O/'exact_certificate.json','7b0961bb6f6b8b55b435fc50a7933b979c5505241a3fac0ff6825f704e6c2502'))
C3=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_NECESSARY_DISPLACEMENT_RADIUS_ADJUDICATION_V01/terminal.json'),'5c383c0e75694c2490c7dfb4084a868ebf8af07861222594eabc53fc68589ff9'))
G201=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V01/full_opposite_q3_terminal.json'),'1e64cef126e607e2f1f23736529a409b680eeece75a05cc4bf2ac88d0d682a43'))
pin(Path('TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02.py'),'aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c')
pin(Path('TRIA_KNOWLEDGE_TRANSFER_K3_V01.py'),'2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
pin(Path('diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py'),'78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5')
OUT=Path('diagnostics/TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION_V01')
req(not OUT.exists(),'new output only')
ref=np.frombuffer(mem(Q,t,'reference.bin'),dtype='<f8').reshape(768,16)
delta=F(1,10**6);guard=f(.04999+1e-10);floor=guard+delta;eps=F(1,10**12)
R=dict(operation='TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION',parent=203,LP=0,updates=0,model_calls=0,observer_reads=0,candidates=0,actual_cap_changed=False,results={})
def spread(x):return max(x)-min(x)
def clipint(a,l,h):
 z=max(l,a[0]),min(h,a[1]);req(z[0]<=z[1],'interval');return z
def encode(a):return list(map(str,a))
# Reconstruct reference K1/K2 boxes from original CP192 source, no observer.
refs=[]
for n,v in enumerate(ref):
 x=tuple(map(f,v[:4]));q,i,j=[int(np.argmax(v[s:s+4])) for s in (4,8,12)]
 req(all(np.array_equal(v[s:s+4],np.eye(4)[k]) for s,k in zip((4,8,12),(q,i,j))) and i!=j,'reference schema')
 bits=tuple(int(z>=F(1,2)) for z in x);lo=tuple(1-F(5,2**22) if b else F(1,2**22) for b in bits);hi=tuple(1-F(1,2**22) if b else F(5,2**22) for b in bits)
 req(all(a<=z<=b for a,z,b in zip(lo,x,hi)),'reference box membership')
 yy=int(('0010','0111','1101','0001')[q][2*bits[i]+bits[j]])
 refs.append((n,x,q,i,j,bits,lo,hi,yy))
req(len({(q,i,j,bits) for _,x,q,i,j,bits,lo,hi,yy in refs})==768,'complete reference roster')
for seed,target in [('227',[3,2,0,3,2]),('349',[3,3,0,2,3])]:
 start=time.monotonic();old=C2['results'][seed];rad=C3['results'][seed];U0=F(rad['old_cap']);U=F(rad['first_not_excluded_by_test']['radius']);req(old['target']==target and F(rad['last_certified_excluded']['radius'])<U,'radius identity')
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<eps for row,(l,h) in zip(pp,en)),'exact softmax enclosure')
 p0=[[around(v,eps) for v in row] for row in pr]
 # For a fixed dominant coordinate d, E|D-E D| <= 2 E|D-D_d| <= 4 r (1-p_d).
 # p_d >= p_eff,d - eps - r/2 throughout the path. Combine with generic L1 derivative <= r.
 # Hence candidate route error <= (r/2)*min(1,4*(1-p_d_lower))*range(x)+eps.
 def rowrate(radius):
  return [radius*min(F(1),4*(1-max(F(0),max(row)-eps-radius/2)))/2 for row in pr]
 rates=rowrate(U);oldrates=rowrate(U0)
 def support_gap(A,B,n):return (min(dot(n,u) for u in B)-max(dot(n,u) for u in A))/sum(map(abs,n))
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')));by={v['main_row']:v for v in roster}
 TA=[]
 for comp in (0,1):
  lo,hi=box(target,comp);TA.append(hull([proj((pr[target[1]],pr[target[2]]),x) for x in product(*zip(lo,hi))]))
 # Each K3 source coordinate is in [.1,.9], including the fixed operands.
 # Use exact source-box range upper for both sets rather than assume full [0,1].
 def boxspread(k,c):
  lo,hi=box(k,c);return max(hi)-min(lo)
 geom=[];oldrows=G201['results'][seed]['rows']
 for row in oldrows:
  k=by[row['row']];key=k['key'];tc=row['target_component'];A=TA[tc]
  if k['kind']=='whole':
   lo,hi=box(key,k['component']);B=hull([proj((pr[key[1]],pr[key[2]]),x) for x in product(*zip(lo,hi))])
  else:B=tuple(tuple(map(F,v)) for v in k['polygon'])
  sa=boxspread(target,tc);sb=boxspread(key,k['component'])
  rec=dict(row=k['main_row'],target_component=tc,source_key=key)
  for name,poly in [('closure',B)] + ([('boundary',None)] if 'boundary' in row else []):
   n=tuple(map(F,row[name]['normal']));g=F(row[name]['gap'])
   if name=='closure':req(support_gap(A,B,n)==g,'CP201 support parity')
   else:
    # Boundary subset of closure; the sealed CP201 exact face gap is inherited.
    req(g>0,'CP201 boundary gap')
   generic=g-U-2*eps
   weighted=sum(abs(n[l])*(rates[target[1+l]]*sa+rates[key[1+l]]*sb+2*eps) for l in (0,1))/sum(map(abs,n))
   better=g-weighted
   # For every admissible routing at this analysis radius, positive residual certifies separation.
   rec[name]=dict(anchor_gap=str(g),generic_residual=str(generic),tight_residual=str(better),tight_certified=better>0,generic_certified=generic>0)
  geom.append(rec)
 def gstats(rows,name):
  xs=[q[name] for q in rows if name in q]
  return dict(pairs=len(xs),generic=sum(q['generic_certified'] for q in xs),tight=sum(q['tight_certified'] for q in xs),generic_min=float(min(F(q['generic_residual']) for q in xs)),tight_min=float(min(F(q['tight_residual']) for q in xs)))
 # K1/K2 direct route and logit interval over full source boxes, exact anchor arithmetic.
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 M=[[around(v,U) for v in row] for row in M0];b=[around(v,U) for v in b0];c=[around(v,2*U) for v in c0]
 def routebox(lo,hi,role,radius,rates):
  # anchor exact softmax positive, independently enclosed. Candidate changes bounded by row-rate times source range.
  a=sm(mul(I(v),p) for v,p in zip(lo,p0[role]))[0];z=sm(mul(I(v),p) for v,p in zip(hi,p0[role]))[1]
  err=rates[role]*(max(hi)-min(lo))
  return clipint((a-err,z+err),min(lo),max(hi))
 def point_route(x,role):return sm(mul(I(v),p) for v,p in zip(x,p0[role]))
 def ginterval(uv,q,M,b,c,d):
  ff=uv+[I(F(int(v==q))) for v in range(4)]
  aa=[add(sm(mul(v,a) for v,a in zip(ff,row)),bb) for row,bb in zip(M,b)]
  return add(d,sm(mul(v,relu(a)) for v,a in zip(c,aa)))
 aM=[[I(v) for v in row] for row in M0];abias=[I(v) for v in b0];ac=[I(v) for v in c0]
 ret=[];k12geom=[];paircheck=[]
 # Fixed CP202 target witness, compare directly to each opposite-label q3 K1/K2 reference.
 xA=tuple(map(F,old['target_x']))
 # shared difference direct endpoint bound; not sufficient envelope; exact interval of actual G.
 def candidate_point(x,role):
  a=point_route(x,role);e=rates[role]*spread(x);return clipint((a[0]-e,a[1]+e),min(x),max(x))
 uA=[candidate_point(xA,role) for role in target[1:3]]
 q3=[I(F(0))]*3+[I(F(1))]
 def pre2(uv):return [add(sm(mul(v,a) for v,a in zip(uv+q3,row)),bb) for row,bb in zip(M,b)]
 aa=pre2(uA)
 for n,x,q,i,j,bits,lo,hi,yy in refs:
  uv=[routebox(lo,hi,role,U,rates) for role in (i,j)]
  uv0=[routebox(lo,hi,role,F(0),[F(0)]*4) for role in (i,j)]
  signed=lambda z:z if yy else neg(z)
  g0=signed(ginterval(uv0,q,aM,abias,ac,I(d0)))
  g1=signed(ginterval(uv,q,M,b,c,around(d0,2*U)))
  routes=[u[0]-F(1,2) if bits[role] else F(1,2)-u[1] for u,role in zip(uv,(i,j))]
  req(g0[0]>=guard and all(v>delta for v in [uv0[l][0]-F(1,2) if bits[role] else F(1,2)-uv0[l][1] for l,role in enumerate((i,j))]),'anchor K1/K2 box')
  ret.append(dict(row=n,q=q,roles=[i,j],bits=list(bits),label=yy,anchor_lower=str(g0[0]),candidate_lower=str(g1[0]),candidate_upper=str(g1[1]),route_lower=list(map(str,routes)),strong_certified=g1[0]>=floor,native_certified=g1[0]>=guard))
  if q==3 and yy==0:
   B=hull([proj((pr[i],pr[j]),z) for z in product(*zip(lo,hi))])
   for comp,A in enumerate(TA):
    gap,norm=sep(A,B)
    # Cross-domain projected separation with row-rate bound.
    sa=boxspread(target,comp);sb=max(hi)-min(lo)
    move=sum(abs(norm[l])*(rates[target[1+l]]*sa+rates[[i,j][l]]*sb+2*eps) for l in (0,1))/sum(map(abs,norm))
    res=gap-move
    k12geom.append(dict(row=n,target_component=comp,anchor_gap=str(gap),tight_residual=str(res),robust=res>0))
   ub=[candidate_point(x,role) for role in (i,j)];bb=pre2(ub)
   du=[]
   for l,role in enumerate((i,j)):
    if role==target[1+l]:
     xx=tuple(a-b for a,b in zip(xA,x));a=point_route(xx,role);e=rates[role]*spread(xx);du.append((a[0]-e,a[1]+e))
    else:du.append(diff(uA[l],ub[l]))
   df=du+[I(F(0))]*4
   dh=[]
   for a,z,m in zip(aa,bb,M):
    d=sm(mul(v,h) for v,h in zip(df,m));h=diff(relu(a),relu(z));h=(max(h[0],min(0,d[0])),min(h[1],max(0,d[1])))
    if masks(a)==masks(z)==[1]:h=d
    req(h[0]<=h[1],'coupled interval');dh.append(h)
   upper=sm(mul(v,h) for v,h in zip(c,dh))[1]
   # g_A>=delta, g_B<=-guard at fixed reference point => G>=delta+guard.
   paircheck.append(dict(row=n,upper=str(upper),required=str(delta+guard),contradiction=upper<delta+guard))
  req(time.monotonic()-start<100,'bounded exact algebra')
 req(len(ret)==768 and len(paircheck)==144 and len(k12geom)==288,'coverage')
 stats=dict(analysis_radius=str(U),old_cap=str(U0),dominant_row_probabilities=[float(max(row)) for row in pr],route_rates=[float(v) for v in rates],K3_closure=gstats(geom,'closure'),K3_boundary=gstats(geom,'boundary'),K12=dict(rows=768,route_coordinates=1536,robust_route_coordinates=sum(F(v)>=delta for x in ret for v in x['route_lower']),min_route_lower=float(min(F(v) for x in ret for v in x['route_lower'])),anchor_min_margin_lower=float(min(F(x['anchor_lower']) for x in ret)),robust_native_margin_rows=sum(x['native_certified'] for x in ret),robust_strong_margin_rows=sum(x['strong_certified'] for x in ret),min_margin_lower=float(min(F(x['candidate_lower']) for x in ret)),individual_upper_below_native_floor=sum(F(x['candidate_upper'])<guard for x in ret)),K3_K12_geometry=dict(pairs=len(k12geom),robust=sum(x['robust'] for x in k12geom),min_anchor_gap=float(min(F(x['anchor_gap']) for x in k12geom)),min_residual=float(min(F(x['tight_residual']) for x in k12geom))),K3_K12_coupled_necessity=dict(pairs=len(paircheck),contradictions=sum(x['contradiction'] for x in paircheck),min_upper=float(min(F(x['upper']) for x in paircheck)),required=float(delta+guard)))
 R['results'][seed]=dict(stats=stats,geometry=geom,retention=ret,K3_K12_geometry=k12geom,K3_K12_coupled_necessity=paircheck,elapsed=time.monotonic()-start)
 print(seed,json.dumps(stats,sort_keys=True),flush=True)
R['status']='RADIUS_DEPENDENT_COMPATIBILITY_ADJUDICATION_COMPLETE_SCOPED'
R['limits']='Analysis at first CP203 non-excluded radius per seed, never an actual cap change. Robust positive separation/retention bounds universal over cap; failed lower bound does not prove failure. Necessary pair test uses one fixed CP202 F corner and 144 q3 opposite-label reference points. No inference of joint feasibility from absence of contradiction. No model forward or observer.'
R['elapsed']=time.monotonic()-START
OUT.mkdir(exist_ok=False);raw=(json.dumps(R,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();(OUT/'terminal.json').write_bytes(raw);print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
