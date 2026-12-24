# Plane-wave certificates for the ceiling on d-wave pair order

This note changes two parts of the released proof (issue #5902, `proof.md`; "R" below). First, Lemma 5(i) of R is replaced by a stronger family of inequalities: local operators with all their translates, one matrix for each momentum (Sections 4 to 6). Second, the decomposition into components (R, Lemma 3) and the average over their densities (R, Section 8) are replaced by one state with density exactly 7/8 (Sections 1 and 8). Everything else of R is kept.

**What kind of result.** The identity of operators, the window and the last step are exact. The positivity of the matrices is evaluated in double precision with a proved bound of the rounding errors. The same holds for the best upper bound of e(7/8); the other energies, and a weaker bound of e(7/8), are exact. So the ceiling is a result of kind (b) of R, Section 1, also with exact energies only.

Notation as in R: H, U = 8, N, K = H − μN, Δ_x, F = φ(c_{0↑}c_{(1,0)↓}), q(M) = (number of c†) − (number of c), T_r translations, [N,M] = q(M)M.

**Method.** All commutators are taken with H − μN, without a pair field. The pair order enters only through the objective e − λF. Conditions of a Hamiltonian with a field are used nowhere.

## 1. The state

A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}, D = D_L = L⁻²Σ_xΔ_x, P_L(ψ) = ⟨ψ,D†Dψ⟩, S_L the ground states with N_L electrons on the L × L torus, N_L/L² → 7/8 (R, Section 1); e(φ) = φ(h_0), n(φ) = φ(n_{0↑}+n_{0↓}). The released proof takes a limit of ground states and decomposes it into components, whose densities may differ. Here one state is enough. It is built from the vectors D^kψ_L, k = 0, 1, 2, ..., which have N_L − 2k electrons.

**Lemma S.** There is a translation-invariant even state φ on the infinite lattice with

 n(φ) = 7/8, e(φ) = e(7/8), φ(Δ_0) real and φ(Δ_0) ≥ A/2.

It satisfies e(φ) − μn(φ) = min over all translation-invariant states, for every μ ∈ ∂e(7/8).

*Proof.* Let A > 0 (for A = 0 take ω of R, Section 2, and average it over the phase of c: φ(Δ_0) = 0). Choose L = L_j → ∞ and ψ_L ∈ S_L with P_L(ψ_L) → A²/4. If ψ_L is a density matrix, one of its eigenvectors has at least the same P_L, is again a ground state with N_L electrons, and is used instead. So ψ = ψ_L is a unit vector. P = P_L(ψ), E = E(Λ_L,N_L).

*Constants.* d₀ = ‖Δ_0‖, κ = ‖[H_L,Δ_0]‖ (the same for all L ≥ 8, since Δ_0 is local). Then ‖D‖ ≤ d₀, ‖[H_L,D]‖ ≤ κ. [Δ_x,Δ_y†] = 0 if the supports are disjoint, i.e. unless |x−y|₁ ≤ 2 (13 sites y), because Δ_x and Δ_y† are even. So ‖[D,D†]‖ ≤ L⁻⁴·L²·13·2d₀² = b/L², b = 26d₀² (in fact d₀ = ½ and b = 6.5: 2√2Δ_0 = c_{0↑}b_↓ + b_↑c_{0↓} with b_σ = ½Σ_eη_ec_{eσ}, an operator of norm √2).

*Tower.* χ_k = D^kψ, m_k = ‖χ_k‖², k = 0, 1, 2, ...; m_0 = 1, m_1 = P. For k ≥ 1

 m_k = ⟨χ_{k−1},D†χ_k⟩ ≤ m_{k−1}^{1/2}‖D†χ_k‖, ‖D†χ_k‖² = ⟨χ_k,D†Dχ_k⟩ + ⟨χ_k,[D,D†]χ_k⟩ ≤ m_{k+1} + (b/L²)m_k.

So, as long as m_k > 0, m_{k+1}/m_k ≥ m_k/m_{k−1} − b/L², hence

