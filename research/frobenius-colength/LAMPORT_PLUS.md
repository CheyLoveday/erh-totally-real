# Lamport-Plus research record

## Frozen common source and notation

At ERH c578e9b1, select one datum D, exceptional prime p, nonempty marked set Lambda, and m>0. O is the actual embValRing at p (a valuation ring; do not assume discrete). M is D.integralSourceForms, A is M intersect D.ramifiedSourceForms (restricted scalars), and j = ceil(2*m*f*a/p) is D.collisionExponent p. Y is the literal ordered product of hLambda.scaledHeckeOperator over Lambda. Require preservation of M and A. Set S_M=Y^m M+p^j M, S_A=Y^m A+p^j A, S'=A intersect S_M. Their ramified theorem bounds ColengthDvd(A,S_A,p^b), not ColengthDvd(M,S_M,p^b). Original #77 used a different word quotient and scalar cutoff T.

### J1-LP: split ramified quotient (abstract theorem)

ASSUME a commutative ring O, O-module M, commuting automorphisms T_w with T_w^q=1, q>=1, q a unit in O. Write N_w=sum_{i=0}^{q-1} T_w^i and A=intersection ker N_w. Assume an endomorphism Y commutes with every T_w. TAKE any scalar t in O and m>=0. PROVE
A intersect (Y^m M+t M) = Y^m A+t A.

<1>1. Define E_w=q^{-1} N_w. Since N_w^2=q N_w (count pairs of residues), E_w^2=E_w; ker E_w=ker N_w.
<1>2. Define P=product_w (1-E_w). Pairwise commutation gives P^2=P. For each w, E_w P=0. Conversely P fixes every a in A. Thus im P=A.
<1>3. Y commutes with P, and P is O-linear. Consequently P(Y^m x+t z)=Y^m P(x)+t P(z).
<1>4. If a belongs to the left side, choose x,z in M with a=Y^m x+t z. Apply P; P(a)=a and P(x),P(z) are in A. This proves inclusion into the right. Reverse inclusion follows from stability and A<=M.
<1>5. QED. In fact P induces a direct-summand inclusion A/S_A -> M/S_M.

Without q invertible, S_A<=S' always; the resulting quotient surjection A/S_A -> A/S' still suffices for transferring lower certificates. Do not assert equality in this case.

ADVERSE: O=Z_2, M=O[C_2] with swap T, q=2, Y=1-T, A=O(1,-1), t=2. Then S_A=2A and S'=A. Thus freeness and commutation alone do not prove equality.

SOURCE OPEN: export the local free-action and integral-representative construction inside MarkOperator; qualify q=D.N-1, all norm kernels, action and commutation, and check if q is a unit at the selected prime. If not, use only the unconditional surjection. A=Delta M is available in source text but is not itself an equivariant splitting.

### J2-LP: exact valuation profile without a DVR (abstract theorem)

ASSUME O a rank-one valuation domain with real-valued additive valuation v on its fraction field, v(p)=1 for a nonzero nonunit p; A finite free rank n, B an O-endomorphism, j>=0. Define S=B(A)+p^j A. PROVE:
1. S has a diagonal description in a basis of A, with principal generators s_i and slopes alpha_i=v(s_i) in [0,j].
2. b_min=ceil(sum_i alpha_i), where b_min is the least b with ColengthDvd(A,S,p^b).
3. For each nonzero u in O, set t=v(u), D_u={lambda in A^dual : lambda(S) subset uO}; F_u=image(D_u -> A^dual/m_O A^dual). Then dim_k F_u=#{i:alpha_i>=t}. In particular sum_{d=1}^j dim F_(p^d)=sum floor(alpha_i), with 0<=sum alpha_i-sum floor(alpha_i)<n for n>0 (zero for n=0).

