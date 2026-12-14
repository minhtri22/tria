# TRIA — Activation-aware multi-step transfer V01

Parent CP170, kế thừa 57 tri thức. Hai exact anchor và bước 1 đã niêm phong từ AAF V01, không giải lại. Horizon tối đa 8 bước tổng cộng/seed (7 LP mới/seed), giữ nguyên exact L1/Linf cap CP170 tại từng bước; tái tuyến tính hóa Jacobian FCP, objective CE K3 và cùng cận dưới activation-aware tại trạng thái mới. Mỗi bước một ứng viên full-step; chấp nhận nếu dịch chuyển khác zero, reference 768/768, không vi phạm envelope quá 1e-8, giảm fit CE >1e-6. Dừng riêng mỗi seed khi không đạt. Toàn bộ hai quỹ đạo niêm phong trước observer forward. Observer mới khác byte với K3/FPT/DFE/AAF, cùng semantic cells. Không chọn bằng observer, không chạy lại TEST CP154, không sửa model gốc. Không có matched fresh competitor trajectory; FPT chỉ là lịch sử khác phạm vi. Horizon và fixed caps là thiết kế hữu hạn, không phải tối ưu phổ quát.

## Kết quả
Aggregate runner verdict PARTIAL_OR_UNRESOLVED. Phân xử thành phần: lặp lại bảo toàn với giảm CE trên toàn bộ prefix được chấp nhận PASS_SCOPED; đủ 8 bước cả hai seed FAIL_SCOPED; thu nhận K3 đồng thời bảo toàn tại endpoint FAIL_SCOPED trong horizon/contract này. Không suy ra mọi hướng khác bất khả thi.

|Seed|Step|Fit CE|K3 observer CE|K3 đúng/768|Reference robust/768|Observer robust/768|
|---|---:|---:|---:|---:|---:|---:|
|227|0|0.5307987049246633|0.5861016888171368|626|768|768|
|227|1|0.46642611739996537|0.5205101658286456|626|768|768|
|227|2|0.4140511374140803|0.46575137639827907|630|768|768|
|227|3|0.37069837012025436|0.41976846446850535|644|768|768|
|227|4|0.33658662259447863|0.3812630477590539|646|768|768|
|227|5|0.31250017196816615|0.3534696646231359|643|768|768|
|227|6|0.2982244498600301|0.3338958963267258|646|768|768|
|227|7|0.2925719794261372|0.3273765987320139|647|768|768|
|349|0|0.9964224933234939|1.0635918816700058|629|768|768|
|349|1|0.7709823865775145|0.817749355733867|643|768|768|
|349|2|0.614238673164805|0.6540309255687805|637|768|768|
|349|3|0.5094696735925427|0.5485976605257478|655|768|768|
|349|4|0.46401338994222935|0.5010010998419724|665|768|768|

K3 endpoint per-q S227 [175,162,144,166]; S349 [173,158,167,167], denominator 192. Cả hai không đạt >=95% tổng, >=90% mỗi q và >=5 điểm phần trăm tăng từ baseline; điểm K3 không tăng đơn điệu nhưng CE observer giảm ở mọi trạng thái được chấp nhận. 13/13 trạng thái gồm 2 baseline, 2 inherited step1 và 9 bước mới bảo toàn reference/observer. 11 LP mới, 9 commits bản sao, 2 reject FIT_STAGNATION. S227 dừng tại candidate W8: predicted CE gain 0.009233942971425116, actual fit gain -0.0039960846277474205. S349 dừng tại candidate W5: predicted 0.13607908682058553, actual -0.14972850814572686. Hai rejected candidate đều đạt reference 768/768 và envelope không vi phạm, không commit, không observer forward. 8448 logit bounds và 16896 route bounds trên 11 candidate mới, zero breaches. Tất cả LP optimal numerical trong dung sai; không tuyên bố certificate exact. Giữ nguyên hai B306 gốc. Không tự động thử tỷ lệ nhỏ hơn hoặc tiếp tục khi dừng.

## Tri thức bổ sung (append-only)
- AAM-K01 — PASS_SCOPED: activation-aware direction có thể lặp lại trên trạng thái do nó tạo ra; 7 và 4 bước tổng (bao gồm AAF step1), 13/13 trạng thái giữ K1/K2 trên reference và observer, observer CE giảm 0.25872509008512284 và 0.5625907818280335. Không suy ra autonomous learning, bảo toàn trên mọi input hay cả đường liên tục giữa trạng thái.
- AAM-K02 — FAIL_SCOPED: joint K3 acquisition không đạt và horizon 8 không hoàn tất với fixed-cap full-step method; cả hai dừng vì predicted gain dương nhưng actual fit CE tăng dù reference envelope còn bảo toàn. Đây là giới hạn objective prediction của ứng viên được thử, chưa định vị nguyên nhân phi tuyến hoặc chứng minh bất khả thi toàn cục.
57 + 2 = 59 ID.

## Evidence and self-QA
Source TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01.py SHA256 955359b6e3c3e4d6b6f9bf79656d383554821c470afff0ce57fe220432b4f382.
Terminal diagnostics/TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01/terminal.json SHA256 3728fadfa022ab81300e3e0e33638024276b1472cec365225aa47b4a1a7a9b53.
Ordinary Native Core task_job_submit proxy rjob_fe8a272df8ac1522fa79435f29a1f4ef, event 6726 exit 0. Runner 3.938s. 52 batches, 32448 forward rows, 113 member artifacts 9498475 bytes excluding terminal. Runner pins 44/44 parent members, original weights before/after, exact caps, inherited fit/reference parity, scalar/vector scorer agreement, raw artifact readback. Post-run 9/9 selected hashes and 86/86 trajectory release member bindings match terminal; release LP11/batches26/rows12480/9 commits, before observer forward. Final accepted state SHA S227 23e3199e0550fc13663fa66e30f573284025eaa9da534906a12c8882e34de6d6; S349 0a16e2cdd233f9d22c5da68ea049682f93148a459cd880c4e58412a3f295f830. No independent full re-score after run. Source publication initial lease-token input error corrected before scientific execution; zero scientific retries. Infra error excluded from knowledge IDs.

## Next scientific question (not executed)
TRIA_K3_OBJECTIVE_NONLINEAR_RESIDUAL_LOCALIZATION: offline source-grounded decomposition of predicted versus actual CE change for rejected S227 W8/S349 W5, contrasted with preceding accepted steps. Use sealed fit inputs, predictions, states, sparse LP objective and existing source; reconstruct local signed-logit derivatives and algebraic terms without new model forward, LP, candidates, updates, or scale trials. Distinguish margin-map nonlinear residual (including ReLU switch and cross terms) from CE curvature, operator-specific contributions and fit-vs-observer scope. Do not assume same cause as CP168 until decomposition verifies it. No architecture changes.
