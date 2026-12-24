# Report of agent 1 on the first draft of the method for T >= 0.25

The file as the agent wrote it, with paths and internal names replaced. The numbers of sections and formulas belong to that draft, not to the present `proof.md`.

# Review of the dressed gauge step and the block angular bound (H6, route to T = 0.25)

Reviewer: agent 1 (Claude Fable 5.2), 2026-12-23. Read: `dressed.md`, `PLAN.md`, `log.md`, Sections 3 and the start of Section 4 of the proof of #5393, Sections 1 to 3 of the finished proof. Not read: `fixedN.md` (another referee), the search code, the certificates.

Marks: [D] re-derived by hand, [N] tested numerically here, [R] read only, [-] not checked.

## 1. Dressed rotation G = exp(X) exp(aY)

**Formula [D][N].** With X, Y, H real symmetric,

    G H G^-1 = H + [X,H] + a[Y,H] + (1/2)[X,[X,H]] + a[X,[Y,H]] + (a^2/2)[Y,[Y,H]] + ...

and a[X,[Y,H]] = a[Y,[X,H]] + a[[X,Y],H] (Jacobi). The Hermitian part to second order is

    H + (1/2)[X,[X,H]] + a[Y,[X,H]] + (a^2/2)[Y,[Y,H]] + a[[X,Y],H].

- Coefficients 1 : 2a : a^2 inside -(1/2) grad phi grad phi (K + D) are right: (1/2)[X,[X,H]] = -(1/2) sum dphi_b^2 K_b, the cross term is a[Y,[X,H]] with [X,H] = sum_b dphi_b (c+_i c_j - c+_j c_i), and the last is -(a^2/2)[Y,[H,Y]]. So D = 2a[B,J] + a^2[B,[H,B]] with J the anti-Hermitian bond operator; the sign of the cross term is a convention and is absorbed in the sign of a.
- Order of the exponentials: exp(X)exp(aY) and exp(aY)exp(X) and exp(X+aY) differ in the Hermitian second-order part only by a multiple of a[[X,Y],H] (coefficients 1, 0, 1/2).
- **All odd orders are anti-Hermitian** (a nested commutator of H with real symmetric generators is symmetric for an even number of them and antisymmetric for an odd number). So no third-order term enters the Hermitian part at all; the remainder is fourth order, sum |grad phi|^4.
- Test (`check_dressed.py`, 4-site ring and open 2x2, U = 8, a = 0.3, random phi of size eps): the norm of Re(GHG^-1) - H minus the formula is 2.8e-3, 1.7e-4, 1.1e-5 at eps = 0.08, 0.04, 0.02 (ring), a factor 16 per halving. With the cross term halved the remainder is 3.8e-2, 9.0e-3, 2.2e-3 (second order), so the factor 2a is confirmed.

**Size of the [[X,Y],H] term [N].** In the same test its norm is 0.125 of a total 0.22 (eps = 0.08): it is as large as the kept terms. It is not an error term. It must be carried in the interpolated Hamiltonian, see point 2. The write-up should say so; "up to terms with bounded sum of norms" is wrong for this term as an operator statement.

**Boundedness of conjugations [D].** B is neutral, so exp(X) B exp(-X) multiplies each monomial by exp(sum of differences of phi inside its support): bounded by exp(range times max|grad phi|) <= exp(C q/a_0). [X, tau_i B] has the coefficient grad phi_i. The series for exp(aY) H exp(-aY) converges when |a| C |grad phi| < 1 (local terms, n-fold commutators grow like C^n n!); with a = 0.03 this is far inside. Say it in the text.

**Near the pair operators [D].** grad phi = 0 for |z| < a_0, so Y has no term there and exp(aY) commutes with the pair operators if a_0 exceeds the range of B by 2. At the circles |z| = a_0 and R the gradient jumps: the replaced terms are O(q^2/a_0^2) on O(a_0) sites and O(q^2/R^2) on O(R) sites, bounded.

