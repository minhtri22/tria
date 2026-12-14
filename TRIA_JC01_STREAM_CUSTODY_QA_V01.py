"""Focused custody qualification; no scientific step or C00-C07 rerun."""
import json,sys,struct
import TRIA_JC01_EVIDENCE_V01 as e
import TRIA_JC01_RUNNER_V02 as r
def need(ok,msg):
    if not ok:raise ValueError(msg)
def main():
    need(len(sys.argv)==1,"fixture only")
    need(not e.ATTEMPT.exists(),"scientific root already exists")
    meter=e.Meter()
    pin="452c754b55bf86ebc8626dc9588993b4b6892ed123901b1b75232c56cfc3fb0c"
    raw=r.verify_qualification_manifest(pin)
    qroot=e.create_root(e.EVIDENCE/"STREAM_CUSTODY_QA_V01")
    initial=struct.pack("<dd",.125,.25);state=struct.pack("<dd",.25,.375)
    row=b'{"synthetic":true,"step":1}\n'
    def injected():
        yield state,row
        raise ValueError("synthetic mid-arm interruption")
    try:r.stream_arm(qroot,"FIXTURE",initial,injected())
    except ValueError as ex:need(str(ex)=="synthetic mid-arm interruption","unexpected fixture failure")
    else:raise ValueError("expected interruption not observed")
    sp=qroot/"states"/"FIXTURE.bin";up=qroot/"updates"/"FIXTURE.jsonl"
    need(sp.read_bytes()==initial+state and up.read_bytes()==row,"partial prefix not preserved")
    try:r.stream_arm(qroot,"FIXTURE",initial,iter(()))
    except ValueError as ex:need("already exists" in str(ex),"wrong collision")
    else:raise ValueError("overwrite was permitted")
    need(not e.ATTEMPT.exists(),"unexpected scientific root")
    p=e.ROOT/"TRIA_JC01_RUNNER_V02.py"
    receipt={"status":"PASS_SCOPED_STREAM_CUSTODY_ONLY","qualification_manifest_sha256":e.sha(raw),
             "runner_sha256":e.sha(p.read_bytes()),"qa_source_sha256":e.sha((e.ROOT/"TRIA_JC01_STREAM_CUSTODY_QA_V01.py").read_bytes()),
             "state_prefix_bytes":len(sp.read_bytes()),"state_prefix_sha256":e.sha(sp.read_bytes()),
             "update_prefix_bytes":len(up.read_bytes()),"update_prefix_sha256":e.sha(up.read_bytes()),
             "exclusive_collision_rejected":True,"scientific_updates":0,"scientific_trajectories":0,
             "observed_resource":meter.sample(),"actual_qualification_payload_manifest_verified":True}
    e.write(qroot/"receipt.json",e.data(receipt))
    print(json.dumps(receipt,sort_keys=True),flush=True)
if __name__=="__main__":main()