(1) m_{k+1}/m_k ≥ P − kb/L².

Fix K ≥ 2. For L large P − Kb/L² ≥ A²/8 > 0, so m_k ≥ (A²/8)^k > 0 for k ≤ K.

*The vector.* Φ = K^{−1/2}Σ_{k=0}^{K−1}χ_k/m_k^{1/2}. The χ_k have N_L − 2k electrons, so they are orthogonal, ‖Φ‖ = 1, and with (1)

 ⟨Φ,DΦ⟩ = K⁻¹Σ_{k=0}^{K−2}⟨χ_{k+1},Dχ_k⟩/(m_{k+1}m_k)^{1/2} = K⁻¹Σ_{k=0}^{K−2}(m_{k+1}/m_k)^{1/2} ≥ (1−1/K)(P − Kb/L²)^{1/2}.

*Density and energy.* ⟨Φ,NΦ⟩/L² = (N_L − K + 1)/L² → 7/8. H_L conserves N, so ⟨Φ,H_LΦ⟩ = K⁻¹Σ_k⟨χ_k,H_Lχ_k⟩/m_k, and H_Lχ_k = Eχ_k + Σ_{i=0}^{k−1}D^i[H_L,D]D^{k−1−i}ψ gives

 |⟨χ_k,H_Lχ_k⟩/m_k − E| ≤ k d₀^{k−1}κ m_k^{−1/2} ≤ C(K), independent of L.

So ⟨Φ,H_LΦ⟩/L² → e(7/8) for L → ∞ at fixed K, by (2.2) of R (E(Λ_L,N_L)/L² → e(7/8)).

*Limits, in this order: L → ∞ at fixed K, then K → ∞.* The order matters: C(K) ≤ K d₀^{K−1}κ(8/A²)^{K/2} grows exponentially with K, and at fixed L the density of Φ is lowered by (K−1)/L². Let φ_{K,L} be the translation average of ⟨Φ,·Φ⟩. It vanishes on odd elements, since all components of Φ have the same parity of N. For a subsequence of L it converges on all local elements to a translation-invariant even state φ_K with n(φ_K) = 7/8, e(φ_K) = e(7/8), φ_K(Δ_0) = lim⟨Φ,DΦ⟩ ≥ (1−1/K)A/2, real. A limit point φ of φ_K for K → ∞ has the stated properties. The last sentence of the lemma is (3.1) of R, which rests on R, Lemma 2 (e(φ′) ≥ e(n(φ′))): e(φ′) − μn(φ′) ≥ e(7/8) − (7/8)μ for every translation-invariant φ′ and every μ ∈ ∂e(7/8), with equality for φ. ∎

*Remarks.* (i) All ground states are covered: mixtures (by the eigenvector), any momentum, any S_z. (ii) φ need not have a definite electron number, and it need not be ergodic; neither is used below. The torus projector used for the energy has φ(Δ_0) = 0 and cannot be used here. (iii) Phase separation is included: for a torus with two phases side by side D is the average over the whole torus, and different total densities do not occur at fixed N_L.

*Source of the idea.* Superpositions of the states D^kψ as symmetry-breaking states of low energy: T. Koma and H. Tasaki, J. Stat. Phys. 76, 745 (1994), arXiv:cond-mat/9708132, and H. Tasaki, J. Stat. Phys. 174, 735 (2019), arXiv:1807.05847, which also reviews the earlier work of Horsch and von der Linden. The formal proof of A ≤ 0.2345 of the OpenRSI Foundation (hubbard-2d-lean, H03-pair-ceiling) uses such states at density 7/8 for its functional; that suggested the lemma. The proof above is written for the present definitions and is complete.

**Lemma T (stationarity).** φ([H − μN, B]) = 0 for every μ ∈ ∂e(7/8) and every local B, also for B that changes the electron number.

