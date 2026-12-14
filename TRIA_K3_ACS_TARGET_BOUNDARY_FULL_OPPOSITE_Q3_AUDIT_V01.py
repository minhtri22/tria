"""Full same-q opposite-label coverage extension, exact source-only geometry, no LP."""
from pathlib import Path
import hashlib,json
src=Path('TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V02.py')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='80eb2919c3590c56516de4a7d1985b0a920f26c7cff41e246e69866d6e69bfc2'
# Reuse only imports/constants and pure geometry definitions, not prior execution.
s=raw.decode('utf-8');prefix=s.split("t=json.loads(pin(P/'preflight_terminal.json'",1)[0]
exec(compile(prefix,str(src),'exec'))
from collections import Counter
t=json.loads(pin(P/'preflight_terminal.json','2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d'))
h=json.loads(pin(Q/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
c=json.loads(pin(C/'exact_conflict_certificate.json','2ec82206234f71fa6762aa096c6569495d2fdbe117da467a9aab2294afb07225'))
old=json.loads(pin(O/'terminal.json','7246a113428f87025db957ea59177cc437dc29d49823ef6230b7e78bca055e0b'))
def mem(p,t,n):
 v=t['members'][n];return pin(p/n,v['sha256'],v['bytes'])
R=dict(operation='TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION',parent=200,scope='all CP198 protected regions of q3 opposite label; both target boxes',LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,results={})
for seed in ('227','349'):
 r=json.loads(gzip.decompress(mem(P,t,seed+'_region_roster.json.gz')))
 req(len(r)==t['results'][seed]['obligations'],'complete sealed roster')
 w=np.frombuffer(mem(Q,h,seed+'_anchor.bin'),dtype='<f8')
 Rw=w[:16].reshape(4,4);p=np.exp(Rw-Rw.max(1,keepdims=True));p/=p.sum(1,keepdims=True)
 pr=[tuple(map(f,row)) for row in p];mr=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b=tuple(map(f,w[208:240]));V=w[240:304].reshape(2,32);vr=tuple(f(V[1,k])-f(V[0,k]) for k in range(32));dr=f(w[305])-f(w[304])
 en=softmax_enclosure(Rw);eps=max(sum(max(abs(x-a),abs(x-b)) for x,a,b in zip(row,l,u)) for row,(l,u) in zip(pr,en));req(eps<F(1,10**12),'softmax enclosure');eps=F(1,10**12)
 U=F(*map(int,h['qualification'][seed]['exact_caps'][0]));pairerr=U+2*eps
 req(pairerr==F(old['results'][seed]['pair_error_upper']),'prior bound parity')
 target=c['results'][seed]['target_key'];req(label(target)==1,'target label')
 Pt=(pr[target[1]],pr[target[2]]);TA=[]
 for comp in range(2):
  lo,hi=box(target,comp);A=hull([proj(Pt,x) for x in product(*zip(lo,hi))]);req(area(A)>0,'target rank');TA.append(A)
 rows=[];inv=Counter();protected=[k for k in r if k['key'][0]==target[0] and label(k['key'])==0]
 req(len({k['main_row'] for k in protected})==len(protected),'unique protected region roster')
 for k in protected:
  key=k['key'];lo,hi=box(key,k['component']);Pb=(pr[key[1]],pr[key[2]])
  if k['kind']=='whole':
   poly=hull([proj(Pb,x) for x in product(*zip(lo,hi))]);req(F(k['anchor_lower'])>0,'whole positive');kind='whole'
   face=()
  else:
   poly=tuple(tuple(map(F,v)) for v in k['polygon']);bits=[v=='1' for v in k['activation']]
   def margin(u):
    ff=(*u,*[F(int(key[0]==v)) for v in range(4)]);a=[dot(m,ff)+b[v] for v,m in enumerate(mr)]
    req(all(a[v]>=0 if bits[v] else a[v]<=0 for v in range(32)),'activation')
    return -(dr+dot(vr,[max(F(0),x) for x in a]))
   ms=[margin(u) for u in poly];req(min(ms)==F(k['anchor_lower']) and max(ms)>0,'exact margin parity')
   kind='boundary' if k['boundary'] else 'interior'
   face=hull([u for u,m in zip(poly,ms) if m==0]);req(bool(face)==k['boundary'],'boundary parity')
  req(area(poly)>0,'positive polygon');inv[kind]+=1
  for comp,A in enumerate(TA):
   rec=dict(row=k['main_row'],key=key,component=k['component'],target_component=comp,kind=kind,same_roles=key[1:3]==target[1:3])
   for name,B in [('closure',poly)]+([('boundary',face)] if face else []):
    gap,n=sep(A,B);intr=intersect(A,B);req((gap>0)==(not intr),'SAT/clip parity')
    out=dict(gap=fs(gap),gap_float=float(gap),normal=list(map(fs,n)),intersection_vertices=len(intr))
    if gap>pairerr:
     # Independent direct support verification of the separating normal over both sets.
     direct=(min(dot(n,x) for x in B)-max(dot(n,x) for x in A))/sum(map(abs,n));req(direct==gap,'oriented support parity')
     out.update(verdict='SEPARATED_ALL_ADMISSIBLE_ROUTING',robust_gap=float(gap-pairerr))
    elif gap>2*eps:out['verdict']='SEPARATED_AT_ZERO_ROUTING_EXISTENCE'
    elif intr:
     u=tuple(sum(v[j] for v in intr)/len(intr) for j in range(2));slack=clearance(A,u)
     out['intersection_clearance']=float(slack)
     if slack>pairerr:
      x=fiber(Pb,lo,hi,u)
      m=F(k['anchor_lower']) if kind=='whole' else margin(u)
      out.update(verdict='COLLISION_ALL_ADMISSIBLE_ROUTING',protected_x=list(map(fs,x)),anchor_margin_or_lower=fs(m),robust_surplus=float(slack-pairerr))
     elif slack>2*eps:out['verdict']='COLLISION_AT_ZERO_ROUTING_ONLY_WITNESS'
     else:out['verdict']='UNRESOLVED_TOUCH_OR_SMALL_CLEARANCE'
    else:out['verdict']='UNRESOLVED_SMALL_SEPARATION'
    rec[name]=out
   rows.append(rec)
  req(time.monotonic()-START<120,'bounded')
 # Historical 36 pair subsets must match exactly on the geometry gap.
 index={(k['row'],k['target_component']):k for k in rows}
 for q in old['results'][seed]['rows']:
  v=index[(q['row'],q['target_component'])]
  req(F(v['closure']['gap'])==F(q['correct_closure']['gap_exact']) and F(v['boundary']['gap'])==F(q['boundary']['gap_exact']),'36 pair parity')
 stats={}
 for name in ('closure','boundary'):
  xs=[x[name] for x in rows if name in x];stats[name]=dict(pairs=len(xs),counts=dict(Counter(x['verdict'] for x in xs)),min_gap=min(x['gap_float'] for x in xs),min_robust_gap=min((x['robust_gap'] for x in xs if 'robust_gap' in x),default=None))
  stats[name]['nonrobust']=[{k:v for k,v in x.items() if k not in ('closure','boundary')}|{name:x[name]} for x in rows if name in x and x[name]['verdict']!='SEPARATED_ALL_ADMISSIBLE_ROUTING']
 R['results'][seed]=dict(target=target,region_inventory=dict(inv),unique_boxes=len({(tuple(k['key']),k['component']) for k in protected}),pairs=len(rows),stats=stats,rows=rows,source_pair_parity=True)
 print(seed,json.dumps({k:v for k,v in R['results'][seed].items() if k!='rows'},sort_keys=True),flush=True)
R['status']='FULL_OPPOSITE_LABEL_Q3_GEOMETRY_AUDIT_COMPLETE_SCOPED'
R['limits']='Same q3 only because q one-hot differs for other operators. All CP198 certified positive regions, with real arithmetic frozen effective anchor geometry; no full-network parameter feasibility conclusion. No LP/model calls.'
R['elapsed']=time.monotonic()-START
raw=(json.dumps(R,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
with (O/'full_opposite_q3_terminal.json').open('xb') as f:f.write(raw)
print('TERMINAL_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
