"""Pure shared terminal policy. No imports, model, solver or execution."""
def monitor_reason(now,last,start,peak,parent_peak,rss,output):
    if now-last>0.5:return "MONITOR_STALE"
    if now-start>=175:return "WORKER_DEADLINE"
    if max(peak,parent_peak)>rss:return "RSS_LIMIT"
    if output>65536:return "OUTPUT_LIMIT"
    return None

def terminal_status(reason,code,active,samples,peak,parent_peak,rss,elapsed,total,limit,manifest,errors):
    return "PENDING_DISTINCT" if (not errors and reason is None and code==0 and active==0
        and samples>0 and 0<peak<=rss and 0<parent_peak<=rss and elapsed<=180
        and total<=limit and manifest) else "HOLD"