*Proof.* R, Lemma 4(i); it uses only that φ is translation invariant, even and a minimiser. In short: for B even and self-adjoint, supported in S, let T(Y) = e^{−isB}Ye^{isB}, applied to all translates of S by mZ² with m so large that no bond joins two of them; average over the m² translations. The new state is translation invariant, and e − μn changes by m^{−2}φ(T(K_S) − K_S) ≥ 0 for all real s of both signs, with equality at s = 0. So the derivative i φ([K_S,B]) is zero. A general even B is a sum of two self-adjoint ones; for odd B both sides vanish. ∎

**Symmetrisation.** Average φ over
- (a) spin rotations c_x → Wc_x, W ∈ SU(2) (Haar measure);
- (b) α_g, g ∈ D4: c_{xσ} → ζ_g c_{gx,σ}, ζ_g = 1 if g keeps the two axes, ζ_g = i if g exchanges them (α_gα_h = α_{gh} up to the sign of odd elements, so this is a group action on the even algebra, and φ vanishes on odd elements);
- (c) complex conjugation: φ → (Y → conj φ(κY)), κ antilinear, κ(c_{xσ}) = c_{xσ}.

These maps leave H and N invariant and map translation-invariant even states to such states. So the average has the same density 7/8, the same energy e(7/8), and is again a minimiser; Lemma T holds for it. Δ_0 is a singlet; α_g(Δ_0) = ζ_g²·(sites moved) and η_{ge} = ζ_g²η_e, so α_g(Δ_0) = Δ_0; Δ_0 has real coefficients and φ(Δ_0) is real. So φ(Δ_0) keeps its value under the average, no phase has to be turned, and with φ(Δ_0) = √2F(φ) (R, Section 5)

(1.1) A ≤ 2√2 F(φ).

From here on φ is this averaged state. Averaging over phases is never done.

## 2. The terms with μ

[H − μN, B] = [H,B] − μq(B)B. So a multiplier l_B contributes l_B[H,B] − μ l_B q(B)B. For neutral B the second term is absent and the relation holds for every μ. For charged B the certificate depends on μ. Write, for a certificate computed at μ_c,

 𝓗 = Σ_B l_B[H,B], 𝓒 = Σ_B l_B q(B)B, φ(𝓗 − μ𝓒) = 0 for every μ ∈ ∂e(7/8).

A certificate at μ_c is used only through a lower bound of φ(E), E = h̃ − λc_{0↑}c_{(1,0)↓} − 𝓗 + μ_c𝓒, that holds for **every** state with the symmetries of Section 1, minimiser or not (Section 7), provided that all blocks are squares φ(X†X) ≥ 0. That is the case for all certificates of this release; if blocks of kind (ii) of R, Lemma 5 occurred, they would be moved into 𝓗 and 𝓒 as in R, Section 7, and "=" in the next formula would become "≥". Between two values μ₁ < μ₂ the formula of R, Section 7, is used: with μ = (1−t)μ₁ + tμ₂

 e(φ) − λF = φ(h̃ − λc_{0↑}c_{(1,0)↓}) − (1−t)φ(𝓗₁−μ𝓒₁) − tφ(𝓗₂−μ𝓒₂) = (1−t)²φ(E₁) + 2t(1−t)φ(E_m) + t²φ(E₂),
 E_m = h̃ − λc_{0↑}c_{(1,0)↓} − ½(𝓗₁+𝓗₂) + ½(μ₂𝓒₁+μ₁𝓒₂).

φ(E_m) is bounded by a third certificate, which may use neutral multipliers only: φ([H,B]) = 0 for neutral B by Lemma T, whatever μ is. So the bound of a middle certificate holds for φ (more generally for minimisers at any μ), not for every state. The plane-wave inequalities below contain no H and no μ, so they are allowed in all three. The window of μ is (7.1) of R.

## 3. Rules for monomials

For the symmetrised φ of Section 1 and a monomial M of charge q(M) = 2m:

