"""PPB R03: isolated no-model qualification of external Windows process accounting.
No scientific launcher, no admission, no change to Native Core. Observed accounting
is not a hard aggregate CPU/RSS/whole-filesystem containment guarantee.
"""
import ctypes as ct
from ctypes import wintypes as W
import json,os,subprocess,sys,time
from pathlib import Path
import TRIA_PPB_CODEC_V01 as C

ROOT=C.BASE/"EXTERNAL_SUPERVISOR_QUAL_V01"
CASES={"exit0":(0,8.),"exit7":(7,8.),"stop":(124,1.5)}
def req(v,m):C.need(v,m)
H=W.HANDLE;D=W.DWORD;B=W.BOOL;Z=ct.c_size_t;L=ct.c_longlong;U=ct.c_ulonglong
class Basic(ct.Structure):
    _fields_=[("process_time",L),("job_time",L),("flags",D),("min_ws",Z),("max_ws",Z),("active_limit",D),("affinity",Z),("priority",D),("scheduling",D)]
class IO(ct.Structure):
    _fields_=[(n,U) for n in ("reads","writes","other","read_bytes","write_bytes","other_bytes")]
class Extended(ct.Structure):
    _fields_=[("basic",Basic),("io",IO),("process_memory",Z),("job_memory",Z),("peak_process_memory",Z),("peak_job_memory",Z)]
class Accounting(ct.Structure):
    _fields_=[("user",L),("kernel",L),("period_user",L),("period_kernel",L),("faults",D),("total",D),("active",D),("terminated",D)]
class Memory(ct.Structure):
    _fields_=[("cb",D),("faults",D)]+[(n,Z) for n in ("peak_ws","ws","quota_peak_paged","quota_paged","quota_peak_nonpaged","quota_nonpaged","pagefile","peak_pagefile","private")]
K=ct.WinDLL("kernel32",use_last_error=True)
PS=ct.WinDLL("psapi",use_last_error=True)
def bind(lib,n,args,rest):
    f=getattr(lib,n);f.argtypes=args;f.restype=rest;return f
create=bind(K,"CreateJobObjectW",[ct.c_void_p,W.LPCWSTR],H)
setinfo=bind(K,"SetInformationJobObject",[H,ct.c_int,ct.c_void_p,D],B)
query=bind(K,"QueryInformationJobObject",[H,ct.c_int,ct.c_void_p,D,ct.POINTER(D)],B)
assign=bind(K,"AssignProcessToJobObject",[H,H],B)
terminate=bind(K,"TerminateJobObject",[H,W.UINT],B)
close=bind(K,"CloseHandle",[H],B)
current=bind(K,"GetCurrentProcess",[],H)
times=bind(K,"GetProcessTimes",[H]+[ct.POINTER(W.FILETIME)]*4,B)
meminfo=bind(PS,"GetProcessMemoryInfo",[H,ct.c_void_p,D],B)
def checked(ok,label):
    if not ok:raise OSError(ct.get_last_error(),label)
def info(job,cls,obj):
    checked(query(job,cls,ct.byref(obj),ct.sizeof(obj),None),"QueryInformationJobObject")
    return obj
def cpu(handle):
    a,b,k,u=(W.FILETIME() for _ in range(4))
    checked(times(handle,ct.byref(a),ct.byref(b),ct.byref(k),ct.byref(u)),"GetProcessTimes")
    convert=lambda x:((int(x.dwHighDateTime)<<32)|int(x.dwLowDateTime))/1e7
    return {"user_s":convert(u),"kernel_s":convert(k)}
def peak(handle):
    m=Memory();m.cb=ct.sizeof(m)
    checked(meminfo(handle,ct.byref(m),ct.sizeof(m)),"GetProcessMemoryInfo")
    req(m.peak_ws>0,"empty peak working set")
    return int(m.peak_ws)
def total(x):return x["user_s"]+x["kernel_s"]
def child(case):
    req(case in CASES,"fixture case")
    gate=ROOT/(case+".gate.json")
    deadline=time.monotonic()+10.
    while not gate.exists():
        req(time.monotonic()<deadline,"gate timeout")
        time.sleep(.01)
    g=json.loads(C.safe(gate,ROOT).read_bytes())
    req(g=={"pid":os.getpid(),"parent":os.getppid(),"case":case},"gate identity")
    if case=="stop":
        time.sleep(10.)
        raise RuntimeError("fixture was not stopped")
    x=bytearray(2*1024*1024)
    for i in range(0,len(x),4096):x[i]=1
    n=sum(i*i for i in range(50000))
    time.sleep(.15)
    print(json.dumps({"case":case,"pid":os.getpid(),"checksum":n,"allocated":len(x)}),flush=True)
    raise SystemExit(CASES[case][0])
