*Proof of the first version (issue #5902), unchanged. The program `check_ceiling.py` that it names is in this folder under the tag v3. `proof.md` says which parts are used here.*

# A ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model: statement and proof

## 1. Conventions and statement

- Λ_L = (Z/L)², H_L = −Σ_{⟨xy⟩,σ}(c†_{xσ}c_{yσ} + h.c.) + U Σ_x n_{x↑}n_{x↓}, U = 8. No chemical potential is included in H_L.
- Δ_x = (4√2)⁻¹ Σ_e η_e (c_{x↑}c_{x+e↓} − c_{x↓}c_{x+e↑}), e over the four neighbours, η = +1 (horizontal), −1 (vertical). P_L(ψ) = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩_ψ.
- For every L let S_L be the set of all ground states of H_L (vectors or density matrices, any S_z, any momentum) with N_L electrons, N_L/L² → 7/8. A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}.
- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open rectangles Λ with n|Λ| integer (Lemma 0 of the energy-bound note, `energy/proof_energy_bounds.md`; for n > 1 use E(Λ,2|Λ|−N) = E(Λ,N) + U(|Λ|−N)).
- [N,M] = q(M)M for a monomial M with q(M) = (number of c†) − (number of c).

**Theorem 1.** At U = 8 and density 7/8, for all ground states:

(a) A ≤ 0.24862. Every number that enters this statement is checked in exact integer or rational arithmetic, including the energy bounds.

(b) A ≤ 0.24469. This number is stronger, but it is not an exact certificate in the strict sense: it rests on upper bounds of energies that were evaluated in double precision with a proved bound of the rounding error. The certificates of the ceiling and the lower bound of the energy are exact here as well.

| case | upper bound on e(7/8) | upper bounds at other densities | arithmetic of the upper bounds | ceiling |
|---|---|---|---|---|
| (a) | −0.699347714 | 1, 1/2 | exact | A ≤ 0.24862 |
| (b) | −0.708408785 | 1, 15/16, 13/16, 3/4, 1/2 | double precision, proved rounding bound | A ≤ 0.24469 |
| (c) | −0.699353774 | the same | double precision, proved rounding bound, trial state of (a) | A ≤ 0.24862 |

All cases use e(7/8) ≥ −0.85250429 (exact arithmetic). The values at the other densities are in Section 10.

Theorem 1 follows from

**Theorem 2.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.

*Convexity and continuity of e.* Adding or removing one electron changes E(Λ,·) by at most κ = 4+U upwards (trial states c†_{xσ}ψ, c_{xσ}ψ), so e is Lipschitz. Placing p rectangles with N₁ electrons and q−p rectangles of the same shape with N₂ electrons side by side and using E(Λ∪Λ',N+N') ≤ E(Λ,N) + E(Λ',N') gives e(θn₁+(1−θ)n₂) ≤ θe(n₁)+(1−θ)e(n₂) for rational θ = p/q, and by continuity for all θ.

## 2. From the tori to one infinite-volume state

Let 𝔄 be the CAR algebra over Z², 𝔄₊ its even part (even number of fermion operators; Δ_0 ∈ 𝔄₊), 𝔄_S the algebra of a finite set S. For S of diameter below L/2 the map c_{xσ} ↦ c_{xσ} identifies 𝔄_S with the same algebra on Λ_L.

For a box B of k² sites put Δ_B = k⁻² Σ_{x∈B} Δ_x.

**Lemma 1.** For k < L/2 and any state ω_L on Λ_L with translation average ω̄_L, P_L = ω_L(D†D) ≤ ω̄_L(Δ_B†Δ_B), D = L⁻²Σ_xΔ_x.

*Proof.* D = L⁻²Σ_yΔ_{B+y}. For any operators, (L⁻²Σ_yX_y)†(L⁻²Σ_yX_y) ≤ L⁻²Σ_yX_y†X_y, because L⁻²Σ_y(X_y−X̄)†(X_y−X̄) ≥ 0. ∎

