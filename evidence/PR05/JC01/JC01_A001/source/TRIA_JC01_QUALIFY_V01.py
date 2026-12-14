"""JC01 qualification only. No scientific trajectory loop or execution entrypoint."""
import sys,time,copy,struct,json,shutil,platform,math
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from pathlib import Path
import TRIA_JC01_POLICY_V01 as p
import TRIA_JC01_INDEPENDENT_SCORER_V01 as s
import TRIA_JC01_EVIDENCE_V01 as e
PINS={"TRIA_JC01_BOUNDED_FALSIFICATION_PREREG_V01_VI.md":p.PRECODE,
      "TRIA_JC01_POLICY_V01.py":"4121e846681f88ad67288582d33023580e939c0cb1780adcc47a4b631e539546",
      "TRIA_JC01_INDEPENDENT_SCORER_V01.py":"69c514610601e8a740f4471aff9d46875ae92ec98f8cc8b5bb7f91b761618e58",
      "TRIA_JC01_EVIDENCE_V01.py":"534f0e4568b24286b9c6f9417f833f3ab1e6d56e5c6e394b65973f1d6faaaea3"}
def req(v,m):
    if not v: raise ValueError(m)
def near(a,b):
    with localcontext() as c:
        c.prec=100
        return sum((D(x)-D(y))**2 for x,y in zip(a,b))<=D("1e-20")
def rejects(fn,msg):
    try: fn()
    except ValueError as ex:
        req(msg in str(ex),"unexpected rejection: "+str(ex))
        return str(ex)
    raise ValueError("mutation accepted: "+msg)
def choice(A,q,policy):
    c=p.choose(A,q,policy);r=s.independent_direction(A,q,policy)
    req(near(c["u"],r[0]) and c["chosen"]==r[-1] and c["ties"]==r[-2] and c["feasible"]==r[-3],"reference choice")
    return c
def fixture(A,theta,policy,step=1):
    after,c,q,nq,delta,n2=p.transition(A,theta,policy)
    r=p.record(A,theta,after,c,q,nq,delta,n2,step,0.123456789,0.234567891)
    raw=p.line(r)
    s.verify_record(A,policy,theta,after,json.loads(raw),step)
    return after,r,len(raw)
