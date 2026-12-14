import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
import numpy as np,json,hashlib,io,gzip,time
from pathlib import Path
from scipy.sparse import csr_matrix
from collections import defaultdict
from itertools import combinations
from fractions import Fraction as F
p=Path('diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_V01');q=Path('diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02')
out=Path('diagnostics/TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION');out.mkdir(exist_ok=False)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(d,n,v):
 b=(d/n).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes'],n;return b
def dump(obj):return json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)
t=json.loads((p/'preflight_terminal.json').read_bytes());h=json.loads((q/'terminal.json').read_bytes())
assert sha((p/'preflight_terminal.json').read_bytes())=='2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d'
assert sha((p/'solve_terminal.json').read_bytes())=='41c102909ce2a2d96793ea3d022ee95def7806c9c70e9a46258c59a7b8822edc'
assert sha((q/'terminal.json').read_bytes())=='3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'
R={'operation':'TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION','parent':198,'LP':0,'model_calls':0,'updates':0,'observer_reads':0,'candidate_generation':0,'results':{}}
for seed in ('227','349'):
 def readmat(d,n,t):
  z=np.load(io.BytesIO(pin(d,n,t['members'][n])),allow_pickle=False)
  return csr_matrix((z['data'],z['indices'],z['indptr']),shape=tuple(z['shape'])),z
 A,z=readmat(p,seed+'_ACS_LP_input.npz',t);B,o=readmat(q,seed+'_LP_input.npz',h);m,n=B.shape
 assert (A[:m,:n]!=B).nnz==0 and A[:m,n:].nnz==0 and np.array_equal(z['rhs'][:m],o['rhs']) and np.array_equal(z['c'][:n],o['c']) and np.array_equal(z['limits'][:n],o['limits'])
 r=json.loads(gzip.decompress(pin(p,seed+'_region_roster.json.gz',t['members'][seed+'_region_roster.json.gz'])))
 x=np.frombuffer(pin(q,seed+'_LP_solution.bin',h['members'][seed+'_LP_solution.bin']),dtype='<f8');assert x.size==n
 v=np.zeros(A.shape[1]);v[:n]=x
 main=np.array([k['main_row'] for k in r]);assert np.array_equal(z['rhs'][main],[k['rhs'] for k in r])
 hinges=np.setdiff1d(np.arange(m,A.shape[0]),main);H=A[hinges,n:].tocsr()
 assert np.all(np.diff(H.indptr)==1) and np.all(H.data==-1) and len(set(H.indices))==A.shape[1]-n
 v[n+H.indices]=np.maximum(0,A[hinges,:613]@v[:613]-z['rhs'][hinges])
 res=A[main]@v-z['rhs'][main];assert np.max(A[hinges]@v-z['rhs'][hinges])<1e-8
 stats={};groups=defaultdict(list)
 for cat in ('whole','boundary','interior'):
  idx=[j for j,k in enumerate(r) if ('whole' if k['kind']=='whole' else 'boundary' if k['boundary'] else 'interior')==cat];a=res[idx]
  worst=idx[int(np.argmax(a))]
  stats[cat]={'count':len(idx),'positive':int(np.count_nonzero(a>1e-8)),'max':float(a.max()),'median':float(np.median(a)),'worst':{'row':int(main[worst]),'key':r[worst]['key'],'component':r[worst]['component']}}
 ar=A[main,:613].toarray();bd=[i for i,k in enumerate(r) if k['boundary']]
 for j in bd:
  k=r[j];key=k['key'];label=int(('0010','0111','1101','0001')[key[0]][2*int(key[3]>=2)+int(key[4]>=2)])
  groups[(key[0],k['activation'])].append((j,label))
 # Elementary bound on sum of rows: D_j in [-v_j,v_j], v in [0,1], r>=v_R? only r>=|D_R|. Use min(0,v coeff) and r>=|D_R| via D bound; conservatively use v>=|D| only.
 # For all main rows, positive extra hinge coefficients permit dropping terms. For router coefficients, use r bound to absorb deficits in |D_R|.
 def approx(a):
  if (a[306:612]<-1e-12).any() or a[612]<-1e-12:return 1e100
  sl=a[306:612]-abs(a[:306])
  return float(sum(min(0,w) for w in sl[16:])+min(0,a[612]+sum(min(0,w) for w in sl[:16])))
 def exact_sum(rows):
  a=[F(0)]*613;rhs=F(0)
  for row in rows:
   rr=A.getrow(row);rhs+=F(float(z['rhs'][row]))
   for j,w in zip(rr.indices,rr.data):
    if j<613:a[j]+=F(float(w))
    else:assert j>=613 and w>=0 and z['limits'][j,0]>=0
  assert all(x>=0 for x in a[306:]),'nonnegative abs auxiliaries'
  sl=[a[306+j]-abs(a[j]) for j in range(306)]
  lower=sum(min(F(0),w) for w in sl[16:])+min(F(0),a[612]+sum(min(F(0),w) for w in sl[:16]))
  return lower,rhs,sl,a
 # pair with opposite labels and same anchor activation, also across roles
 pairs=[]
 for g,items in groups.items():
  for (i,l),(j,k) in combinations(items,2):
   if l==k:continue
   a=ar[i]+ar[j];lo=approx(a)
   pairs.append((lo,i,j))
 pairs.sort(reverse=True)
 top=[]
 for lo,i,j in pairs[:10]:
  lower,rhs,sl,a=exact_sum([int(main[i]),int(main[j])])
  top.append({'rows':[int(main[i]),int(main[j])],'keys':[r[i]['key'],r[j]['key']],'components':[r[i]['component'],r[j]['component']],'lower':float(lower),'rhs':float(rhs),'exact_nonnegative':lower>=0,'positive_abs_slack':sum(w>0 for w in sl),'router_r_slack':float(a[612]+sum(min(F(0),w) for w in sl[:16]))})
 # Direct proof using acquisition row plus individual boundary rows. No solver. 
 acq=int(z['zero_acquisition_rows'][0]);a=A.getrow(acq)[:,:613].toarray().ravel()
 combos=sorted([(approx(a+ar[i]),i) for i in bd],reverse=True)
 direct=[]
 for lo,i in combos[:10]:
  rr=[acq,int(main[i])];lower,rhs,sl,aa=exact_sum(rr)
  direct.append({'rows':rr,'key':r[i]['key'],'component':r[i]['component'],'lower':float(lower),'rhs':float(rhs),'contradiction':lower>rhs,'gap':float(lower-rhs)})
 R['results'][seed]={'base_exact':True,'base_residual':float((B@x-o['rhs']).max()),'historical_solution_violations':stats,'boundary_pairs':len(pairs),'top_opposing_pairs':top,'target_plus_boundary':direct}
 print(seed,dump(R['results'][seed]),flush=True)
R['status']='READONLY_LOCALIZATION_COMPLETE_SCOPED'
raw=(dump(R)+'\n').encode();(out/'terminal.json').write_bytes(raw);print('TERMINAL_SHA256='+sha(raw),flush=True)