Choose L_j → ∞ and ground states ψ_j ∈ S_{L_j} with 4P_{L_j}(ψ_j) → A². Each ψ_j has fixed electron number, so ω̄_{L_j} vanishes on odd elements. 𝔄 is separable; after passing to a subsequence ω̄_{L_j} converges on all local elements to a state ω on 𝔄. ω is translation invariant and even, and

(2.1) ω(n_{0↑}+n_{0↓}) = 7/8,
(2.2) ω(h_0) = lim E(Λ_{L_j},N_{L_j})/L_j² = e(7/8), where h_x = −Σ_{σ}Σ_{e=(1,0),(0,1)}(c†_{xσ}c_{x+e,σ}+h.c.) + U n_{x↑}n_{x↓},
(2.3) A²/4 ≤ ω(Δ_B†Δ_B) for every box B.

## 3. All components minimise e − μn with the same μ

For a translation-invariant state φ on 𝔄 (not necessarily with a definite electron number) let e(φ) = φ(h_0), n(φ) = φ(n_{0↑}+n_{0↓}).

**Lemma 2.** e(φ) ≥ e(n(φ)).

*Proof.* Let Λ be an ℓ×ℓ box and p_N the projection on N electrons in Λ. H_Λ commutes with p_N, so φ(H_Λ) = Σ_Nφ(p_NH_Λp_N) ≥ Σ_Nφ(p_N)E(Λ,N) ≥ |Λ|Σ_Nφ(p_N)e(N/|Λ|) ≥ |Λ| e(Σ_Nφ(p_N)N/|Λ|) = |Λ| e(n(φ)), by the infimum formula and convexity. And φ(H_Λ) = |Λ|e(φ) + O(ℓ), the bonds that leave Λ. Divide by |Λ|. ∎

Fix μ ∈ ∂e(7/8), a subgradient of the convex function e at the interior point 7/8. Put G = e(7/8) − (7/8)μ = min_n(e(n)−μn). By Lemma 2

(3.1) e(φ) − μn(φ) ≥ G for every translation-invariant state φ, and ω attains equality by (2.1), (2.2).

Call a translation-invariant even state with equality in (3.1) a *minimiser*.

**Lemma 3.** There is a probability measure ν on the translation-invariant even states such that ω = ∫φ dν(φ), ν-almost every φ is a minimiser for the same μ, ∫n(φ)dν = 7/8 and A²/4 ≤ ∫|φ(Δ_0)|²dν(φ).

*Proof.* Z² acts on 𝔄₊ by translations, and [τ_x(X),Y] = 0 for local X, Y ∈ 𝔄₊ and large x. So 𝔄₊ is a separable, norm asymptotically abelian system. The translation-invariant states of 𝔄₊ form a metrizable compact convex set, so by Choquet's theorem ω|𝔄₊ is the barycentre of a probability measure ν carried by its extreme points (the ergodic states). For an extreme point φ and local X ∈ 𝔄₊ the means X_B = |B|⁻¹Σ_{x∈B}τ_x(X) over k×k boxes B satisfy φ(X_B†X_B) → |φ(X)|² as k → ∞. This is standard; the argument is as follows. Let (π, Ω, U) be the GNS representation of φ with the unitaries U(x) that implement τ_x and fix Ω. (i) An orthogonal projection E that commutes with π(𝔄₊) and all U(x) is 0 or 1: with λ = ‖EΩ‖², if 0 < λ < 1 then φ is the mixture, with weights λ and 1−λ, of the invariant states (Ω,Eπ(·)Ω)/λ and (Ω,(1−E)π(·)Ω)/(1−λ); as φ is extreme both equal φ, so EΩ = λΩ because Ω is cyclic, and E² = E gives λ² = λ, a contradiction. If λ is 0 or 1, then EΩ = 0 or (1−E)Ω = 0, and E = 0 or 1 because Ω is separating for the commutant. So only multiples of 1 commute with π(𝔄₊) and all U(x). (ii) Let M be a weak limit point of the bounded family π(X_B). It commutes with π(𝔄₊), since ‖[X_B,Y]‖ → 0 for local Y, and with U(x), since ‖τ_x(X_B) − X_B‖ → 0. So M = c·1 with c = (Ω,MΩ) = φ(X). (iii) By von Neumann's mean ergodic theorem π(X_B)Ω converges in norm; the limit is MΩ = φ(X)Ω. Hence φ(X_B†X_B) = ‖π(X_B)Ω‖² → |φ(X)|². Extend φ to 𝔄 by φ(odd) = 0; the extension is φ∘½(1+parity automorphism), again a state. With X = Δ_0, (2.3), dominated convergence (‖Δ_B‖ ≤ ‖Δ_0‖) and B ↑ Z²: A²/4 ≤ lim∫φ(Δ_B†Δ_B)dν = ∫|φ(Δ_0)|²dν. The function φ ↦ e(φ) − μn(φ) is continuous and affine, is ≥ G everywhere and has the mean G, so it equals G ν-almost everywhere. The density has the mean 7/8 by (2.1). ∎