(3.1) φ(gM) = B1(g)^m φ(M), where gM moves only the sites, B1(g) = +1 if g keeps the axes, −1 if it exchanges them;
(3.2) φ(fM) = (−1)^m φ(M), where f exchanges the labels ↑ and ↓;
(3.3) φ([S⁺,M]) = 0; (3.4) φ(M†) = φ(M) ∈ R; (3.5) φ(T_rM) = φ(M).

*Proof.* (3.1): α_g multiplies every c by ζ_g and every c† by ζ_g^{−1}, so α_g(M) = ζ_g^{−2m}gM, and ζ_g^{−2} = B1(g). (3.2): φ(M) = 0 unless S_z(M) = 0 (rotation about z). Let a, b be the numbers of c†_↑, c†_↓ and a', b' those of c_↑, c_↓; then a − b = a' − b' and 2m = (a−a') + (b−b') = 2(b−b'). The rotation by π about y maps c_↑ → c_↓, c_↓ → −c_↑, and the same for c†, so M → (−1)^{b+b'}fM = (−1)^m fM. (3.4): (c) gives φ(M) real because M has real coefficients, and φ(M†) = conj φ(M). ∎

The exchange f without the sign is **not** a symmetry of φ. It would map c_{0↑}c_{x↓} + (the singlet partner) to minus itself and set F to zero.

## 4. Plane waves

A *block* is a list of types O_1..O_N: finite sums of monomials with integer coefficients, each O_a of definite charge q_a, all q_a of the same parity (all O_a odd, or all even). Charges −3, −1, +1, +3 may occur in one block. g_ab(r) = φ(O_a†T_rO_b).

**Lemma 1.** Let v_a be real functions on Z² with finite support, k_j finitely many momenta, X_j ≥ 0 Hermitian N×N matrices, F_ab(r) = Σ_x v_a(x)v_b(x+r). Then Σ_r Σ_ab F_ab(r)[Σ_j (X_j)_ab e^{ik_j·r}] g_ab(r) ≥ 0 for every translation-invariant state.

*Proof.* For X_j = Σ_c conj(u_c)u_c^T put B_{j,c} = Σ_a u_{c,a}Σ_x v_a(x)e^{ik_j·x}T_xO_a, a local operator. φ(B_{j,c}†B_{j,c}) ≥ 0, and translation invariance gives the sum. ∎ Nothing about charges is used: if the block mixes charges, g_ab(r) contains expectation values of operators of charge q_b − q_a ∈ {0, ±2, ±4, ±6}, which are zero only if φ conserves the electron number.

**Theorem 2.** Let c_a ∈ (1/6)Z² be a point for each type (its centre), d = r + c_b − c_a. Let Y be real, Y_ba(−r) = Y_ab(r), and Y_ab(r) = 0 unless both components of d are at most ρ in size. Take an integer M > 2ρ, w = M − ρ, a real even function v on (1/6)Z with v(t) = 0 for |t| ≥ w/2, the same for both directions, v_a(x) = v(x_1+c_{a1})v(x_2+c_{a2}), and assume F_ab(r) > 0 where Y_ab(r) ≠ 0. If

 X(k) = Σ_r Y(r)/F(r) e^{−ik·r} ≥ 0 (entry by entry quotient) for all k = 2πj/M, j ∈ {0..M−1}²,

then φ(𝒮) ≥ 0 for 𝒮 = Σ_r Σ_ab Y_ab(r)O_a†T_rO_b and every translation-invariant state φ.

*Proof.* Apply Lemma 1 with X_j = M^{−2}X(k_j). Σ_jX_je^{ik_j·r} is the sum of Y(r')/F(r') over r' = r mod M with d' in the range. Two such r' of the same pair (a,b) differ by a vector with a component of size at least M > 2ρ, so there is at most one. If r = r' + Ms, s ≠ 0, some component of d has size at least M − ρ = w, and then F_ab(r) = 0, since v(t)v(t+d_i) = 0 for all t. So F_ab(r)Σ_jX_je^{ik_j·r} = Y_ab(r) for all r. ∎