<1>1. Fix a basis, write a square matrix for B. Smith diagonalization over a valuation domain exists: among the finitely many nonzero entries choose a dividing pivot, move it to the leading position, and use elementary invertible row/column operations to clear its row/column. Iterate; zero blocks cause no difficulty. Obtain diagonal entries t_i, allowing zero with v(0)=infinity.
<1>2. The left basis change also preserves p^j A. Each coordinate ideal t_i O + p^j O is principal by total divisibility, with generator s_i and valuation min(v(t_i),j). All s_i are nonzero. S=direct sum s_i O in the chosen basis.
<1>3. Necessity of determinant bound: apply ColengthDvd to the basis of A. Each row of the combination matrix lies in S, so its determinant is divisible by product_i s_i. Since the determinant divides p^b, sum_i alpha_i<=b.
<1>4. Sufficiency: the diagonal matrix diag(s_i) has determinant dividing p^b iff sum_i alpha_i<=b. The source theorem ColengthDvd.of_det_dvd applies after the basis isomorphism. It can also be proved directly by imposing the coordinate divisibility constraints successively: for a finite input family, choose an entry with minimum valuation of that coordinate; clear the other entries with integral elementary operations and multiply the pivot by s_i. The determinant cost divides product_i s_i; after each step earlier coordinate constraints persist. Zero coordinate needs no operation. Therefore the minimum integer is ceil(sum alpha_i).
<1>5. In diagonal dual coordinates, lambda in D_u iff each lambda_i s_i is divisible by u. If alpha_i>=t, any lambda_i works. Otherwise lambda_i is zero or has positive valuation >=t-alpha_i, so reduces to zero in k. Conversely take arbitrary coefficients on eligible coordinates and zero elsewhere. This proves the rank formula.
<1>6. Count integer thresholds for each alpha_i and sum. In a DVR with p uniformizer, alpha_i are integers and the sum of ranks is the module length. In a nondiscrete ring, do not claim finite composition length; the valuation-cut profile (including fractional cuts in the value group) recovers the slopes.
<1>7. QED.

SOURCE OPEN: identify a finite free presentation of the actual A. The existing source ColengthDvd uses determinants over any valuation domain, so retain that interface. A DVR-only length theorem does not automatically apply to embValRing.

### J3-LP: joint primitive row transport (abstract theorem + open ERH adapter)

ASSUME O local valuation domain, A<=M finite free (or use only the finite seed family), S_A<=A. Rows lambda_i:M -> O, seeds v_j in A, and the square evaluation matrix E=(lambda_i(v_j)) has unit determinant. Suppose lambda_i(S_A) subset p^{d_i}O.

<1>1. The row map A -> product O/p^{d_i} descends through S_A. E invertible implies surjectivity (lift any target tuple to O^r and apply E^{-1} to the seeds).
<1>2. Apply ColengthDvd(A,S_A,p^b) to the selected seeds. Each column of the readout of the resulting combination matrix lies in the coordinate ideal product p^{d_i}O; taking determinants yields p^{sum d_i} divides p^b. E is a unit, so sum d_i<=b.
<1>3. QED.

OPEN ERH adapter, in order:
- Fix one eligible cycle of the actual leftmost operator of Y, with P=T.P=p^T.frobExp (not silently p), c even, block rank and degree a. Qualify on-cycle and off-cycle weights, twists and normalization as in HeckeEdges.
- For adjacent pair H_s=sum_b X_{b,s}^P X_{b,s+1}, prove coefficient divisibility after the actual polyAction and deepScale over O modulo principal ideal (p), not just the maximal ideal.
- Multiply H_s by all residual padding monomials of multidegree (a,...,a)-(P at s,1 at s+1). For a>=P and c>=2 this gives width W_1=binom(a-P+k-1,k-1)*binom(a-1+k-1,k-1)*binom(a+k-1,k-1)^(c-2). A monic common leading term gives distinct leading exponents and a triangular unit readout. Need the source coordinate identification for all rows, not independent per-row witnesses.
- Prove literal transpose/edge/Hecke transport once for an arbitrary divisor z and a finite row family. Obtain integral seeds on the same ramified class orbit(s) using the exported free-action coordinate map and finite differences.
- Full product: Y^m M lies in the leftmost factor image for m>0; for another factor prove appropriate commutation before moving it. Each row must also kill p^j M modulo the claimed depth. Use d_i=min(raw_depth,j) unless raw_depth<=j is separately proved.
- For multiple pairings use Q_e=product H_s^e_s, degree condition P e_s+e_(s-1)<=a, depth sum e_s. Prove the ideal-power statement under actual scaling; do not multiply scalar-valued linear rows as if the result were linear.

ADVERSE: lambda=(1,0), B=[[0,p],[1,0]]: lambda B is p-divisible but lambda B^2=(p,0) is not p^2-divisible. Repeated application alone does not multiply the depth. A primitive but dependent row family does not give a joint surjection.

### J4-LP: first-return comparison (conditional)

