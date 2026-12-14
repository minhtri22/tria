"""Static analysis only: no model module import, model calls, LP, observer or updates.
The 192 seen cells x 2 components x 4 sealed states are the ONLY scope.
Historical artifacts are read-only; a separate receipt is created by this successor.
"""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[name] = '1'
import hashlib
import json
import sys
import traceback
from itertools import product, permutations
from pathlib import Path

OP = 'TRIA_K3_SOURCE_DOMAIN_AFFINE_INTERCEPT_CORRECTION_AND_STATIC_QUALIFICATION'
TOL = 1e-8
SEALED_TOL = 1e-10
ROOT = Path(sys.argv[1]).resolve(strict=True)
OUT = Path(sys.argv[2]).resolve(strict=True)
P = ROOT / 'diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02'
A = ROOT / 'diagnostics/TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01'
EXPECTED = {'227': {'anchor':'806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1', 'candidate':'d9078185d884e9f2ba6b0c35e0eec1d0b5e95cdfc4eb47fe1371ed240ee42d12', 'target':171, 'key':[3,2,0,3,2], 'old_boxes':[293,296], 'old_unions':[143,144]}, '349': {'anchor':'6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804', 'candidate':'690b76b6fb58878fb59217989fb9c66cb2d89f71a25059228fb7576a4a7fc8d5', 'target':182, 'key':[3,3,0,2,3], 'old_boxes':[285,287], 'old_unions':[135,136]}}
R = {'operation':OP, 'status':'HOLD', 'parent_checkpoint':193, 'source_checkpoint':192, 'knowledge_ids_preserved':80, 'new_knowledge_ids':0, 'scientific_verdict':'NOT_ADJUDICATED', 'execution_route':'OPERATOR_LOCAL', 'tolerance':TOL, 'model_calls':0, 'LP':0, 'updates':0, 'observer_reads':0, 'historical_artifacts_modified':False, 'full_domain_admission':False, 'planned_cells_per_state':192, 'planned_components_per_state':384, 'planned_state_component_comparisons':1536, 'completed_state_component_comparisons':0, 'pins':{}, 'checks':{}, 'results':{}}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(ok, name):
    if not bool(ok):
        raise RuntimeError(name)

def pin(path, digest, length=None):
    path = Path(path)
    raw = path.read_bytes()
    require(sha(raw) == digest, 'SHA256: ' + str(path))
    if length is not None:
        require(len(raw) == length, 'length: ' + str(path))
    R['pins'][path.relative_to(ROOT).as_posix()] = {'sha256':digest,'bytes':len(raw)}
    return raw

def member(p, t, name):
    v = t['members'][name]
    return pin(p/name, v['sha256'], v['bytes'])

def arr(p, t, name, shape):
    raw = member(p,t,name)
    v = np.frombuffer(raw,dtype='<f8').reshape(shape)
    require(np.isfinite(v).all(), 'finite: '+name)
    return v

def extrema(h,lo,hi):
    return np.minimum(h*lo,h*hi).sum(-1), np.maximum(h*lo,h*hi).sum(-1)

def correction(active, pre, hidden, C):
    return C * (active * pre - hidden)

def branch_fixtures():
    count = 0
    for pre, active, c in product((-2.,0.,2.),(False,True),(-3.,0.,3.)):
        # Tests both signs, active/inactive and zero; no network evaluation.
        h = max(0.,pre)
        require(c*h+correction(active,pre,h,c)==c*active*pre, 'synthetic intercept identity')
        count += 1
    return count

