"""TRIA CP209: inherited q3 circuit shared hidden-unit capacity, exact source algebra.
No donor execution, model forwards, LP, training, candidate updates, or old pair/circuit replay.
Run only in the pinned CP208 Machine-1 task worktree. Outputs are create-only.
"""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import hashlib
import json
import time
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
import numpy as np

OP = 'TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION'
ROOT = Path.cwd()
EXPECTED_ROOT = Path(r'D:\WORK\RESEARCH\.remotemcp\w\prj_d2c68ce0aa26bdd659083cb0\tsk_bf304825fea617d4e5ab1d53')
CP208 = '9875a1bcb7481983980b8109b9e5b1f1cfd4146b'
BASE = Path('diagnostics')
SOURCE = OP + '_CIRCUIT_V02.py'
TERMINAL = BASE / (OP + '_CIRCUIT_V01') / 'terminal.json'
CP204 = BASE / 'TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION_V01' / 'dominant_mass_refinement.json'
ANCHOR = BASE / 'TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02'
DEST = BASE / (OP + '_HIDDEN_V02')
PINS = {
    SOURCE: ('22f32aa6c18d206efb7bf8ea96c2278f12dcfc7007f9e1259fad49b7c030e9e2', 14238),
    str(TERMINAL): ('259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe', 1433580),
    str(CP204): ('f58f6bfa21915b10e9951ea7e176c1fc19d076374d079f4d4d4d6e9c310fcf67', None),
    str(ANCHOR / 'terminal.json'): ('3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9', None),
    str(ANCHOR / '227_anchor.bin'): ('806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1', 306*8),
    str(ANCHOR / '349_anchor.bin'): ('6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804', 306*8),
}
EPS, DELTA, S = F(1,10**12), F(1,10**6), 10**12
MAX_FREE = 16

def req(x, msg):
    if not bool(x):
        raise RuntimeError(msg)

def pin(path, receipt):
    raw = Path(path).read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    req(h == receipt[0] and (receipt[1] is None or len(raw) == receipt[1]), 'PIN_MISMATCH: ' + str(path))
    return raw

def f(x): return F(float(x))
def I(x): return F(x), F(x)
def add(a,b): return a[0]+b[0], a[1]+b[1]
def mul(a,b):
    v = [x*y for x in a for y in b]
    return min(v), max(v)
def sm(xs):
    z = I(0)
    for x in xs: z = add(z,x)
    return z