## 2. Commutators [H, .] that vanish in the states [D]

Legitimate, with one condition on where the term sits. Let W = [X,Y] = sum_i c_i Btilde_i, c_i = O(q^2 w_i), and W_c = a[W,H]. Put W_c into the interpolated part: H_b = H - ang - b(rad + W_c). Then <[W,H_b]>_b = 0 exactly, for any weights, and

    <[W,H]>_b = <[W, ang + b rad + b W_c]>_b = O(sum_i q^4 w_i wtilde_i) = O(1).

Non-constant weights do no harm: stationarity is used for the whole operator W, not site by site. The local rules of the finished proof (stationarity and energy-entropy with H in place of H_b, error O(q^2 wtilde_i)) still hold, because b W_c is again a sum of local terms with coefficients O(q^2 w_i).

## 3. Block version of the angular bound

**Each step [D]:**
- Convexity of M -> Tr exp(L + M), Golden-Thompson, commuting block sums (disjoint supports, even parity): correct.
- Replacing k(i-p) by the value at the block centre is needed (otherwise the common eigenbasis depends on p). The norm error is sum_i l |grad k| ||O_i|| = O(l/a_0) for |z| > 2l, plus sum over a_0 < |z| < 2l of |k| = O(log(l/a_0)), plus O(l^2/a_0^2) at the inner cutoff circle if l > a_0, plus O(l/R) at the outer one. Independent of R. Correct.
- Translation average with the grid fixed: correct, as in #5393 with the matchings fixed.
- |f| <= ||O_B||/l^2: correct. N(K_1 - K_2) = 2 E|cos a - cos b| = 16/pi^2: re-derived. The allowance 1/(2 pi beta delta_g) = 10.19 at T = 0.25, q = 0.125: re-derived. A crude sum of norms per site of the dressed angular operators is enough at this allowance; no patch computation is needed.
- Two centres and two kernels by convexity with weights N_1/(2(N_1+N_2)) and N_2/(2(N_1+N_2)): gives the stated condition 2 beta delta_g (N_1 + N_2) < 1/pi.

**Repair 1, dropped terms across blocks.** As written ("density O(1/l), matching argument, constant O(1/(eps l))") the step does not follow: the exponential-moment estimate needs the sup norm of f, and the sup norm of the cross-block field is not small, only its density. Two ways to close it:
- (preferred) Average over the l^2 shifts s of the grid. An operator O_i with a w x w support lies inside one block for exactly (l-w+1)^2 shifts, so A_p = theta^-1 E_s A_p^(s), theta = ((l-w+1)/l)^2, where A_p^(s) keeps the terms inside blocks of grid s. Jensen for Tr exp gives Tr exp(-beta H + c A_p) <= E_s Tr exp(-beta H + (c/theta) A_p^(s)). No cross terms remain; the condition gets the factor 1/theta -> 1.
- (alternative) Split the cross field into its block mean (sup norm O(w/l), estimate (5)) and a remainder of zero block mean, whose kernel sum is bounded pointwise by O(1/l) plus a near part bounded in l and a_0.

**Repair 2, the sin 2 theta kernel.** Estimate (5) of #5393 is proved for D_2 = d_1^2 - d_2^2. For 2 d_1 d_2 the same proof works in the continuum: |int G 2 d_1 d_2 F| = |int (d_1 G d_2 F + d_2 G d_1 F)| <= int |grad F||grad G|. [D] for this step; the comparison of the lattice kernel 2 z_1 z_2/|z|^4 with the continuum operator [-] has to be written (the lattice kernel is not a lattice rotation of cos 2 theta/|z|^2).

**Repair 3.** L need not be a multiple of l: use block sides l and l+1 (L >= l^2), or state the restriction.

With these the restriction 4 beta q^2 < 1/pi of the finished package is replaced by 0.81 beta q^2 (1+o(1)) < 1/pi. [D]

## 4. Target and inequalities

