"""One-shot ACS LP, two sealed matrices, no retry or target reselection."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
import numpy as np, scipy, json, hashlib, time, io, warnings, traceback
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from pathlib import Path
ROOT=Path.cwd();OUT=ROOT/'diagnostics/TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_V01';START=time.monotonic()
R=dict(operation='TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_EXECUTION',parent=197,status='HOLD_TECHNICAL',knowledge_ids=83,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,results={},members={},preflight_sha256='2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d',one_shot_consumed=False)
OPTIONS={'presolve':False,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9,'time_limit':10.0,'maxiter':10000,'threads':1,'random_seed':0}
def req(ok,m):
 if not bool(ok):raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h,n=None):
 b=p.read_bytes();req(sha(b)==h and (n is None or len(b)==n),'pin '+p.name);return b
def put(n,b):
 with (OUT/n).open('xb') as f:f.write(b)
 R['members'][n]=dict(sha256=sha(b),bytes=len(b))
def save(n,x):put(n,(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode())
def main():
 req(scipy.__version__=='1.17.1','exact scipy version')
 req(not (OUT/'one_shot_consumed.json').exists(),'one-shot already consumed')
 pin(ROOT/'TRIA_K3_ACS_FEASIBILITY_V01_preflight.py','b1a7085dfa11d9aefdc7a2d1429219605919b993b3aef435d863c3ea55f74809')
 core=pin(ROOT/'TRIA_FCP01_CORE_V01.py','f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da')
 req(b'"time_limit": 10.0' in core and b'"presolve": False' in core,'inherited solver option source')
 p=json.loads(pin(OUT/'preflight_terminal.json',R['preflight_sha256']))
 req(p['status']=='ACS_PREFLIGHT_PASS_SCOPED' and len(p['checks'])==8 and all(x=='PASS' for x in p['checks'].values()) and p['LP']==p['model_calls']==p['updates']==0,'preflight gate')
 for n,h in p['pins'].items():pin(ROOT/n,h)
 plan={}
 for z in ('227','349'):
  for n in (z+'_region_roster.json.gz',z+'_ACS_LP_input.npz'):
   v=p['members'][n];raw=pin(OUT/n,v['sha256'],v['bytes'])
  with np.load(io.BytesIO(raw),allow_pickle=False) as k:
   mat=csr_matrix((k['data'],k['indices'],k['indptr']),shape=tuple(k['shape']));rhs=k['rhs'];c=k['c'];limits=k['limits'];acq=k['zero_acquisition_rows']
  req(list(mat.shape)==p['results'][z]['shape'] and mat.nnz==p['results'][z]['nnz']<=2500000 and len(acq)==1 and np.isfinite(mat.data).all() and np.isfinite(rhs).all() and np.isfinite(c).all(),'matrix gate')
  plan[z]=(mat,rhs,c,limits)
 req(sum(x['bytes'] for x in p['members'].values())<=134217728,'artifact cap')
 save('one_shot_consumed.json',dict(operation=R['operation'],preflight_sha256=R['preflight_sha256'],seeds=['227','349'],max_LP=2,options=OPTIONS,no_retry=True))
 R['one_shot_consumed']=True
 for z,(mat,rhs,c,limits) in plan.items():
  req(time.monotonic()-START<75,'runner bound before solve')
  R['LP']+=1;t=time.monotonic()
  with warnings.catch_warnings(record=True) as ws:
   warnings.simplefilter('always')
   r=linprog(c,A_ub=mat,b_ub=rhs,bounds=limits,method='highs-ds',options=dict(OPTIONS))
  d=dict(status=int(r.status),success=bool(r.success),message=str(r.message),nit=int(r.nit),elapsed=time.monotonic()-t,shape=list(mat.shape),nnz=mat.nnz,options=OPTIONS,warnings=[str(w.message) for w in ws],solver_method='highs-ds')
  if r.success:
   req(r.x is not None and np.isfinite(r.x).all(),'finite solver candidate')
   d['primal_residual']=max(float((mat@r.x-rhs).max()),float(np.max(limits[:,0]-r.x)),float(np.max(r.x-limits[:,1])),0.)
   d['objective']=float(c@r.x);d['disposition']='POSTROUND_REQUIRED' if d['primal_residual']<=1e-8 else 'NUMERICAL_RESIDUAL_HOLD'
   put(z+'_ACS_LP_solution.bin',np.asarray(r.x,dtype='<f8').tobytes())
  elif r.status==2:d['disposition']='SUFFICIENT_ENVELOPE_LP_REPORTED_INFEASIBLE'
  elif r.status==1:d['disposition']='SOLVER_BUDGET_UNRESOLVED'
  else:d['disposition']='SOLVER_UNRESOLVED'
  R['results'][z]=d;save(z+'_ACS_solver.json',d);print(json.dumps(dict(seed=z,result=d,LP=R['LP']),sort_keys=True),flush=True)
 R['status']='ACS_SOLVES_COMPLETE_POSTROUND_REQUIRED' if any(x['disposition']=='POSTROUND_REQUIRED' for x in R['results'].values()) else 'ACS_NONZERO_ACQUISITION_UNRESOLVED'
 R['limits']='HiGHS numeric status, no exact infeasibility witness. No implication of architecture incapacity. No rerun, no alternative target, no observer. Solver options forwarded, not OS thread attestation.'
code=1
try:main();code=0
except Exception as e:R['error']=str(e);R['traceback']=traceback.format_exc()
R['elapsed']=time.monotonic()-START
save('solve_terminal.json',R)
print(json.dumps(dict(status=R['status'],terminal=R['members']['solve_terminal.json'],LP=R['LP'],results=R['results'],error=R.get('error')),sort_keys=True),flush=True)
raise SystemExit(code)