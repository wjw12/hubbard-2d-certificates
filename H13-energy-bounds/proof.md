# Certified bounds on e(7/8) of the square-lattice Hubbard model at U = 8: statements and proofs

## 1. Conventions

- H_Λ = −Σ_{⟨ij⟩⊂Λ,σ} (c†_iσ c_jσ + h.c.) + U Σ_{i∈Λ} n_i↑ n_i↓, nearest-neighbour bonds of the square lattice, t = 1, U = 8. No chemical potential and no shift are included in H.
- E(Λ,N) is the lowest eigenvalue of H_Λ on states with N electrons (all S_z).
- e(n) = lim E(Λ_k,N_k)/|Λ_k| over open rectangles Λ_k whose sides tend to infinity, with N_k/|Λ_k| → n. Order of limits: ground state at fixed N first, then volume.

**Lemma 0.** The limit exists. It equals inf E(Λ,N)/|Λ| over open rectangles with N = n|Λ|. It is unchanged if Λ_k is a torus (periodic boundary conditions).

*Proof.* (a) *Subadditivity.* Let Λ be a disjoint union of open rectangles Λ_a, and let φ_a be a state on Λ_a with N_a electrons. Write φ_a = Φ_a†|0⟩ with Φ_a† a polynomial of degree N_a in the creation operators of Λ_a, and Ψ = Φ_1†Φ_2†…|0⟩. The norm factorises, ⟨Ψ|Ψ⟩ = Π⟨φ_a|φ_a⟩: order the creation operators of Fock space rectangle by rectangle; then Ψ is the tensor product of the φ_a in the occupation basis. An operator inside Λ_a that contains an even number of fermion operators acts only on that factor, because its Jordan–Wigner strings outside Λ_a cancel. A bond term c†_iσ c_jσ with i ∈ Λ_a, j ∈ Λ_b, a ≠ b, changes N_a by one. Ψ has fixed N_a, so the expectation value of the bond term is zero. The interaction has no terms between different rectangles. Hence ⟨H_Λ⟩_Ψ = Σ_a ⟨H_{Λ_a}⟩_{φ_a} and E(Λ,ΣN_a) ≤ Σ_a E(Λ_a,N_a). (1)

(b) *Limit.* Let n = r/q in lowest terms and I = inf E(Λ_0,n|Λ_0|)/|Λ_0| over all open rectangles for which n|Λ_0| is an integer. I is finite, because H_Λ ≥ −8|Λ|.

*Change of N.* Adding an electron (N < 2|Λ|) or removing one (N > 0) raises E(Λ,·) by at most κ = 4 + U. To see this, use the trial states c†_iσψ (or c_iσψ) with ψ a normalised ground state. The energy differences weighted with the norms sum to Σ_iσ⟨c_iσ[H,c†_iσ]⟩, and the norms sum to 2|Λ| − N. The hopping part of the first sum is at most 4(2|Λ| − N) and the interaction part at most U(2|Λ| − N), so at least one trial state has energy at most E(Λ,N) + 4 + U. For c_iσ the norms sum to N, the hopping part is at most 4N, and the interaction part is not positive.

*Upper estimate.* Let N_k/|Λ_k| → n and fix Λ_0 as in the definition of I. Fill Λ_k with translates of Λ_0; a set of s_k sites with s_k/|Λ_k| → 0 remains. Put min(N_k − (number of electrons in the translates), s_k) electrons, or none if this is negative, on the remaining sites in a state with definite occupation numbers without doubly occupied sites; its energy is zero. Here n ≤ 1. The electron number reached in this way differs from N_k by o(|Λ_k|). By (1) and the change-of-N estimate, E(Λ_k,N_k) ≤ (|Λ_k| − s_k)E(Λ_0,n|Λ_0|)/|Λ_0| + κ o(|Λ_k|). So limsup E(Λ_k,N_k)/|Λ_k| ≤ I.