def around(x,e): return x-e, x+e
def ab(a): return max(abs(a[0]),abs(a[1]))
def relu(a): return max(F(0),a[0]),max(F(0),a[1])
def dot(a,b): return sum((x*y for x,y in zip(a,b)),F(0))
def outward(a): return F((a[0]*S)//1,S),F(-((-a[1]*S)//1),S)
def intersect(a,b):
    z = max(a[0],b[0]), min(a[1],b[1])
    return z if z[0]<=z[1] else None
def enc(a): return [str(x) for x in a]
def exact_record(d): return {k:str(v) if isinstance(v,F) else v for k,v in d.items()}
def mix_class(zs):
    if all(a[0]>=0 for a in zs): return 'stable_active'
    if all(a[1]<=0 for a in zs): return 'stable_inactive'
    if any(a[0]>0 for a in zs) and any(a[1]<0 for a in zs): return 'forced_mixed'
    return 'possible_mixed'

def expbounds(x):
    req(0<=x<20,'softmax exp range')
    term=F(1);s=term
    for i in range(1,96):
        term*=x/i;s+=term
    return s,s+term*x/96/(1-x/97)

def softmax_enclosure(w):
    ret=[]
    for row in w:
        r=list(map(f,row));mx=max(r)
        eb=[expbounds(mx-x) for x in r]
        elo=[1/b for a,b in eb];ehi=[1/a for a,b in eb]
        ret.append(([a/sum(ehi) for a in elo],[b/sum(elo) for b in ehi]))
    return ret

def source_points_and_circuits(seed, source, pr):
    W=source['witnesses'];points={};circuits={}
    for case,oc in source['cases'].items():
        cc=[(z['center'],tuple(sorted((k,F(a)) for k,a in z['weights'].items()))) for z in oc['circuits']]
        if circuits:
            req(cc==[(a,z['weights']) for a,z in circuits.items()], 'same-seed circuit identity')
            continue
        for a,ww in cc:
            req(a not in circuits and W[a]['kind']=='target' and W[a]['label']==1 and F(W[a]['floor'])==DELTA, 'target obligation')
            req(all(W[k]['label']==0 and W[k]['strict'] and W[k]['kind']=='protected' and F(W[k]['floor'])==0 and F(W[k]['anchor_interval'][1])<0 for k,_ in ww), 'protected obligation')
            req(len(ww) in (2,3) and sum(s for _,s in ww)==1 and all(s>0 for _,s in ww), 'positive weights')
            coeff={a:F(1),**{k:-s for k,s in ww}}
            for k in coeff:
                x=tuple(map(F,W[k]['x']));rr=tuple(W[k]['roles']);uv=tuple(dot(pr[i],x) for i in rr)
                req(uv==tuple(map(F,W[k]['nominal_uv'])), 'nominal source parity')
                points[k]=(x,rr,uv)
            req(all(sum(s*points[k][2][i] for k,s in coeff.items())==0 for i in range(2)), 'barycentric identity')
            circuits[a]=dict(weights=ww,coeff=coeff)
    req(len(circuits)==(5 if seed=='227' else 4), 'distinct circuit coverage')
    return points,circuits

def run_case(seed,case,oc,points,circuits,pr,M0,b0,c0,cp204):
    ur,uh=map(F,(oc['U_R'],oc['U_H']))
    req(not oc['summary']['circuit_excluded'] and ur<=F(cp204['results'][seed]['radius']), 'remaining rectangle scope')
    keys=sorted(points);names=list(circuits)
    rates=[]
    for row in pr:
        ell=max(row)-EPS-ur/2
        rates.append(2*ur*ell*(1-ell) if ell>F(1,2) else ur/2)
    def uerr(x,role): return EPS*max(map(abs,x))+rates[role]*(max(x)-min(x))
    M=[[around(x,uh) for x in m] for m in M0]; c=[around(x,2*uh) for x in c0]
    def ckey(coeff): return tuple(sorted((k,a) for k,a in coeff.items() if a))
    @lru_cache(maxsize=32768)
    def form(key):
        ff=[]
        for h in range(2):
            grouped={}
            for k,a in key:
                x,rr,_=points[k];role=rr[h]
                grouped[role]=tuple(v+a*z for v,z in zip(grouped.get(role,(F(0),)*4),x))
            val=sum((dot(pr[role],x) for role,x in grouped.items()),F(0))
            err=sum((uerr(x,role) for role,x in grouped.items()),F(0))
            ff.append(outward(around(val,err)))
        s=sum((a for _,a in key),F(0))
        return ff+[I(0)]*3+[I(s)],s
    @lru_cache(maxsize=65536)
    def af(key,j):
        ff,s=form(key)
        return outward(add(sm(mul(z,h) for z,h in zip(ff,M[j])),mul(I(s),around(b0[j],uh))))
    def affine(coeff,j): return af(ckey(coeff),j)
    pre={k:[affine({k:F(1)},j) for j in range(32)] for k in keys}
    anchor_pre={}
    for k,(x,rr,uv) in points.items():
        ff=[around(a,EPS*max(map(abs,x))) for a in uv]+[I(0)]*3+[I(1)]
        anchor_pre[k]=[outward(add(sm(mul(I(m),z) for m,z in zip(M0[j],ff)),I(b0[j]))) for j in range(32)]
    D={a:[affine(z['coeff'],j) for j in range(32)] for a,z in circuits.items()}
    # Groups are determined by shared potentially helpful nonlinear units, not a weight grid.
    elig={a:{j for j in range(32) if c[j][0]<0 and mix_class([pre[k][j] for k,_ in z['weights']]) in ('forced_mixed','possible_mixed')} for a,z in circuits.items()}
    groups={'all':names}; unseen=set(names);component=0
    while unseen:
        component+=1;stack=[min(unseen)];unseen.remove(stack[0]);gg=[]
        while stack:
            a=stack.pop();gg.append(a)
            for b in sorted(unseen & {b for b in names if elig[a]&elig[b]}):
                unseen.remove(b);stack.append(b)
        if 1<len(gg)<len(names): groups['overlap_'+str(component)]=sorted(gg)
    unit_rows=[]
    for j in range(32):
        zs={k:pre[k][j] for k in keys}
        fixed={k:int(z[0]>=0) for k,z in zs.items() if z[0]>=0 or z[1]<=0}
        free=[k for k in keys if k not in fixed]
        req(len(free)<=MAX_FREE, f'MASK_BUDGET_HOLD {seed} {case} unit={j} free={len(free)}')
        orders=[]
        for a,b in combinations(keys,2):
            if a in fixed and b in fixed: continue
            z=affine({a:F(1),b:F(-1)},j)
            if z[0]>0: orders.append((a,b))
            elif z[1]<0: orders.append((b,a))
        retained=0;order_pruned=0;interval_pruned=0
        per={a:[] for a in names};grows={g:[] for g in groups}
        for bits in product((0,1),repeat=len(free)):
            mm={**fixed,**dict(zip(free,bits))}
            if any(mm[a]<mm[b] for a,b in orders):
                order_pruned+=1;continue
            hh={}; jj={}; rejected=False
            for a,z in circuits.items():
                ww=z['weights'];coef={k:s*mm[k] for k,s in z['coeff'].items()}
                h=affine(coef,j)
                ri=sm(mul(I(s),relu(zs[k]) if mm[k] else I(0)) for k,s in z['coeff'].items())
                h=intersect(h,ri)
                # J=min(weighted positive part, weighted negative part) for a fixed mask.
                pos={k:s for k,s in ww if mm[k]};neg={k:-s for k,s in ww if not mm[k]}
                p,n=affine(pos,j),affine(neg,j)
                if h is None or p[1]<0 or n[1]<0:
                    rejected=True;break
                Jlo=min(max(F(0),p[0]),max(F(0),n[0]));Jhi=min(p[1],n[1])
                if Jlo>Jhi:
                    rejected=True;break
                di=D[a][j]
                h=intersect(h,(min(F(0),di[0])-Jhi,max(F(0),di[1])-Jlo))
                if h is None:
                    rejected=True;break
                hh[a]=(coef,h);jj[a]=(Jlo,Jhi)
            gr={}
            if not rejected:
                for g,gg in groups.items():
                    cs={};hs=[]
                    for a in gg:
                        co,h=hh[a];hs.append(h)
                        for k,s in co.items():cs[k]=cs.get(k,F(0))+s
                    h=intersect(affine(cs,j),sm(hs))
                    if h is None:
                        rejected=True;break
                    gr[g]=(sum(mul(c[j],z)[1] for z in hs),mul(c[j],sm(hs))[1],mul(c[j],h)[1],sum(jj[a][1] for a in gg))
            if rejected:
                interval_pruned+=1;continue
            retained+=1
            for a in names: per[a].append((hh[a][1],jj[a]))
            for g in groups: grows[g].append(gr[g])
        req(retained>0 and retained+order_pruned+interval_pruned==2**len(free), 'mask coverage')
        row=dict(unit=j,readout=enc(c[j]),fixed_witnesses=len(fixed),free_witnesses=len(free),order_constraints=len(orders),mask_total=2**len(free),order_pruned=order_pruned,interval_pruned=interval_pruned,mask_retained=retained,circuits={},groups={})
        for a,z in circuits.items():
            ww=z['weights'];ss=[zs[k] for k,_ in ww]
            Jlo=min(v[1][0] for v in per[a]);Jhi=max(v[1][1] for v in per[a])
            route=ab(D[a][j])*ab(c[j]);nonlin=max(F(0),-c[j][0])*Jhi
            row['circuits'][a]=dict(mixture_class=mix_class(ss),full_class=mix_class(ss+[zs[a]]),anchor_mixture_class=mix_class([anchor_pre[k][j] for k,_ in ww]),readout_class='negative' if c[j][1]<0 else 'nonnegative' if c[j][0]>=0 else 'uncertain',usable_nonlinear=nonlin>0,J=enc((Jlo,Jhi)),D=enc(D[a][j]),route_upper=str(route),nonlinear_upper=str(nonlin),contribution_upper=str(max(mul(c[j],h)[1] for h,_ in per[a])))
        for g,gg in groups.items():
            ind=sum(F(row['circuits'][a]['contribution_upper']) for a in gg)
            mi=max(x[0] for x in grows[g]);si=max(x[1] for x in grows[g]);joint=max(x[2] for x in grows[g])
            route=sum(F(row['circuits'][a]['route_upper']) for a in gg)
            ncap=max(F(0),-c[j][0])*max(x[3] for x in grows[g])
            ju=min(joint,route+ncap)
            req(ju<=si<=mi<=ind, 'shared enclosure monotonicity')
            row['groups'][g]=exact_record(dict(independent_upper=ind,shared_mask_upper=mi,shared_readout_upper=si,joint_upper=ju,route_upper=route,nonlinear_upper=ncap))
        unit_rows.append(row)
        print(f'UNIT {seed} {case} {j:02d} free={len(free)} retained={retained}/{2**len(free)}',flush=True)
    cc={}
    for a in names:
        rows=[z['circuits'][a] for z in unit_rows]
        r=dict(mixture_classes=dict(Counter(z['mixture_class'] for z in rows)),full_classes=dict(Counter(z['full_class'] for z in rows)),anchor_mixture_classes=dict(Counter(z['anchor_mixture_class'] for z in rows)),readout_classes=dict(Counter(z['readout_class'] for z in rows)),usable_units=sum(z['usable_nonlinear'] for z in rows),J_upper=sum(F(z['J'][1]) for z in rows),route_upper=sum(F(z['route_upper']) for z in rows),nonlinear_upper=sum(F(z['nonlinear_upper']) for z in rows),contribution_upper=sum(F(z['contribution_upper']) for z in rows))
        req(all(sum(r[k].values())==32 for k in ('mixture_classes','full_classes','anchor_mixture_classes','readout_classes')), 'unit class coverage')
        cc[a]=exact_record(r)
    result={}
    for g,gg in groups.items():
        rows=[z['groups'][g] for z in unit_rows]
        sums={k:sum(F(z[k]) for z in rows) for k in rows[0]}
        req(len(gg)>1,'multi-obligation group')
        th=F(len(gg))*DELTA;old=sum(F(z['best_upper']) for z in oc['circuits'] if z['center'] in gg)
        best=min(sums['joint_upper'],old)
        result[g]=exact_record(dict(circuits=gg,required=th,strict=True,**sums,inherited_independent_upper=old,best_upper=best,excluded=best<=th,mask_conflict_units=sum(F(z['shared_mask_upper'])<F(z['independent_upper']) for z in rows),readout_conflict_units=sum(F(z['shared_readout_upper'])<F(z['shared_mask_upper']) for z in rows),joint_tightened_units=sum(F(z['joint_upper'])<F(z['independent_upper']) for z in rows)))
    # Exact arithmetic self-QA from stored unit-level records, not independent interval reconstruction.
    for a,r in cc.items():
        req(F(r['J_upper'])==sum(F(z['circuits'][a]['J'][1]) for z in unit_rows), 'QA Jensen sum')
        req(F(r['nonlinear_upper'])==sum(F(z['circuits'][a]['nonlinear_upper']) for z in unit_rows), 'QA nonlinear sum')
    for g,r in result.items():
        req(F(r['joint_upper'])==sum(F(z['groups'][g]['joint_upper']) for z in unit_rows), 'QA group sum')
        req(F(r['best_upper'])==min(F(r['joint_upper']),F(r['inherited_independent_upper'])) and r['excluded']==(F(r['best_upper'])<=F(r['required'])), 'QA group verdict')
    summary=dict(unique_witnesses=len(keys),units=32,circuit_unit_rows=32*len(names),mask_total=sum(z['mask_total'] for z in unit_rows),mask_retained=sum(z['mask_retained'] for z in unit_rows),order_pruned=sum(z['order_pruned'] for z in unit_rows),interval_pruned=sum(z['interval_pruned'] for z in unit_rows),max_free=max(z['free_witnesses'] for z in unit_rows),groups={g:{k:(float(F(v)) if k.endswith('_upper') or k=='required' else v) for k,v in r.items()} for g,r in result.items()})
    print('CASE '+seed+' '+case+' '+json.dumps(summary,sort_keys=True),flush=True)
    return dict(U_R=str(ur),U_H=str(uh),witnesses=keys,circuit_capacity=cc,groups=result,units=unit_rows,summary=summary)

def main():
    req(os.name=='nt' and os.path.normcase(str(ROOT))==os.path.normcase(str(EXPECTED_ROOT)), 'wrong Machine-1 task worktree')
    req(not DEST.exists(), 'OUTPUT_EXISTS: no retry or overwrite')
    raw={k:pin(k,v) for k,v in PINS.items()}
    C8=json.loads(raw[str(TERMINAL)]);C4=json.loads(raw[str(CP204)])
    req(C8['parent']==207 and C8['operation']==OP and C8['status']=='SOURCE_EXPANDED_CONVEX_CIRCUIT_NECESSARY_ADJUDICATION_COMPLETE_SCOPED', 'CP208 identity')
    req(all(C8[k]==0 for k in ('LP','model_calls','updates','observer_reads','candidates')), 'inherited counters')
    out=dict(operation=OP,parent_checkpoint=208,scientific_base=CP208,inherited_ids=102,LP=0,model_calls=0,updates=0,observer_reads=0,candidates=0,architecture_changed=False,actual_cap_changed=False,prior_pair_replays=0,prior_circuit_replays=0,source_pins={k:{'sha256':v[0],'bytes':len(raw[k])} for k,v in PINS.items()},runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),results={})
    start=time.monotonic()
    for seed in ('227','349'):
        w=np.frombuffer(raw[str(ANCHOR / (seed+'_anchor.bin'))],dtype='<f8')
        req(w.size==306 and np.all(np.isfinite(w)), 'B306 anchor schema')
        R=w[:16].reshape(4,4);pp=np.exp(R-R.max(1,keepdims=True));pp/=pp.sum(1,keepdims=True)
        pr=[tuple(map(f,row)) for row in pp];en=softmax_enclosure(R)
        req(all(sum(max(abs(f(x)-a),abs(f(x)-b)) for x,a,b in zip(row,lo,hi))<EPS for row,(lo,hi) in zip(pp,en)), 'exact softmax enclosure')
        M0=[tuple(map(f,row)) for row in w[16:208].reshape(32,6)];b0=list(map(f,w[208:240]));V=w[240:304].reshape(2,32);c0=[f(V[1,j])-f(V[0,j]) for j in range(32)]
        source=C8['results'][seed];points,circuits=source_points_and_circuits(seed,source,pr)
        req(set(source['cases'])==({'original','CP204'} if seed=='227' else {'CP204'}),'exact rectangle roster')
        cases={case:run_case(seed,case,oc,points,circuits,pr,M0,b0,c0,C4) for case,oc in source['cases'].items()}
        out['results'][seed]=dict(circuits={a:{k:str(s) for k,s in z['weights']} for a,z in circuits.items()},cases=cases)
    cases=[v for s in out['results'].values() for v in s['cases'].values()]
    req(sum(len(s['circuits']) for s in out['results'].values())==9 and len(cases)==3 and sum(v['summary']['circuit_unit_rows'] for v in cases)==448,'final coverage')
    out['self_qa']=dict(status='PASS_SCOPED',distinct_circuits=9,rectangles=3,hidden_unit_case_rows=96,circuit_unit_rows=448,mask_accounting=True,exact_group_sums_and_verdicts=True,limitations='Arithmetic self-QA only; not independent reconstruction of every interval.')
    out['status']='SHARED_HIDDEN_CAPACITY_ADJUDICATION_COMPLETE_SCOPED'
    out['limits']='Finite inherited q3 K3 circuits only, grouped by seed; no simultaneous parameter sharing across seeds. Mask patterns outer-relaxed by sign orders and interval consistency, not feasible parameter witnesses. Shared head coefficients per unit; common routing bounded but not jointly solved across units. No full K1/K2 retention adjudication. Nonexclusion is not compatibility or architecture capacity. No old 576-pair or 14-circuit evaluation replay. No new mechanism or cap change.'
    out['elapsed_seconds']=time.monotonic()-start
    data=(json.dumps(out,indent=2,sort_keys=True,allow_nan=False)+'\n').encode('utf-8')
    DEST.mkdir(exist_ok=False)
    with (DEST/'terminal.json').open('xb') as h: h.write(data)
    print('TERMINAL_SHA256='+hashlib.sha256(data).hexdigest()+' BYTES='+str(len(data)),flush=True)
    print('TERMINAL_PATH='+str(DEST/'terminal.json'),flush=True)
    print('SCIENTIFIC_RESULT_READY_FOR_AUTHOR_REVIEW; CP209_NOT_PUBLISHED',flush=True)

if __name__=='__main__':
    main()
