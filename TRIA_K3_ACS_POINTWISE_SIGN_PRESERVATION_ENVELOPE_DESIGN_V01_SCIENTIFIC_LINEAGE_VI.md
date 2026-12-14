# TRIA — ACS pointwise sign preservation envelope V01

Operation: TRIA_K3_ACS_POINTWISE_SIGN_PRESERVATION_ENVELOPE_DESIGN. CP199 -> CP200. Design and exact algebraic adjudication complete scoped; proposed paired sufficient envelope FAIL_SCOPED, no new scientific execution admission. Inherit 87 IDs, append 2. No new LP constructed or solved, no model call, no candidate, no observer, no weight update. Same CP182 anchors, CP198 exact anchor-correct region roster, CP192 targets S227 fit171 [3,2,0,3,2], S349 fit182 [3,3,0,2,3], inherited physical caps, K1/K2 and architecture.

## 1. Scientific contract

For each anchor-correct activation polytope K (closure of positive margin), require m1(x)>=alpha*m0(x) for every x in K, 0<alpha<1. This guarantees strict positivity whenever m0>0, and m1>=0 at m0=0. It does not require correction of originally incorrect regions except the locked acquisition target. Choose alpha=1/2 prospectively for this analytic design audit; no tuning, optimization, candidate selection or observer. Interior slack (1-alpha)m0 depends on position; zero-margin slack is exactly zero for any alpha. Fixed fraction is sufficient, not necessary. Unchanged uniform positive-box and partial-interior obligations, original CP192 acquisition and K1/K2/point/CE rows. Only proposed replacement of boundary main rows; no obligations dropped.

## 2. Pointwise affine lower envelope, inherited shared hinges

For each K of fixed anchor activation, a_k(x) and h0_k(x)=relu(a_k(x)) are affine in x; signed c_k=s(V1k-V0k). Reuse CP197 T_k(x) (affine first-order preactivation increment), E_k=(sum|M[k,:2]|/2+1) U r_phys, Hcap_k=(4+sum|M[k,:2]|/2)U+U^2, v>=abs(D), r_phys>=max abs(D_R). Use shared t_K,k from original region hinge construction: for active c<0, t>=max(0,-a_min - (T(x0)-S-E)); inactive c<0, t>=max(0,a_max+T(x0)+S+E). These bounds remain sufficient for each point. For active c>=0, lower F_k(x)=c(T_k(x)-E_k); active c<0, F_k(x)=c(T_k(x)+E_k+t); inactive c>=0 zero, inactive c<0 c*t. Exact h0(x) rather than hbar; readout lower s*(D_V1-D_V0)*h0(x) - (v_V0+v_V1)*Hcap. Thus I_K(x,D)=sum F_k(x)+readout+s(D_d1-D_d0). For fixed D and shared hinges this is affine in x and lower-bounds actual margin change in the inherited real-arithmetic envelope. It retains dependence on x instead of replacing signed T(x) and anchor h0(x) by independent whole-region extrema. Reuse all shared hinge constraints; no need to force candidate activation unchanged. Under exact inherited support bounds it is at least as strong a lower bound as uniform I_K because T(x) remains inside its old spread and h0(x) inside its old radius. Require I_K(x,D)+(1-alpha)m0(x)>=0. Both terms affine on K for fixed D, so enforcing this at every vertex of the 4D lift suffices over K by convexity. At D=0 and minimal hinges, I=0 and RHS slack nonnegative, including exact zero at boundary. No tolerance permitting negative boundary margins.

For audit, normalized D/v/r coordinates and exact rational binary64 weights, effective routing P, exact dyadic U; prospective row uses exact rational coefficients, while the target row is the sealed binary64 CP192 row interpreted exactly. Inactive/active hinge mapping checked against old main row. This is not an implementation or rounding certification of prospective LP. Full numeric directed enclosure/rounding and postround model certificate would still be needed for actual execution, if justified.

## 3. Exact pair test

For each of 36 prior conflict regions, reconstruct all lifted vertices via box corners, rank-one edge/semantic-plane intersections, rank-two fibers of polygon vertices; compare exact counts with CP198 roster. Verify exact activation sign, m0>=0, existence of zero and positive vertices. Read all original pins. Add the fixed acquisition inequality and one prospective pointwise preservation row. Drop nonnegative hinge terms. Let summed coefficients on normalized D be a_j, on v be b_j>=0, on r be c>=0; set l_j=b_j-|a_j|. Given |D|<=v<=1 and |D_R|<=r<=1, a rigorous lower bound on summed LHS is L=sum_{j>=16}min(0,l_j)+min(0,c+sum_{j<16}min(0,l_j)). Compare L against summed RHS b_target+(1-alpha)m0(x). If gap L-RHS>0, those two obligations plus inherited epigraph/cap bounds are contradictory. This test is sufficient for contradiction, not necessary; absence of a positive gap is not a feasibility witness. No solver, no construction of full new LP, no additional model samples. Every tested old pair still satisfies its original contradiction before replacement.

