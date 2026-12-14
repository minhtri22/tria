"""Exact Farkas-style arithmetic certificate on two sealed ACS matrices; no optimization."""
import json,hashlib,io,gzip,collections
import numpy as np
from scipy.sparse import csr_matrix
from pathlib import Path
from fractions import Fraction as F
p=Path('diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_V01')
out=Path('diagnostics/TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION')
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(n,h,nb=None):
 b=(p/n).read_bytes();assert sha(b)==h and (nb is None or len(b)==nb),n;return b
t=json.loads(pin('preflight_terminal.json','2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d'))
assert sha((out/'terminal.json').read_bytes())=='aab4ee3de3b71d595aacd3d66418bfa1a9bdcbbc633de50533eabfd57a6a0922'
R=dict(operation='TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION',LP=0,model_calls=0,updates=0,observer_reads=0,results={})
for seed,target,brow in [('227',[3,2,0,3,2],39606),('349',[3,3,0,2,3],45111)]:
 def mem(n):
  v=t['members'][n];return pin(n,v['sha256'],v['bytes'])
 zn=seed+'_ACS_LP_input.npz';rn=seed+'_region_roster.json.gz'
 z=np.load(io.BytesIO(mem(zn)),allow_pickle=False)
 A=csr_matrix((z['data'],z['indices'],z['indptr']),shape=tuple(z['shape']))
 rhs=z['rhs'];lim=z['limits'];r=json.loads(gzip.decompress(mem(rn)))
 acq=int(z['zero_acquisition_rows'][0]);b=next(k for k in r if k['main_row']==brow)
 assert b['boundary'] and rhs[brow]==0 and rhs[acq]<0 and b['key'][:3]==target[:3]
 label=lambda k:int(('0010','0111','1101','0001')[k[0]][2*int(k[3]>=2)+int(k[4]>=2)])
 assert label(b['key'])==0 and label(target)==1
 def getrow(i):
  rr=A.getrow(i);return {int(j):F(float(w)) for j,w in zip(rr.indices,rr.data) if w}
 for j in range(306):
  for side in (0,1):
   assert getrow(2*j+side)=={j:F(1-2*side),306+j:F(-1)} and rhs[2*j+side]==0
 for j in range(16):
  for side in (0,1):
   assert getrow(613+2*j+side)=={j:F(1-2*side),612:F(-1)} and rhs[613+2*j+side]==0
 assert np.all(lim[306:613,0]>=0) and np.all(lim[306:613,1]<=1)
 def pair(ar,br):
  a=collections.defaultdict(F)
  for row in (ar,br):
   for j,v in getrow(row).items():a[j]+=v
  return a
 def certificate(ar,br,complete=False):
  a=pair(ar,br);comb=collections.defaultdict(F,{ar:F(1),br:F(1)})
  if any(v<0 for j,v in a.items() if j>=306):return None
  initial=dict(a)
  for j in range(306):
   v=a[j];s=0 if v<0 else 1
   amt=min(abs(v),a[306+j]) if j<16 else abs(v)
   if amt>a[306+j]:return None
   if amt:
    row=2*j+s;comb[row]+=amt
    for k,w in getrow(row).items():a[k]+=amt*w
   v=a[j]
   if v:
    assert j<16
    amt=abs(v);row=613+2*j+s;comb[row]+=amt
    for k,w in getrow(row).items():a[k]+=amt*w
  if any(v<0 for v in a.values()):return None
  assert all(a[j]==0 for j in range(306))
  lb={j:v for j,v in a.items() if v}
  if any(lim[j,0]<0 for j in lb):return None
  # All lower-bound terms are legal -variable <= 0. Recompute cancellation independently.
  test=collections.defaultdict(F);bval=F(0)
  for i,w in comb.items():
   assert w>0;bval+=w*F(float(rhs[i]))
   for j,v in getrow(i).items():test[j]+=w*v
  for j,w in lb.items():test[j]-=w
  assert all(v==0 for v in test.values()) and bval<0
  if not complete:return True
  groups={}
  for name,l,h in [('router',0,16),('mixing',16,208),('hidden_bias',208,240),('readout',240,304),('output_bias',304,306)]:
   ss=[initial.get(306+j,F(0))-abs(initial.get(j,F(0))) for j in range(l,h)]
   groups[name]=dict(min=float(min(ss)),max=float(max(ss)),strictly_positive=sum(v>0 for v in ss),negative=sum(v<0 for v in ss))
  return dict(matrix_rows={str(j):str(v) for j,v in sorted(comb.items())},nonnegative_variable_bounds={str(j):str(v) for j,v in sorted(lb.items())},row_count=len(comb),lower_bound_count=len(lb),exact_rhs=str(bval),rhs=float(bval),all_column_coefficients_exact_zero=True,router_remaining_coeff=str(a[612]),groups=groups)
 bd=[k for k in r if k['boundary']];hits=[]
 for k in bd:
  if certificate(acq,k['main_row']):
   hits.append(dict(row=k['main_row'],key=k['key'],component=k['component'],label=label(k['key']),same_roles=k['key'][:3]==target[:3]))
 proof=certificate(acq,brow,True);assert proof is not None
 assert any(k['row']==brow for k in hits)
 R['results'][seed]=dict(acquisition_row=acq,target_key=target,boundary_row=brow,boundary_key=b['key'],component=b['component'],target_label=1,boundary_label=0,boundary_count=len(bd),direct_exact_contradictions=len(hits),same_roles_contradictions=sum(k['same_roles'] for k in hits),hits=hits,certificate=proof)
 print(seed,json.dumps({k:v for k,v in R['results'][seed].items() if k not in ('hits','certificate')},sort_keys=True),json.dumps({k:v for k,v in proof.items() if k not in ('matrix_rows','nonnegative_variable_bounds')},sort_keys=True),flush=True)
 # Post-read pin on both raw inputs.
 mem(zn);mem(rn)
R['status']='EXACT_SEALED_LP_CONTRADICTION_BOTH_SEEDS'
raw=(json.dumps(R,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
with (out/'exact_conflict_certificate.json').open('xb') as f:f.write(raw)
print('CERTIFICATE_SHA256='+sha(raw),'BYTES='+str(len(raw)),flush=True)
