# Source crosswalk and adaptive execution

## Pins

ERH fork base c578e9b1b80b7d649bde82eb8f0ff02d176ae301; Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842, DedekindZetaZeroFree 15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4. Public donor RH paper and original Lean overlay: https://github.com/CheyLoveday/RH-public/releases/tag/v0.1.0 ; check donor's own pinned environment; not binary compatible by assumption. ODskills 6b9dbaa762a27e889798e5a7deefa27144c95f3d.

## Verified source-text suppliers (not new build evidence)

| Supplier | Exact receiving obligation | Gap / qualification |
|---|---|---|
| lean/New/UpperBound/Divisibility/MarkOperator.lean:1033 integralSourceForms_inf_ramifiedSourceForms_eq_map_ramifyingOp | J1, J3: A=Delta M | Local lemmas hιC_mem_levelX_iff, act_free, hρ_int and hρ_central are scoped inside proof; extract reusable package; prime-to-order not automatic |
| same:1384 IsMarked.commute_scaledHeckeOperator_ramifyingOp | J1, J3: normalized operator commutation | For projection require individual T_w commutation or prove equivalent; inspect proof not just full Delta identity |
| same:1486 IsMarked.isOntoUpToColength_ramified_firstReturn | J4 upper | A, actual ordered product^D.m, D.collisionExponent p and ambient complex dimension n_C |
| lean/New/UpperBound/Divisibility/HeckeEdges.lean:841 isOntoUpToColength_scaledHeckeOperator_of_cycle | J3 local model | actual on/off-cycle weights, determinant twists, integral representatives, edge conjugacy and transpose |
| same:989 isOntoUpToColength_prod_scaledHeckeOperator_of_cycles | J4/J5 full product | upper costs add; lower directions may overlap |
| lean/New/UpperBound/ElementaryDivisors/FrobeniusFactors.lean and TwistingData.lean | J3/J6 alternating polynomial source | P=p^frobExp, parity, wrap, principal ideal vs residue |
| lean/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean:1366 elementary_divisors; :1420 elementary_divisors_length | J2 upper-to-profile | length endpoint requires DVR; use determinant on actual valuation ring |
| lean/New/Reduction/Lattices/Colength.lean:39 ColengthDvd; :140 IsOntoUpToColength; :203 ColengthDvd.of_det_dvd; :497 ColengthDvd.of_relLength_le | J2/J3 | determinant supplier general valuation domain, converse length DVR only |
| lean/Lib/General/Algebra/SharpMinors.lean:39 maximalMinors; :235 isLeast_length_quotient_rowLattice | J2/J7 | inspect DVR hypotheses, row vs column transpose; reuse the construction, generalize valuation endpoint only if needed |
| lean/Lib/General/Algebra/FittingIdealsAndLengths.lean:474 fittingIdeal; :483 fittingIdeal.sup_smul_top_le | J2/J7 | common finite presentation, determinant ideal; no automatic global compatibility |
| lean/New/UpperBound/Size/ShortColumns.lean: collisionExponent | J3/J4 | j=ceil(2*m*f*a/p); cap every detector depth |
| lean/New/UpperBound/Divisibility/LocalDivisibility.lean:417 IsMarked.isOntoUpToColength_ramified_prod_scaledHeckeOperator_pow; :501 exists_colengthDvd_gaugeLe_of_exceptional; :548 exists_colengthDvd_gaugeLe_compositeLift | J8 actual downstream consumer | retain all prime regimes and gauge transfer |
| lean/New/UpperBound/Size/Estimates.lean:570 sourceColengthCost; :593 sourceColengthBudget; :659 sum_sourceColengthCost_mul_log_le | J8 quantitative budget | improve an upper bound only after coverage, normalization and same-source proof |
| lean/New/Reduction/MainInequality.lean:93 star_inequality_of_map; :198 star_inequality_of_columnFamily | J7/J8 common columns | same c_loc, tensors, height, clearing submodules, spans and columns; no sum of unrelated local indices |

Source is readable but no live elaboration or transitive axiom inspection has occurred. The three literature axioms in external.lean are explicit global endpoint assumptions; any new algebra theorem should target standard axioms only, with source dependency audit separate. No claim of independent verification of the full ERH proof.

## ODskills run record

Selected and read from https://github.com/CheyLoveday/odskills-public/tree/6b9dbaa762a27e889798e5a7deefa27144c95f3d/skills/mathematics :

| Skill | Applied output |
|---|---|
| discover-cross-project-connections | source/receiver table; identified ramification and first-return interfaces |
| derive-structural-invariants | J1 exact quotient, J2 valuation-cut profile, J5 sectors and tensor overlap |
| lamport-plus (full research) | frozen claims, hierarchical ordinary proofs, source gaps, adverse controls; read research-and-evidence and proof-and-learning references |
| attack-mathematical-claim | checked nonunit tame-order and repeated-depth countermodels; exact bounded controls |
| reframe-mathematical-bottleneck | map-first closure from source cost to actual index/covolume inequality; distinguished sharpness lower bound from downstream upper-bound improvement |
| discover-mathlib | provisional project supplier scan for Smith/Colength/Fitting APIs; pinned Mathlib declaration checks and consumer probes NOT_RUN |
| audit-lean-correspondence | source-text comparison; no new elaborated statements or executed checker results |

Next adaptive triggers:
- If row or quotient interface is unresolved, use discover-mathlib (including pinned Mathlib search and minimal isolated consumer probe) before write-lean-proofs.
- If actual source identity fails, use audit-mathematical-claim or attack-mathematical-claim; then reframe only the missing bridge.
- If finite source pattern is needed, use design-computational-strategy and audit-computational-evidence, with exact controls and coverage.
- On a source-qualified formal candidate use write-lean-proofs, then independent audit-lean-correspondence. No local Lean builds; prepare an odProof isolated cloud handoff with exact target, pin, imports, build and axiom checks. No cloud run is authorized by this document.
- Do not use proof performance profiling before the actual source claim is proved and compiled.

## First implementation ticket

J3 one-cycle, one-pair full-padding lower theorem:
1. Export source coordinate package (free class action, integral representative choice, regular group action, actual edge conjugacy).
2. Construct and verify the Frobenius pairing row over the principal ideal (p).
3. Obtain all padding rows from a shared monic leading term and a jointly primitive evaluation matrix.
4. Transport rows once through edge/Hecke operator, select actual integral ramified seeds, cap depth by j.
5. Apply determinant lower bound to same A and S_A as first-return upper theorem.
6. Establish normalized rank/width only after proof of the coordinate counts.

Stop at the first missing source bridge; do not promote the abstract algebra or finite test to an ERH result.