| Measure | S227 | S349 |
|---|---:|---:|
| CP199 conflict regions audited | 12 | 24 |
| Lift vertices in those regions | 242 | 388 |
| Vertices with direct contradiction | 164 | 307 |
| Zero anchor-margin vertices | 102 | 216 |
| Zero anchor-margin vertices with contradiction | 102 | 216 |
| Positive anchor-margin vertices with contradiction | 62 | 91 |
| Regions with remaining direct conflict | 12 | 24 |
| Regions cleared by this check | 0 | 0 |
| Zero-boundary gap min | .08165592426262383 | .29211005337247775 |
| Zero-boundary gap max | .09488326690061874 | .3107010175941889 |

In total, 471/630 vertices still have positive exact contradiction gaps; 318/318 zero-margin vertices. These are summed per region, not globally unique points. 159 vertices do not yield a contradiction under this check. For all 36 regions a zero-boundary contradiction remains, independent of alpha because slack is exactly zero there and main-row coefficient is independent of alpha. Cannot clear this paired envelope by reducing alpha alone. The same-role O witnesses from CP199 are included: rows 39606 and 45111, both still contradictory. No proof of genuine functional incompatibility: the inherited sufficient acquisition envelope and inherited remainder/cross/hinge conservatism may be responsible. Do not call the 471 vertices actual sign losses.

## 4. Resource sizing and decision

Replacing 253/294 boundary main rows with all their lifted-vertex rows requires 4219/4802 rows, using inherited shared hinge auxiliaries. Structural main-row upper bound (267 + existing region hinge count) per vertex. Keeping every other row, nnz upper estimates 2,547,472 / 2,794,970, above 2.5M cap. These are upper estimates, not measured matrices or a proof that actual nnz exceeds cap. No construction to refine these counts because all known conflicts persist. No budget expansion.

Design audit event 6988 exit0 in 6.5s. Runner SHA-256 5f3265f441b2f0e2085d02fa41c912ad2b28f1eebf483818fb5f70f28253ba25, exact full terminal SHA-256 48ec52d3d46490d89c0f5f1790c2ae15bd456ee27f373a2f7f4e338655d248ac, 687918 bytes, Git blob 2abd1a9c1f3bbea99c185b4019b17742c529ad9a. Exact terminal contains positive-gap witnesses as rational coordinates and gaps. Self-QA scoped to pins, activation/geometry count parity, old contradiction, exact bound and zero eligibility. 36/36 adjudicated. No scientific rerun. The full CP198 matrices/rosters remain pinned locally (external raw replica pending), not confused with CP200 terminal publication.

## 5. Scientific knowledge (append-only)

ACS-K05 — FAIL_SCOPED: Replacing each conflicting ACS V01 uniform boundary increment by an affine position-dependent sufficient increment with shared inherited hinges, exact anchor hidden readout and retention fraction alpha=1/2 still produces direct contradictions with the unchanged CP192 acquisition row in all 12/24 CP199 conflict regions. Exact binary-rational geometry and algebra check 242/388 lifted vertices, of which 164/307 have positive contradiction gaps under inherited displacement epigraphs and caps. This rejects this particular envelope pairing, not pointwise sign preservation generally.
ACS-K06 — FAIL_SCOPED: Every one of the 102/216 exact zero-anchor-margin vertices of the 36 CP199 conflict regions still yields a strictly positive direct contradiction gap (ranges 0.08165592426262383–0.09488326690061874 and 0.29211005337247775–0.3107010175941889) with the fixed CP192 target row. At these vertices the pointwise margin slack (1-alpha)m0 is exactly zero for any retention fraction, so changing alpha alone cannot remove the contradictions of this envelope. The actual nonlinear target/boundary sign compatibility remains UNRESOLVED.

87+2=89 IDs. Preserve all prior IDs. Both CP199 sealed LP contradictions remain valid historically; new audit rejects a prospective variant without another LP. True nonlinear sign-preserving acquisition UNRESOLVED.

## 6. Next sole research question

TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION — for fixed same-role, opposite-label witnesses, adjudicate whether the acquisition target F domain and the protected zero-margin O boundary necessarily collide in candidate's shared two-coordinate routing representation under the existing routing caps. Use the exact source polytopes and analytic necessary conditions, not sufficient incremental envelopes or another LP. If projected overlap is unavoidable, actual sign/target-clearance requirements are incompatible in that scope; if separation is possible or unresolved, do not assert feasibility and identify the remaining envelope conservatism. No architecture change, no target change, no solver, no model update. Do not infer a different-role collision without accounting for ordered routing features. This is the next question, not an established result.