Use same D, Lambda and Y throughout. The AxiomMath first-return source theorem yields b_min <= n_C*(2*f*a/p+1/m^2)/h, h=firstReturnStep p. J3 yields sum_i d_i<=b_min. Therefore

sum_i d_i / n_C <= b_min/n_C <= (2*f*a/p+1/m^2)/h.

A full class-coordinate model with free group of order (D.N-1)^f and compatible integral readout basis could supply a width fraction ((D.N-2)/(D.N-1))^f times W_1/binom(a+k-1,k-1)^c, with additional complementary index dimensions accounted for. This normalized formula is conditional on the source rank and class count equalities, and cannot be substituted until verified. Start with one pairing and depth min(1,j), then extend. Source equality, rank and integer cutoff are open leaves, not assumed results.

### J5-LP: characters and joint marked factors (candidate)

If q is a unit and all needed q-th roots of unity exist integrally with distinct residue characters, define Fourier idempotents e_chi=|G|^{-1} sum_g chi(g)^{-1} T_g. Orthogonality gives A as the sum of sectors nontrivial in every cyclic coordinate. For any Y commuting with every T_g, each sector is stable, and the truncated quotient is the direct sum of sector quotients. The slopes concatenate for finite free sectors, so the exact normalized colength before rounding adds. Do not sum independently rounded integer exponents as an equality. OPEN: verify guards, sector freeness and actual source coordinates. In nonunit-order cases do not use Fourier projection; retain integral difference modules.

For several cycles the same source must be used. In a true tensor-coordinate model V= tensor V_i with dimensions n_i, if local detector subspaces F_i have rank r_i, the sum of the subspaces F_i tensor other V_j has dimension product n_i - product(n_i-r_i) (choose adapted bases). This corrects naive addition of overlapping ranks. Actual marked operators may mix class coordinates and complementary factors; prove the tensor embedding and row transport first.

### J6-LP: detector completeness (open)

At depth one compute the image of the actual shallow frame orbit in the multihomogeneous polynomial evaluation code. The adjacent incidence equations vanish on that orbit, but need not generate its entire vanishing ideal. In higher depth use the valuation cuts of J2, not just ordinary powers of a residue ideal. Distinguish finite residue orbit, algebraic orbit closure and integral source-reachable row module. The exact question is whether the explicit detector family spans the relevant F_u at every cut (or how large its codimension is). Avoid extrapolating finite evidence. Test k=c=2 first, then larger cycles, wrong transpose, and a high-degree finite-field relation outside a naive incidence ideal.

### J7-LP: a common global determinant constraint (abstract theorem, source application open)

ASSUME K number field and a single matrix C of size n by r, r>=n, entries in O_K, rank n. For each finite prime ideal v, let I be the ideal generated by all n-minors of C. Choose any ONE nonzero n-minor delta using the same n columns J at all embeddings. Then
sum_v ord_v(I) log N(v) <= sum_{sigma:K->C} log|sigma(delta)|
<= sum_sigma sum_{i in J} log ||sigma(C_i)||_2.

<1>1. Every minor belongs to I. Thus ord_v(I)<=ord_v(delta), and both are nonnegative by integrality.
<1>2. The norm/product formula for nonzero delta gives sum_v ord_v(delta) log N(v)=sum_sigma log|sigma(delta)|, counting complex embeddings individually.
<1>3. Hadamard bounds the selected determinant by the product of the selected column norms at each embedding. All selected column norms are positive because delta is nonzero.
<1>4. QED. Local normalized colengths can enter this inequality ONLY through a verified identification of their presentations with the localization of C (including rank, ramification, normalization and denominator clearing). Rational coefficients require accounting for the clearing factor.

This is a possible exact response to the question of global continuum constraints on locally underdetermined fibres: a common determinant/height budget constrains joint local profiles, even if it does not determine each one. The bound is classical linear algebra/product formula, not a claimed novel height theorem. OPEN: identify the one common source column family in MainInequality, and prove that its relevant local indices dominate the detector/Fitting charges. Independent Y_p or unrelated local lattices do not satisfy this premise. A smaller source loss upper budget, not simply a larger local lower bound, would be needed to sharpen the final analytic inequality.

## Proof status

J1 and J2 and the abstract implications in J3, J5, J7 are paper arguments only; no new Lean compile, axiom report or independent mathematical review has been run. All ERH source-specific bridges remain open. No downstream ERH theorem is claimed.