The components may differ in density, in energy and in φ(Δ_0). Different densities occur only if e(n) is affine near 7/8 (phase separation); this case is included. μ is one number for all of them.

## 4. Stationarity and local stability

For local even A and K = H − μN the commutator [K,A] = [K_S,A] is well defined, K_S = sum of all terms of H − μN that touch the support S of A. For X of definite parity [K,X] is defined in the same way (all terms of K are even).

**Lemma 4.** Let φ be a minimiser for μ. Then (i) φ([K,A]) = 0 for every local A, including operators that change the electron number. (ii) φ(X†[K,X]) ≥ 0 for every local X of definite parity (even or odd), including operators that change the electron number.

*Proof.* Let T(Y) = Σ_kV_k†YV_k, ΣV_k†V_k = 1, V_k ∈ 𝔄_S of definite parity. Choose m so large that no lattice bond joins two of the translates S_γ = S + mγ, γ ∈ Z², and let T_γ be the translated map. For even Y with support outside S_γ, V_k commutes with Y, so T_γ(Y) = Y. T_γ and T_{γ'} commute as maps, because V_kV'_l = ±V'_lV_k with the same sign for the adjoints. So T^∞ = Π_γT_γ is defined on local even elements (only finitely many factors act), is completely positive and unital, and φ' = φ∘T^∞ on 𝔄₊, extended by zero to odd elements, is a state. It is invariant under mZ². Let φ'' be its average over the m² translations of the cell. φ'' is translation invariant and even. A term of H − μN touches at most one S_γ; if it touches none it is not changed. Summed over the cell,

e(φ'') − μn(φ'') = e(φ) − μn(φ) + m⁻²φ(T(K_S) − K_S).

By (3.1) for φ'' and equality for φ,

(4.1) φ(T(K_S) − K_S) ≥ 0.

(i) For odd A both sides are zero. Let A be even and self-adjoint, and T(Y) = e^{−isA}Ye^{isA}. (4.1) holds for all real s, of both signs, and is an equality at s = 0. So the derivative i φ([K_S,A]) vanishes. A general even A is a combination of two self-adjoint ones.

(ii) Let ‖X‖ ≤ 1, V₁ = √ε X, V₂ = (1−εX†X)^{1/2}; V₂ is even. Then T(K_S) − K_S = ε(X†K_SX − ½X†XK_S − ½K_SX†X) + O(ε²). (4.1) gives φ(X†K_SX) ≥ ½φ(X†XK_S + K_SX†X). By (i) with A = X†X the two terms on the right are equal, so φ(X†K_SX − X†XK_S) ≥ 0. ∎

## 5. Gauge rotation and symmetrisation

Let φ₀ be a minimiser. The gauge automorphism c_{xσ} ↦ e^{iθ}c_{xσ} leaves H, N and translation invariance unchanged and multiplies φ₀(Δ_0) by e^{2iθ}. Choose θ such that φ₀(Δ_0) = |φ₀(Δ_0)|.

Average the rotated state over the following automorphisms, which preserve h-energy and density per site and commute with the set of translations:

- spin rotations c_x ↦ Wc_x, W ∈ SU(2), the same for all x (Haar measure);
- α_g, g ∈ D4: c_{xσ} ↦ ζ_gc_{gx,σ}, with ζ_g = 1 if g maps the horizontal axis to itself and ζ_g = i if g exchanges the axes. On 𝔄₊ this is an action of D4 (ζ_gζ_h and ζ_{gh} differ at most by a sign);
- complex conjugation: φ ↦ (Y ↦ conj φ(κ(Y))), κ antilinear with κ(c_{xσ}) = c_{xσ}.

Δ_0 is a singlet, α_g(Δ_0) = Δ_0 because η_{ge} = ζ_g²η_e, and Δ_0 has real coefficients. The result φ is a minimiser with n(φ) = n(φ₀), φ(Δ_0) = |φ₀(Δ_0)|, and with the symmetries

(5.1) φ(g(M)) = B1(g)^mφ(M) for a monomial M of charge q = 2m, where g(M) moves the sites only and B1(g) = +1 (axes kept), −1 (axes exchanged): α_g(M) = ζ_g^{−q}g(M);
(5.2) φ(f(M)) = (−1)^mφ(M), where f exchanges the spin labels;
(5.3) φ([S⁺,M]) = 0, S⁺ = Σ_xc†_{x↑}c_{x↓};
(5.4) φ(M†) = φ(M) ∈ R for monomials;
(5.5) translation invariance.

*Proof of (5.2).* Let M have a, b creation operators with spin ↑, ↓ and a', b' annihilation operators with spin ↑, ↓. Rotations about the z axis give φ(M) = 0 unless a − b = a' − b'. The rotation c_↑ → c_↓, c_↓ → −c_↑ maps M to (−1)^{b+b'}f(M). From 2m = (a−a') + (b−b') and a − a' = b − b' follows m = b − b', so the sign is (−1)^m.

Put F = φ(c_{0↑}c_{(1,0)↓}). By (5.1) φ(c_{0↑}c_{e↓}) = η_eF and by (5.2) φ(c_{0↓}c_{e↑}) = −η_eF. Hence φ(Δ_0) = (4√2)⁻¹·4·2F = √2F, F ≥ 0. With Lemma 3:

(5.6) A² ≤ 8∫F(φ)²dν.

From here on φ is such a symmetrised minimiser. Lemma 4 applies to it.

## 6. One certificate

**Lemma 5.** Let O_1..O_r be polynomials with real coefficients, each of definite charge q_j, all q_j of the same parity. Let G₀ ⊂ D4 be a subgroup with a real character χ, and χ_j = χ·B1^{(q_j−q_1)/2}. The blocks of a certificate are independent of one another: each uses its own G₀ and χ, and no statement is needed about which symmetry sectors occur, whether one is missing or whether one occurs twice. (That only affects how good the bound is.) For a real matrix R:
(i) Σ_ij(R^TR)_ijΣ_{g∈G₀}χ_j(g)φ(O_i†g(O_j)) ≥ 0,
(ii) Σ_ij(R^TR)_ijΣ_{g∈G₀}χ_j(g)φ(O_i†g([K,O_j])) ≥ 0.

*Proof.* v_j = Σ_gχ_j(g)g(O_j). By (5.1), with M = O_i†g⁻¹h(O_j) of charge q_j−q_i, φ(g(O_i)†h(O_j)) = B1(g)^{(q_j−q_i)/2}φ(O_i†g⁻¹h(O_j)). Since χ_i(g)B1(g)^{(q_j−q_i)/2} = χ_j(g) and χ_j is a character, φ(v_i†v_j) = Σ_{g,h}χ_j(g⁻¹h)φ(O_i†g⁻¹h(O_j)) = |G₀|Σ_gχ_j(g)φ(O_i†g(O_j)). So (i) equals |G₀|⁻¹Σ_kφ(W_k†W_k), W_k = Σ_jR_kjv_j. For (ii) replace O_j by [K,O_j] (same charge, K commutes with g) and use Lemma 4(ii) for W_k, which has definite parity. ∎

**Lemma 6.** For a normal ordered monomial M = c†_Pc_Q (P, Q sets of orbitals) every state obeys |φ(M)| ≤ ½ if P ≠ Q, and |φ(M)| ≤ 1 if P = Q.

*Proof.* The second part is ‖M‖ ≤ 1. If P ≠ Q, pass to M† if necessary; then there is p ∈ P∖Q. M = n_pM = M(1−n_p), because c†_p occurs once and c_p does not occur. So |φ(M)|² = |φ(n_p·M(1−n_p))|² ≤ φ(n_p)φ((1−n_p)M†M(1−n_p)) ≤ φ(n_p)(1−φ(n_p)) ≤ ¼. ∎

Let h̃ = −8c†_{0↑}c_{(1,0)↑} + U n_{0↑}n_{0↓}; φ(h̃) = e(φ) (2 bonds × 2 spins × 2 directions per site). A certificate consists of rational μ_c, λ > 0, blocks as in Lemma 5 of kind (i) and (ii), and multipliers l_A for monomials A of even charge. Collect

𝓢 = Σ_{(i)}Σ(R^TR)_ijΣχ_j(g)O_i†g(O_j),
𝓗 = Σ_Al_A[H,A] + Σ_{(ii)}Σ(R^TR)_ijΣχ_j(g)O_i†g([H,O_j]),
𝓒 = Σ_Al_Aq(A)A + Σ_{(ii)}Σ(R^TR)_ijq_jΣχ_j(g)O_i†g(O_j).

[K,Y] = [H,Y] − μq(Y)Y. By Lemma 4 and 5, for a minimiser at μ,

(6.1) φ(𝓢) ≥ 0, φ(𝓗 − μ𝓒) ≥ 0.

The program normal orders h̃ − λc_{0↑}c_{(1,0)↓} − 𝓢 − 𝓗 + μ_c𝓒 and reduces it with (5.1)–(5.5) to r₁ + r_nn_{0↑} + Σ_Mr_MM. With Lemma 6 and φ(n_{0↑}) = n(φ)/2, for *every* state φ with the symmetries of Section 5 (minimiser or not)

(6.2) φ(h̃ − λc_{0↑}c_{(1,0)↓} − 𝓗 + μ_c𝓒) ≥ c + ν(n(φ) − 7/8), ν = r_n/2, c = r₁ + (7/8)ν − Σ|r_M|b_M.

## 7. All values of μ

(7.1) *Window.* For μ ∈ ∂e(7/8) and any n', μ(n'−7/8) ≤ e(n') − e(7/8) ≤ e_up(n') − e_low. Also |μ| ≤ 4+U, because e has the Lipschitz constant κ = 4+U (Section 1). So μ lies in an interval [μ_lo,μ_hi] computed from the given energies: each n' < 7/8 gives a lower limit, each n' > 7/8 an upper limit, and on a side without a density in the list the program uses ∓(4+U). It stops if the interval is empty or a single point, or if a part of it is not covered by a certificate.

*Interval.* Let (𝓗₁,𝓒₁), (𝓗₂,𝓒₂) belong to two certificates with the same λ at μ₁ < μ₂, let μ = (1−t)μ₁ + tμ₂, 0 ≤ t ≤ 1, and let φ be a symmetrised minimiser at μ. The convex combination of (6.1) gives φ((1−t)(𝓗₁−μ𝓒₁) + t(𝓗₂−μ𝓒₂)) ≥ 0, so

e(φ) − λF ≥ φ(h̃ − λc_{0↑}c_{(1,0)↓} − (1−t)𝓗₁ − t𝓗₂ + μ[(1−t)𝓒₁ + t𝓒₂]) = (1−t)²φ(E₁) + 2t(1−t)φ(E_m) + t²φ(E₂),

E_i = h̃ − λc_{0↑}c_{(1,0)↓} − 𝓗_i + μ_i𝓒_i, E_m = h̃ − λc_{0↑}c_{(1,0)↓} − ½(𝓗₁+𝓗₂) + ½(μ₂𝓒₁ + μ₁𝓒₂).

(Expand with (1−t) = (1−t)² + t(1−t), t = t² + t(1−t).) E₁ and E₂ are bounded below by (6.2). For E_m a third, *middle* certificate gives 𝓢_m and neutral multipliers l_A, whose terms l_A[H,A] do not depend on μ, and the same reduction gives φ(E_m) ≥ c_m + ν_m(n(φ)−7/8). (Here φ([H,A]) = 0 for neutral A by Lemma 4.) A middle certificate may contain neither blocks of kind (ii) nor multipliers of charged monomials, since their terms would depend on μ; the program rejects such a file. The multipliers and blocks of kind (ii) of the two end certificates enter E_m through 𝓗₁, 𝓗₂, 𝓒₁, 𝓒₂, which the program keeps as exact coefficient lists.

## 8. The final average

For a minimiser, e(φ) = G + μn(φ) = e(7/8) + μ(n(φ)−7/8) and e(7/8) ≤ e(n') − μ(n'−7/8) for every n'. So with δ = n(φ) − 7/8

(8.1) e(φ) ≤ e_up(n') − μ(n'−7/8) + μδ for every n' in the list.

With Section 7, λF(φ) ≤ p(t) + r(t)δ, where p and r are polynomials of degree 2 in t with explicit rational coefficients. On a subinterval of t a polynomial of degree 2 lies between its smallest and largest Bernstein coefficient. For the subinterval [a,b] and p(t) = (1−t)²c₁ + 2t(1−t)c_m + t²c₂ these three coefficients are P(a,a), P(a,b), P(b,b) with the symmetric bilinear form P(x,y) = (1−x)(1−y)c₁ + (x(1−y)+(1−x)y)c_m + xyc₂; terms linear in μ have the coefficients at a, (a+b)/2, b. The program divides every interval between neighbouring grid values into 32 equal parts. This gives, for μ in the subinterval, F(φ) ≤ max of three lines in δ, for each family of certificates and each n'; let g(δ) be the minimum over the families. So 0 ≤ F(φ) ≤ g(δ(φ)). In particular δ(φ) lies in D = {δ ∈ [−7/8,9/8] : g(δ) ≥ 0}; other densities do not occur at this μ. The mean of δ is 0 (Lemma 3), hence

(8.2) A² ≤ 8∫F²dν ≤ 8ĝ(0), ĝ(0) = sup{∫g²dρ : ρ a probability measure on D with mean 0}.

g is piecewise linear. Its breakpoints, the zeros of all lines, 0 and the ends of the interval are among the finite set of points used by the program. So D is a union of closed intervals between points of this set, and g² is convex between neighbouring points of D. The supremum is therefore attained by a measure on these points, and by at most two of them (one linear constraint): ĝ(0) is the maximum of g²(0) and of all chords between a point of D at δ < 0 and one at δ > 0. All of this is rational arithmetic. The largest value over the subintervals of the window is the result. ∎

## 9. Exact check of a certificate

- All numbers in the file must have fixed type and range (operator coefficients: integers ≤ 2¹⁰ in absolute value; coordinates ≤ 15; |l_A| ≤ 2⁴⁴ in units 2⁻³⁰; R in 32-bit integers, units 2⁻³⁰; μ_c, λ rational strings); anything else is rejected.
- R^TR is formed exactly from 15-bit parts, whose sums of products stay below 2⁵³ in double precision, and stored as X_h2³⁰ + X_l.
- Products are normal ordered with Wick's theorem in 64-bit integers. A bound on the sum of all absolute contributions is accumulated in floating point before each product, and the program stops if it reaches 2⁶².
- Each monomial is replaced by the smallest of its 32 images under D4, spin exchange and adjoint, with the sign of (5.1), (5.2), (5.4) and the sign of the reordering; monomials equal to minus an image are zero, and so are odd ones.
- The relations (5.3) are generated from all monomials that occur and used for elimination in rational arithmetic.
- The remaining steps (Sections 7, 8) use rational numbers.
- The last line of the output is one verdict. The exit code is 0 only if every certificate is accepted and the families cover the whole window of μ. With `--lines` the program reads no certificate; it then says so and ends with exit code 2.

The search for R and l_A (semidefinite programming in floating point) has no influence on validity: any R and l_A give a valid, possibly weak, bound.

## 10. Assumptions, and where the program tests them

Energy bounds used as input. The program does not prove them; it tests only that they are consistent. The exact ones are proved in the energy-bound note, `energy/proof_energy_bounds.md`, and the files in `energy/` certify them.

| quantity | value | arithmetic | used in |
|---|---|---|---|
| e(7/8) ≥ | −0.85250429 | exact | (a), (b), (c) |
| e(7/8) ≤ | −0.699347714 | exact | (a) |
| e(1) ≤ | −0.480223122 | exact | (a) |
| e(1/2) ≤ | −0.966073221 | exact | (a) |
| e(7/8) ≤ | −0.708408785 | double precision, proved rounding bound | (b) |
| e(7/8) ≤ | −0.699353774 | double precision, proved rounding bound | (c) |
| e(1) ≤ | −0.480266022 | double precision, proved rounding bound | (b), (c) |
| e(15/16) ≤ | −0.588554295 | double precision, proved rounding bound | (b), (c) |
| e(13/16) ≤ | −0.784791268 | double precision, proved rounding bound | (b), (c) |
| e(3/4) ≤ | −0.868774470 | double precision, proved rounding bound | (b), (c) |
| e(1/2) ≤ | −0.966147961 | double precision, proved rounding bound | (b), (c) |

Conditions of the proof on the contents of the files, with the lines of `check_ceiling.py` that test them:

| condition | lines |
|---|---|
| U is an integer, the same in all certificates and in the input (Section 1) | 230, 415 |
| 0 ≤ n′ ≤ 2, no density twice, 7/8 is in the list (Theorem 2) | 416, 417 |
| e_low ≤ e_up(7/8); the window is an interval of positive length (7.1) | 379, 418 |
| −(4+U) ≤ μ ≤ 4+U and μ_lo, μ_hi from the energies (7.1) | 375 |
| every μ in the window is covered by at least one family (Section 7) | 384 |
| one λ > 0 in a family, also in the middle certificates (Section 7) | 427, 431 |
| ends at increasing μ, exactly one middle certificate per interval (Section 7) | 426 |
| a middle certificate has no ground-state blocks and no charged multipliers (Section 7) | 265, 309 |
| every O_j has a definite charge and is not zero (Lemma 5) | 253 |
| the charges in a block have the same parity (Lemma 5) | 278 |
| G₀ is a group and χ a character with values ±1 (Lemma 5) | 267, 269, 271, 274 |
| χ_j = χ·B1^((q_j−q_1)/2) is computed, not read (Lemma 5) | 279 |
| R is a real matrix of the right shape; R^TR is formed by the program, so it is positive semidefinite (Lemma 5) | 281, 283 |
| multipliers belong to monomials of even charge without repeated orbitals (Lemma 4) | 304 |
| [H,A] contains all terms of H that touch A (Section 4) | 218, 313 |
| the residual costs r_M·1 for P = Q and r_M·½ otherwise, in absolute value (Lemma 6) | 369 |
| a monomial that does not fit the code (more than 6+6 operators, extent above 15) stops the program | 68, 72, 101, 184, 292, 300 |
| no 64-bit sum can overflow | 128, 294, 306 |
| all numbers in the files have the stated type and range; no missing or additional arrays | 34, 37, 40, 240 |
| densities with g(δ) < 0 are excluded, all break points are used (Section 8) | 398, 400, 401 |
| the result is rounded upwards | 410 |
| the program is not run with -O | 31 |

Not tested by the program: the statements of Sections 2 to 8, the energy bounds above, and the correctness of Python, NumPy and Numba integer arithmetic and of double-precision products and sums of integers below 2⁵³. For the matrix products this counts the partial sums of conventional matrix multiplication; a library with a Strassen-type algorithm forms other intermediate sums and is excluded.