The state lives on the infinite lattice; M is a number of the certificate, not a size of the system. The centres are free parameters. The program chooses v itself, and tests |d| ≤ ρ and F > 0 for every entry of the final Y, after all images of Sections 5 and 6 have been added.

**Centred block.** Let all types of a block be even, and let y_ab = Σ_rY_ab(r), let Y satisfy Theorem 2, and let G = (g_00, l; l^T, y) be a positive semidefinite real (N+1)×(N+1) matrix whose lower part is y. Then φ(𝒮) + g_00 + 2Σ_a l_aφ(O_a) ≥ 0 for every translation-invariant φ with (3.4).

*Proof.* The operators O_a − φ(O_a) are local. Lemma 1 and Theorem 2 hold for them, with g_ab(r) − w_aw_b in place of g_ab(r), w_a = φ(O_a) real. So φ(𝒮) ≥ Σ_ab y_ab w_aw_b, and Σ_ab y_ab w_aw_b + 2Σ_a l_aw_a + g_00 = (1,w)G(1,w)^T ≥ 0. ∎ (The statement is linear in φ, although w_aw_b appears in the proof.) The types may be pair operators of charge ±2: φ(O_a) ≠ 0 is allowed.

## 5. Point group: 16 images, and which momenta are tested

Assume that the types are pairwise different up to sign and translation, and that the list is closed under D4 up to sign and translation: g(O_a) = σ_a(g)T_{t_a(g)}O_{g·a}, where g moves only the sites. Then a → g·a is a permutation. The program finds g·a, t_a(g), σ_a(g) itself and stops if a type is missing or occurs twice. By (3.1) with 2m = q_b − q_a, by (3.5) and (3.4):

(5.1) φ(O_a†T_rO_b) = B1(g)^{(q_b−q_a)/2}σ_a(g)σ_b(g) φ(O_{g·a}†T_{gr+t_b−t_a}O_{g·b}),
(5.2) φ(O_a†T_rO_b) = φ(O_b†T_{−r}O_a).

*Proof of (5.1).* g(O_a†T_rO_b) = g(O_a)†T_{gr}g(O_b) = σ_aσ_b(T_{t_a}O_{g·a})†T_{gr+t_b}O_{g·b}. ∎

A certificate lists entries (a,b,r;V). The program forms Y as the sum of the 16 images (8 elements g, each with and without (5.2)), each with the value V times the sign of (5.1). So Y is real, Y_ba(−r) = Y_ab(r), and φ(𝒮) = 16Σ V φ(O_a†T_rO_b): only the listed products have to be expanded. Images that coincide are added; that is why no orbit has to be counted.

*Momenta.* The program tests that the centres are covariant: g(c_a) = c_{g·a} + t_a(g). Then d transforms as d → g(d), F is unchanged (v is even and the same in both directions), and X(gk) = D X(k) D† with a unitary D (a permutation, signs and phases). So it is enough to test 0 ≤ k_2 ≤ k_1 ≤ π.

## 6. The link inside a block with both charges