*Lower estimate.* n|Λ_k| need not be an integer. Take q translates of Λ_k side by side. They form a rectangle Λ' with |Λ'| = q|Λ_k| sites, and n|Λ'| = r|Λ_k| is an integer. Distribute r|Λ_k| electrons over the q translates, with N_k^{(1)},…,N_k^{(q)} each equal to n|Λ_k| rounded up or down. By (1) and the change-of-N estimate, q|Λ_k| I ≤ E(Λ',n|Λ'|) ≤ Σ_a E(Λ_k,N_k^{(a)}) ≤ q[E(Λ_k,N_k) + κ(|N_k − n|Λ_k|| + 1)]. Hence E(Λ_k,N_k)/|Λ_k| ≥ I − κ(|N_k − n|Λ_k|| + 1)/|Λ_k| → I. For n = 7/8, q = 8.

So the limit exists and equals I.

(c) A torus and the rectangle with the same sites differ by O(perimeter) bond terms, each of norm at most 2. ∎

Tools used below:

- **Even operators.** If h is a polynomial of even degree in the fermion operators of a cluster C ⊂ Λ, then the spectrum of h on the Fock space of Λ is that of h on the Fock space of C. (Order the sites of C first; h acts as h ⊗ 1.)
- **Smallest |S_z|.** If h commutes with N and with the total spin, each multiplet of spin S has a member with S_z = 0 (N even) or 1/2 (N odd). So the lowest eigenvalue at given N is found in the sector (N_↑,N_↓) = (⌈N/2⌉,⌊N/2⌋).

## 2. Upper bound

**Theorem 1.** Let ψ be any state of an open L_x × L_y rectangle with N = (7/8) L_x L_y electrons. Then e(7/8) ≤ ⟨ψ|H|ψ⟩ / (⟨ψ|ψ⟩ L_x L_y).

This is Lemma 0. The state need not be a ground state or converged.

**Certificate and rounding.** `upper/check_upper.py` reads a matrix product state. The double-precision arrays A_i[s] (left bond × right bond, s = one of the four states of site i) that it holds after its preprocessing step define ψ. Every double-precision number is a dyadic rational, so ψ is an exactly specified vector with definite (N_↑,N_↓) = (N/2,N/2), and errors of the preprocessing (Clebsch–Gordan factors, orthonormalisation) only change which ψ is used.

The program contracts from left to right the matrices X on the bonds: I (norm), H (energy terms completed so far), O_{jσ} (the operator c†_jσ waiting for its partner, with the Jordan–Wigner string). Sites are ordered i = x L_y + y; for j < i, c†_jσ c_iσ = (a†_jσ P_j) P_{j+1} … P_{i−1} a_iσ with P = (−1)^n and local matrices a.

