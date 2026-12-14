import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
import sys,hashlib,json,time,traceback
from pathlib import Path
from itertools import product,permutations
import numpy as np
ROOT=Path.cwd(); P=ROOT/'diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02'; A=ROOT/'diagnostics/TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01'
OUT=ROOT/'diagnostics/TRIA_K3_SOURCE_DOMAIN_CERTIFICATE_COVERAGE_LOCALIZATION_V02'
TOL=1e-8;OP='TRIA_K3_SOURCE_DOMAIN_CERTIFICATE_COVERAGE_LOCALIZATION'
R=dict(operation=OP,status='HOLD',source_checkpoint=192,technical_parent=193,custody_parent=195,knowledge_ids_inherited=80,model_calls=0,LP=0,updates=0,corner_evaluations=0,new_inputs_evaluated=0,observer_use='sealed diagnostic only',pins={},results={},checks={})
def req(x,m):
 if not bool(x):raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h,n=None):
 b=p.read_bytes();req(sha(b)==h and (n is None or len(b)==n),'pin '+p.name);R['pins'][p.relative_to(ROOT).as_posix()]=dict(sha256=h,bytes=len(b));return b
def member(p,t,n):
 v=t['members'][n];return pin(p/n,v['sha256'],v['bytes'])
def arr(p,t,n,shape):
 x=np.frombuffer(member(p,t,n),dtype='<f8').reshape(shape);req(np.isfinite(x).all(),'finite '+n);return x
