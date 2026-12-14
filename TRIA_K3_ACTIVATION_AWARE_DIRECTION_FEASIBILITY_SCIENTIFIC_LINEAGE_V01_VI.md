# TRIA — Activation-aware direction feasibility V01

Parent CP169, 55 tri thức. Thiết kế b1b9cf8dd81bdaee4b62fd691b10f04a2de2b3e85308558bc3664d8f05de34bf. Kế thừa kernel B306, FCP exact caps/directed rounding, DFE exact anchors, fit/reference, objective/Jacobian, LP cũ đã niêm phong. Chỉ thay ràng buộc bảo toàn theo cận dưới sign-selective ReLU remainder, routing curvature và cross terms; sparse LP, biến phụ không phải tham số model. Mỗi seed một full-step candidate, không scale search. Fresh observers khác byte với K3/FPT/DFE panels, cùng semantic cells; toàn bộ candidate seal trước mọi forward. 192 fit + 768 reference + 768 K3 observer + 768 retention observer per state. Ba trạng thái mỗi seed, 24 batches, 14.976 forward rows. Không commit, không CP154 TEST, không đổi kiến trúc.

## Kết quả PASS_SCOPED
|Seed|State|Fit CE|K3 observer CE|K3 observer correct/768|Reference robust/768|Retention observer robust/768|
|---|---|---:|---:|---:|---:|---:|
|227|base|0.5307987049246633|0.5876822272963179|627|768|768|
|227|oldLP|0.46639854965392197|0.5228626896688463|630|760|760|
|227|aware|0.46642611739996537|0.522716505831414|630|768|768|
|349|base|0.9964224933234939|1.0508137408325258|634|768|768|
|349|oldLP|0.7690392395092359|0.8037285247308764|649|768|768|
|349|aware|0.7709823865775145|0.8059999909515748|649|768|768|

Fit gain ratio aware/oldLP S227 0.9995719304413553, S349 0.9914543088126188; both >0.5 pragmatic floor. Observer CE gains 0.06496572146490387 and 0.24481374988095095. K3 final per q [168,156,144,162] and [170,156,167,156] out of 192 each. Still below K3 acquisition threshold. Both LP solver statuses optimal (numerical, not exact certificate); primal residual 1.117989615814774e-9 and 1.2212834719221854e-9, accepted by fixed 1e-8 tolerance. Same exact L1/Linf caps. Risk pairs 1302 and 994. Rounded min bounds 0.04999100010000063 and 0.04999100009997219. Actual reference min signed margins 0.07175597795631034 and 0.12928957890107545, fresh retention min 0.07175699346870568 and 0.12928623477112444. All 1536 reference margin bounds and 3072 signed route bounds checked: zero breaches beyond fixed 1e-8 tolerance. Minimum observed actual-minus-bound slack per seed 0.014536365449170474 and 0.01783414504380243 for margin, 0.00003250734244231168 and 0.00003133196535959337 for route. Reference flip rows 214/768 and 193/768; not a frozen activation mask. Observer flip rows same counts. No claim all eight historical row IDs newly diagnosed; full panel robust 768/768 is sufficient.

## Tri thức bổ sung
- AAF-K01 — PASS_SCOPED: sign-selective activation-aware LP produces nonzero finite direction within inherited caps improving fit and fresh observer K3 CE and preserving full reference and fresh near-binary K1/K2 observer margins for both anchors; retains 99.957% and 99.145% of old LP fit CE improvement. One local step only, no conclusion of complete K3 acquisition, autonomous learning or long-horizon retention.
- AAF-K02 — PASS_SCOPED: real-arithmetic lower-bound design is consistent with all observed reference margins/routes within fixed numerical tolerance for both selected candidates while allowing activation flips. Not a universal or formal FP64 certificate; no claim about all possible directions or unseen semantic tasks.

55 + 2 = 57 IDs.

## Evidence and self-QA
Source TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01.py SHA256 dadd35c682205aa00d33e9a6420913c18b74c920ab83c83307488567a8ae9941.
Terminal diagnostics/TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01/terminal.json SHA256 69194e7917e003aed2576a6ef8146b11b471d2bb7bea19e8ebeaf3922cbb64fc.
Ordinary Native Core task_job_submit proxy rjob_8867f7b919c0bc15b4b966c832d66111, event 6722, exit 0. Runner 0.781s, 44 member artifacts 2354863 bytes excluding terminal. Parent 54/54 hash pins, all output readback, old fit CE parity, scalar/vector scoring, original weight pins before/after, exact cap checks. Postrun 9/9 selected member hashes, 19/19 candidate release member bindings match terminal; release counts LP2, forward0. Not a new independent full re-score of raw arrays after run. No retries. Envelope uses conservative real arithmetic and numerical tolerance, two anchors, one candidate each, same semantic tasks; 50% plasticity floor was proposed design criterion. 
## Next scientific question (not executed)
TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER: Can the demonstrated finite preserving update be repeated on each newly created state, relinearizing from current weights while preserving original K1/K2 and actually acquiring K3? Reuse AAF, fixed fit/reference and fresh observer, compare against already measured one-step and FPT histories only within their scopes. Predefine small bounded trajectory (e.g. 8 steps each), stop on invalid bound/actual retention or no progress, do not use observer for selection, preserve both originals. No architecture change. Design budget and criteria before running; no default extra review.