- kappa_Q < 16T/pi for omega(K_1 + K_2 + D_11 + D_22) is the right and sufficient target, given point 3: sum w_i = 4 pi log(R/a) is unchanged, so the exponent is 4q - pi beta kappa_Q q^2. [D]
- D4 average: the radial operator is D4 invariant if B_2 is the rotated copy of B_1 and B_1 is even under the reflection across its bond; the constraints may be symmetrised as in the finished proof. [D]
- The states <.>_b are Gibbs states of a real, spin-symmetric, number-conserving H_b, so reality, spin symmetry and neutrality of moments hold as before. [D]
- Matrix form of the energy-entropy inequality: it holds at every site for the Gibbs state of H_b; it is linear in the commutator matrix and jointly convex in the two moment matrices, so tangent inequalities are linear in the state and survive the weighted average. Replacing H_b by H costs O(q^2 wtilde_i) in the commutator matrix only. Certificates must use tangents (as the plan says), not the nonlinear inequality at averaged moments unless Jensen is invoked for the normalised average. [D]
- The amplitude a may differ from cell to cell. [D]
- For the limit states of `fixedN.md` the matrix form needs the step the plan names. [-]

## 5. Plan

- Relaxed against exact: the one-operator gain is 11 to 12 % on clusters at n = 0.75, but the relaxation gains about 0.06 to 0.07 at mu = 1.5 (1.35 to 1.28), roughly half. So the slack sits in the two new moments, not only in K.
- Do first (minutes): at the float optimum of set L, mu = 1.5, print the three parts <K>, <[B,J]>, <[B,[H,B]]> and compare with cluster values. That says which operators to add.
- Order by measured gain per cost at mu = 1.5: set L (0.013), longer charged operators (0.005) and one more tangent round (0.003 to 0.006) together; then squares aimed at the two new moments; the second dressing operator last (true gain 0.01 to 0.03, of which the relaxation may keep half, at the price of 8-fermion moments).
- Margin: set L gives 1.282/1.269 at mu = 1.5 against 1.2732, and cells plus rounding need 0.01 to 0.02. With the additive assumption the margin is about 0.008. My odds for T = 0.25: 40 to 45 %; for 0.255: 80 %.
- Run the hardest cells first: T in [0.25, 0.2525], mu in [0.5, 2]. They decide 0.25 in about 10 core-hours. Fix now: if they do not close with margin 0.015 in floating point within one day, certify and release 0.255.
- Releasing 0.255 gives the dressing and the block bound to a group that iterates within an hour. Release once, with the best number the gate gives.

## 6. Cheap further gains

- A derivative of the density, B = n_1 - n_0 or D_1 - D_0, gives nothing: Y becomes -sum (Laplacian of phi) n_i, a change of phi, and phi is harmonic. [D]
- One-body B gives nothing at leading order: its translation sum commutes with the total current. [D]
- A unitary second factor (anti-Hermitian generator) has no cross term with X at second order and only raises the cost. [D]
- The present B_1 is (1/U)[H_U, J] for the bond, the first step of the sequence J, [H,J], [H,[H,[H,J]]], ... Only the odd steps are admissible. The next candidates of low cost are hops weighted by a density difference one site further along or beside the bond, and the diagonal three-body operator n_1 D_0 - n_0 D_1, whose double commutator has no factor U. Rank them on the exact clusters by gain per added moment before paying for 8-fermion moments. [-]
- In principle the method has no floor: with longer B the cost tends to the low-frequency optical weight. [argument only]

## Repairs before certificates

1. Cross-block terms (grid-shift average).
2. Estimate (5) for the sin 2 theta kernel, lattice part.
3. The [[X,Y],H] term carried in the interpolation, with the bound sum w^2.
4. The checker builds D from the commutators [B,J] and [B,[H,B]] itself and tests the second-order identity on a small cluster; it does not read D from a file.
5. Explicit norm bound for the dressed angular operators at the largest |a| used, against 10.19 times theta.
6. Block sides when l does not divide L; convergence condition for exp(aY).