def geometry(x):
    keys,L,U,Y = [],[],[],[]
    tables = ('0010','0111','1101','0001')
    for g,(q,(i,j)) in enumerate(product(range(4),permutations(range(4),2))):
        for aa,bb in product(range(4),repeat=2):
            if aa%2 != (g+bb//2)%2 or bb%2 != (g//2+aa//2)%2:
                continue
            keys.append([q,i,j,aa,bb])
            lo=np.full((2,4),.10); hi=np.full((2,4),.90)
            for k,v in ((i,(.22,.55,.65,.82)[aa]),(j,(.18,.35,.45,.77)[bb])):
                lo[:,k]=v+np.array([-.016,.008]); hi[:,k]=v+np.array([-.008,.016])
            require(np.all((lo[:,i]>=.60)==(hi[:,i]>=.60)) and np.all((lo[:,j]>=.40)==(hi[:,j]>=.40)), 'constant label')
            Y.append(int(tables[q][2*int(aa>=2)+int(bb>=2)]));L.append(lo);U.append(hi)
    keys=np.array(keys);L=np.array(L);U=np.array(U);Y=np.array(Y)
    require(len(keys)==192 and len(set(map(tuple,keys)))==192, 'seen cell inventory')
    require(np.array_equal(keys[:,:3],np.stack([x[:,k:k+4].argmax(1) for k in (4,8,12)],1)), 'sealed semantic order')
    require(np.all((x[:,:4]>=L[:,0])&(x[:,:4]<=U[:,0])), 'fit membership')
    for k in (4,8,12):
        require(np.array_equal(x[:,k:k+4],np.eye(4)[keys[:,(k-4)//4]]), 'one hot')
    require(np.all(L<U) and L.min()>=0 and U.max()<=1, 'geometry bounds')
    return keys,L,U,Y

def reconstruct(w,p,x,keys,L,U,Y,old,phase):
    # Sealed fit predictions are read from CP182/CP192; no model is imported.
    Rw=w[:16].reshape(4,4);M=w[16:208].reshape(32,6);b=w[208:240];V=w[240:304].reshape(2,32);d=w[304:]
    Q=np.exp(Rw-Rw.max(1,keepdims=True));Q/=Q.sum(1,keepdims=True)
    H=np.einsum('jt,itk->ijk',M[:,:2],Q[keys[:,1:3]])
    bias=M[:,2:][:,keys[:,0]].T+b
    route=np.einsum('itk,ik->it',Q[keys[:,1:3]],x[:,:4])
    require(abs(route-p[:,2:]).max()<=SEALED_TOL,'sealed route parity')
    pre=np.column_stack((p[:,2:],x[:,4:8]))@M.T+b
    hidden=np.maximum(pre,0.)
    sign=2*Y-1;C=sign[:,None,None]*(V[1]-V[0])[None,None,:];D=sign*(d[1]-d[0]);m=sign*(p[:,1]-p[:,0])
    require(abs(m-(D+(C[:,0]*hidden).sum(1))).max()<=SEALED_TOL,'sealed margin parity')
    dl=L-x[:,None,:4];dh=U-x[:,None,:4]
    lo,hi=extrema(H[:,None],dl[:,:,None,:],dh[:,:,None,:]);lo+=pre[:,None];hi+=pre[:,None]
    active=lo>0;stable=(active|(hi<=0)).all(2)
    J=np.einsum('isj,ijk->isk',active*C,H);mn,mx=extrema(J,dl,dh)
    c0=C*(np.maximum(lo,0.)-hidden[:,None]);c1=C*(np.maximum(hi,0.)-hidden[:,None])
    oldL=np.where(stable,m[:,None]+mn,m[:,None]+np.minimum(c0,c1).sum(2))
    oldU=np.where(stable,m[:,None]+mx,m[:,None]+np.maximum(c0,c1).sum(2))
    terms=correction(active,pre[:,None],hidden[:,None],C)
    delta=np.where(stable,terms.sum(2),0.)
    # Correct only the stable branch, preserving the interval branch exactly.
    origin=m[:,None]+terms.sum(2)
    newL=np.where(stable,origin+mn,oldL)
    newU=np.where(stable,origin+mx,oldU)
    # Independent absolute affine calculation and interval calculation.
    al,ah=extrema(H[:,None],L[:,:,None,:],U[:,:,None,:]);al+=bias[:,None];ah+=bias[:,None]
    ap=al>0;ast=(ap|(ah<=0)).all(2)
    aj=np.einsum('isj,ijk->isk',ap*C,H);offset=D[:,None]+(ap*C*bias[:,None]).sum(2)
    il,iu=extrema(aj,L,U)
    directL=np.where(ast,il+offset,D[:,None]+np.minimum(C*np.maximum(al,0.),C*np.maximum(ah,0.)).sum(2))
    directU=np.where(ast,iu+offset,D[:,None]+np.maximum(C*np.maximum(al,0.),C*np.maximum(ah,0.)).sum(2))
    lc,uc,sc=(0,1,2) if phase=='anchor' else (1,2,3)
    require(np.isin(old[:,:,sc],[0.,1.]).all(),'stored stable bit')
    legacy=max(abs(oldL-old[:,:,lc]).max(),abs(oldU-old[:,:,uc]).max())
    parity=max(abs(newL-directL).max(),abs(newU-directU).max())
    require(legacy<=TOL and np.array_equal(stable,old[:,:,sc].astype(bool)),'legacy parity')
    require(parity<=TOL and np.array_equal(stable,ast),'corrected direct parity')
    require(np.isfinite(newL).all() and np.isfinite(newU).all() and (newL<=newU+TOL).all(),'finite ordered bounds')
    require((newL[:,0]<=m+TOL).all() and (newU[:,0]>=m-TOL).all(),'F includes sealed fit margin')
    require(np.array_equal(newL[~stable],oldL[~stable]) and np.array_equal(newU[~stable],oldU[~stable]),'unstable branch unchanged')
    witness=[]
    for k,s in zip(*np.nonzero(abs(delta)>TOL)):
        units=[{'unit':int(j),'fit_preactivation':float(pre[k,j]),'box_preactivation_low':float(lo[k,s,j]),'box_preactivation_high':float(hi[k,s,j]),'active_in_box':bool(active[k,s,j]),'C':float(C[k,0,j]),'term':float(terms[k,s,j])} for j in np.flatnonzero(terms[k,s]!=0.)]
        witness.append({'row':int(k),'component':int(s),'key':keys[k].tolist(),'delta':float(delta[k,s]),'old_lower':float(oldL[k,s]),'new_lower':float(newL[k,s]),'old_upper':float(oldU[k,s]),'new_upper':float(newU[k,s]),'units':units})
    return newL,newU,stable,delta,{'legacy_max_error':float(legacy),'corrected_max_error':float(parity),'stable_components':int(stable.sum()),'witnesses':witness,'nonzero_delta_count':int(np.count_nonzero(delta))}

def counts(v):
    mask=v>0
    return {'boxes':int(mask.sum()),'unions':int(mask.all(1).sum())}

def main():
    T=json.loads(pin(P/'terminal.json','3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9'))
    AT=json.loads(pin(A/'terminal.json','c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f'))
    pin(ROOT/'TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02.py','aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c')
    pin(ROOT/'TRIA_KNOWLEDGE_TRANSFER_K3_V01.py','2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529')
    release=json.loads(member(P,T,'candidate_release.json'))
    require(T['members']['candidate_release.json']['sha256']=='27426c0339f1da1b6d11ad381d80e55c96f4ded4cccc7b580d50f8f83dc7aaaf','release identity')
    require(len(release['members'])==36 and all(T['members'].get(k)==v for k,v in release['members'].items()) and set(release['eligible'])=={'227','349'},'release manifest binding')
    R['checks']['SQ01']='PASS_SCOPED'
    x=arr(P,T,'fit.bin',(192,16));require(np.array_equal(x,arr(A,AT,'fit.bin',(192,16))),'fit parity CP182')
    keys,L,U,Y=geometry(x)
    R['checks']['SQ02']='PASS_SCOPED';R['synthetic_fixtures']=branch_fixtures()
    all_witness=[]
    for seed,e in EXPECTED.items():
        res={};R['results'][seed]=res
        lock=json.loads(member(P,T,seed+'_target_lock.json'));target=lock['target']
        require(target==e['target'] and lock['target_key']==e['key'] and keys[target].tolist()==e['key'],'exact locked target')
        for phase in ('anchor','candidate'):
            require(T['members'][seed+'_'+phase+'.bin']['sha256']==e[phase],'weight identity')
            w=arr(P,T,seed+'_'+phase+'.bin',(306,))
            if phase=='anchor':
                require(np.array_equal(w,arr(A,AT,seed+'_candidate.bin',(306,))),'CP182 anchor identity')
                p=arr(A,AT,seed+'_fit_prediction.bin',(192,4))
            else:p=arr(P,T,seed+'_fit_prediction.bin',(192,4))
            old=arr(P,T,seed+'_'+phase+'_K3_certificates.bin',(192,2,4 if phase=='anchor' else 5))
            nl,nu,st,delta,info=reconstruct(w,p,x,keys,L,U,Y,old,phase)
            res[phase]=info;R['completed_state_component_comparisons']+=384
            all_witness.extend((seed,phase,item) for item in info['witnesses'])
            idx=0 if phase=='anchor' else 1
            if phase=='anchor':
                historic=old[:,:,0];combined=nl;anchor_mask=nl>0;anchor_delta=delta;floors=old[:,:,3].copy()
                require(np.array_equal(historic>0,anchor_mask),'anchor sign preservation')
            else:
                historic=old[:,:,4];carry=old[:,:,0]
                rounded=arr(P,T,seed+'_rounded_increment_certificates.bin',(192,2))
                require(np.array_equal(carry,rounded),'stored rounded increment binding')
                require(np.array_equal(historic,np.maximum(carry,old[:,:,1])),'historic combined identity')
                # Do NOT silently adjust an old LP/increment proof if its premise changes.
                require(np.count_nonzero(anchor_delta)==0,'anchor premise changed; inherited proof HOLD')
                required=floors>0
                require((carry[required]>0).all() and (carry[required]>=floors[required]-np.minimum(TOL,floors[required]/4)).all(),'historical floors')
                require((carry<=nu+TOL).all() and (carry[st]<=nl[st]+TOL).all(),'carried lower consistency')
                combined=np.maximum(carry,nl)
                require(not (anchor_mask & ~(combined>0)).any(),'protected box lost')
                require(not anchor_mask[target].all() and (combined[target]>0).all(),'target union acquisition')
                info['target']=int(target);info['target_key']=e['key'];info['target_corrected_bounds']=combined[target].tolist();info['target_acquired']=True
                info['carry_min_floor_slack']=float((carry-floors)[required].min());info['carried_proof']='HISTORICAL_PREMISE_AND_CONSISTENCY_PRESERVED'
            info['old_counts']=counts(historic);info['corrected_counts']=counts(combined)
            info['changed_certificate_signs']=int(((historic>0)!=(combined>0)).sum())
            require(info['old_counts']=={'boxes':e['old_boxes'][idx],'unions':e['old_unions'][idx]},'historical count parity')
            require(info['changed_certificate_signs']==0,'certificate sign changed')
    require(R['completed_state_component_comparisons']==1536,'qualification inventory')
    require(len(all_witness)==1,'unexpected correction inventory')
    s,ph,z=all_witness[0]
    require(s=='349' and ph=='candidate' and z['row']==64 and z['component']==1 and z['key']==[1,1,2,0,0],'exact causal witness identity')
    require(abs(z['delta']-0.00759659889697506)<=TOL and abs(sum(u['term'] for u in z['units'])-z['delta'])<=TOL,'causal witness magnitude')
    require(abs((z['new_lower']-z['old_lower'])-z['delta'])<=TOL and abs((z['new_upper']-z['old_upper'])-z['delta'])<=TOL,'causal witness on both bounds')
    for k in ('SQ03','SQ04','SQ05','SQ06','SQ07','SQ08'):R['checks'][k]='PASS_SCOPED'
    R['status']='STATIC_QUALIFICATION_PASS_SCOPED'
    R['qualification_scope']='CP192 represented 192 cells only; no new scientific adjudication; inherited increment proof not independently re-proved'
    # Verify all files actually read by this successor remain byte-identical.
    for n,v in list(R['pins'].items()):
        raw=(ROOT/n).read_bytes();require(sha(raw)==v['sha256'] and len(raw)==v['bytes'],'post-read integrity: '+n)
    R['post_read_integrity']='PASS'

if __name__=='__main__':
    code=1
    try:
        require(OUT.parent==ROOT/'diagnostics','output location')
        require(OUT.name=='TRIA_K3_AFFINE_INTERCEPT_STATIC_QUALIFICATION_V01_OPERATOR_LOCAL','exact output identity')
        R['runner_sha256']=sha(Path(__file__).read_bytes())
        import numpy as np
        R['numpy_version']=np.__version__
        R['python_version']=sys.version.split()[0]
        main();code=0
    except Exception as exc:
        R['status']='HOLD';R['error']=str(exc);R['traceback']=traceback.format_exc()
    with (OUT/'terminal.json').open('x',encoding='utf-8',newline='\n') as f:
        json.dump(R,f,sort_keys=True,indent=2,allow_nan=False);f.write('\n')
    print(json.dumps({'status':R['status'],'terminal_sha256':sha((OUT/'terminal.json').read_bytes()),'checks':R['checks'],'completed_state_component_comparisons':R['completed_state_component_comparisons'],'error':R.get('error')},sort_keys=True))
    raise SystemExit(code)
