"""Refine routing separation using exact dominant mass bound. No model/solver/updates."""
from pathlib import Path
import hashlib,json,time
from fractions import Fraction as F
src=Path('TRIA_K3_ACS_SHARED_HEAD_EXACT_NECESSARY_CERTIFICATE_V02.py')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3dd049961959b7b16ee7f6b476b1206017c2eb90f575ff9acdcad61de1721eac'
exec(compile(raw.decode('utf-8').split("R=dict(operation=audit['operation']",1)[0],str(src),'exec'))
D=Path('diagnostics/TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION_V01')
J=json.loads(pin(D/'terminal.json','0a420be64ca030652bf2359726407341f5cd595356db9658d46a12af7d19a71e',2988944))
C=json.loads(pin(Path('diagnostics/TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION_V01/full_opposite_q3_terminal.json'),'1e64cef126e607e2f1f23736529a409b680eeece75a05cc4bf2ac88d0d682a43'))
R=dict(operation=J['operation'],parent=203,LP=0,updates=0,model_calls=0,observer_reads=0,candidates=0,actual_cap_changed=False,results={})
eps=F(1,10**12)
def down(x):return F((x*10**12)//1,10**12)
def up(x):return -down(-x)
def boxspread(k,c):
 lo,hi=box(k,c);return max(hi)-min(lo)
for seed in ('227','349'):
 z=J['results'][seed];U=F(z['stats']['analysis_radius']);target=C['results'][seed]['target']
 w=np.frombuffer(mem(Q,t,seed+'_anchor.bin'),dtype='<f8');R0=w[:16].reshape(4,4);p=np.exp(R0-R0.max(1,keepdims=True));p/=p.sum(1,keepdims=True);pr=[tuple(map(f,row)) for row in p]
 en=softmax_enclosure(R0);req(all(sum(max(abs(f(v)-a),abs(f(v)-b)) for v,a,b in zip(row,l,h))<eps for row,(l,h) in zip(p,en)),'anchor enclosure')
 emax=up(expbounds(2*U)[1]);rates=[];lower=[]
 for row in pr:
  p0=max(row)-eps
  # Odds of any non-dominant category vs dominant increase by <= exp(2U).
  pd=down(p0/(p0+(1-p0)*emax));req(pd>F(1,2),'dominant lower')
  # Convexity in logit direction implies max E|D-E D| on vertices of [-U,U]^4.
  # On vertex, E|D-E D|=4U s(1-s); every subset has s<=1-pd or s>=pd.
  # Thus derivative L1<=4U pd(1-pd), and source-coordinate drift <= half times range.
  rate=up(2*U*pd*(1-pd));rates.append(rate);lower.append(pd)
 rows=[];old={(x['row'],x['target_component']):x for x in z['geometry']}
 for x in C['results'][seed]['rows']:
  v=old[(x['row'],x['target_component'])];key=x['key'];comp=x['target_component']
  sa=boxspread(target,comp);sb=boxspread(key,x['component'])
  out=dict(row=x['row'],target_component=comp,source_key=key,component=x['component'])
  for name in ('closure','boundary'):
   if name not in x:continue
   n=tuple(map(F,x[name]['normal']));gap=F(x[name]['gap']);req(gap==F(v[name]['anchor_gap']),'source gap parity')
   move=sum(abs(n[l])*(rates[target[1+l]]*sa+rates[key[1+l]]*sb+2*eps) for l in range(2))/sum(map(abs,n))
   residual=gap-move
   out[name]=dict(residual_lower=str(down(residual)),certified=residual>0,prior_certified=v[name]['tight_certified'])
   req(not v[name]['tight_certified'] or residual>0,'refinement not weaker on prior certified')
  rows.append(out)
 summary={}
 for name in ('closure','boundary'):
  xs=[x[name] for x in rows if name in x]
  summary[name]=dict(pairs=len(xs),certified=sum(x['certified'] for x in xs),previously_uncertified=sum(not x['prior_certified'] for x in xs),newly_certified=sum(x['certified'] and not x['prior_certified'] for x in xs),min_residual_lower=float(min(F(x['residual_lower']) for x in xs)))
 R['results'][seed]=dict(radius=str(U),dominant_probability_lower=list(map(str,lower)),route_rate_upper=list(map(str,rates)),summary=summary,rows=rows,prior_stats=z['stats'])
 print(seed,json.dumps({k:v for k,v in R['results'][seed].items() if k!='rows'},sort_keys=True),flush=True)
R['status']='RADIUS_GEOMETRY_DOMINANT_MASS_REFINEMENT_COMPLETE_SCOPED'
R['limits']='Exact real arithmetic routing over complete analysis box. No candidate, no joint feasibility inference, no actual cap change. CP201 source support normals unchanged; outward rational rounding at 1e-12.'
raw=(json.dumps(R,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
with (D/'dominant_mass_refinement.json').open('xb') as f:f.write(raw)
print('REFINEMENT_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
