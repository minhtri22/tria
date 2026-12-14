# A1-05 — CPU cost ledger candidate
Task tsk_bf304825fea617d4e5ab1d53; no scientific jobs or measured cost. Historical E02 and independent accounting/containment E03 HOLD. Owner amended delivery to allow administrative source publication only; not an exemption from accounting. Do not assign UNKNOWN=0.
| Budget | CPU-s |
|---|---:|
| Stage0 contract/data |10800|
| Calibration |14400|
| Reserve |3600|
| Stage0 total |28800|
| Program |806400|
| Proposed A1 allowance (not spend or final allocation) |3600|
| Shared A2/A3 startup/counter |900|
A1 provisional subcaps 300/600/1000/700/600/400; no minimum spend/carryover. Administrative worktree provisioning, task reads/writes/leases/checkpoints, failed operations, Git fetch/checkout and future packaging/cleanup are chargeable where attributable; actual and upper bound UNKNOWN. No new allocation, no borrowing, no reset. Scientific job count zero does not imply machine CPU zero. Preserve C_prior_upper+3600+3600<=10800 under full allowance, per package actual+remaining upper+inflight+cleanup<=subcap; unknown => HOLD before resource-controlled execution.
Ledger rows must include cost_id, parent/component, task/operation receipt, stage/workload/stratum, event type, measured/exclusive CPU-us, reference/tree CPU, time interval, units, error bound, in-flight/cancel/cleanup reserve, actual vs projected, evidence/hash, status. Reconcile exclusive sum to inclusive tree within qualified tolerance, no duplicate costs; record failed or partial actuals and reserve, no result-dependent retry. cpu_accounting.py supplies pure arithmetic only, not a measured counter.
Projection: each critical stratum 3 independent blocks of 2 warmups+5 measured events; fixed overhead u=1. c_b=sum exclusive CPU/sum positive units; missing/invalid/nonpositive, max/min>1.20 or error unbound HOLD. B=1.25max c; MCEE=[max(0,min c-e),max c+e]. Production sum N_j*B_j plus nonoverlapping overheads; calibration-only work charged separately. Match compute only with complete integer schedule enumeration, same token ceilings and interval ratio <=1.05; actual matched ratio later independently checked. No estimated speed treated as measured. K, N, c, e, MCEE and match schedule UNKNOWN.
T06 logical conservative query counts 15,482,880 DEV and 2,949,120 TEST; DEV 97200 CPU-s evaluation, TEST72000 before auxiliary cost, not evidence of feasible throughput. Preserve all control/reuse key obligations and resource ledger. No A2/A3, DEV/TEST or execution authorized.


## RP01 shared-cap integration
| Exclusive account | Actual or bound CPU-us | Evidence |
|---|---|---|
| SC-A2-ACTUAL | UNKNOWN | inclusive A2 actual incl failures/cleanup; reconcile exclusive cost IDs |
| SC-A3-REMAINING | UNKNOWN | remaining startup/counter upper bound, excluding cleanup below |
| SC-CLEANUP-UNALLOCATED | UNKNOWN | only cleanup not already counted in preceding rows |
| SC-TOTAL | UNKNOWN | disjoint sum <=900000000 |
| SC-HEADROOM | UNKNOWN | 900000000 minus disjoint sum |
Before future dispatch: require valid provenance, exclusive event IDs and bounded cleanup, then shared_startup_counter_projection from cpu_accounting.py. Known A2 actual >900000000 => FAIL_ACTUAL_OVERRUN independent of unknown remaining. Otherwise any unknown => HOLD. Arithmetic example 600+250+50=900 CPU-s, headroom0, NOT actual data. No renewed 900 cap for A3. E02/E03 remain HOLD; no budget change. No execution.