- *One step.* X ↦ Φ(X) = Σ_{s's} o_{s's} A_{s'}^T X A_s = V^T (X ⊗ o) V, where V stacks the A_s and V^T V = G = Σ_s A_s^T A_s. So ‖Φ(Δ)‖₂ ≤ ‖o‖ ‖G‖ ‖Δ‖₂. All local operators o used (1, a, a†P, P) have norm 1; n_↑n_↓ carries the factor U.
- *Bound on G.* ‖G‖₂ ≤ 1 + ‖G − 1‖₂, and the second term is bounded per charge sector by the Frobenius norm of the computed G − 1 plus its rounding error (different sectors are orthogonal blocks, so the maximum over sectors is taken).
- *Rounding.* With u = 2⁻⁵³ and γ_k = ku/(1−ku), a computed product of an a×k and a k×b matrix satisfies |fl(PQ) − PQ| ≤ γ_k |P||Q| elementwise, for any order of the k additions and with or without fused multiply–add (Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., §3.1, §3.5). Hence ‖fl(PQ) − PQ‖_F ≤ γ_k ‖P‖_F ‖Q‖_F. The program uses γ_{k+2}. This holds for conventional matrix multiplication, which OpenBLAS and MKL use, and not for Strassen-type algorithms. No overflow or underflow occurs at these magnitudes; entries below 10⁻³⁰⁰ would add at most 10⁻²⁹⁰.
- *Accumulation.* For X = I, H, O_{jσ} the program keeps r_X with ‖X_computed − X_exact‖₂ ≤ r_X: r_new = ‖G‖ Σ (norm of o)·r_old + (rounding of this step). Each block row and block column of Φ(X) contains one block, so the operator norm of the error is at most the root of the sum of the squared Frobenius bounds of the blocks. The bounds are evaluated in double precision and multiplied by 1.001; the relative rounding error of these short evaluations is below 10⁻⁹.
- *Result.* At the end the bond has dimension 1, and e(7/8) ≤ (h + r_H)/((ν + r_I) L_x L_y) for h + r_H < 0, evaluated with rational numbers and rounded up to 9 decimals.

### 2.1 Gates on the seams

The product state has no correlation across the cuts between the clusters. A part of the lost energy is recovered by a two-site rotation on every cut bond of one direction.

**Setting.** L_y ≥ 3. Φ is the product of copies of a normalised cluster state ψ on the translates of the cluster by (aL_x, bL_y). A *seam bond* joins the site (x,L_y−1) of a cluster to the site (x,0) of the cluster above it. Seam bonds are disjoint. On each of them acts the same operator u: with |ion⟩ = (|2,0⟩ + |0,2⟩)/√2 and |cov⟩ the singlet of two singly occupied sites, u rotates the plane (|ion⟩,|cov⟩) by an angle φ and is the identity on the complement. In terms of fermion operators,

T = ½(M − M†), M = Σ_σ [n_{a,−σ} c†_aσ c_bσ (1 − n_{b,−σ}) + (a ↔ b)], T³ = −T, u = 1 + sin φ T + (1 − cos φ) T².

T is even, commutes with N and is real antisymmetric. So u is orthogonal, and different u's commute. With tan(φ/2) = p/q, sin φ and cos φ are rational, and so is the matrix of u in the occupation basis. Let Ψ = (Πu)Φ.

**Theorem 1b.** e(n) ≤ (E_ψ + Δ)/(L_xL_y), where n = N/(L_xL_y), E_ψ = ⟨ψ|H|ψ⟩ and Δ is the sum over x of

1. the change of −K + U(n_↑n_↓ on both sites) on the seam bond, in the state ρ_top(x) ⊗ ρ_bottom(x) (before the gates the value of −K is zero),
2. the change of −K on the bond (x,L_y−2)–(x,L_y−1), in ρ_{(x,L_y−2),(x,L_y−1)} ⊗ ρ_bottom(x), and the change of −K on (x,0)–(x,1), in ρ_top(x) ⊗ ρ_{(x,0),(x,1)},
3. for x < L_x − 1 the change of −K on (x,L_y−1)–(x+1,L_y−1) and on the bond (x,0)–(x+1,0) of the cluster above, in ρ_{(x,L_y−1),(x+1,L_y−1)} ⊗ ρ_{(x,0),(x+1,0)}.

Here ρ are the one- and two-site density matrices of ψ.

*Proof.* On a large rectangle take Ψ with gates on all seam bonds inside it. Ψ has the electron number and the norm of Φ, so it is a valid trial state, and the clusters at the edges change the energy by O(perimeter). Let h be one term of H. ⟨h⟩_Ψ = ⟨U†hU⟩_Φ, and only the gates that touch the sites of h remain in U†hU. In Φ, ⟨ΠX_a⟩ = Π⟨X_a⟩ for even operators X_a on different clusters, and the value is zero if an X_a changes the electron number of its cluster (proof of Lemma 0). Since L_y ≥ 3, no bond inside a cluster touches both a top and a bottom gate of the same cluster, so items 1–3 list all terms that a gate changes, except hopping between clusters that are neighbours in the x direction. That term, c†_iσ c_jσ, with its gates is a product of an operator on clusters of one column of the tiling, which raises the electron number of this column by one, and an operator on the next column. At least one cluster changes its electron number, so the value is zero with and without gates. If the sites of the lower cluster precede those of the upper one, the restriction of Φ to the sites involved is the matrix ρ ⊗ ρ' in the ordered occupation basis, because ρ and ρ' have no elements between states of different electron number. ∎

**Certificate and rounding.** `upper/check_upper_seam.py` repeats the contraction above and computes the matrices D[s₁s₂;t₁t₂] = ⟨ψ|(|s₁s₂⟩⟨t₁t₂|)|ψ⟩ for the pairs of sites i < j in items 2 and 3. |s₁s₂⟩⟨t₁t₂| is the product of the local matrix units at i and j, with P on the sites between them if the first one changes the parity.

- The part to the left of and including j has an operator-norm radius as before, because each matrix unit has norm at most 1. The right environments R_i = Σ_s A_s R_{i+1} A_s^T are positive and carry a trace-norm radius: ‖Σ_s A_s Δ A_s^T‖₁ ≤ ‖G‖‖Δ‖₁, and a rounding error of Frobenius norm f in a block of size m has trace norm at most √m f. Then |tr(X̂R̂) − tr(XR)| ≤ ‖X̂ − X‖₂‖R‖₁ + ‖X̂‖₂‖R̂ − R‖₁ + rounding of the last trace.
- The coefficients of items 1–3 are matrices with integer entries over a common denominator. The program computes them with integers of arbitrary size, checks u^Tu = 1 and T³ = −T exactly, rounds D to multiples of 2⁻⁴⁸ and evaluates the bilinear form exactly. The radii ε of the entries of D contribute at most Σ|W|(|ρ|ε' + |ρ'|ε + εε').
- With φ = 0 the result agrees with `check_upper.py`.

`proof_gates4.md` extends Theorem 1b to general orthogonal gates on four sites, two on each side of a cut, for L_y = 4. This gave the best upper bound of the first version; the present one is proved in `strips/proof.md`.

### 2.2 An upper bound in exact arithmetic

`upper/check_upper_exact.py` evaluates Theorems 1 and 1b without rounding. `upper/check_upper_exact_par.py` has the same functions and distributes the primes over several processes.

- *State.* The file holds integers. For a block with left label (n,j), local electron number l and right label (n',j') let M be its integer matrix. The label (n,j) stands for j + 1 bond indices with m = −j, −j+2, …, j and (N_↑,N_↓) = ((n+m)/2,(n−m)/2). The matrix A_i[s] has the blocks c·M between (n,j,m) and (n',j',m+s_z), with c = 1 for l ≠ 1 and for j' = j + 1, and c = −(j−m)/2 (s = ↑) or (j+m)/2 (s = ↓) for j' = j − 1. These factors come from the Clebsch–Gordan coefficients after a diagonal change of basis on the bonds, but the proof does not need this: any integers define a state. A_i[s] connects only bond indices whose (N_↑,N_↓) differ by the electrons of s, and the last bond has the single index (N/2,N/2). So ψ has exactly N/2 electrons of each spin, and ν = ⟨ψ|ψ⟩ and h = ⟨ψ|H|ψ⟩ are integers.
- *Size.* With G_i = Σ_s A_i[s]^T A_i[s], ν ≤ Π_i ‖G_i‖₂ ≤ B, where B is the product of the largest absolute row sums of the G_i, computed with integers. ‖H‖ ≤ 2·(number of bonds) + U L_xL_y, because ‖Σ_σ(c†_iσc_jσ + h.c.)‖ ≤ 2. So |h| ≤ ‖H‖B. Matrix elements ⟨ψ|(|s⟩⟨t|)|ψ⟩ are at most ν in size.
- *Reconstruction.* The program computes the integers modulo distinct primes p < 2²² until the product of the primes exceeds 2‖H‖B, and obtains them from the Chinese remainder theorem. It checks 0 < ν ≤ B.
- *Exactness of the modular step.* All matrices hold integers of size at most 2²¹ + 2, and a matrix product adds at most 1000 products. So every partial sum, in any order, is an integer below 2⁵³, which double precision represents exactly. This counts the partial sums of conventional matrix multiplication; a Strassen-type algorithm forms other intermediate sums and is excluded, as for the double-precision checkers. The same holds for the matrix products in the two lower-bound checkers. The reduction x − p·rint(x/p) is exact for |x| < 2⁵³ − 2²², whatever the rounding of x/p. For the coefficients of H the reduced matrices are multiplied by integers of size at most 8 and at most 40 of them are added before the next reduction.
- *Rotations.* With tan(φ/2) = p/q the matrices of items 1–3 of Theorem 1b are integers over a common denominator. The change of the energy is Σ W D D'/(den ν²) with integers W, D, D', evaluated with integers of arbitrary size.

The result is a rational number, rounded up to 9 decimals.

*The 32×4 state.* `upper/x324_C600_int.npz` has 112 electrons and ‖H‖ ≤ 2·220 + 8·128 = 1464. A matrix product adds at most 182 products, the largest entry of the A_i[s] is 6270, and 2‖H‖B + 1 has 3470 bits. The product of the 158 largest primes below 2²² exceeds it by a factor 81. For each prime there are 3278 residues: ν, h, and 26 elements for each of 126 two-site matrices. With tan(φ/2) = 17/200 the bound is e(7/8) ≤ −349673857/500000000 = −0.699347714, without rotations −171369669/250000000 = −0.685478676.

*Stored residues.* A bound is certified by a run that computes all residues itself (mode `all`). Residues can also be read from a file. The program then tests the reconstructed integers: 0 < ν ≤ B′, |h| ≤ ‖H‖ν, |x| ≤ ν for every two-site element x, and trace ν for every two-site matrix. Here B′ is a second upper bound of ν, smaller than B. It is computed as follows. Let L_i be the matrix of overlaps of the left part of the state up to site i. If L_{i−1} ≤ diag(d) as a quadratic form, then L_i = Σ_s A_i[s]^T L_{i−1} A_i[s] ≤ M := Σ_s A_i[s]^T diag(d) A_i[s] ≤ diag(v), v_k = Σ_l |M_kl| w_l/w_k for any weights w > 0. The last inequality follows from 2|x_kx_l| ≤ x_k²w_l/w_k + x_l²w_k/w_l. We take w_k = M_kk^{1/2}. The rounding error of an element of M in double precision is at most γ(M_kkM_ll)^{1/2} by the Cauchy–Schwarz inequality, with γ = 2(m + 8)2⁻⁵³ for m added products; the program adds a bound for it to v. After the last site d is an upper bound of ν.

**Lemma 1c.** Let P be the product of all primes and V = ‖H‖B′. Let the stored residues be wrong only for primes with product Q. If P/Q > 2V, then the file passes the tests only if all reconstructed integers are right.

*Proof.* The true integers have absolute values ≤ V: ν ≤ B′, |h| ≤ ‖H‖ν and |x| ≤ ν. Integers that pass the tests have absolute values ≤ V for the same reason. A reconstructed integer agrees with the true one modulo P/Q. So the difference is a multiple of P/Q of size at most 2V < P/Q, hence zero. ∎

If the residues of ν are right, the same argument works with ‖H‖ν in place of V. For the 32×4 state ν has 3073 bits and B′ has 3204 bits. Wrong residues for any 11 primes are therefore always detected, and for any 17 primes if those of ν are right. For small states the program uses more primes than the reconstruction needs, so that wrong residues for any two primes are detected.

These tests do not replace the computation. If h is replaced by 2h for every prime, this state still passes all tests. A reader who does not trust the file has to run `all`, or to recompute primes of his choice with `verify`. A file that gives a wrong number and passes the tests is wrong for at least 12 of the 158 primes, so 10 primes chosen at random find an error with probability at least 0.55, and 40 with probability at least 0.97.

## 3. Lower bound from an open cluster

**Theorem 2.** Let h be an operator on the open cluster C = {0..L_x−1}×{0..L_y−1},

h = −Σ_b w_b K_b + Σ_i (u_i U n_i↑n_i↓ − μ_i n_i) + Σ_b v_b n_i n_j, K_b = Σ_σ (c†_iσ c_jσ + h.c.), b = ⟨ij⟩ ⊂ C,

with Σ_b w_b = 2, Σ_i u_i = 1, Σ_b v_b = 0 and μ = Σ_i μ_i. If h ≥ λ on the Fock space of C, then e(n) ≥ λ + μ n for every n.

*Proof.* Take a torus Λ of side L > max(L_x,L_y) + 1. Let R be the rotation by 90° and τ_x the translations. In Σ_x ½(τ_x h + τ_x R h) every bond of Λ has the coefficient ½(Σ_{horizontal} w_b + Σ_{vertical} w_b) = 1, each site has interaction U Σu_i = U and chemical potential μ, and the density–density terms have the coefficient ½Σ_b v_b = 0. So H_Λ − μN = ½Σ_x (τ_x h + τ_x R h) ≥ λ|Λ|, because each term has the spectrum of h (even operators). On N = n|Λ| this gives E(Λ,N)/|Λ| ≥ λ + μn. Take L → ∞ (Lemma 0). ∎

This is the method usually credited to Anderson (1951; not read by us, see README.md), used for the two-dimensional Hubbard model by Valenti, Stolze and Hirschfeld, Phys. Rev. B 43, 13743 (1991).

**Exact check.** `lower/check_lower.py` checks the sums with integers and h − λ ≥ 0 for N = 0..2L_xL_y in the sector (⌈N/2⌉,⌊N/2⌋).

- The two reflections act as signed permutation matrices S. The program checks S² = 1, S = S^T, Sh = hS and that they commute. The four matrices P of symmetrised unit vectors have orthogonal nonzero integer columns, and their total number equals the dimension. So h − λ ≥ 0 is equivalent to C = P^T(h − λ)P ≥ 0 for the four P (the columns of different P belong to different eigenspaces of S).
- C is an integer matrix times 2⁻²⁰. The program takes any upper triangular R with entries in 2⁻ˢZ and shows that E = C − R^T R is diagonally dominant with nonnegative diagonal. Then E ≥ 0 (Gershgorin) and C = R^T R + E ≥ 0.
- *No rounding.* In units 2⁻²ˢ all entries of R^T R are sums of integer products. Any partial sum in any order is at most Σ_k|R_ki||R_kj| ≤ max_i ‖R_i‖² < 2⁵³, which is checked. (The computed column norm has relative error below 10⁻¹¹, and the test uses a margin of 10⁻⁹.) So all intermediate results are integers below 2⁵³ and double precision is exact. The same holds for E and its row sums, whose sizes are checked.

The floating-point Cholesky factorisation only proposes R.

## 4. Lower bound from sums of squares on the infinite lattice

Let Λ be a torus of side L, with L a multiple of 4 and larger than twice the extent of every operator product below, N = nL² (n = 7/8; an even integer). Let ψ be a normalised ground state of H_Λ with N electrons. Let ω(A) be the average of ⟨ψ|U†AU|ψ⟩ over translations, the point group D4, all global spin rotations (this includes the spin flip) and complex conjugation in the occupation basis. H_Λ is invariant under all of them. Then ω is a state (linear, ω(1) = 1, ω(A†A) ≥ 0), invariant under these symmetries, and

(i) ω(h₀) = E(Λ,N)/L² for h₀ = −8 c†_{0↑}c_{e↑} + U n_{0↑}n_{0↓}: each site has 2 bonds, 2 spins and 2 directions, equal under ω.
(ii) ω(n_{x σ}) = n/2.
(iii) ω([H,A]) = 0 for every A, since each U ψ is an eigenvector. ω([S⁺,A]) = 0 for S⁺ = Σ_x c†_{x↑}c_{x↓}, by spin rotation invariance.
(iv) ω(A†) = ω(A) for real A: ω(A†) is the complex conjugate of ω(A), and ω(A) is real.
(v) For a normal ordered monomial m = c†_{p1}…c†_{pk} c_{q1}…c_{qk}, k ≥ 1, |ω(m)| ≤ n/2. *Proof.* By Cauchy–Schwarz |ω(c†_P c_Q)|² ≤ ω(c†_P (c†_P)†) ω(c_Q† c_Q), both factors are expectations of products of commuting projections n_p, and each is at most ω(n_{p1}) = n/2.

**Theorem 3.** Let O_1..O_m be polynomials in fermion operators, G₀ a subgroup of D4 with a real character χ = ±1, and R a real matrix. Then Σ_ij (R^T R)_ij Σ_{g∈G₀} χ(g) ω(O_i† g(O_j)) ≥ 0.

*Proof.* Put v_j = Σ_g χ(g) g(O_j). By invariance of ω and because χ is a character, ω(v_i† v_j) = |G₀| Σ_g χ(g) ω(O_i† g(O_j)). So the sum equals |G₀|⁻¹ Σ_k ω(W_k†W_k) with W_k = Σ_j R_kj v_j. ∎

Suppose that, after normal ordering and use of the symmetries of ω and of (iii),

h₀ − Σ_blocks Σ_ij (R^T R)_ij Σ_g χ(g) O_i† g(O_j) − Σ_A λ_A [H,A] ≅ r₁ + r_n n_{0↑} + Σ_m r_m m, (2)

where ≅ means equal under every ω as above and m runs over nonconstant monomials other than n_{0↑}. Then by (i)–(v) and Theorem 3, E(Λ,N)/L² ≥ r₁ + r_n n/2 − (n/2)Σ_m|r_m|. The right side does not depend on L, so it is a lower bound on e(n) (Lemma 0). This remains true for every choice of the R and λ_A; a bad choice only makes the bound weak.

**Exact check.** `lower/check_sos.py` reads the O_i (explicit polynomials with integer coefficients), the groups with characters, integer matrices R in units 2⁻³⁰ and integers λ_A in units 2⁻³⁰, and computes the r's.

- All numbers in the file must be integers of fixed type and range (|coefficient| ≤ 2¹⁰, |coordinate| ≤ 15, |λ_A| ≤ 2⁴⁴ in units 2⁻³⁰, R in 32 bits); anything else is rejected before use.
- R^T R is formed exactly: R is split into 15-bit parts, whose products stay below 2⁵³. The result is stored as X_h 2³⁰ + X_l.
- Products are normal ordered with Wick's theorem: c_{Q}c†_{P} is the sum over all sets of contracted equal orbitals, with the sign of the permutation. Coefficients are accumulated in 64-bit integers. Before each product the program adds a bound on its absolute value, computed in floating point from the range-checked factors, and stops if the total reaches 2⁶². So no overflow can occur. Orbitals outside a 31×31 window, products with more than six creation or annihilation operators and products of extent above 15 do not fit the integer code of a monomial and lead to rejection.
- Each monomial is replaced by the smallest image under translations, D4, spin flip and Hermitian conjugation, with its sign; monomials equal to minus one of their images are dropped.
- Relations ω([S⁺,A]) = 0 are generated from all monomials that occur and used to eliminate monomials with rational arithmetic.

The search used semidefinite programming in the form introduced for lattice models by Han, arXiv:2006.06002.