def write(n,obj):
 b=(json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 with (OUT/n).open('xb') as f:f.write(b)
 return dict(sha256=sha(b),bytes=len(b))
def main():
 T=json.loads(pin(P/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
 AT=json.loads(pin(A/'terminal.json','c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f'))
 pin(ROOT/'TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02.py','aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c')
 pin(ROOT/'TRIA_KNOWLEDGE_TRANSFER_K3_V01.py','2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
 q=json.loads(pin(ROOT/'diagnostics/TRIA_K3_AFFINE_INTERCEPT_STATIC_QUALIFICATION_V01_OPERATOR_LOCAL/terminal.json','94c45bab73c15b42e584b38d16317e667cc5b4a587871a85dff63aafbbfb978a'))
 req(q['status']=='STATIC_QUALIFICATION_PASS_SCOPED' and q['completed_state_component_comparisons']==1536 and q['knowledge_ids_preserved']==80,'qualification identity')
 pin(ROOT/'diagnostics/TRIA_K3_AFFINE_INTERCEPT_STATIC_QUALIFICATION_V01_OPERATOR_LOCAL/qualify_affine_intercept_v01.py',q['runner_sha256'])
 rel=json.loads(member(P,T,'candidate_release.json'));req(T['members']['candidate_release.json']['sha256']=='27426c0339f1da1b6d11ad381d80e55c96f4ded4cccc7b580d50f8f83dc7aaaf' and len(rel['members'])==36 and all(T['members'].get(k)==v for k,v in rel['members'].items()),'release binding')
 fit=arr(P,T,'fit.bin',(192,16));obs=arr(P,T,'k3_observer.bin',(768,16))
 keys=[];L=[];U=[];Y=[];seen=[];tables=('0010','0111','1101','0001')
 for g,(op,(i,j)) in enumerate(product(range(4),permutations(range(4),2))):
  for aa,bb in product(range(4),repeat=2):
   keys.append([op,i,j,aa,bb]);seen.append(aa%2==(g+bb//2)%2 and bb%2==(g//2+aa//2)%2)
   lo=np.full((2,4),.10);hi=np.full((2,4),.90)
   for k,v in ((i,(.22,.55,.65,.82)[aa]),(j,(.18,.35,.45,.77)[bb])):
    lo[:,k]=v+np.array([-.016,.008]);hi[:,k]=v+np.array([-.008,.016])
   req(np.all((lo[:,i]>=.60)==(hi[:,i]>=.60)) and np.all((lo[:,j]>=.40)==(hi[:,j]>=.40)),'label constancy')
   Y.append(int(tables[op][2*int(aa>=2)+int(bb>=2)]));L.append(lo);U.append(hi)
 keys=np.array(keys);L=np.array(L);U=np.array(U);Y=np.array(Y);seen=np.array(seen);ix=np.flatnonzero(seen)
 req(len(keys)==768 and len(set(map(tuple,keys)))==768 and len(ix)==192,'geometry inventory')
 for X,K,B,comp in ((fit,keys[seen],seen,0),(obs,keys,np.ones(768,dtype=bool),1)):
  for k in range(3):req(np.array_equal(X[:,4+4*k:8+4*k],np.eye(4)[K[:,k]]),'semantic order')
  req(np.all((X[:,:4]>=L[B,comp])&(X[:,:4]<=U[B,comp])),'sealed point membership')
  i=K[:,1];j=K[:,2];n=np.arange(len(X));lab=np.array([int(tables[o][2*int(a)+int(b)]) for o,a,b in zip(K[:,0],X[n,i]>=.60,X[n,j]>=.40)])
  req(np.array_equal(lab,Y[B]),'label parity')
 R['checks']['geometry']='PASS';R['geometry']=dict(cells=768,represented=192,unrepresented=576,components_per_state=1536,states=4)
 def bounds(w):
  Rw=w[:16].reshape(4,4);M=w[16:208].reshape(32,6);b=w[208:240];V=w[240:304].reshape(2,32);d=w[304:]
  Q=np.exp(Rw-Rw.max(1,keepdims=True));Q/=Q.sum(1,keepdims=True)
  H=np.einsum('jt,itk->ijk',M[:,:2],Q[keys[:,1:3]])
  bias=M[:,2:][:,keys[:,0]].T+b
  C=(2*Y-1)[:,None,None]*(V[1]-V[0])[None,None,:];D=(2*Y-1)*(d[1]-d[0])
  lo=bias[:,None]+np.minimum(H[:,None]*L[:,:,None,:],H[:,None]*U[:,:,None,:]).sum(-1)
  hi=bias[:,None]+np.maximum(H[:,None]*L[:,:,None,:],H[:,None]*U[:,:,None,:]).sum(-1)
  active=lo>0;stable=(active|(hi<=0)).all(2)
  J=np.einsum('isj,ijk->isk',active*C,H);off=D[:,None]+(active*C*bias[:,None]).sum(2)
  low=np.where(stable,off+np.minimum(J*L,J*U).sum(2),D[:,None]+np.minimum(C*np.maximum(lo,0.),C*np.maximum(hi,0.)).sum(2))
  high=np.where(stable,off+np.maximum(J*L,J*U).sum(2),D[:,None]+np.maximum(C*np.maximum(lo,0.),C*np.maximum(hi,0.)).sum(2))
  # Independent center/radius interval algebra; no input or corner evaluation.
  mid=(L+U)/2;rad=(U-L)/2
  pc=bias[:,None]+np.einsum('ijk,isk->isj',H,mid);pr=np.einsum('ijk,isk->isj',abs(H),rad)
  ll=pc-pr;uu=pc+pr;aa=ll>0;ss=(aa|(uu<=0)).all(2)
  JJ=np.einsum('isj,ijk->isk',aa*C,H);oo=D[:,None]+(aa*C*bias[:,None]).sum(2)
  mm=oo+(JJ*mid).sum(2);rr=(abs(JJ)*rad).sum(2)
  hc=(np.maximum(ll,0)+np.maximum(uu,0))/2;hr=(np.maximum(uu,0)-np.maximum(ll,0))/2
  cm=D[:,None]+(C*hc).sum(2);cr=(abs(C)*hr).sum(2)
  low2=np.where(ss,mm-rr,cm-cr);high2=np.where(ss,mm+rr,cm+cr)
  err=max(abs(low-low2).max(),abs(high-high2).max())
  req(err<=TOL and np.array_equal(ss,stable) and np.isfinite(low).all() and np.isfinite(high).all() and (low<=high+TOL).all(),'independent algebra parity')
  return low,high,stable,lo,hi,float(err)
 def cat(l,u,s):
  return np.where(l>0,'CERT_POS',np.where(s,'EXACT_NONPOS',np.where(u<=0,'CERT_ALL_NONPOS','UNRESOLVED_INTERVAL')))
 def summary(l,u,s,mask,combined):
  c=cat(l,u,s)[mask];c0=combined[mask]>0
  return dict(cells=int(mask.sum()),components=int(c.size),direct_positive=int((c=='CERT_POS').sum()),combined_positive=int(c0.sum()),combined_unions=int(c0.all(1).sum()),stable=int(s[mask].sum()),exact_nonpositive=int((c=='EXACT_NONPOS').sum()),interval_all_nonpositive=int((c=='CERT_ALL_NONPOS').sum()),interval_unresolved=int((c=='UNRESOLVED_INTERVAL').sum()),carry_only_positive=int((c0&(c!='CERT_POS')).sum()),combined_unresolved_interval=int(((c=='UNRESOLVED_INTERVAL')&~c0).sum()),O_positive=int(c0[:,1].sum()),F_positive=int(c0[:,0].sum()))
 allrows=[];losses=[];total=0
 for seed in ('227','349'):
  res={};R['results'][seed]=res;states={}
  for phase in ('anchor','candidate'):
   w=arr(P,T,seed+'_'+phase+'.bin',(306,));l,u,st,lo,hi,err=bounds(w);total+=l.size
   old=arr(P,T,seed+'_'+phase+'_K3_certificates.bin',(192,2,4 if phase=='anchor' else 5))
   lc,uc,sc=(0,1,2) if phase=='anchor' else (1,2,3)
   # Check represented-cell scientific continuity against already qualified correction, not repeat SQ01-SQ08.
   expectedL=old[:,:,lc].copy();expectedU=old[:,:,uc].copy()
   for item in q['results'][seed][phase]['witnesses']:
    expectedL[item['row'],item['component']]+=item['delta'];expectedU[item['row'],item['component']]+=item['delta']
   parity=max(abs(l[seen]-expectedL).max(),abs(u[seen]-expectedU).max())
   req(parity<=TOL and np.array_equal(st[seen],old[:,:,sc].astype(bool)),'corrected represented parity '+seed+phase)
   combined=l.copy()
   if phase=='candidate':
    carry=arr(P,T,seed+'_rounded_increment_certificates.bin',(192,2))
    req(np.array_equal(carry,old[:,:,0]) and np.array_equal(old[:,:,4],np.maximum(carry,old[:,:,1])),'carry binding')
    req((carry<=u[seen]+TOL).all() and (carry[st[seen]]<=l[seen][st[seen]]+TOL).all(),'carry consistency')
    combined[seen]=np.maximum(carry,l[seen])
   historic=old[:,:,0 if phase=='anchor' else 4]
   req(np.array_equal(combined[seen]>0,historic>0),'historical signs')
   pred=arr(P,T,seed+'_'+phase+'_K3_prediction.bin',(768,4))
   mo=(2*Y-1)*(pred[:,1]-pred[:,0])
   req((mo>=combined[:,1]-TOL).all() and (mo<=u[:,1]+TOL).all(),'sealed observer bound consistency')
   req((mo[combined[:,1]>0]>0).all(),'certified observer sign')
   states[phase]=(l,u,st,combined,mo,lo,hi)
   res[phase]=dict(all=summary(l,u,st,np.ones(768,dtype=bool),combined),represented=summary(l,u,st,seen,combined),unrepresented=summary(l,u,st,~seen,combined),direct_center_radius_max_error=err,represented_parity_max_error=float(parity),observer_correct=int((mo>0).sum()),observer_certified=int((combined[:,1]>0).sum()),by_q={str(i):summary(l,u,st,keys[:,0]==i,combined) for i in range(4)})
   for i in range(768):
    allrows.append(dict(seed=seed,phase=phase,row=i,key=keys[i].tolist(),represented=bool(seen[i]),label=int(Y[i]),lower=l[i].tolist(),upper=u[i].tolist(),stable=st[i].tolist(),combined=combined[i].tolist(),observer_margin=float(mo[i])))
  al,au,ast,ac,am,alo,ahi=states['anchor'];cl,cu,cst,cc,cm,clo,chi=states['candidate']
  CW=(am>0)&(cm<=0);WC=(am<=0)&(cm>0);expectedCW={'227':[695],'349':[398,414,494,574,589,631]}[seed]
  req(np.flatnonzero(CW).tolist()==expectedCW,'historical CW parity')
  loss=(ac>0)&(cc<=0);gain=(ac<=0)&(cc>0)
  req(not loss[seen].any(),'old protected scope lost')
  true_loss=loss&(cst|(cu<=0));unknown_loss=loss&~(cst|(cu<=0))
  res['transitions']=dict(anchor_certified_to_uncertified=int(loss.sum()),of_which_exact_or_all_nonpositive=int(true_loss.sum()),of_which_interval_unresolved=int(unknown_loss.sum()),new_positive_boxes=int(gain.sum()),O_losses=int(loss[:,1].sum()),O_losses_exact_or_all_nonpositive=int(true_loss[:,1].sum()),O_losses_interval_unresolved=int(unknown_loss[:,1].sum()),union_losses=int(( (ac>0).all(1)&~(cc>0).all(1)).sum()),union_gains=int((~(ac>0).all(1)&(cc>0).all(1)).sum()),observer_CW=int(CW.sum()),observer_WC=int(WC.sum()),CW_anchor_positive_O=int((CW&(ac[:,1]>0)).sum()),CW_anchor_nonpositive_exact_O=int((CW&ast[:,1]&(al[:,1]<=0)).sum()),CW_anchor_interval_unresolved_O=int((CW&~ast[:,1]&(ac[:,1]<=0)).sum()),by_q={str(q):dict(box_losses=int(loss[keys[:,0]==q].sum()),box_gains=int(gain[keys[:,0]==q].sum()),CW=int((CW&(keys[:,0]==q)).sum())) for q in range(4)})
  for i in np.flatnonzero(CW):
   losses.append(dict(seed=seed,row=int(i),key=keys[i].tolist(),represented=bool(seen[i]),anchor_margin=float(am[i]),candidate_margin=float(cm[i]),anchor_O_lower=float(al[i,1]),anchor_O_upper=float(au[i,1]),anchor_O_combined=float(ac[i,1]),anchor_O_stable=bool(ast[i,1]),candidate_O_lower=float(cl[i,1]),candidate_O_upper=float(cu[i,1]),candidate_O_combined=float(cc[i,1]),candidate_O_stable=bool(cst[i,1]),anchor_O_class=str(cat(al,au,ast)[i,1]),candidate_O_class=str(cat(cl,cu,cst)[i,1])))
 req(total==6144 and len(allrows)==3072 and len(losses)==7,'complete accounting')
 R['comparisons']=total;R['observer_CW_details']=losses
 R['checks']['sealed_scope_continuity']='PASS';R['checks']['independent_algebra']='PASS';R['checks']['observer_bounds']='PASS'
 R['checks']['historical_integrity']='PASS'
 for path,v in list(R['pins'].items()):
  b=(ROOT/path).read_bytes();req(sha(b)==v['sha256'] and len(b)==v['bytes'],'post pin '+path)
 R['members']={'coverage_rows.json':write('coverage_rows.json',allrows)}
 R['status']='FULL_DOMAIN_LOCALIZATION_COMPLETE_SCOPED';R['scientific_verdict']='PENDING_AUTHOR_ADJUDICATION'
 R['limits']='FP64 real arithmetic bounds, not formal outward-rounded intervals; exact affine only on stable components; interval ambiguity not true failure; carried proof restricted to represented cells; no new model evaluations or optimization; zero-displacement preservation of existing positive bounds does not establish acquisition feasibility.'
req(not OUT.exists(),'output exists');OUT.mkdir()
code=1
try:main();code=0
except Exception as e:R['error']=str(e);R['traceback']=traceback.format_exc()
receipt=write('terminal.json',R)
print(json.dumps(dict(status=R['status'],terminal=receipt,checks=R['checks'],results=R['results'],CW=R.get('observer_CW_details'),error=R.get('error')),sort_keys=True,allow_nan=False))
raise SystemExit(code)