Let all types of the block be odd, and let the list also be closed under O → f(O†), the adjoint with the spin labels exchanged:

 f(O_a†) = s_aT_{τ_a}O_{a'}, s_a = ±1, τ_a ∈ Z². The map a → a' joins charge q to charge −q.

**Lemma L.** If O_a and T_rO_b have disjoint supports, then

 φ(O_a†T_rO_b) = −(−1)^{(q_b−q_a)/2}s_as_b φ(O_{b'}†T_{r'}O_{a'}), r' = τ_a − τ_b − r.

*Proof.* Both operators are odd and act on different sites, so they anticommute: φ(O_a†T_rO_b) = −φ(T_rO_b·O_a†). f is an automorphism with f² = 1 and commutes with the adjoint and with translations. From the definition of a': O_a† = s_a f(T_{τ_a}O_{a'}), and O_b = (O_b†)† = s_b f(T_{τ_b}O_{b'})† = s_b f((T_{τ_b}O_{b'})†). So T_rO_b·O_a† = s_as_b f((T_{r+τ_b}O_{b'})†T_{τ_a}O_{a'}). This operator has the charge q_b − q_a, so (3.2) gives φ(T_rO_b·O_a†) = s_as_b(−1)^{(q_b−q_a)/2}φ((T_{r+τ_b}O_{b'})†T_{τ_a}O_{a'}), and translation by −r−τ_b gives the claim. ∎

For q_a = q_b (a normal entry) the sign is −s_as_b: a hole entry is minus the particle entry. For q_b − q_a = ±2 (an anomalous entry) it is +s_as_b. The additional sign comes from (3.2) and is absent when the charge is conserved.

**Corollary.** If Y contains the value V at (a,b,r) and the value (−1)^{(q_b−q_a)/2}s_as_bV at (b',a',r'), the two terms cancel in φ(𝒮), for every r with disjoint supports.

The partner of a pair with disjoint supports has disjoint supports (f and the adjoint keep supports), and the partner of the partner is the entry itself (f² = 1). No single entry is its own partner; if an entry and its partner lie in the same orbit of the 16 images, the images are added with their signs and the terms still cancel, because (5.1), (5.2) and Lemma L are identities for the same φ.

So a certificate may contain such pairs of entries at any distance up to ρ. The program lists one of the two, forms the other with the sign of Lemma L, adds the 16 images of both, tests that the types are odd and that the supports are disjoint (moving both sites sets by g keeps them disjoint), and does not expand them. They stay in Y, and so in the matrices X(k). With the option `--expand` the program expands these entries as well; they must cancel by the rules of Section 3 alone. Pairs with overlapping supports are never treated in this way.

**Scaling.** The program that searches for certificates works with types s_aO_a, scaled to norm about 1. There the two partners a, a' must have the same scale, otherwise the relation of the corollary changes. The file contains Y for the unscaled types with integer coefficients, so the check does not depend on any scaling. For the Cholesky factorisation the checker multiplies rows and columns of X(k) by powers of 2, which does not change its sign.

## 7. One certificate

A certificate consists of rational μ_c, λ > 0, blocks as in Sections 4 to 6, multipliers l_B. The program forms

 h̃ − λc_{0↑}c_{(1,0)↓} − Σ_blocks(𝒮 + centred terms) − 𝓗 + μ_c𝓒, h̃ = −8c†_{0↑}c_{(1,0)↑} + Un_{0↑}n_{0↓},

in normal order and reduces it with (3.1) to (3.5) to r_1 + r_nn_{0↑} + Σ_Mr_MM. With |φ(M)| ≤ ½ for M = c†_Pc_Q, P ≠ Q, and ≤ 1 for P = Q (R, Lemma 6), every state with the symmetries of Section 1 obeys

 φ(E) ≥ c + ν(n(φ) − 7/8), ν = r_n/2, c = r_1 + (7/8)ν − Σ_M|r_M|b_M.

This is (6.2) of R. The coefficient of the pair moment c_{0↑}c_{(1,0)↓} is one of the r_M: if it did not cancel, it would cost |r_M|/2.

## 8. The bound on A

φ has density exactly 7/8 and minimises e − μn for every μ ∈ ∂e(7/8). μ is a subgradient: e(n') ≥ e(7/8) + μ(n' − 7/8). So for every density n' with a known upper bound, e(φ) = e(7/8) ≤ e_up(n') − μ(n' − 7/8). With Sections 2 and 7, for μ = (1−t)μ₁ + tμ₂ in an interval of a family of certificates (one λ, one middle certificate per interval),

(8.1) λF(φ) ≤ e_up(n') − μ(n' − 7/8) − [(1−t)²c₁ + 2t(1−t)c_m + t²c₂].

The slopes ν drop out because n(φ) = 7/8. All families and all n' apply to the same φ and the same μ, so with (1.1)

(8.2) A ≤ √8 max_μ min_{families, n'} (right-hand side of (8.1))/λ, μ in the window (7.1) of R.

The program divides every interval of μ into small pieces, bounds the quadratic polynomial (8.1) on a piece by the largest of its three Bernstein coefficients, and takes the minimum over families and n' and then the maximum over the pieces, in rational arithmetic. F(φ) ≥ 0. So a piece on which the minimum is negative contains no μ ∈ ∂e(7/8); it is left out and reported. If no piece is left, the energy bounds contradict each other and the input is rejected (∂e(7/8) is not empty).

*What the bound covers.* Besides the ground states of the tori, (8.2) holds for 2|φ(Δ_0)| of every translation-invariant state φ of the infinite lattice with density 7/8 and energy e(7/8) per site: turn the phase of c so that φ(Δ_0) ≥ 0 and start at the symmetrisation of Section 1.

With λ_A = λ/√8 a single end certificate means A ≤ (e_up(7/8) − c)/λ_A at its μ.

## 9. What the program does in floating point

The operator identity, the window (integers), F, Y and the last step use integers and rational numbers. Only the positivity of X(k) and of G is tested in floating point:

**Lemma P.** Let X̂ be the computed matrix (real symmetric, n×n, n ≤ 4000; for complex X(k) the real form (Re, −Im; Im, Re) with n = 2N), ‖X̂ − X‖₂ ≤ ε, u = 2^{−53}, γ = (n+4)u/(1−(n+4)u), c > 0. Let A be the computed X̂ − c·1, L any real lower triangular matrix (all numbers finite) and R̂ the computed A − LL^T. Then

 λ_min(X) ≥ c − (1+10^{−8})‖R̂‖_F − 1.01[γ‖L‖_F² + 2u(‖A‖_F + max|X̂_ii| + c)] − ε.

*Proof.* LL^T ≥ 0 for every L. So X = LL^T + (A − LL^T) + c·1 + (X̂ − c·1 − A) + (X − X̂) gives λ_min(X) ≥ c − ‖A − LL^T‖₂ − ‖X̂ − c·1 − A‖₂ − ε. The third matrix is diagonal, its entries are roundings of one subtraction, at most u(max|X̂_ii| + c). An entry of the computed product P̂ is a sum of at most n products, in any order: |P̂ − LL^T| ≤ γ|L||L|^T entry by entry, with 2-norm at most γ‖L‖_F². The subtraction A − P̂ adds at most u|R̂| ≤ u(1+u)(|A| + |P̂|) entry by entry; the part with P̂ is covered by the γ with n+4 in place of n. The norms in the statement are the computed ones: a computed sum of at most n² squares has a relative error below (n²+2)u < 10^{−8}, which the factors 1+10^{−8}, 2 and 1.01 cover together with the products of small terms and the rounding of the bound itself. ∎

The program takes L from the library routine for the Cholesky factorisation of A with c = 2(1.01γ/(1−γ)·Σ|X̂_ii| + ε), forms R̂ itself, and accepts if the right-hand side exceeds 10^{−3}c. So nothing is assumed about the routine: a wrong L gives a large residual and the certificate is rejected. The products LL^T are formed by a matrix product that computes every entry as a sum of n products (no fast multiplication).

*ε.* An entry of X̂ is a sum of T products (Y/F)·cos. Y is an exact integer, converted with one rounding; F is an exact integer with one rounding; the quotient has one more; the table of cosines has an absolute error of at most u. So an entry is wrong by at most (T+5)uΣ_r|Y/F|, one more u for the symmetrisation, and the 2-norm of the error of the real form is at most its largest row sum, at most 2(T+6)u·max_aΣ_bΣ_r|Y_ab(r)/F_ab(r)|. The program uses 2.02(T+8)u. The result assumes IEEE arithmetic without overflow; a square that underflows changes a computed norm by at most about 10^{−150}. This is harmless: the test asks for a margin of 10^{−3}c, and c ≥ 2ε ≥ 10^{−30} for every block that is not zero.
