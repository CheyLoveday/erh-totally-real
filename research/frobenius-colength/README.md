# Proposed collaborative research: integral Frobenius obstructions and sharp ERH colength bounds

**Status:** proposed independent research programme, 2026-11-30. Not a collaboration agreement, upstream submission, or claim of a new ERH proof.

## Governing question

What is the actual elementary-divisor profile of the integral ramified source quotient in the generalized ERH construction? Which parts of the existing upper allowance are forced by arithmetic, which are artifacts of estimates, and which local profiles can be realized simultaneously by one global arithmetic datum?

The aim is structural understanding and sharpness, not to reprove ERH or infer a flaw from underdetermined residue data. The eventual goal is a same-source, two-sided theorem with an exact mathematical interface to the global covolume/index comparison.

## Scope and attribution

* AxiomMath ERH source: [c578e9b1](https://github.com/AxiomMath/erh-totally-real/tree/c578e9b1b80b7d649bde82eb8f0ff02d176ae301), published 2026-11-29; external literature assumptions are in external.lean.
* Chey Loveday, [Extra Type I torsion via integral Frobenius separation](https://github.com/CheyLoveday/RH-public/releases/tag/v0.1.0), published 2026-11-25; [ramified seed construction, 2026-11-24](https://github.com/leanprover-community/riemann-hypothesis/issues/77#issuecomment-7146180600), [selected Type I theorem, 2026-11-25](https://github.com/leanprover-community/riemann-hypothesis/issues/77#issuecomment-7167482262).
* Common mathematical lineage: Alpöge's original proof and the readable edition, as identified in NOTICE. Overlap and public chronology do not establish derivation or knowledge of another party's unpublished work.
* No private research code or unpublished private repository material is included. This is a proposed collaboration for discussion; contributors and provenance of any later imports must be recorded individually.
* No production Lean file, dependency, upstream branch, or theorem status is changed by this research branch.

## Research axes and prioritization

| ID | Question / target | Why it matters | First actionable result | Status |
|---|---|---|---|---|
| J0 | Source and provenance crosswalk | Prevents false joins of the original Type I quotient and the generalized quotient; preserves attribution | Freeze exact source data, coefficient rings, local operators, rank, first return, cutoff | SOURCE_TEXT_REVIEW |
| J1 | Exact ramification and quotient splitting | Removes ambiguity about which denominator a detector measures; also distinguishes wild from tame cases | Prove abstract equivariant splitting; check prime-to-tame-order guard in actual source; otherwise use the one-way quotient map | ABSTRACT_PROOF |
| J2 | Exact normalized colength and detector filtration | Replaces a single coarse exponent by an intrinsic profile, even over nondiscrete valuation rings | Smith normal form of the actual truncated matrix; rank of each valuation cut | ABSTRACT_PROOF |
| J3 | Generalized adjacent Frobenius lower certificate | First substantial integration of prior detector work with the generalized arithmetic source | Transport a primitive padded row family through the literal transposed edge operator on one actual marked cycle | OPEN |
| J4 | Two-sided first-return bound | Measures necessary versus allowed loss on a common arithmetic record | One-pair full-padding theorem and same-source inequality against the first-return estimate | OPEN |
| J5 | Multi-cycle and character-sector structure | Tests whether obstructions reinforce, overlap, or concentrate in particular sectors; may refine the product estimate | Joint row spaces for multiple marked factors; no assumed additivity of separate estimates | OPEN |
| J6 | Detector completeness | Determines whether adjacent contractions see all elementary-divisor directions | Identify actual residue-frame evaluation code and lift filtration; compare incidence ideal with the orbit ideal | OPEN |
| J7 | Global archimedean compatibility | Addresses underdetermined local fibres through one global source rather than unrelated local choices | Common integral presentation and maximal-minor norm inequality; map to actual common column family | ABSTRACT_PROOF / SOURCE_OPEN |
| J8 | Downstream sharpness and extensions | Determines whether an improvement affects the actual analytic estimate or only the auxiliary geometry | Trace sourceColengthCost -> sourceColengthBudget -> index -> same-column covolume inequality; revisit nonexceptional and boundary regimes | OPEN |

### Order of work

1. J0–J2 in parallel: exact contracts and reusable algebra. These are closure-oriented tasks independent of the generalized detector.
2. J3 then J4: one eligible cycle, one row family, one marked product. Do not start the full depth/width optimization before the source bridge is qualified.
3. J5 and J6: structural investigation after a first source theorem, with exact finite controls and adverse cases.
4. J7 can develop abstractly in parallel but must consume a proved common-source map before making any arithmetic claim.
5. J8 only after an improved upper estimate has been derived. A larger certified lower estimate measures sharpness; it does not by itself improve the existing upper bound.

## Core deliverables

* A source-pinned mathematical note, hierarchical proofs and exact open leaves (LAMPORT_PLUS.md).
* A source declaration crosswalk and skill/evidence contracts (SOURCE_CROSSWALK.md).
* A claim ledger with abstract, source, formal and independent assurance separately tracked (CLAIMS.csv).
* Bounded exact controls (controls.py, controls.json); ordinary proofs carry universal scope, not the finite checks.
* Future Lean research overlay outside the default build; all formal implementation and execution use the separately authorized isolated cloud verification workflow. No local Lean builds.

## Primary research theorem (conditional target)

Fix one actual marked source datum D, rational prime p, full mark Lambda, and coefficient valuation domain O. Set M = D.integralSourceForms, A = M intersect U for the ramified subspace U, Y = ordered product of marked scaled Hecke operators, j = D.collisionExponent p, S_A = Y^m A + p^j A. Let b_min be the least natural b with ColengthDvd A S_A (p^b).

The upper source supplies b_min / n_C <= (2*f*a/p + 1/m^2)/h, where n_C is the complex source dimension and h = D.firstReturnStep p. Seek a jointly primitive source row family with unequal depths d_i and unit evaluation matrix on integral ramified seeds, giving sum d_i <= b_min. First aim for one adjacent pair and its full padding space; then optimize multiple contractions and classify all directions.

Any normalized width formula needs a verified common integral coordinate isomorphism, rank/dimension equality, free tame action, and actual seed and detector alignment. This is not a theorem about the original archived Type I quotient by substitution alone.

## Collaboration and release gates

The proposal is open to mathematical review and contribution. Keep author-level provenance for independent ideas, imported proofs, source adapters and new joint results; agree authorship before any joint release. A paper-level argument, Lean build, semantic correspondence, transitive axiom audit and independent replay are distinct acceptance fields. No claim is promoted by a passing finite sweep alone.
