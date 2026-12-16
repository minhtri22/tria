"""CP208: source-expanded algebraic convex-circuit necessary conditions; no LP."""
from pathlib import Path
import hashlib,json,time
from fractions import Fraction as F
from collections import Counter
p=Path('TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_V01.py')
raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()=='3721351673b217305b3f94a7ea27b602655037a7270590e7c3ebec6c7e1d6c52'
exec(compile(raw.decode().split("\nfor seed in ('227','349'):",1)[0],str(p),'exec'))
C7=json.loads(pin(Path('diagnostics')/(op+'_JOINT_V01')/'terminal.json','29abc659073e84797db44dee909b4fa3034750551968cd974a291942d4305cdc'))
G=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V01/full_opposite_q3_terminal.json'),'1e64cef126e607e2f1f23736529a409b680eeece75a05cc4bf2ac88d0d682a43'))
out=dict(operation=op,parent=207,inherited_ids=100,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,architecture_changed=False,actual_cap_changed=False,results={})
def dist(a,b):return sum((x-y)**2 for x,y in zip(a,b))
def choose_triangle(center,ids,features):
 # Smallest nearest-prefix hull containing center; exact fan triangulation.
 # Tie-breaking by stable source key; no weight grid or solver.
 ordered=sorted(ids,key=lambda k:(dist(center,features[k]),k))
 at={}
 for k in ordered:at.setdefault(features[k],k)
 vv=list(at)
 def contained(h):
  if len(h)==1:return center==h[0]
  if len(h)==2:return cross(sub(h[1],h[0]),sub(center,h[0]))==0 and dot(sub(center,h[0]),sub(center,h[1]))<=0
  return all(cross(sub(h[(i+1)%len(h)],v),sub(center,v))>=0 for i,v in enumerate(h))
 hh=hull(vv)
 if not contained(hh):return None
 lo,hi=1,len(vv)
 while lo<hi:
  mid=(lo+hi)//2
  if contained(hull(vv[:mid])):hi=mid
  else:lo=mid+1
 hh=hull(vv[:lo])
 if len(hh)==1:return [(at[hh[0]],F(1))]
 if len(hh)==2:
  a,b=hh;h=next(i for i in range(2) if a[i]!=b[i]);u=(center[h]-a[h])/(b[h]-a[h]);return [(at[x],w) for x,w in [(a,1-u),(b,u)] if w]
 a=hh[0]
 for b,c in zip(hh[1:],hh[2:]):
  den=cross(sub(b,a),sub(c,a))
  if not den:continue
  wb=cross(sub(center,a),sub(c,a))/den;wc=cross(sub(b,a),sub(center,a))/den;wa=1-wb-wc
  if min(wa,wb,wc)>=0:return [(at[x],w) for x,w in [(a,wa),(b,wb),(c,wc)] if w]
 raise RuntimeError('fan certificate absent')
