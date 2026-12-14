# TRIA — A1-01 Dependency Lock Proposal V01
Technical base: d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912; task tsk_bf304825fea617d4e5ab1d53. Status: STATIC PROPOSAL / TARGET RUNTIME LOCK HOLD.
No installations, imports, package discovery command, compile, build or model execution performed.

## Reuse policy
Use an already installed, Owner-approved CPU tensor library providing FP32 affine layers, embedding, LayerNorm, GELU, sigmoid, tanh, softmax, autograd and AdamW; avoid implementing tensor or optimizer kernels. PyTorch-style APIs are a candidate interface, not a verified installed library or a new dependency selection. Require exact distribution name/version, wheel or installation provenance/hash, Python executable/version, OS build, CPU/BLAS and thread runtime, CPU-only behavior and effective affinity before runtime lock. Reuse native deterministic operations when contract parity is evidenced. If the existing runtime cannot supply the locked semantics, HOLD; no install or substitute without Owner decision.
Pure definitions and ledger arithmetic may use built-in Python types and standard-library declarations only, as static text; target interpreter compatibility still requires later review and must not be represented as executed evidence. No dependencies imported during authoring.
Existing Remote-MCP Node/Gateway deployed release 07b852b9b7609665eba1facd2a4171aa83f061e7 supplies administrative custody mechanisms, not proof of TRIA's scientific interpreter, CPU accounting or containment. Do not reuse its venv as TRIA scientific runtime by assumption. No external project copying.

## Exact deferred pins
| Item | State |
|---|---|
| Python executable / version / hash | UNKNOWN |
| Tensor distribution / version / artifact hash | UNKNOWN |
| CPU backend / BLAS / thread runtime | UNKNOWN |
| CPU affinity / four physical cores / power / topology | UNKNOWN |
| OS CPU tree counters and bound | UNKNOWN |
| Vocabulary / codec / exact token ID map | Not materialized |
| Simulator and independent oracle/scorer contract | Partial PRECODE spec; concrete definitions pending |
| Runtime qualification and resource evidence | HOLD |

No execution authorized. This is an explicit dependency proposal and missing-pin ledger, not a fabricated lock. Source must retain unresolved pins, no runtime parity claims. A1-02 pure declarative record/fixture definitions may be drafted without an external dependency, but graph/runtime-dependent implementation requires exact approved pins and static review. EXECUTION_AUTHORIZED = FALSE.


## RP02 numerical contract candidate
All graph paths share CPU FP32, affine/embedding Xavier uniform, affine bias 0, affine LayerNorm gain1/bias0/eps1e-5, exact GELU (no approximation), scaled dot-product attention sqrt(28), slot scores sqrt(112), first-index argmax on finite logits/scores, no dropout, row-major image patches with CHW flatten, proposed 5% warmup rounded upward with minimum 1 and cosine to 0.1. Matrix AdamW decay0.01, other0, betas0.9/0.95, eps1e-8, norm clip1. These conventions settle ambiguous design choices for review, not measured backend semantics. Candidate 512-token mapping control0..15, field16..31, reserved32..255, byte256..511; EOS2, PAD0. All 512 output rows retained. Invalid/reserved native output must be recorded as native failure, not repaired. Byte-level serialization may exceed 256 positions or 16-answer limit; reject rather than truncate; exact per-family renderer and compact-answer representability remain HOLD and must be resolved before workload qualification. No new installed dependency or runtime pin asserted. No compile/import/run. 


## R03.c — Author numerical settlement V03 (for focused review)
Freeze reference conventions at source-contract level, not actual installed backend: FP32 CPU, Xavier uniform affine AND embedding, all biases zero, LN affine gain1/bias0/eps1e-5, GELU exact (torch default approximate="none" to be verified in pinned backend), no dropout, attention scale sqrt28, modular scale sqrt112, finite first-index argmax. RGB uint8 HWC row-major normalized /255, patch order row-major and CHW within each 8x8. AdamW beta .9/.95 eps1e-8, matrix decay .01, other 0, answer-token mean CE, global norm clip1; warmup ceil(5%*steps) minimum1, cosine reaches .1 for schedules with post-warmup steps. Ridge TRAIN standardization uses population std; zero variance scale1; penalty .01 on standardized feature coefficients, intercept unpenalized, FP32 CPU, fixed label ordering. No fitting/calibration performed. Actual backend/Python/BLAS/threads/affinity/determinism/finite policy remain UNKNOWN.
V03 codec supersedes V02 provisional reserved range: controls0..15, fields16..31, signed integer IDs32..223 representing -96..95, status224..231, reserved232..255, UTF-8 bytes256..511. PAD0/BOS1/EOS2/ANSWER10; kinds text0/image1/observation2/control3. Integer answer uses single token if representable else canonical decimal bytes, EOS mandatory; answer max16 incl EOS, T01 decision label must be one token before EOS. Native parser does not repair. Compact offline action grammar LOOKUP228/EOS, RESERVE229/delta integer/version integer/EOS, CONFIRM230/version integer/EOS; representable microcase domain only. No hidden label in renderer, no truncation at cap. Final full task vocabulary/authority visibility and action domain need review; no corpus-wide representability claim.
Checkpoint binding V1 hashes finite named CPU FP32 parameter/buffer bytes, exact name/shape framing, little endian, architecture identity. It is a canonical tensor digest distinct from serialized artifact SHA-256; both must be pinned in future custody. Version/identity checks and weight-epoch invalidation enforce non-adversarial normal updates; concurrent mutation, .data writes, inference-mode tensors without version tracking forbidden. Exact digest verification occurs at admitted boundary; every disposable optimizer step invalidates the binding, any rebind cost belongs to explicit startup/checkpoint/accounting scope. Not a trained model or execution proof. Reviewer must accept numerical choices and actual runtime pin later. EXECUTION_AUTHORIZED=FALSE.
