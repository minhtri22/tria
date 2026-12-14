"""JC01 scientific entrypoint. Locked until explicit exact later execution admission."""
import sys,json,time,struct,platform
from fractions import Fraction as F
import TRIA_JC01_POLICY_V01 as p
import TRIA_JC01_INDEPENDENT_SCORER_V01 as s
import TRIA_JC01_EVIDENCE_V01 as e
ADMISSION="TRIA_JC01_EXECUTION_ADMISSION_V01.json"
def main():
    p.need(len(sys.argv)==3 and sys.argv[1]=="--execute","execution locked: exact admission digest required")
    meter=e.Meter()
    ab=(e.ROOT/ADMISSION).read_bytes()
    p.need(e.sha(ab)==sys.argv[2],"admission digest")
    a=json.loads(ab)
    p.need(a.get("execution_authorized") is True and a.get("attempt_id")=="JC01_A001" and a.get("prereg_sha256")==p.PRECODE,"admission scope")
    p.need(a.get("external_resource_authority") and a.get("backup_custody_authority"),"missing separate resource/custody admission")
    qb=(e.QUAL/"qualification.json").read_bytes()
    q=json.loads(qb)
    p.need(e.sha(qb)==a["qualification_sha256"] and q["status"]=="PASS_SCOPED_FIXTURE_ONLY" and q["controls_pass"]==8,"qualification binding")
    p.need(a["source_pins"]==q["source_pins"],"source authority")
    for name,pin in a["source_pins"].items():p.need(e.sha((e.ROOT/name).read_bytes())==pin,"source hash "+name)
    required={"TRIA_JC01_BOUNDED_FALSIFICATION_PREREG_V01_VI.md","TRIA_JC01_POLICY_V01.py","TRIA_JC01_INDEPENDENT_SCORER_V01.py","TRIA_JC01_EVIDENCE_V01.py","TRIA_JC01_QUALIFY_V01.py","TRIA_JC01_RUNNER_V01.py"}
    p.need(set(a["source_pins"])==required,"source inventory")
    p.need(q["runtime"]["python"]==sys.version and q["runtime"]["platform"]==platform.platform(),"runtime identity")
    root=e.create_root(e.ATTEMPT)
    try:
        e.write(root/"admission.json",ab)
        e.write(root/"design.md",(e.ROOT/"TRIA_JC01_BOUNDED_FALSIFICATION_PREREG_V01_VI.md").read_bytes())
        e.write(root/"qualification.json",qb)
        e.write(root/"controls.json",(e.QUAL/"controls.json").read_bytes())
        for name in sorted(required-{"TRIA_JC01_BOUNDED_FALSIFICATION_PREREG_V01_VI.md"}):
            e.write(root/"source"/name,(e.ROOT/name).read_bytes())
        roster=p.roster();e.write(root/"roster.json",e.data(roster))
        index=[]
        for arm in roster:
            name=arm["arm"];A=p.matrix(arm["geometry"])
            theta=tuple(float.fromhex(x) for x in arm["theta0"]);raw=bytearray(p.pack(theta));rows=[]
            index.append([name,0,0,p.sha(bytes(raw))])
            for step in range(1,65):
                after,c,q0,q1,delta,n2=p.transition(A,theta,arm["policy"])
                r=meter.sample()
                rec=p.record(A,theta,after,c,q0,q1,delta,n2,step,r["cpu_s"],r["wall_s"])
                rows.append(p.line(rec));state=p.pack(after);raw.extend(state)
                index.append([name,step,16*step,p.sha(state)]);theta=after
            e.write(root/"states"/(name+".bin"),bytes(raw))
            e.write(root/"updates"/(name+".jsonl"),b"".join(rows))
        p.need(len(index)==780,"state index coverage")
        e.write(root/"state_index.json",e.data(index))
        # Independent exact byte reader/scorer, no alternate trajectory generation.
        for name,step,offset,digest in index:
            buf=(root/"states"/(name+".bin")).read_bytes()
            p.need(offset==16*step and p.sha(buf[offset:offset+16])==digest,"index digest")
        results=s.score(root,roster)
        p.need(all(results["arms"][x["arm"]]["tau"]<=43 and results["arms"][x["arm"]]["retention"]==1 for x in roster if x["policy"]=="C"),"C method check")
        e.write(root/"results.json",e.data(results))
        e.write(root/"resource.json",e.data({"observed_worker":meter.sample(),"aggregate_authority":a["external_resource_authority"],"containment":"external verification required","scientific_workers":1,"scientific_updates":768}))
        manifest=e.seal(root)
        terminal={"status":"WORKER_EVIDENCE_COMPLETE_PENDING_EXTERNAL_ACCEPTANCE","manifest_sha256":manifest,"observed_worker":meter.sample(),"attempt_id":"JC01_A001","scientific_verdict_candidate":results["verdict"],"backup_pending":True}
        e.write(root/"terminal.json",e.data(terminal))
        p.need(sum(x.stat().st_size for x in root.rglob("*") if x.is_file())<=e.PRIMARY_CAP,"primary evidence cap")
        print(json.dumps(terminal,sort_keys=True),flush=True)
    except Exception as ex:
        # preserve all partial bytes, do not retry.
        if not (root/"HOLD.json").exists():
            e.write(root/"HOLD.json",e.data({"status":"HOLD","error":str(ex),"attempt_id":"JC01_A001"}))
        raise
if __name__=="__main__":
    main()