for seed in ('227','349'):
 start=time.monotonic();old=C2['results'][seed];target=old['target'];roles=target[1:3];A=tuple(map(F,old['target_x']))
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);pp=np.exp(R0-R0.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in pp]
 en=softmax_enclosure(R0);req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<eps for row,(l,h) in zip(pp,en)),'softmax enclosure')
 M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)];d0=f(w[305])-f(w[304])
 def eff(u):return d0+sum(c*max(0,dot(m,tuple(u)+(F(0),F(0),F(0),F(1)))+b) for m,b,c in zip(M0,b0,c0))
 def margin_interval(x,rr):
  z=eff(proj([pr[i] for i in rr],x));err=eps*max(map(abs,x))*sum(abs(c)*(abs(m[0])+abs(m[1])) for c,m in zip(c0,M0));return around(z,err)
 roster=json.loads(gzip.decompress(mem(P,r,seed+'_region_roster.json.gz')));by={k['main_row']:k for k in roster}
 gr=G['results'][seed];req(gr['target']==target,'CP201 target')
 rr0={v['row']:v for v in gr['rows'] if v['target_component']==0};req(len(rr0)*2==len(gr['rows']),'CP201 closure inventory')
 points={};meta={};features={}
 def put(k,x,rr,kind,yy,floor,strict,**extra):
  uv=proj([pr[i] for i in rr],x);a=margin_interval(x,rr)
  if kind=='protected' and a[1]>=0:return False
  if kind=='reference':req((a[0] if yy else -a[1])>=guard,'K12 reference floor')
  points[k]=(tuple(x),tuple(rr),yy,floor,strict);features[k]=uv
  meta[k]=dict(kind=kind,x=list(map(str,x)),roles=list(rr),label=yy,floor=str(floor),strict=strict,anchor_interval=recint(a),nominal_uv=recint(uv),**extra)
  return True
 lock=json.loads(mem(Q,t,seed+'_target_lock.json'));req(lock['target_key']==target and label(target)==1,'target lock')
 for comp in (0,1):
  lo,hi=box(target,comp)
  for n,x in enumerate(product(*zip(lo,hi))):put('T%d_%02d'%(comp,n),x,roles,'target',1,delta,False,component=comp)
 req(any(points[k][0]==A for k in points),'CP202 target corner retained')
 au=proj([pr[i] for i in roles],A)
 inventory=Counter();skips=[]
 for row,v in sorted(rr0.items()):
  k=by[row];key=k['key'];rr=key[1:3];req(key==v['key'] and k['component']==v['component'] and key[0]==3 and label(key)==0,'CP201 source identity')
  lo,hi=box(key,k['component']);P0=[pr[i] for i in rr];kind=k['kind'];inventory[kind]+=1
  if kind=='whole':
   xy=[(proj(P0,x),x) for x in product(*zip(lo,hi))]
   # Nearest strictly correct source vertex, not a target/parameter search.
   uv,x=min(xy,key=lambda v:(dist(v[0],au),v[1]))
   if not put('B'+str(row),x,rr,'protected',0,F(0),True,row=row,component=k['component'],source_kind=kind):
    uv,x=min(xy,key=lambda v:(eff(v[0]),v[1]))
    if not put('B'+str(row),x,rr,'protected',0,F(0),True,row=row,component=k['component'],source_kind=kind):skips.append(row)
  else:
   poly=[tuple(map(F,z)) for z in k['polygon']];vals=[eff(v) for v in poly]
   req(all(z<=0 for z in vals) and min(vals)<0,'nominal correct region')
   # Boundary and non-boundary polygons: nearest vertex, interpolated if necessary.
   b=min(poly,key=lambda v:(dist(v,au),v));pv=min(poly,key=eff)
   u=tuple((1023*x+y)/1024 for x,y in zip(b,pv))
   x=fiber(P0,lo,hi,u);req(proj(P0,x)==u and all(a<=z<=b for a,z,b in zip(lo,x,hi)),'source fiber')
   if not put('B'+str(row),x,rr,'protected',0,F(0),True,row=row,component=k['component'],source_kind=kind):skips.append(row)
 # Keep all q3 K1/K2 source points; cross-role explicitly included.
 for n,x,q,i,j,bits,yy in refs:
  if q==3:put('R'+str(n),x,(i,j),'reference',yy,guard,False,row=n,q=q)
 ks=[k for k in points if meta[k]['kind']=='protected'];ts=[k for k in points if meta[k]['kind']=='target'];rn=[k for k in points if meta[k]['kind']=='reference' and not points[k][2]];rp=[k for k in points if meta[k]['kind']=='reference' and points[k][2]]
 req(len(ts)==32 and len(rn)==144 and len(rp)==48,'source witness coverage')
 # Algebraically generated circuits: exact nominal 2D barycentric identity, either sign.
 # Test all target corners, separately against K3, K12 and their union.
 circuits=[];geom=Counter();seen=set()
 def make(center,pool,kind):
  ww=choose_triangle(features[center],pool,features)
  geom[kind+'_queries']+=1
  if ww is None:geom[kind+'_outside_hull']+=1;return
  geom[kind+'_inside_hull']+=1
  req(sum(w for k,w in ww)==1 and all(w>0 for k,w in ww) and all(sum(w*features[k][j] for k,w in ww)==features[center][j] for j in range(2)),'exact barycentric identity')
  if len(ww)<2:geom[kind+'_point_identity']+=1;return
  code=(center,tuple(sorted(ww)))
  if code in seen:geom[kind+'_duplicate']+=1;return
  seen.add(code)
  req(all(points[k][2]!=points[center][2] for k,w in ww),'opposite labels')
  circuits.append((center,ww,kind))
 for a in ts:
  make(a,ks,'target_K3')
  make(a,rn,'target_K12')
  make(a,ks+rn,'target_mixed_pool')
 # Reverse circuit with nearest 16 strict protected source points to the target set.
 near=sorted(ks,key=lambda b:(min(dist(features[a],features[b]) for a in ts),b))[:16]
 for b in near:
  make(b,ts,'protected_target')
  make(b,ts+rp,'protected_positive_pool')
 # New expanded necessary pair screen selected by projected proximity, not cap or observed score.
 # 4 nearest strict K3 and 2 nearest opposite reference per target corner.
 pairkeys=[]
 for a in ts:
  for pool,n in [(ks,4),(rn,2)]:
   for b in sorted(pool,key=lambda b:(dist(features[a],features[b]),b))[:n]:
    pairkeys.append((a,b))
 pairkeys=sorted(set(pairkeys))
 cases={}
 for case in ('original','CP204') if seed=='227' else ('CP204',):
  oc=C7['results'][seed]['cases'][case];req(not oc['summary']['excluded'] and not oc['summary']['pair_excluded'],'remaining only')
  ur,uh=map(F,(oc['U_R'],oc['U_H']));req(ur<=F(C4['results'][seed]['radius']),'routing scope')
  rates=[]
  for row in pr:
   ell=max(row)-eps-ur/2;rates.append(2*ur*ell*(1-ell) if ell>F(1,2) else ur/2)
  def uerr(x,role):return eps*max(map(abs,x))+rates[role]*(max(x)-min(x))
  M=[[around(v,uh) for v in row] for row in M0];c=[around(v,2*uh) for v in c0]
  used={k for pair in pairkeys for k in pair}|{k for a,ww,kind in circuits for k in [a]+[z for z,w in ww]}
  feats={};pre={}
  for k in used:
   x,rr,*_=points[k];ff=[outward(clip(around(features[k][i],uerr(x,role)),min(x),max(x))) for i,role in enumerate(rr)]+[I(F(0))]*3+[I(F(1))]
   feats[k]=ff;pre[k]=[outward(add(sm(mul(v,a) for v,a in zip(ff,m)),around(b,uh))) for m,b in zip(M,b0)]
  # Aggregate by actual shared routing row BEFORE bounding the softmax displacement.
  def route_diff(coeff):
   df=[]
   for j in range(2):
    byrole={}
    for k,a in coeff.items():
     x,rr,*_=points[k];role=rr[j];byrole[role]=tuple(v+a*z for v,z in zip(byrole.get(role,(F(0),)*4),x))
    val=sum(dot(pr[role],x) for role,x in byrole.items());err=sum(uerr(x,role) for role,x in byrole.items())
    df.append(outward(around(val,err)))
   req(sum(coeff.values())==0,'bias and q cancellation')
   return df+[I(F(0))]*4
  cache={}
  def ph(a,b):
   if (a,b) in cache:return cache[a,b]
   df=route_diff({a:F(1),b:F(-1)});hh=[];dd=[]
   for j,m in enumerate(M):
    u,v=pre[a][j],pre[b][j];d=outward(sm(mul(z,h) for z,h in zip(df,m)));dd.append(d)
    h=join(diff(relu(u),relu(v)),(min(0,d[0]),max(0,d[1])))
    if u[0]>=0 and v[0]>=0:h=join(h,d)
    hh.append(outward(h))
   cache[a,b]=(hh,dd);cache[b,a]=([neg(z) for z in hh],[neg(z) for z in dd]);return hh,dd
  def necessary(a,b):
   req(points[a][2] and not points[b][2],'positive-negative')
   return points[a][3]+points[b][3],points[a][4] or points[b][4]
  def upper(h):return sum(mul(v,z)[1] for v,z in zip(c,h))
  def bad(u,t,st):return u<=t if st else u<t
  prr=[]
  for a,b in pairkeys:
   th,st=necessary(a,b);h,_=ph(a,b);u=upper(h)
   prr.append(dict(a=a,b=b,required=str(th),strict=st,upper=str(u),excluded=bad(u,th,st)))
  jr=[]
  for center,ww,kind in circuits:
   positive=points[center][2];coeff={center:F(1),**{k:-v for k,v in ww}}
   df=route_diff(coeff);req(all(sum(v*features[k][j] for k,v in coeff.items())==0 for j in range(2)),'nominal cancellation')
   # The same common M,b and routing rows enter all witnesses. Jensen gap bound:
   # E ReLU(Z)-ReLU(EZ) <= (1/2) E|Z-EZ| <= sum_{i<j} w_i w_j |Zi-Zj|.
   # If all mixture preactivations have same stable sign, the gap is exactly zero.
   pHs=[];pUs=[];ths=[];strict=False
   for k,v in ww:
    a,b=(center,k) if positive else (k,center);hh,_=ph(a,b);pHs.append((v,hh));pUs.append(v*upper(hh));th,st=necessary(a,b);ths.append(v*th);strict|=st
   th=sum(ths);ind=sum(pUs);shared=F(0);joint=F(0);tight=0;stable=0
   for j,m in enumerate(M):
    d=outward(sm(mul(z,h) for z,h in zip(df,m)))
    zlist=[pre[k][j] for k,v in ww]
    if all(z[0]>=0 for z in zlist) or all(z[1]<=0 for z in zlist):
     gap=F(0);stable+=1
    else:
     bar=sm(mul(I(v),pre[k][j]) for k,v in ww)
     gi=sm(mul(I(v),relu(pre[k][j])) for k,v in ww)[1]-relu(bar)[0]
     gp=sum(v*w*ab(ph(k,h)[1][j]) for (k,v),(h,w) in combinations(ww,2))
     gap=min(gi,gp);req(gap>=0,'Jensen gap upper')
    jh=(min(0,d[0])-gap,max(0,d[1]))
    if not positive:jh=neg(jh)
    hp=sm(mul(I(v),hh[j]) for v,hh in pHs)
    jh=join(hp,jh);tight+=int(jh!=hp)
    shared+=mul(c[j],hp)[1];joint+=mul(c[j],jh)[1]
   best=min(ind,shared,joint);pbad=[]
   for (k,v),(weight,hh) in zip(ww,pHs):
    a,b=(center,k) if positive else (k,center);t0,s0=necessary(a,b)
    if bad(upper(hh),t0,s0):pbad.append(k)
   excluded=bad(best,th,strict)
   jr.append(dict(kind=kind,center=center,weights={k:str(v) for k,v in ww},required=str(th),strict=strict,independent_upper=str(ind),shared_upper=str(shared),jensen_upper=str(joint),best_upper=str(best),excluded=excluded,pair_excluded=pbad,joint_only=excluded and not pbad,tight_units=tight,stable_mixture_units=stable,aggregate_routing_difference=[recint(a) for a in df[:2]]))
  summary=dict(pairs=len(prr),pair_excluded=sum(v['excluded'] for v in prr),circuits=len(jr),circuit_excluded=sum(v['excluded'] for v in jr),joint_only=sum(v['joint_only'] for v in jr),jensen_improved=sum(F(v['jensen_upper'])<F(v['shared_upper']) for v in jr),joint_improved=sum(F(v['best_upper'])<F(v['independent_upper']) for v in jr))
  cases[case]=dict(U_R=str(ur),U_H=str(uh),pairs=prr,circuits=jr,summary=summary)
  def best(vs,key):return None if not vs else min(vs,key=lambda v:F(v[key])-F(v['required']))
  bp=best(prr,'upper');bj=best(jr,'best_upper')
  print(seed,case,json.dumps(dict(summary=summary,best_pair={k:(float(F(v)) if k in ('upper','required') else v) for k,v in bp.items()},best_circuit=None if bj is None else dict(kind=bj['kind'],center=bj['center'],gap=float(F(bj['best_upper'])-F(bj['required'])),joint_only=bj['joint_only'])),sort_keys=True),flush=True)
 out['results'][seed]=dict(inventory=dict(inventory),strict_protected=len(ks),skipped_regions=skips,target_corners=len(ts),K12_q3_negative=len(rn),K12_q3_positive=len(rp),geometry=dict(geom),witnesses=meta,cases=cases,elapsed=time.monotonic()-start)
 print(seed,'geometry',json.dumps(dict(inventory=dict(inventory),strict=len(ks),skips=len(skips),geom=dict(geom)),sort_keys=True),flush=True)
out['status']='SOURCE_EXPANDED_CONVEX_CIRCUIT_NECESSARY_ADJUDICATION_COMPLETE_SCOPED'
out['limits']='One strict source point per opposite-q3 protected region (if anchor sign certified), all 32 target corners and 192 q3 references. Nearest-prefix nominal convex hull circuits only, not all possible nonnegative combinations; nonexclusion not feasibility. Pair proximity selection four K3/two K12 per target. Exact rational bounds with outward 1e-12 interval rounding; no model or LP.'
dest=Path('diagnostics')/(op+'_CIRCUIT_V01');dest.mkdir(exist_ok=False)
data=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
with (dest/'terminal.json').open('xb') as f:f.write(data)
print('TERMINAL_SHA256='+hashlib.sha256(data).hexdigest()+' BYTES='+str(len(data)),flush=True)