def run_case(w,case):
    expected,limit=CASES[case];job=create(None,None);checked(job,"CreateJobObjectW")
    p=None;assigned=False;observed_peak=0;stop_reason=None;begin=time.monotonic()
    try:
        limits=Extended()
        # KILL_ON_JOB_CLOSE, ACTIVE_PROCESS=1, per-job commit-memory limit.
        limits.basic.flags=0x2000|0x8|0x200
        limits.basic.active_limit=1;limits.job_memory=256*1024*1024
        checked(setinfo(job,9,ct.byref(limits),ct.sizeof(limits)),"SetInformationJobObject")
        actual=info(job,9,Extended())
        req(actual.basic.flags&limits.basic.flags==limits.basic.flags and actual.basic.active_limit==1 and actual.job_memory==limits.job_memory,"job limit readback")
        out=w.root/(case+".stdout");err=w.root/(case+".stderr")
        with out.open("xb") as fo,err.open("xb") as fe:
            p=subprocess.Popen([sys.executable,"-B",str(Path(__file__).resolve()),"--fixture-child",case],cwd=str(C.ROOT),stdin=subprocess.DEVNULL,stdout=fo,stderr=fe,shell=False,close_fds=True)
            handle=H(int(p._handle))
            checked(assign(job,handle),"AssignProcessToJobObject")
            assigned=True
            req(info(job,1,Accounting()).active==1,"single active child")
            w.json(case+".gate.json",{"pid":p.pid,"parent":os.getpid(),"case":case})
            while p.poll() is None:
                try:observed_peak=max(observed_peak,peak(handle))
                except OSError:
                    if p.poll() is None:raise
                if time.monotonic()-begin>limit:
                    stop_reason="WALL";checked(terminate(job,124),"TerminateJobObject");break
                if total(cpu(handle))+total(cpu(current()))>20.:
                    stop_reason="CPU";checked(terminate(job,125),"TerminateJobObject");break
                if out.stat().st_size+err.stat().st_size>65536:
                    stop_reason="OUTPUT";checked(terminate(job,126),"TerminateJobObject");break
                time.sleep(.01)
            code=p.wait(timeout=5)
            lifetime=cpu(handle)
            try:
                final_peak=peak(handle)
                observed_peak=max(observed_peak,final_peak)
                peak_final_available=True
            except (OSError,ValueError):
                final_peak=None;peak_final_available=False
        accounting=info(job,1,Accounting());after=info(job,9,Extended())
        req(accounting.total==1 and accounting.active==0,"job exact single process and terminal")
        req(code==expected and stop_reason==("WALL" if case=="stop" else None),"fixture exit disposition")
        req(observed_peak>0 and out.stat().st_size+err.stat().st_size<=65536,"bounded output and peak observation")
        if case!="stop":
            o=json.loads(out.read_bytes());req(o["pid"]==p.pid and o["case"]==case,"child stdout provenance")
        return {"case":case,"pid":p.pid,"exit_code":code,"stop_reason":stop_reason,"lifetime_cpu":lifetime,"job_cpu":{"user_s":accounting.user/1e7,"kernel_s":accounting.kernel/1e7},"observed_peak_rss_bytes":observed_peak,"terminal_peak_rss_bytes":final_peak,"terminal_peak_available":peak_final_available,"job_peak_commit_bytes":int(after.peak_job_memory),"total_processes":int(accounting.total),"active_after_exit":int(accounting.active),"wall_s":time.monotonic()-begin,"stdout_sha256":C.digest(out),"stderr_sha256":C.digest(err),"job_limit_flags":int(actual.basic.flags)}
    finally:
        if p is not None and p.poll() is None:
            if assigned:checked(terminate(job,127),"terminate owned job")
            else:p.terminate()
            p.wait(timeout=5)
        checked(close(job),"CloseHandle")
def main():
    req(os.name=="nt" and sys.argv[1:]==["--qualify"],"no-model fixture only")
    req(not C.ATTEMPT.exists() and not C.BACKUP.exists(),"science namespace")
    req(not (C.ROOT/"TRIA_PPB_EXECUTION_ADMISSION_V02.json").exists(),"science admission absent")
    q=C.QUAL/"receipt.json";r=C.BASE/"RESIDUAL_QUALIFICATION_V02"/"receipt.json"
    req(C.digest(q)=="144be6a8999b939a25cf03420b4844abd1c6950629d888a23731a70931b9975f","parent Q pin")
    req(C.digest(r)=="740971056ba599d8308656adec865f96c90b9ab0b6f1dd5921239894efdeed40","parent residual pin")
    w=C.Writer(ROOT);rows=[]
    for case in CASES:
        x=run_case(w,case);rows.append(x);w.json(case+".result.json",x)
    sup_cpu=cpu(current());sup_peak=peak(current())
    receipt={"status":"PASS_SCOPED_EXTERNAL_PROCESS_FIXTURE","cases":rows,"supervisor_pid":os.getpid(),"supervisor_cpu":sup_cpu,"supervisor_peak_rss_bytes":sup_peak,"aggregate_observed_cpu_s":total(sup_cpu)+sum(total(x["lifetime_cpu"]) for x in rows),"conservative_observed_peak_rss_bytes":sup_peak+max(x["observed_peak_rss_bytes"] for x in rows),"terminal_peak_complete":all(x["terminal_peak_available"] for x in rows),"hard_aggregate_cpu_rss_claim":False,"scientific_route_integrated":False,"model_constructed":False,"scientific_updates":0,"scientific_execution_authorized":False,"source_sha256":C.digest(Path(__file__))}
    w.json("receipt.json",receipt);mh=w.seal()
    print(json.dumps({"status":receipt["status"],"terminal_peak_complete":receipt["terminal_peak_complete"],"exit_codes":[x["exit_code"] for x in rows],"receipt_sha256":C.digest(w.root/"receipt.json"),"manifest_sha256":mh}),flush=True)
if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--fixture-child":child(sys.argv[2])
    else:main()
