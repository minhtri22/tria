# TRIA × ICC — FBS-A001: Author causal adjudication V01
Ngày 2026-12-10. Parent TRIA CP93, ICC terminal CP41. Owner-approved scope only. Not distinct reviewer acceptance.

## Binding and execution
Design TRIA_ICC_CCC_FBS_A001_OWNER_APPROVED_DESIGN_AND_SOURCE_BINDING_V01_VI.md SHA256 a6cb7be56ac4b13da4f582bd44f2f035cf3706a8264ae3954d3a88b25d02d84e. Evaluator CCC_FBS_A001_FROZEN_EVALUATOR_V01.py SHA256 7865dac268af62d5c63e4fa9f0a6d8601903d4445a4a656de481d306108d9b76. Both CAS create MISSING with path lease, exact readback. ICC CP40 evaluator, CP41 frozen dispatch/terminal settlement. Native Core task_job_submit operation TRIA_ICC_CCC_FBS_A001_FROZEN_EVAL_V01; proxy rjob_427f46aef9e7ffa22c904dfc0b3cdf6f; node job job_0498f4bd68d92fba6667a424f960fa86; argv SHA256 77b0a2da00549693675273883f8c5a80c25b29bbe25330318f5d0cb9d8c5e43d. SUCCEEDED, exit 0, native terminal event 6456, stdout 224 bytes EOF, stderr empty EOF. Research Adapter OFF, no workaround. Global specialized science diagnostic does not deny ordinary Core; no earlier job-specific denial was replaced. Actual one dispatch only. 4 hybrids, 2048/2048 new logical forwards; 0 updates, 0 TRAIN, 0 diagonal recomputations, 0 CCC-A001 retry, no TEST/composition/new parameter. Evaluator elapsed 0.375 s (not total native job wall time). Exact historical Python 3.12.10, NumPy 2.4.4, extension and BLAS hashes verified, BLAS threads 1. Eight input binary members freshly rehashed, source pins validated, closure/outcome hashes matched before any forward. Original evidence preserved read-only.

## Evidence
ICC diagnostics/CCC_FBS_A001_V01; outcome SHA256 c2633afe2fc8cd5c7fa1c6088bf0a8393513e71b3c8a101d360934b1681ed05c; manifest SHA256 495e873f38be484790aa2c486734d89be0cedfbb8d04a0da0a170ca540481279 (12 members); terminal SHA256 9989d50e31dd78fefd2487f20000de7663a036511c7d78461f9afef2d6e996b3. Exact terminal/manifest/outcome/attempt readback, terminal hashes linked to stdout and native event. Author read both complete row ledgers in bounded chunks: 227_rows.json 184547ceac325dd4e058c9c6d24b045ca44e519e46f8e3c75f29091761455ab8; 349_rows.json 071158024bcb99936999913dbbf41bbcd9948eee136f6c2af9f875ad76b45010. 1024 rows total, aggregate K1 min/count and 32/4 witnesses recomputed from ledgers; matches outcome. New raw binary predictions internally written/readback and hashed by evaluator, not independently rehashed by Author via a separate byte reader. Distinct review pending.

## Scientific result (Author)
K1 min margin / qualifying at 0.05:
| Seed | F00 R-C- | F10 R+C- | F01 R-C+ | F11 R+C+ |
|---|---|---|---|---|
|227|+0.424124 /256|+0.400379 /256|-0.700169 /224|-0.718945 /224|
|349|+0.648290 /256|+0.613277 /256|-0.085090 /252|-0.112652 /252|
Both seeds CONDITIONAL_C_SUFFICIENCY at 0.04999,0.05,0.05001. Each F01 reproduces exact first-loss witness set (32 and 4, all ordered operands (1,0)); no new K1 failures outside witnesses; F10 restores all K1 including 36/36 witnesses. All four corners per seed route-correct 512/512, no route ties. R change alone not sufficient to cause K1 loss when C old; C change sufficient to cause loss with R old; restoring C old sufficient for joint K1 with R new. Not assertion R has zero effect. Per-witness signed-margin effects, arithmetic mean:
|Seed|delta_R|delta_C|delta_RC|total|
|---|---:|---:|---:|---:|
|227|-0.021591|-1.142489|+0.004223|-1.159857|
|349|-0.033883|-0.732231|+0.007444|-0.758670|
All 36 delta_C negative, all delta_R negative, interaction positive on all 36 (partially offsets loss, not cause of crossing on these witnesses). Max per-row factorial reconstruction residual 8.881784197001252e-16 both seeds. Conditional R effects after C change negative on witnesses too. No claims from subtracting panel minima as if row-identical.

K2 min margin / correct / qualifying:
|Seed|F00|F10|F01|F11|
|---|---|---|---|---|
|227|-3.420005 /200/200|-3.447574 /200/200|-3.145653 /196/194|-3.145653 /196/192|
|349|-5.701774 /176/176|-5.782266 /176/176|-4.685167 /182/180|-4.748010 /184/183|
No corner establishes joint K2. F10 restores K1 but differs from F11 on K2 (seed227 +4 correct, +8 qualifying, worse minimum margin; seed349 -8 correct, -7 qualifying, worse minimum margin). Thus local rollback is not a demonstration of accumulation or a learning remedy. Do not prescribe freezing C during training. No conclusion on individual M,b,V,d causal contributions, gradients, Adam history, persistence, generalization, composition, arbitrary seed or architecture.

## Adjudication and next
Local block-intervention claim supported scoped at Author level, refinement of CCC-A001-K03 and KM03/KM06. Broader causal learning mechanism remains UNRESOLVED. Do not modify canonical lineage; 33 historical accepted TRIA IDs preserved. No retry; FBS-A001 budget fully consumed. Distinct Reviewer acceptance for parent CCC-A001 and FBS evidence remains PENDING. Single next action: independent scientific acceptance on sealed existing CCC-A001 + FBS evidence, zero forwards/updates, preserve parent verdict and scopes; no new experiment or architecture authorized. Scientific Knowledge First — Capability Before Efficiency.