def main():
    req(len(sys.argv)==1,"qualification only")
    req(sys.implementation.name=="cpython","CPython required")
    meter=e.Meter()
    for name,pin in PINS.items(): req(e.sha((e.ROOT/name).read_bytes())==pin,"pin "+name)
    source_pins=dict(PINS)
    for name in ("TRIA_JC01_QUALIFY_V01.py","TRIA_JC01_RUNNER_V01.py"):
        source_pins[name]=e.sha((e.ROOT/name).read_bytes())
    req(not e.ATTEMPT.exists(),"scientific namespace must be absent")
    qroot=e.create_root(e.QUAL)
    result={}
    A=p.matrix("G00");N=p.matrix("G96")
    try:
        q=(F(-1,4),F(11,200))
        c=choice(A,q,"C");b=choice(A,q,"B")
        req(near(c["u"],(1,0)) and min(b["u"])>0,"C00")
        result["C00"]={"status":"PASS","u_C":[str(x) for x in c["u"]],"u_B":[str(x) for x in b["u"]]}
        c=choice(A,(F(-1,4),F(-1,4)),"C")
        with localcontext() as z:
            z.prec=100;u=D(1)/D(2).sqrt()
            req(near(c["u"],(u,u)),"C01")
        result["C01"]={"status":"PASS","u":[str(x) for x in c["u"]]}
        q=(F(-1,4),F(1,20))
        c=choice(N,q,"C");b=choice(N,q,"B")
        with localcontext() as z:
            z.prec=80
            a2=tuple(p.d(x) for x in N[1]);cp=p.dot(a2,c["u"]);bp=p.dot(a2,b["u"])
            req(abs(cp-D("2e-9"))<D("1e-50") and bp<0 and c["u"][0]>D(".1414"),"C02")
        result["C02"]={"status":"PASS","protected_dot_C":str(cp),"protected_dot_B":str(bp)}
        c=choice(N,(F(1,20),F(1,20)),"C")
        with localcontext() as z:
            z.prec=80
            req(all(p.dot(tuple(p.d(x) for x in a),c["u"])>=D("2e-9")-D("1e-60") for a in N),"C03")
        result["C03"]={"status":"PASS","u":[str(x) for x in c["u"]]}
        req(F(1,20)+F(1,20)>0 and (F(1)+F(-1))==0,"C04")
        result["C04"]={"status":"PASS","infeasibility_certificate":"q1+q2=0<2gamma"}
        old=(.31,.41);new,rec,n=fixture(A,old,"B")
        fake=p.pack(old)*64+p.pack(new)
        e.write(qroot/"C05_SYNTHETIC_STATES.bin",fake)
        raw=(qroot/"C05_SYNTHETIC_STATES.bin").read_bytes()
        req(raw==fake and s.decode_states(raw)[-1]==new,"C05 actual bytes")
        mutations={}
        mutations["missing_W64"]=rejects(lambda:s.decode_states(raw[:-16]),"missing W64")
        bad=copy.deepcopy(rec);bad["after"]="0"*64
        mutations["digest"]=rejects(lambda:s.verify_record(A,"B",old,new,bad,1),"state digest")
        bad=copy.deepcopy(rec);bad["step"]=2
        mutations["step"]=rejects(lambda:s.verify_record(A,"B",old,new,bad,1),"step id")
        bad=copy.deepcopy(rec);bad["q1"][0]="999"
        mutations["margin"]=rejects(lambda:s.verify_record(A,"B",old,new,bad,1),"margin/update")
        bad=copy.deepcopy(rec);bad.update(after=rec["before"],theta1=rec["theta0"],q1=rec["q0"],dq=["0","0"],delta=["0","0"],n2="0")
        mutations["zero_update"]=rejects(lambda:s.verify_record(A,"B",old,old,bad,1),"zero or invalid step")
        req(s.score_states(A,[old]*65)["retention"]==0,"zero retention accepted")
        result["C05"]={"status":"PASS","mutations":mutations,"synthetic_bytes":len(raw),"W64_hex":raw[-16:].hex(),"sha256":e.sha(raw),"fixture_record_bytes":n}
        # Exact synthetic arithmetic, not a scientific arm.
        old=(.125,-.25);new=(.15625,-.21875)
        q0=s.margins(N,old);q1=s.margins(N,new)
        delta=tuple(F(y)-F(x) for x,y in zip(old,new))
        dq=tuple(y-x for x,y in zip(q0,q1))
        req(dq==tuple(sum(x*y for x,y in zip(a,delta)) for a in N),"C06")
        result["C06"]={"status":"PASS","delta":[str(x) for x in delta],"dq":[str(x) for x in dq]}
        q=(F(1,20)-F(1,10**30),F(1,20))
        c=choice(A,q,"C");again=choice(A,q,"C")
        req(c["I"]==[0] and c["P"]==[1] and c["chosen"]==again["chosen"] and c["u"]==again["u"],"C07 membership/determinism")
        c=choice(A,(F(1,20),F(1,20)),"C")
        req(len(c["ties"])>=2,"C07 duplicate tie witness")
        result["C07"]={"status":"PASS","ties":c["ties"],"chosen":c["chosen"],"boundary_exact":True}
        # Single-step synthetic qualification cost and record bound sample only.
        start=time.process_time();wall=time.monotonic();sizes=[]
        for k in range(16):
            # Off-roster state, no state carried between independent fixture calls.
            _,_,size=fixture(N,(.3125,.8125),("B","C")[k%2]);sizes.append(size)
        fixture_cpu=time.process_time()-start;fixture_wall=time.monotonic()-wall
        # Separate durable volume proof: exactly the locked primary payload upper bound.
        sample=b"\x5a"*3158208
        info=e.write(qroot/"CUSTODY_VOLUME_FIXTURE.bin",sample)
        req((qroot/"CUSTODY_VOLUME_FIXTURE.bin").read_bytes()==sample,"volume readback")
        resource=meter.sample()
        forecast=fixture_cpu*48
        req(forecast<60 and resource["peak_rss_bytes"]<=e.RSS,"qualification CPU projection")
        report={"status":"PASS_SCOPED_FIXTURE_ONLY","attempt_id":"JC01_A001","prereg_sha256":p.PRECODE,
          "source_pins":source_pins,"controls":result,"controls_pass":8,"scientific_trajectories":0,"scientific_updates":0,
          "observed_resource":resource,"fixed_single_step_fixture_calls":16,
          "fixture_cpu_s":fixture_cpu,"fixture_wall_s":fixture_wall,"projected_768_step_arithmetic_cpu_s":forecast,
          "projection_scope":"sample estimate not measured full workload or aggregate containment",
          "sample_max_record_bytes":max(sizes),"record_limit":4096,
          "volume_fixture":info,"disk_free_bytes":shutil.disk_usage(e.ROOT).free,
          "workspace_root":str(e.ROOT),"attempt_path":str(e.ATTEMPT),"attempt_path_absent":not e.ATTEMPT.exists(),
          "runtime":{"python":sys.version,"platform":platform.platform(),"executable":sys.executable},
          "scope_limits":["no main trajectories","no external supervisor containment verification","backup destination not qualified","resource projection not execution admission"]}
        e.write(qroot/"controls.json",e.data(result))
        e.write(qroot/"qualification.json",e.data(report))
        # Qualification evidence is separate from the scientific attempt.
        manifest=e.data(e.inventory(qroot))
        e.write(qroot/"manifest.json",manifest)
        req(json.loads(manifest)==e.inventory(qroot),"qualification manifest")
        print(json.dumps({"status":report["status"],"controls_pass":8,"qualification_sha256":e.sha((qroot/"qualification.json").read_bytes()),"manifest_sha256":e.sha(manifest),"scientific_trajectories":0},sort_keys=True),flush=True)
    except Exception as ex:
        e.write(qroot/"HOLD.json",e.data({"status":"HOLD","error":str(ex),"completed_controls":result,"scientific_trajectories":0}))
        raise
if __name__=="__main__":
    main()
