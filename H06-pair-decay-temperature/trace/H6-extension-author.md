# Block H6: record of the extension-author agent

Autonomous AI run in Claude Code (Opus 5.6), exported from the session file and redacted by a program. Times are UTC. Order and wording are unchanged apart from the redactions.

Left out or changed: names, e-mail and network addresses, private paths and private repository names; harness prompts and messages that are not about this block; outputs that show files of private repositories or texts of papers (34 withheld); long inputs above 20000 and outputs above 4000 characters (74 shortened, marked); lines with other private text (103 removed, marked); lines that name or quote files of our other blocks, which are not published (0 removed, marked). Entries about other work that is not published yet: 8 withheld for now, marked. The model's internal reasoning is not in the session file, so it is not shown. "PKG", "WORK" and "SCRATCH" stand for folders.

### 2026-12-24T04:25:51Z message from the lead agent

~~~~
Extend a result that we posted today. Issue #6249 (OpenRSI physics-commons, PC-4354 block H6) proves for the Hubbard model at U = 8, t = 1 on even L x L tori that d-wave pair correlations decay at least as fast as distance^(-1/4), uniformly in L, for all T >= 0.25, in the grand canonical ensemble and at fixed total particle number N. It does not cover sectors in which N_up and N_down are both fixed; there the rival result #5449 (T >= 0.28470) is still better. Closing this gap would make our result better than all others in every respect. The second goal is a lower temperature, with 0.20 as the next target.

Read first:
- HOME (rules; the state of 23:30 at the end is binding)
- the released package HOME : README.md, proof.md (all of it), check_dressed.py, angular.py, log.md, search/
- the reviews HOME and review_F/FINAL.md

Part A, both spin numbers fixed, T >= 0.25:
1. Work out what changes in Section 5 of the proof: a limit component then has two chemical potentials mu_up and mu_down (a chemical potential and a field), spin rotations are broken to rotations about one axis, and the number of cells becomes two-dimensional in (mu, h). Decide which symmetries remain (spin flip combined with h -> -h, particle-hole symmetry, D4, translations) and what region of (mu, h) has to be covered, including large fields, where one spin species is empty or full and a simple bound should be enough.
2. Look for a cheaper way before accepting a two-dimensional cover: for example convexity or concavity in h, a comparison of <K> at field h with field 0, or a bound of the kinetic energy that improves with polarisation. A short proof that the case h = 0 is the worst would save nearly all of the computing.
3. If a cover is needed, estimate the number of cells and core-hours from the logs of the released run, and write the changed certificate search and the changed checker. No production run before I have seen the plan.

Part B, below 0.25: from the released logs, estimate how the bound depends on T, on the operator set and on the second rotation, and say what would be needed for 0.20 (larger operator set, a third rotation, more nodes), with the basis for the estimate. Floating-point trials on the small operator set are welcome.

Work in HOME Do not change the release. At most 2 GB of memory, short runs on one thread with nice; longer ones through the core ledger with --wait.

Report at most 250 words: what is proved for Part A, the plan with cost if a cover is needed, the estimate for Part B, open steps.
~~~~

### 2026-12-24T04:25:53Z agent

~~~~
I'll start with the rules, the released package and the reviews.
~~~~

### 2026-12-24T04:25:54Z tool call: Bash

~~~~
cd HOME wc BRIEF.md H6/release/*.md H6/release/*.py H6/review_E/REVIEW2.md H6/review_F/FINAL.md; ls -la H6 H6/release H6/release/search; cat BRIEF.md
~~~~

### 2026-12-24T04:25:55Z tool call: Bash

~~~~
cd HOME cat README.md; cat proof.md
~~~~

### 2026-12-24T04:25:55Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T04:25:55Z output

~~~~
<persisted-output>
Output too large (51.7KB). Full output saved to: HOME

Preview (first 2KB):
# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, grand canonical and at fixed particle number

Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in two ensembles:

- grand canonical, for every chemical potential;
- fixed particle number N, for every N (the sum over all S_z).

The constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

The proof (`proof.md`) has five parts.

1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with finitely many nodes, proved in the text, for operators that add or remove one particle. It brings the temperature into the bound.
4. **Certificates for wide cells.** The inequalities are affine in (T,μ), so one set of vectors serves a whole rectangle, with one exact identity at each corner.
...
</persisted-output>
~~~~

### 2026-12-24T04:25:56Z tool call: Bash

~~~~
cd HOME sed -n 1,130p proof.md
~~~~

### 2026-12-24T04:25:57Z tool call: Bash

~~~~
cd HOME sed -n 131,240p proof.md
~~~~

### 2026-12-24T04:25:57Z tool call: Bash

~~~~
cd HOME sed -n 241,348p proof.md
~~~~

### 2026-12-24T04:25:58Z tool call: Bash

~~~~
cd HOME sed -n 20,94p README.md; cat log.md; cat search/README.md search/conf_B.json check_output.txt; ls cert cert/* | head -50; du -sh cert
~~~~

### 2026-12-24T04:25:58Z output

~~~~
# Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L

Conventions. Λ = (Z/LZ)², L even. K_b = Σ_σ (c†_xσ c_yσ + h.c.) for a bond b = {x,y}, H = -Σ_b K_b + 8 Σ_x n_x↑ n_x↓, T = 1/β. K_1 and K_2 are K_b for the bonds from the origin to e_1 and e_2. The d-wave pair operator is Δ_i = (4√2)⁻¹ Σ_e η_e (c_i↑ c_{i+e}↓ - c_i↓ c_{i+e}↑), e = ±e_1, ±e_2, with η = 1 for ±e_1 and -1 for ±e_2, so ‖Δ_i‖ <= √2. τ_v is the translation by v. An operator is neutral if it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ or N, in b in [0,1] and in T >= 0.25.

**Theorem.** Let T* = 0.25. There are constants C and η > 1/4 such that for all T >= T*, all even L and all i, j

- (grand canonical) |<Δ†_iΔ_j>| <= C (1+|i-j|)^{-η} for all real μ;
- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L².

C depends neither on L nor on μ or N. At fixed N the proof shows that C exists, by a compactness argument, and does not give a value for it.

Not covered: sectors in which N_↑ and N_↓ are both fixed. #5393 (T >= 0.29649) and #5449 (T >= 0.28470) prove the exponent 1/4 there. By averaging, their results also hold at fixed N and in the grand canonical ensemble.

**What is taken from others.** The isotropic logarithmic rotation, the split of its cost into a radial and an angular part, and the heat-flow bound of the angular part are from PC-4354 issue #5393 by Feng-Yuan Kuang (repository fykuang02/PC-4354-H6, commit 482a2b58b692, `submission/H6.tex`). The bound 16/π² used for T >= 0.319 is also from there. The method of the rotation goes back to McBryan and Spencer and to Koma and Tasaki (arXiv:cond-mat/9709068), the step with the product formula to Benassi, Fröhlich and Ueltschi (arXiv:1612.02478, Section 6). The energy-entropy inequality in matrix form is that of Fawzi, Fawzi and Scalet (doi 10.1038/s41467-024-51592-3; Theorem 3.4 in arXiv:2311.18706v3); we use a version with finitely many nodes and prove it. New here: a second, local two-body rotation (Section 1), the bound of the angular part on blocks (Section 2), certificates for the resulting cost at temperature T, valid on wide cells (Section 4), and the argument for fixed particle number (Section 5).

**Idea.** The rotation exp(Σφ_in_i) costs the kinetic energy. This is the cost of a rigid twist, the diamagnetic term of the superfluid stiffness. Hazra, Verma and Randeria (arXiv:1811.12428, equations (2) and (3)) bound the stiffness by this term and T_c by π/2 times the bound. For nearest-neighbour hopping on the square lat
[... 11043 characters omitted ...]
te matrix V, Σ_ij V_ij Σ_{g∈𝓗} χ(g) Ω(O_i† gO_j) >= 0. Indeed V = R^TR reduces this to one operator P = Σ_iR_kiO_i. With B = Σ_g χ(g) gP one has Σ_{g,g'} χ(g)χ(g')(gP)†(g'P) = B†B, and Ω of the left side is |𝓗| Σ_g χ(g) Ω(P† gP), by Ω(gO) = Ω(O) and χ(g)χ(g') = χ(g⁻¹g').

*(c) Stationarity.* <[H_b,O]>_b = 0. For neutral local O at site i, H_b differs from H - μN near i by terms of size O(q²w̃_i), and [N,O] = 0. Hence Ω([H,O]) ≃ 0, because Σ w_iw̃_i = O(1).

*(d) Energy-entropy inequality.* Fix numbers 0 < s_j < 1, v_j > 0 (j = 1..n), v_0 > 0 and η_0 >= 0 with

    ln(1/ρ) + η_0 >= v_0(1-ρ) + Σ_j v_j (1-ρ)/(1 - s_j + s_jρ)      for all ρ > 0.                            (6)

**Lemma 1.** Let <.> be the Gibbs state of a Hamiltonian H' at temperature T in finite volume, B, B_1..B_n any operators and x real. Then

    <B†[H',B]> >= T Λ_x(B; B_1..B_n),
    Λ_x = (x-η_0)<B†B> + v_0(<B†B> - e^x<BB†>)
          + Σ_j (v_j/s_j)( 2Re<B_j†B> - <B†B> - (1-s_j)<B_j†B_j> - s_je^x<B_jB_j†> ).                          (7)

*Proof.* Use the eigenbasis of H', p_n = e^{-βE_n}/Z. For a pair (m,n) put u = p_n, v = p_m, β_0 = <m|B|n>, β_j = <m|B_j|n>. The left side is the sum over pairs of T u ln(u/v)|β_0|². On the right side, with a_j = (1-s_j)u + s_je^xv > 0, 2u Re(β̄_jβ_0) - a_j|β_j|² <= u²|β_0|²/a_j. So the pair contributes at most
~~~~

### 2026-12-24T04:25:58Z output

~~~~
    |β_0|²u [ x - η_0 + v_0(1-ρ) + Σ_j(v_j/s_j)(1/(1-s_j+s_jρ) - 1) ],      ρ = e^xv/u.

As 1/(1-s+sρ) - 1 = s(1-ρ)/(1-s+sρ), (6) bounds the bracket by x - ln ρ = ln(u/v). ∎

Without operators B_j we use the scalar inequality: u ln(u/v) >= (1+x)u - e^xv for all real x gives, by the same sum over pairs,

    <B†[H',B]> >= T( (1+x-η_0)<B†B> - e^x<BB†> ).                                                          (7')

(It holds with 1+x in place of 1+x-η_0. The program uses the weaker form.) (7) and (7') are linear in the state for fixed x, B, B_j. This is used in Section 5. The supremum over the B_j in the span of given operators is, up to the quadrature error in (6), the matrix inequality of Fawzi, Fawzi and Scalet (Theorem 3.4 in arXiv:2311.18706v3).

Let [N,B] = -ch·B and [N,B_j] = -ch·B_j with ch = ±1. Then [H-μN,B] = [H,B] + ch μ B. Apply Lemma 1 to H_b - μN and B = τ_ihΣ_gχ(g)gP, B_j = τ_ihΣ_gχ(g)gP_j for each site i and each h in D4, replace H_b by H as in (c), and sum with the weights w_i. With

    E_{T,μ}(P; P_1..P_n; x) = P†[H,P] + ch μ P†P - T·(the right side of (7) or (7') without T and <.>),            (8)

where every product O†O' or OO'† stands for its sum over the group as in (b), this gives Ω(E_{T,μ}(P; P_j; x)) ≳ 0. The error does not depend on μ: only H_b - H is replaced.

## 4. The certificates

**One identity.** Fix a = -160/4096, so Q is fixed. For a point (T,μ) consider an identity

    -Q = Σ(squares as in (b)) + Σ_k E_{T,μ}(P^k; P^k_j; x_k) + Σ_A λ_A[H,A] + r_1 + Σ_m r_m m                    (9)

under Ω, that is after the identifications in (a). The m are monomials in c†, c, so ‖m‖ <= 1. Apply Ω: at (T,μ)

    <Rad>_b = Ω(Q) + O(1) <= κ Σ_iw_i + O(1),       κ = -r_1 + Σ_m|r_m|.

**Cells.** For fixed vectors P^k, P^k_j and numbers x_k, E_{T,μ} is affine in (T,μ). All cells have the same temperature range T* <= T <= 0.319. Let (T_c,μ_c), c = 1..4, be the corners of a rectangle, and suppose that (9) holds at each corner with the same list of P^k, P^k_j, x_k, but with squares, λ and r of its own, and with the bound κ_c. For (T,μ) = Σ_cp_c(T_c,μ_c), p_c >= 0, Σ_cp_c = 1, multiply the four identities by p_c and add. Squares and commutators keep their form and Σ_cp_cE_{T_c,μ_c} = E_{T,μ}. So at (T,μ)

    <Rad>_b <= κ(T,μ) Σ_iw_i + O(1),       κ(T,μ) = Σ_c p_cκ_c.                                                   (10)

Suppose that 0 < κ_c < 16T_c/π at every corner of every cell. Let λ be the smallest value of 16T_c/(πκ_c) over all corners, or 1.1 if that is smaller. Then λ > 1, κ_c <= 16T_c/(πλ), and with the weights p_c 0 < κ(T,μ) <= 16T/(πλ) on every cell. This is the λ of Section 1. (The program co
[... 10940 characters omitted ...]
omial p and B, B_j in 𝒜. By Step 2 the term with δ(p(M_n)) tends to zero, so

    ω( |p(Ō)|² [ B†δ(B) - T Λ_x(B; B_1..B_n) ] ) >= 0      (Λ_x without the brackets <.>), and the same for (E').

The polynomials in the Ō are dense in C(S), by the definition of ℬ. Approximating √g by them, we may replace |p(Ō)|² by any g >= 0 in C(S). So the bracket has a nonnegative mean in ω_s for almost every s, for given B and x. (Here it helps that (E) is linear in the state for fixed x. For the form with f the passage from averages to single s would need an extra argument.) One null set serves all rational x and a countable dense set of B in every finite region, and by continuity all x and B. The mean is real, because the imaginary part of ω_s(B†δ(B)) is ω_s(δ(B†B))/(2i) = 0. Taking the supremum over x gives the form with f.

*Averages factorise.* Let O be in 𝒜. Since Ō is the function s → ω_s(O),

    ∫ ω_s( |M_n(O) - ω_s(O)|² ) dν(s) = ‖(M_n(O) - Ō)Φ‖² → 0,      |C|² = C†C.

So on a subsequence of n the integrand tends to zero for almost every s. One subsequence and one null set serve all neutral monomials O (diagonal sequence), so all O in 𝒜. By the Cauchy-Schwarz inequality ω_s(A M_n(O)) → ω_s(A) ω_s(O) for all A in 𝒜, for almost every s, along this subsequence. Leaving out finitely many v in M_n does not change the limits.
~~~~

### 2026-12-24T04:25:58Z output

~~~~
**Step 4: one chemical potential.** Fix such an s with a density other than 0 or 2, and write <.> for ω_s. (If the density is 0, then ω_s(Q) = 0, because ω_s is then the vacuum in every finite region, and K_μ, B_μ, J_μ and H annihilate the vacuum. If it is 2, then ω_s(Q) = 0 because θ(Q) = Q, Section 4.) There are σ and σ' with <c†_σc_σ> > 0 and <c_σ'c†_σ'> > 0 at the origin. Let X, X_j, R be in 𝒱 and R_v = τ_vR with |v| so large that the operators below act on separate sites. B = X R_v† and B_j = X_jR_v† are neutral, and with the signs from moving odd operators past each other

    B_j†B = X_j†X R_vR_v†,   B_jB_j† = X_jX_j† R_v†R_v,   B†δ(B) = X†δ(X) R_vR_v† + X†X R_vδ(R_v†).

Insert this in (E) and (E') for ω_s, average over the v in Λ_n outside a fixed neighbourhood of 0 and let n → ∞ along the subsequence of Step 3. (E') gives, after the supremum over x,

    <X†δ(X)><RR†> + <X†X><Rδ(R†)> >= T f( <X†X><RR†>, <XX†><R†R> ).                                        (11)

The left side is finite. So R = c_σ' shows that <X†X> > 0 implies <XX†> > 0, and X = c_σ shows that <RR†> > 0 implies <R†R> > 0. For R with <RR†> > 0 and for Y in 𝒱 with <Y†Y> > 0 define

    μ_R = <Rδ(R†)>/<RR†> - T ln(<RR†>/<R†R>),       ν_Y = -<Y†δ(Y)>/<Y†Y> + T ln(<Y†Y>/<YY†>).

**Lemma 2.** For X, X_j in 𝒱, all real x and all R, Y as above,

    <X†δ(X)> + μ_R <X†X> >= T Λ_x(X; X_1..X_n),        <Xδ(X†)> - ν_Y <XX†> >= T Λ_x(X†; X_1†..X_n†).

*Proof.* First inequality: (E) with B, B_j as above and x + ln(<RR†>/<R†R>) in place of x. The averages over v give <B_j†B> → <X_j†X><RR†>, <B_jB_j†> → <X_jX_j†><R†R>, and so on. Divide by <RR†>. The factor e^x becomes e^x again, and the shift of x contributes T ln(<RR†>/<R†R>)<X†X>. The second inequality is the same with B = X†Y_v, B_j = X_j†Y_v and x + ln(<Y†Y>/<YY†>). In the same way (E') gives both inequalities with the right side of (7') in place of TΛ_x. ∎

By (11), divided by <X†X><RR†> and with f(ab,cd) = b f(a,c) + a f(b,d), ν_Y <= μ_R for all Y and R. So μ_s = inf_R μ_R is finite and sup_Y ν_Y <= μ_s.

**Lemma 3.** sup_Y ν_Y = μ_s.

*Proof.* Take X = c_σ and the operators Y = p(δ)X with a complex polynomial p. They are local.

*Two measures.* The forms (O,O') = <O†O'> and (O,O')' = <O'O†> on 𝒱 are positive semidefinite. By <δ(O†O')> = 0 and δ(O†) = -δ(O)†, δ is symmetric for both. So (X,δ^kX) and (X,δ^kX)' are moment sequences, and by Hamburger's theorem there are finite positive measures α, α' on the real line with (X,δ^kX) = ∫t^k dα and (X,δ^kX)' = ∫t^k dα'. For Y = p(δ)X

    <Y†Y> = ∫|p|²dα,  <Y†δ(Y)> = ∫t|p|²dα,  <YY†> = ∫|p|²dα',  <Yδ(Y†)> = -∫t|p|²dα'.

*Polynomials are dense.* H is a sum of t
[... 6902 characters omitted ...]
d f start at a small positive time and let it go to 0.) Now take g = e^{±𝒯f/ρ}/Z_±, Z_± = ∫e^{±𝒯f/ρ}dm. Then ±∫g𝒯f dm = ρ∫g ln g dm + ρ ln Z_±, so ρ ln Z_± <= u(1). Add the two signs.

*Step 2: the kernel.* Let P(z) = z_1²-z_2² for k_c and 2z_1z_2 for k_s. In the plane P_{2t} has the kernel e^{-|z|²/4t}/(4πt), and D of it is P(z)/(4t²) times it. With s = |z|²/(4t), the kernel of π𝒯 is

    (P(z)/|z|⁴) ∫_{|z|²/R²}^{|z|²/a_0²} s e^{-s} ds = (P(z)/|z|⁴) [q_1(|z|²/R²) - q_1(|z|²/a_0²)],   q_1(s) = (1+s)e^{-s}.

Replacing q_1(s) by 1{s<1} turns this into k(z). As |P(z)| <= |z|², the error has L¹ norm at most 2π∫_0^∞ |q_1(s) - 1{s<1}| ds/s < ∞, independent of a_0 and R, and summing over periodic images does not increase it. So π𝒯f and the convolution k*f differ by a bounded function.

*Step 3: from the lattice to the continuum.* Let f(z) = f_i on the unit cell of i. For z in the cell of p, replacing i - p by the true displacement moves the argument of k by at most √2. Away from the two circles this changes k by O(|i-p|^{-3}), and at each circle O(ϱ) cells change by O(ϱ^{-2}). So |Σ_i k(i-p)f_i| <= π|𝒯f(z)| + C_1 for all z in the cell of p. (This uses only |k| <= |z|⁻² and |∇k| <= C|z|⁻³.) For 0 < λ_0 < 1/π average over z and use step 1 with ρ = 1/(πλ_0) > 1. The result is Lemma A with C(λ_0) = 2e^{λ_0C_1 + πλ_0u(1)}. ∎
~~~~

### 2026-12-24T04:25:58Z output

~~~~
| | #5393 | #5449 | here |
|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | **0.25** |
| Fixed (N_↑,N_↓), unequal numbers included | yes | yes | **no** |
| Fixed N, all S_z | yes | yes | yes |
| Grand canonical, every μ | yes, by averaging | yes, by averaging | yes |
| Constant uniform in L and in the particle numbers | yes | yes | yes |
| Constant at fixed N | by estimates without a limit | by estimates without a limit | existence only, by compactness |
| Other interactions | exponent 1/4 for T >= 1/π at every U | U = 8 only | U = 8 only |
| Below the threshold | exponent 4T/(πκ), smaller than 1/4 | same, with smaller κ | nothing stated |
| Cost of the rotation per site, κ | 151/100 | 1.44998 | at most 1.2503 at T = 0.25 |
| Rotation | angle times density | the same | with a second, local two-body rotation |
| Input for κ | positivity, stationarity, spectral moments, no temperature | the same with more moments, no temperature | positivity, stationarity and the energy-entropy inequality at temperature T |

This improves the thresholds of #5393 and #5449 (0.284703, accepted) for the two ensembles above. What is different in the method: both earlier proofs use the rotation exp(Σφ_in_i) only and bound the kinetic energy without using the temperature. Here a second rotation acts on pairs of neighbouring sites, and the energy-entropy inequality uses the temperature.

**Not proved here:**

- the exponent 1/4 at any temperature below 0.25;
- anything for sectors in which N_↑ and N_↓ are both fixed. There 0.284703 of #5449 remains the best result that we know;
- a value of the constant at fixed N;
- anything about a transition. A lower bound on a decay exponent is not a transition temperature.

## Check

    pip install -r requirements.txt
    python check_dressed.py cert/a cert/b     # exact integer arithmetic (numpy, scipy)
    python test_dressed.py test_data          # tests of the checker (numpy, scipy)

The first command computes the operator Q from the definition of B, prints κ at the corners of every cell, tests that the cells cover all μ (up to particle-hole symmetry) and 0.25 <= T <= 0.319, and tests the angular condition. Its verdict (`check_output.txt`):

    angular part: N <= 6.370 for |a| = 160/4096, allowed 9.822
    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
    for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542

There are eight cells. `cert/b` uses a smaller set of operators than `cert/a`. The run takes ab
[... 10737 characters omitted ...]
 1.249331 1.242713 1.244236 1.237795 residual 2.6e-04 margin 0.02391 t=253s
T [0.25,0.319] mu [1.25,1.75] a = -160/4096 kappa <= 1.250274 1.233824 1.242288 1.227304 residual 2.5e-03 margin 0.02297 t=288s
T [0.25,0.319] mu [1.75,2.25] a = -160/4096 kappa <= 1.237067 1.217710 1.228734 1.212179 residual 3.7e-03 margin 0.03617 t=326s
T [0.25,0.319] mu [2.25,3] a = -160/4096 kappa <= 1.201516 1.177782 1.191757 1.175360 residual 3.2e-04 margin 0.07172 t=364s
T [0.25,0.319] mu [3,4] a = -160/4096 kappa <= 1.176800 1.204031 1.169341 1.208799 residual 3.6e-04 margin 0.06921 t=406s
46 blocks, 15476 moments, 9184 independent, t=440s
T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239211 residual 8.2e-05 margin 0.03206 t=441s
angular part: N <= 6.370 for |a| = 160/4096, allowed 9.822
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
cert:
a
b

cert/a:
k_0.25_0.319_-1_0.25.npz
k_0.25_0.319_0.25_0.75.npz
k_0.25_0.319_0.75_1.25.npz
k_0.25_0.319_1.25_1.75.npz
k_0.25_0.319_1.75_2.25.npz
k_0.25_0.319_2.25_3.npz
k_0.25_0.319_3_4.npz
ops.json

cert/b:
k_0.25_0.319_-99_-1.npz
ops.json
14M	cert
~~~~

### 2026-12-24T04:30:11Z agent

~~~~
The proof and reviews are read as far as the text goes; next the search code and the checker, since the changed certificate search has to build on them.
~~~~

### 2026-12-24T04:30:12Z tool call: Bash

~~~~
cd HOME cat cellrun5.py; cat build.py
~~~~

### 2026-12-24T04:30:12Z tool call: Bash

~~~~
cd HOME cat gen.cpp kms.py comm.py dr3.py
~~~~

### 2026-12-24T04:30:13Z tool call: Bash

~~~~
cd HOME cat mt.py solve2.py solve.py dr.py cellrun3.py
~~~~

### 2026-12-24T04:30:13Z tool call: Bash

~~~~
cd HOME cat check_dressed.py; cat ../../H6/review_E/REVIEW2.md | head -80
~~~~

### 2026-12-24T04:30:13Z output

~~~~
# matrix tangents for the energy-entropy inequality: T*( x0 G + sum_j w_j/s_j [Z_j' G + G Z_j - Z_j'((1-s_j)G + s_j e^{x0} R)Z_j - G] + w_0 (G - e^{x0} R) ) <= C + ch mu G
import sys,kms
from kms import *
from numpy.polynomial import legendre as Lg
def radau(n):
  """Gauss-Radau on [0,1] with a node at 0"""
  from scipy.special import roots_jacobi
  x,w=roots_jacobi(n-1,0,1); s=(x+1)/2; wj=w/ (1+x); s=np.r_[0,s]; w0=2/n**2; return s,np.r_[w0,wj]/2
SN,WN=radau(8); r=np.array([.01,.3,1.,5.,80.]); assert abs(WN.sum()-1)<1e-12
def full(Mm,m):
  Mm=Mm.tocoo(); i,j=Mm.row//m,Mm.row%m; o=i!=j; return sp.csr_matrix((np.r_[Mm.data,Mm.data[o]],(np.r_[Mm.row,j[o]*m+i[o]],np.r_[Mm.col,Mm.col[o]])),shape=Mm.shape)
def mblock(G,Cc,R,m,T,mu,ch,Z,x0):
  I=sp.identity(m*m,format='csr'); one=np.eye(m); O=Cc*.5+ch*mu*G; O=O-T*(x0*G+WN[0]*(G-math.exp(x0)*R))
  for s,w,z in zip(SN[1:],WN[1:],Z):
    z=np.where(abs(z)<1e-10,0,z); zl=sp.csr_matrix(np.kron(z.T,one)); zr=sp.csr_matrix(np.kron(one,z.T)); zz=sp.csr_matrix(np.kron(z.T,z.T))
    O=O-T*w/s*((zl+zr)@G-zz@((1-s)*G+s*math.exp(x0)*R)-G)
  return O
def tang(G,R,x0,e): m=len(G); return [np.linalg.solve((1-s)*G+s*math.exp(x0)*R+e*np.eye(m),G) for s in SN[1:]]
def main():
  T=float(sys.argv[1]); mus=[float(v) for v in sys.argv[2].split(',')]; CH=eval(sys.argv[3]); st=sys.argv[4]; it=int(sys.argv[5]); tag=sys.argv[6]; X0=[float(v) for v in sys.argv[7].split(',')]; rounds=int(sys.argv[8]); xs=[-6,-4,-3,-2,-1,0,1,2,3,4,6]
  P=make(comp(SETS[st]),tag,verbose=False,aux=charged(*CH),comm=commp); rel=relations(P,4); tr=np.fromfile(f"{D}/{tag}.bin",dtype=np.int32).reshape(-1,5); stt=np.searchsorted(tr[:,0],np.arange(len(P['blocks'])+1)); H={}
  for b,(nm,ir,rp) in enumerate(P['blocks']):
    if ':' in nm: t=tr[stt[b]:stt[b+1]]; m=len(rp); base,q=nm.split(':'); H[base,ir,q]=full(sp.csr_matrix((t[:,4].astype(float),(t[:,1].astype(np.int64)*m+t[:,2],t[:,3])),shape=(m*m,len(P['mons']))),m); H[base,ir,'m']=m
  keys=sorted({k[:2] for k in H})
  for mu in mus:
    bl0,c,c0,var,vec,cs=assembleK(P,0,T,mu,xs); Bm,Bb=assembleB(P,rel,var,n=0); Bm,Bb=clean(Bm,Bb,bl0); i1=mid(P,())[0]
    R_=[];C_=[];V_=[];const=np.zeros(len(P['mons']))
    for k,e in P['full'].items():
      for a,b in e.items():
        if a==i1: const[k]+=float(b)
        else: R_.append(k);C_.append(var[a]);V_.append(float(b))
    Ex=sp.csr_matrix((V_,(R_,C_)),shape=(len(P['mons']),len(var))); extra=[]; X=z=None
    for rd in range(rounds+1):
      bl=bl0+extra; r=admm(bl,c,c0,iters=it,verbose=10**6,relax=1.7,tol=1e-6,B=Bm,Bb=Bb); z=r['z']; val=Ex@z+const; n=2*val[mid(P,((0,0,0,0),(1,0,0,0)))[0]]
      print('RESULT mt',st,CH,'T',T,'mu',mu,
[... 21897 characters omitted ...]
ndex((nm,ir,'sos'))
      k=e>1e-9*max(1e-3,e.max()); Xp.append(((Q[:,k]*e[k])@Q[:,k].T)[ii,jj]*w2); wt.append(e.sum())
      if not k.sum(): continue
      F0=(Q[:,k]*np.sqrt(e[k]*fac)).T*s
      if nm!='mt' and k.sum()>.6*m: F0=np.linalg.qr(F0,mode='r')
      Fj=np.stack([F0]+([F0@np.where(abs(z_)<1e-10,0,z_).T for z_ in Z] if Z is not None else []),axis=1)
      arr[f'R{len(meta)}']=np.rint(Fj*2.**SH).astype(np.int64); meta.append([b,x4])
    r0=c-Ap.T@np.concatenate(Xp); l0=np.linalg.lstsq(Bm0.T.toarray(),r0,rcond=1e-10)[0]; res=r0-Bm0.T@l0; du=c0-np.concatenate(Xp)@np.concatenate([b[4][np.triu_indices(b[2])[0]*b[2]+np.triu_indices(b[2])[1]]*np.where(np.equal(*np.triu_indices(b[2])),1.,np.sqrt(2.)) for b in bl])+l0@Bb0
    np.savez_compressed(fn,cell=np.array(ce),a=np.array(a4,dtype=np.int64),blocks=np.array(meta,dtype=np.int64),lam=np.rint(l0*2.**SH).astype(np.int64),**arr)
    nt=len(recs); w_=wt[len(bl0):]; keep=sorted(sorted(range(nt),key=lambda i:-w_[i])[:3*len(keys)*2]) if nt else []; seed=dict(recs=[recs[i] for i in keep]); pickle.dump(seed,open(OUT+'/seed.pkl','wb'))
    print('CELL',ce,'need %.4f'%(16*ce[0]/math.pi),'dual %.5f |r|_1 %.5f estimate %.5f'%(-du,abs(res).sum(),-du+abs(res).sum()),'size %.1f MB'%(os.path.getsize(fn)/1e6),'t %.0f'%(time.time()-t0),flush=True)
if __name__=='__main__': main()
~~~~

### 2026-12-24T04:30:13Z output

~~~~
"""cellrun5.py: certificates on wide cells by the corner method.
The energy-entropy expressions are affine in (T,mu).  Solve the relaxation at the centre, keep its energy-entropy vectors, and find for each corner of
the cell squares and commutators that complete the identity.  The bound is then valid on the whole cell, by interpolation of the four identities.
usage: cellrun5.py CONF OUT a4096 "T1,T2,m1,m2[,T0,mu0];..." rounds iters     CONF = JSON file {st,CH,X5,tag,xs,X0}
Resumable: finished cells are skipped; the state after each round is kept in OUT/mid_*.pkl; the tangents of the last centre start the next one, or the whole state in the file named by the variable SEED."""
import sys,os,json,pickle,math,time
from dr import *
from dr3 import more5
from solve2 import Prob
from fastblock import Key
import kms
SH=34; QC=1<<24; ETA=1e-9; up=lambda v:math.ceil(v*QC)/QC
def cblock(H_,m,T,mu,Z,x0):                                    # mu = ch*mu; matrix form at one point, coefficients of the checker
  G,Cc,R=[H_[q] for q in 'GCR']; one=np.eye(m); w0=WN[0]; c=x0-ETA+w0; ex=math.exp(x0); O=Cc*.5+up(mu-T*c)*G+up(T*w0*ex)*R
  for s,w,z in zip(SN[1:],WN[1:],Z):
    z=np.where(abs(z)<1e-10,0,z); y=one-z; k=lambda a:sp.csr_matrix(np.kron(a.T,a.T)); zz=k(z); O=O+up(T*w/s)*(k(y)@G)+up(-T*w)*(zz@G)+up(T*w*ex)*(zz@R)
  return O
def pull(H_,Fj,T,mu,x0):                                       # the functional sum_f E(f; z) over the monomials
  g=lambda a:(a.T@a).ravel(); f=Fj[:,0]; Y=g(f); ex=math.exp(x0)
  if Fj.shape[1]==1: return H_['C'].T@Y*.5+up(mu-T*(1+x0-ETA))*(H_['G'].T@Y)+up(T*ex)*(H_['R'].T@Y)
  w0=WN[0]; a=up(mu-T*(x0-ETA+w0))*Y; b=up(T*w0*ex)*Y
  for j,(s,w) in enumerate(zip(SN[1:],WN[1:])): z=Fj[:,1+j]; gz=g(z); a=a+up(T*w/s)*g(f-z)+up(-T*w)*gz; b=b+up(T*w*ex)*gz
  return H_['C'].T@Y*.5+H_['G'].T@a+H_['R'].T@b
def tri(b): ii,jj=np.triu_indices(b[2]); return ii,jj,np.where(ii==jj,1.,np.sqrt(2.)),ii*b[2]+jj
def psd(X,off,q,b):
  ii,jj,w,_=tri(b); v=X[off[q]:off[q+1]]/w; m=b[2]; Y=np.zeros((m,m)); Y[ii,jj]=v; Y[jj,ii]=v; e,Q=np.linalg.eigh(Y); e=np.maximum(e,0); k=e>1e-9*max(1e-3,e.max()); return e[k],Q[:,k]
def main():
  cf=json.load(open(sys.argv[1])); OUT=sys.argv[2]; a4=int(sys.argv[3]); cells=[tuple(map(float,c.split(','))) for c in sys.argv[4].split(';')]; rounds,iters=int(sys.argv[5]),int(sys.argv[6]); os.makedirs(OUT,exist_ok=True)
  tag=cf['tag']+'_%d'%os.getpid(); xs=cf.get('xs',[-6,-4,-2,0,2,4,6]); X0=cf.get('X0',[-2,0,2]); al=a4/4096; os.environ['X5']=repr(cf.get('X5',[])); os.environ['L5']=repr(cf.get('L5',[])); st=cf['st']
  SEC=comp({**SETS[st[0]],**eval(st[1:] or '{}')}); AUX=charged(*eval(cf['CH'])); more5(SEC,A
[... 15466 characters omitted ...]
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,F(0))+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      else: out[k]=f
    return out
  for x in rel:
    r=reduce(x)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  full={}
  for k in range(len(mons)): full[k]=reduce({k:1})
  free=[k for k in range(len(mons)) if k not in piv]
  if verbose: print('monomials',len(mons),'independent moments',len(free),'blocks',[(q[0],q[1],len(q[2])) for q in bl],f'{time.time()-t0:.0f}s',flush=True)
  return dict(blocks=[q[:3] for q in bl],types=[q[3] for q in bl],trip=trip,mons=mons,full=full,free=free,tag=tag)
def mid(P,m):  # id of a monomial already in canonical form somewhere
  if not hasattr(mid,'c') or mid.c[0] is not P: mid.c=(P,{k:i for i,k in enumerate(P['mons'])})
  best=None
  for hc in(0,1):
    for g in range(NG):
      for f in(0,1):
        q=[(o[0]^hc,o[1]^f,*g_(g,o[2:])) for o in (m[::-1] if hc else m)]
        if q: a=min(o[2] for o in q); b=min(o[3] for o in q); q=[(o[0],o[1],o[2]-a,o[3]-b) for o in q]
        s=1
        for i in range(1,len(q)):
          j=i
          while j>0 and key(q[j])<key(q[j-1]): q[j],q[j-1]=q[j-1],q[j]; s=-s; j-=1
        if tuple(q) in mid.c[1]: return mid.c[1][tuple(q)],s
  return None
~~~~

### 2026-12-24T04:30:13Z output

~~~~
#!/usr/bin/env python3
"""Exact check of upper bounds kappa_Q on the dressed kinetic density Q = K_1 + K_2 + D_11 + D_22 in Gibbs states of the square-lattice
Hubbard model H - mu N, hopping 1, U = 8, for all (T, mu) in the cells of a cover.                usage: check_dressed.py CERTDIR [CERTDIR ..]

D_11 = -2a [B^,J] + a^2 [B^,[H,B]], B = sum_s (c+_0s c_1s + h.c.)(n_1,-s - n_0,-s), J = sum_s (c+_0s c_1s - c+_1s c_0s) on the bond (0,e_1),
B^ = sum of all translates of B.  The program computes these commutators itself.  D_22 is the rotated copy.  Only a is read from the file.
All files k_*.npz must have the same temperature strip [T1,T2] and the same a.  A file covers a cell [T1,T2] x [m1,m2] (m1 = -99 means -infinity).
For each corner (T_c,mu_c) of the cell the program verifies in integer arithmetic the operator identity
  -Q = sum of squares + sum of energy-entropy expressions at (T_c,mu_c) + sum_A lam_A [H,A] + r_1 + sum_m r_m m
up to translations, D4, spin rotations, spin flip and complex conjugation; kappa_c = -r_1 + sum |r_m|.
Squares: vectors f, operators P = sum_g chi(g) g(f.O), P+P >= 0.
Energy-entropy expressions: vectors f, z_1..z_n and a number x.  With [N,O] = -ch O, B = f.O, B_j = z_j.O (each summed over the group)
  <B+[H,B]> + ch mu <B+B> - T Lambda_x(B; B_1..B_n) >= 0                                                                      (Lemma 1)
  = <B+[H,B]> + (ch mu - T(x-eta+w_0)) <B+B> + T w_0 e^x <BB+> + sum_j ( T w_j/s_j <(B-B_j)+(B-B_j)> - T w_j <B_j+B_j> + T w_j e^x <B_jB_j+> ).
The program replaces each coefficient by a rational number that is not smaller; every coefficient multiplies a square.  The vectors and x of the
energy-entropy expressions are the same at all corners, and the expressions are affine in (T,mu).  So at (T,mu) = sum_c p_c (T_c,mu_c) the sum of
the identities with weights p_c gives <Q> <= sum_c p_c kappa_c.  A cell without lower end has the two corners at m2 and only operators that lower N.
A corner counts if 0 < kappa_c < 16 T_c/pi.
Lemma 1 needs ln(1/r) + eta >= w_0(1-r) + sum_j w_j (1-r)/(1-s_j+s_j r) for all r > 0; the program proves this for its constants."""
import sys,os,json,time,math,glob,numpy as np
from fractions import Fraction as F
if not __debug__: sys.exit('do not run with -O')
LIM=9                                                           # largest coordinate in ops.json; keys hold coordinates up to 63, see orb and the test in canon
t0=time.time(); SH=34; QB=24; QC=1<<QB; AQ=4096
class Bad(Exception): pass
def need(c,msg):
  if not c: raise Bad(msg)
# ---------------------------------------------------------------- algebra.  orbital = ((x+64)<<8 | (y+64)<<1 
[... 24766 characters omitted ...]
 | λ = 1.01541 from the hot corner | yes |
| one cell of type c | λ = 1.06103 from T_1 | yes |
| a = 200 only in a complete strip outside the chain | angular bound with 200 | yes (conservative) |

This run used the four norm sums printed by `angular.py` (12.000003, 8.000004, 212.384273, 195.473432) so that it needs no computation (`tests2/t_cover_light.py`, 2 seconds). The version that calls `angular.pieces()` itself, and with it the new test that the pieces add up, did not get a core (`tests2/t_cover.py`); see the note at the end.

## 3. `text/proof_draft.md`

| Point of my first report | In the draft | Correct |
|---|---|---|
| D1, R_4 | three facts, linear growth of the ad_X eigenvalue, the three regions of sites | yes |
| D2, eigenbasis in the sector | Section 2 (i) | yes |
| D3, one rule for the angular condition | "The condition", Section 2 | yes, apart from T1 |
| D4, fixed N with the dressed operators | Step 1 (H_b − H = q² × …), Step 4 (density 0 and 2), Step 5 (mean of Q unchanged, θ(Q) = Q) | yes |
| D5, μ > 4 | "Cover", Section 4: θ(X) = −X + const, θ(Y) = −Y, θ(W) = W, θ(H_b − μN) = H_b − (8−μ)N + const | yes, re-derived |
| M1, scalar inequality | (7′), and the remark that the program uses the weaker form | yes |
| M2, same polynomial | Step 3 | yes |
| C1, cell without lower end | Section 4 | yes |
~~~~

### 2026-12-24T04:30:13Z output

~~~~
// Moment matrices of operators on the infinite square lattice.
// stdin:  nblocks; per block: nchar g-list (indices of D4 elements with character), nops; per op: nterms; per term: coef k then k ops (type spin x y)
// Entry (i,j) = sum_g chi(g) omega(O_i^dagger g(O_j)), i<=j.  Output binary triplets block,i,j,id,coef (int32) and the monomial list.
#include <cstdio>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <cstdint>
#include <cstring>
#include <string>
#include <map>
#include <cstdlib>
using namespace std;
struct Op{int8_t t,s,x,y;};              // t=0 creation, 1 annihilation; s=0 up, 1 down
typedef vector<Op> Mon; struct Term{int c;Mon m;}; typedef vector<Term> Poly;
static inline int key(const Op&o){return (o.t<<20)|((o.x+64)<<12)|((o.y+64)<<4)|o.s;}   // creations first, then annihilations, each by site then spin
static int G[8][4]={{1,0,0,1},{-1,0,0,1},{1,0,0,-1},{-1,0,0,-1},{0,1,1,0},{0,-1,1,0},{0,1,-1,0},{0,-1,-1,0}};
static int NG=8;
static Op act(int g,Op o){int x=o.x,y=o.y;o.x=G[g][0]*x+G[g][1]*y;o.y=G[g][2]*x+G[g][3]*y;return o;}
struct K{uint64_t w[7];bool operator==(const K&o)const{return !memcmp(w,o.w,sizeof w);}};
struct HK{size_t operator()(const K&k)const{uint64_t h=1469598103934665603ull;for(int i=0;i<7;i++){h^=k.w[i];h*=1099511628211ull;h^=h>>29;}return h;}};
static K pack(const Mon&m){K k;memset(&k,0,sizeof k);uint8_t b[56]={0};int n=m.size();b[0]=n;for(int i=0;i<n;i++){b[1+3*i]=(m[i].t<<1|m[i].s)+1;b[2+3*i]=m[i].x+64;b[3+3*i]=m[i].y+64;}memcpy(k.w,b,56);return k;}
static int sortm(Mon&m){int s=1;for(size_t i=1;i<m.size();i++)for(size_t j=i;j>0&&key(m[j])<key(m[j-1]);j--){swap(m[j],m[j-1]);s=-s;}
  for(size_t i=1;i<m.size();i++)if(key(m[i])==key(m[i-1]))return 0;return s;}
static void shift(Mon&m){int a=99,b=99;for(auto&o:m){a=min<int>(a,o.x);b=min<int>(b,o.y);}for(auto&o:m){o.x-=a;o.y-=b;}}
unordered_map<K,pair<int,int>,HK> cache; unordered_map<K,int,HK> ids; vector<Mon> mons;
static pair<int,int> canon(Mon m){       // m sorted; returns (id,sign), sign 0 if the expectation vanishes by symmetry
  shift(m); K k0=pack(m); auto it=cache.find(k0); if(it!=cache.end())return it->second;
  Mon best;int bs=0;bool zero=false;vector<int> kb;
  for(int hc=0;hc<2;hc++)for(int g=0;g<NG;g++)for(int f=0;f<2;f++){
    Mon q=m; if(hc){reverse(q.begin(),q.end());for(auto&o:q)o.t^=1;} for(auto&o:q){o=act(g,o);o.s^=f;} shift(q);int s=sortm(q);
    vector<int> kk;for(auto&o:q)kk.push_back(key(o));
    if(best.empty()||kk<kb){best=q;bs=s;kb=kk;zero=false;}else if(kk==kb&&s!=bs)zero=true;}
  pair<int,int> r; if(m.empty()){best=m;bs=1;}
  if(zero)r={-1,0};else{K kq=pack(best);auto f=ids.fin
[... 20002 characters omitted ...]
}; et=sum(co[q]*w_ for q,(i,sg,w_) in H1.items())
          sG=2*np.mean(-f*np.log(f)-(1-f)*np.log(1-f)); s_=lambda v:2*sum(co[q]*(w_*w_).mean()*sg*v(i) for q,(i,sg,w_) in H1.items()); k0=2*np.mean(np.log1p(np.exp(-et))); ro=mid(P,((0,0,0,0),(1,0,0,0)))[0]
          row=(Kx[0]+Ky[0]-8*vec[1])/T+2*mu/T*np.asarray(Ex[ro].todense()).ravel()+s_(lambda i:np.asarray(Ex[i].todense()).ravel()); cst=(Kx[1]+Ky[1]-8*cs[1])/T+2*mu/T*const[ro]+s_(lambda i:const[i])+k0-PL/T
          H_=-(ev(Kx)+ev(Ky))+8*(vec[1]@z+cs[1])-2*mu*val[ro]; print('   entropy needed %.3f, Gaussian bound %.3f, new cut value %.3f'%((PL+H_)/T,sG,row@z+cst),flush=True); sc=1/np.linalg.norm(row); extra.append(['th','A1',1,sp.csr_matrix(row[None,:]*sc),np.array([cst*sc]),np.array([1.])])
        if rd==rounds: continue
        for base,ir in keys:
          m=H[base,ir,'m']; G_,R=[(H[base,ir,q]@val).reshape(m,m) for q in 'GR']; ch={'a':1,'c':-1}.get(base[0],0); e=2e-4*np.trace(G_+R)/m
          for x0 in X0:
            Z=tang(G_+e*np.eye(m),R+e*np.eye(m),x0,0); O=mblock(H[base,ir,'G'],H[base,ir,'C'],H[base,ir,'R'],m,T,mu,ch,Z,x0)
            dg=np.array(abs(O[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); O=sp.diags(sc)@O; extra.append(['mt',ir,m,(O@Ex).tocsr(),O@const,s])
if __name__=='__main__': main()
~~~~

### 2026-12-24T04:31:16Z tool call: Bash

~~~~
cd HOME cat t1.py t2.py t3.py t4.py t5.py dq.py fastblock.py; cat conf_test.json; ls ../../ ../../sf ../../dr | head -80; ls HOME 2>/dev/null; sed -n 80,168p ../../review_E/REVIEW2.md; cat ../../review_F/FINAL.md
~~~~

### 2026-12-24T04:31:17Z tool call: Bash

~~~~
cd HOME tail -60 log.md; ls done | head -30; ls qz qp q | head -60; grep -h "MID\|CORNER\|CELL4" qz/*.log done/*.log qp/*.log 2>/dev/null | head -120; free -m; nproc; uptime
~~~~

### 2026-12-24T04:31:17Z output

~~~~
<persisted-output>
Output too large (30.5KB). Full output saved to: HOME

Preview (first 2KB):
import sys; from solve import *
ball=lambda r:[(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if abs(x)+abs(y)<=r]
n1=lambda p:abs(p[0])+abs(p[1])
def fam(R1,R3,R2,quartet=False,ext=0):
  S={}
  d=[c1(z) for z in ball(R1)]+[Ec(x,y,z) for x in ball(R3) for y in ball(R3) for z in ball(R3) if n1(x)+n1(y)+n1(z)<=R3]
  S['a1/2']=d; S['c1/2']=[conj(p) for p in d]
  if quartet:
    q=[quart(x,y,z) for x in ball(R3) for y in ball(R3) for z in ball(R3) if n1(x)+n1(y)+n1(z)<=R3 and y<z]; S['a3/2']=q; S['c3/2']=[conj(p) for p in q]
  pr=[(x,y) for x in ball(R2) for y in ball(R2) if n1(x)+n1(y)<=R2]
  S['n0']=[one()]+[E1(x,y) for x,y in pr]; S['n1']=[T1(x,y) for x,y in pr]
  S['p0']=[D0(x,y) for x,y in pr if x<=y]; S['p1']=[D1(x,y) for x,y in pr if x<y]; S['q0']=[conj(p) for p in S['p0']]; S['q1']=[conj(p) for p in S['p1']]
  return S
if __name__=='__main__':
  a=list(map(int,sys.argv[1].split(','))); P=make(fam(a[0],a[1],a[2],quartet=len(a)>3 and a[3]>0),'t'+sys.argv[1].replace(',','_')); B=assemble(P); print('assembled',sum(b[3].nnz for b in B[0]),flush=True)
  r=admm(*B[:3],iters=int(sys.argv[2]),gpu=len(sys.argv)>3,verbose=int(sys.argv[2])//8//20*20)
  print(sys.argv[1],{k:v for k,v in r.items() if k in('primal','dual','lb','it','t')})
from t1 import *
def tup(k,R): 
  out=[]
  def rec(t,r):
    if len(t)==k: out.append(tuple(t)); return
    for p in ball(r): rec(t+[p],r-n1(p))
  rec([],R); return out
def base(R1=4,R3=3,R2=3): return fam(R1,R3,R2)
def run(name,S,it=1500,**k):
  P=make(S,name,verbose=False); B=assemble(P); r=admm(*B[:3],iters=it,verbose=200,**k); print(name,'max block',max(b[2] for b in B[0]),'moments',len(B[1]),f"primal {r['primal']:.5f} dual {r['dual']:.5f} lb {r['lb']:.5f} it {r['it']} t {r['t']:.0f}",flush=True); return P,B,r
if __name__=='__main__':
  w=sys.argv[1]
  if w=='base': run('b433',base())
  if w=='R2': run('b434',base(4,3,4))
  if w=='R1': run('b633',base(6,3,3))
  if w=='EE':
    for R in (1,2):
...
</persisted-output>
~~~~

### 2026-12-24T04:31:17Z output

~~~~
2. *Density 7/8 only.* Possible in the grand canonical ensemble. Not chosen as main route: (i) with the dressing the hardest μ is 1 to 2, exactly where density 7/8 sits, so the restriction saves little; (ii) the relaxation allows n = 0.73 at μ = 2, where the true density is about 0.93, so certified brackets of μ would be wide; (iii) at fixed N the local chemical potential of a limit state is not known a priori, all μ are needed. Kept as fallback.
3. *Slack.* The present certificates already use several x per block (eleven nodes in the search). The matrix form was missing. It was added with rigorous tangents (Gauss-Radau form of the logarithm): at the old optimum its lowest eigenvalue was -4.7, that is strongly violated. Gain 0.013 to 0.03 for μ <= 2, 0.05 at μ = 4. Why κ hardly moves with T: the true kinetic energy hardly moves either (1.206(20) at T = 0.25 against 1.215 at T = 0 for n near 0.6). The relaxed states have too much hopping and double occupancy. At μ = 3 and 4 they also violate the pressure: with a lower bound 4.50 for the pressure at μ = 4 (Monte Carlo 4.59) they would need an entropy of 1.27 per site, but their momentum distribution allows 0.71. Adding this as a linear constraint gained only 0.003 to 0.004 in κ_Q at μ = 3, 4 and nothing at μ = 2, so it is not used.
4. *Fixed N.* Regularity of Z_N is not needed. See `fixedN.md`: a limit state for neutral operators, then one chemical potential from products with far-away operators.
5. *Below the floor.* The dressing is the paramagnetic term, with an explicit operator instead of a Falk-Bruch bound. The exact cluster values in point 1 are the test asked for: kinetic energy, best one-operator cost, best cost with all 24 two-body operators on 2×2 and 3×1.

## Tests today (floating point)

All with the relaxation of the present package plus the matrix form, T = 0.25, density free. Solver values primal/dual; the true optimum of the relaxation is near them, neither is a certificate.

- *Undressed*: μ = 1: 1.361/1.358, with the matrix form 1.348/1.345; μ = 3: 1.411/1.404 → 1.372/1.359; μ = 0, more charged operators: 1.335/1.332 → 1.314/1.311.
- *Dressed, one operator*, amplitude 0.025 to 0.04: table in PLAN.md. Small set S does not bound the double commutator, set M does.
- *What helps* (μ = 2, no matrix form, base 1.348/1.340): products c†c·cc of spread one 1.341/1.331; five-fermion operators 1.345/1.336; c†cc of spin 3/2 1.348/1.340; ccc 1.347/1.340; c†c†cc 1.347/1.339; set L 1.333/1.325. Energy-entropy inequality for all neutral operators on a bond (μ = 1.5): no gain (1.321/1.311 against 1.320/1.310).
- *Without the D4 average* the dressed cost at a fixed direc
[... 25116 characters omitted ...]
.319 mu 0.25 need 1.6247 primal/dual 1.24151/1.24142 |r|_1 0.00016 estimate 1.24158 margin 0.38308 t 4025
CORNER T 0.319 mu 0.75 need 1.6247 primal/dual 1.24736/1.24712 |r|_1 0.00014 estimate 1.24726 margin 0.37740 t 4109
CELL4 (0.25, 0.319, 0.25, 0.75) a -160 margin 0.02477 size 1.8 MB t 4109
MID T 0.25 mu 2.6 a -160 round 0 blocks 194 kappa 1.1966/1.1866 K 1.2754 L 1.658 M 33.20 n 0.8360 D 0.0555 t 1457
CORNER T 0.25 mu 2.25 need 1.2732 primal/dual 1.20233/1.20127 |r|_1 0.00025 estimate 1.20151 margin 0.07173 t 1898
CORNER T 0.25 mu 3 need 1.2732 primal/dual 1.17963/1.17746 |r|_1 0.00032 estimate 1.17778 margin 0.09546 t 2005
CORNER T 0.319 mu 2.25 need 1.6247 primal/dual 1.19237/1.19150 |r|_1 0.00026 estimate 1.19175 margin 0.43290 t 2114
CORNER T 0.319 mu 3 need 1.6247 primal/dual 1.17714/1.17514 |r|_1 0.00022 estimate 1.17536 margin 0.44930 t 2211
CELL4 (0.25, 0.319, 2.25, 3.0) a -160 margin 0.07173 size 2.0 MB t 2211
MID T 0.25 mu 3.5 a -160 round 0 blocks 194 kappa 1.1888/1.1791 K 1.2700 L 1.725 M 35.12 n 0.9233 D 0.0853 t 1108
               total        used        free      shared  buff/cache   available
Mem:           52201       23957        2659        5922       32036       28244
Swap:          16384        2251       14132
32
 23:31:17 up 19 days, 10:27, 23 users,  load average: 17.51, 17.93, 19.71
~~~~

### 2026-12-24T04:31:38Z tool call: Bash

~~~~
mkdir -p HOME cd HOME cat > ed8.py <<'E'
"""8-site torus (2,2),(2,-2): <Q>/site and <K>/site per sector (Nu,Nd), then in the ensemble (mu,h).  Floating point, random vectors for large sectors."""
import numpy as np,scipy.sparse as sp,itertools,sys,pickle,time
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
T=float(sys.argv[1]); a=-160/4096; U=8.; rng=np.random.default_rng(1)
idx={};sites=[]
def red(x,y):
  for i in range(-4,5):
    for j in range(-4,5):
      u,v=x+2*i+2*j,y+2*i-2*j
      if 0<=u<4 and 0<=v<2: return u,v
for x in range(4):
  for y in range(2):
    r=red(x,y)
    if r not in idx: idx[r]=len(sites); sites.append(r)
S=len(sites); assert S==8
nb=lambda i,d:idx[red(sites[i][0]+d[0],sites[i][1]+d[1])]
def onespin(n):
  st=[sum(1<<i for i in c) for c in itertools.combinations(range(S),n)]; ix={s:k for k,s in enumerate(st)}
  def hop(i,j):                                                   # c+_i c_j
    R=[];C=[];V=[]
    for k,s in enumerate(st):
      if s>>j&1:
        t=s^(1<<j); sg=bin(t&((1<<j)-1)).count('1')
        if not t>>i&1: sg+=bin(t&((1<<i)-1)).count('1'); R.append(ix[t|1<<i]);C.append(k);V.append((-1)**sg)
    return sp.csr_matrix((V,(R,C)),shape=(len(st),)*2,dtype=float)
  num=[sp.diags([float(s>>i&1) for s in st]).tocsr() for i in range(S)]
  return st,hop,num
O={n:onespin(n) for n in range(S+1)}
def sector(nu,nd):
  su,hu,mu_=O[nu]; sd,hd,md=O[nd]; Iu=sp.identity(len(su)); Id=sp.identity(len(sd)); H=sum(sp.kron(mu_[i],md[i]) for i in range(S))*U; K=[];B=[];J=[]
  for d in ((1,0),(0,1)):
    k=b=j_=0
    for i in range(S):
      j=nb(i,d); fu,fd=hu(i,j),hd(i,j); hu_=fu+fu.T; hd_=fd+fd.T; k=k+sp.kron(hu_,Id)+sp.kron(Iu,hd_); j_=j_+sp.kron(fu-fu.T,Id)+sp.kron(Iu,fd-fd.T); b=b+sp.kron(hu_,md[j]-md[i])+sp.kron(mu_[j]-mu_[i],hd_)
    K.append(k.tocsr());B.append(b.tocsr());J.append(j_.tocsr())
  H=(H-K[0]-K[1]).tocsr(); com=lambda x,y:x@y-y@x
  L=sum(com(B[m],J[m]) for m in (0,1)); M=sum(com(B[m],com(H,B[m])) for m in (0,1)); Kt=K[0]+K[1]; Q=Kt-2*a*L+a*a*M; n=H.shape[0]; beta=1/T
  if n<=800:
    e,v=eigh(H.toarray()); w=np.exp(-beta*(e-e[0])); f=lambda X:float((w*np.einsum('ij,ij->j',v,X@v)).sum()/w.sum()); return e[0]-T*np.log(w.sum()),f(Kt)/S,f(Q)/S,f(L)/S,f(M)/S
  R=40; X=rng.choice([-1.,1.],(n,R)); e0=-30.; Y=expm_multiply(-beta/2*(H-e0*sp.identity(n)),X); z=(Y*Y).sum(); f=lambda A:float((Y*(A@Y)).sum()/z); return e0-T*np.log(z/R),f(Kt)/S,f(Q)/S,f(L)/S,f(M)/S
res={}; t0=time.time()
for nu in range(S+1):
  for nd in range(nu+1):
    if nu+nd<=S: res[nu,nd]=sector(nu,nd); print(nu,nd,'F %.4f K %.4f Q %.4f L %.3f M %.2f'%res[nu,nd],'t %.0f'%(time.time()-t0),flush=True)
pickle.dump(res,open(f'ed8_{T}.pkl','wb'))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; time timeout 118 nice -n 10 python ed8.py 0.25
~~~~

### 2026-12-24T04:31:45Z output

~~~~
0 0 F 0.0000 K 0.0000 Q 0.0000 L 0.000 M 0.00 t 0
1 0 F -4.0000 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 0
1 1 F -7.4648 K 0.9678 Q 0.9678 L -0.000 M 0.00 t 0
2 0 F -4.4479 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 0
2 1 F -7.4935 K 0.9342 Q 0.9224 L -0.215 M 3.23 t 0
2 2 F -7.4514 K 0.9005 Q 0.8479 L -0.860 M 9.62 t 1
3 0 F -4.6770 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 1
3 1 F -7.2681 K 0.8967 Q 0.8710 L -0.460 M 6.71 t 1
3 2 F -7.1421 K 0.8622 Q 0.7684 L -1.516 M 16.14 t 1
3 3 F -6.6364 K 0.8223 Q 0.6642 L -2.514 M 25.10 t 2
4 0 F -4.7489 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 2
4 1 F -6.8308 K 0.8526 Q 0.8108 L -0.735 M 10.27 t 2
4 2 F -6.5246 K 0.8162 Q 0.6787 L -2.204 M 22.70 t 3
4 3 F -5.5561 K 0.7469 Q 0.5158 L -3.638 M 34.81 t 3
4 4 F -3.9832 K 0.7315 Q 0.2225 L -7.861 M 68.91 t 4
5 0 F -4.6770 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 4
5 1 F -6.1680 K 0.7987 Q 0.7372 L -1.058 M 13.85 t 5
5 2 F -5.4470 K 0.7444 Q 0.5574 L -2.972 M 29.56 t 5
5 3 F -3.7905 K 0.7181 Q 0.2636 L -7.049 M 63.11 t 5
6 0 F -4.4479 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 5
6 1 F -5.1099 K 0.7199 Q 0.6317 L -1.473 M 17.60 t 5
6 2 F -3.3566 K 0.7070 Q 0.3874 L -5.052 M 49.21 t 6
7 0 F -4.0000 K 0.5000 Q 0.5000 L 0.000 M 0.00 t 6
7 1 F -2.6239 K 0.7035 Q 0.5977 L -1.867 M 26.26 t 6
8 0 F 0.0000 K 0.0000 Q 0.0000 L 0.000 M 0.00 t 6

real	0m6.467s
user	0m4.979s
sys	0m1.432s
~~~~

### 2026-12-24T04:32:00Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('ed8.py').read()
s=s.replace("T=float(sys.argv[1]);","T=float(sys.argv[1]); TW=[float(v)*np.pi for v in sys.argv[2].split(',')];")
s=s.replace("for d in ((1,0),(0,1)):","for d,th in zip(((1,0),(0,1)),TW):")
s=s.replace("fu,fd=hu(i,j),hd(i,j); hu_=fu+fu.T; hd_=fd+fd.T;","p=np.exp(1j*th); fu,fd=p*hu(i,j),p*hd(i,j); hu_=fu+fu.conj().T; hd_=fd+fd.conj().T;")
s=s.replace("sp.kron(fu-fu.T,Id)+sp.kron(Iu,fd-fd.T)","sp.kron(fu-fu.conj().T,Id)+sp.kron(Iu,fd-fd.conj().T)")
s=s.replace("np.einsum('ij,ij->j',v,X@v)","np.einsum('ij,ij->j',v.conj(),X@v).real").replace("n<=800","n<=600").replace("R=40","R=12").replace("(n,R))","(n,R)).astype(complex)").replace("(Y*Y).sum()","(abs(Y)**2).sum()").replace("(Y*(A@Y)).sum()/z","(Y.conj()*(A@Y)).sum().real/z")
s=s.replace("print(nu,nd,'F %.4f K %.4f Q %.4f L %.3f M %.2f'%res[nu,nd],'t %.0f'%(time.time()-t0),flush=True)","None").replace("f'ed8_{T}.pkl'","f'tw_{T}_{sys.argv[2]}.pkl'")
open('ed8t.py','w').write(s+"print(sys.argv,time.time()-t0)\n")
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python
for t in .125,.125 .375,.125 .375,.375 .625,.125 .625,.375 .625,.625 .875,.125 .875,.375 .875,.625 .875,.875; do timeout 60 nice -n 10 $P ed8t.py 0.25 $t & wait; done 2>&1 | tail -12
~~~~

### 2026-12-24T04:33:18Z output

~~~~
['ed8t.py', '0.25', '.125,.125'] 7.432033538818359
['ed8t.py', '0.25', '.375,.125'] 6.628784418106079
['ed8t.py', '0.25', '.375,.375'] 6.907260417938232
['ed8t.py', '0.25', '.625,.125'] 7.538873910903931
['ed8t.py', '0.25', '.625,.375'] 5.426692485809326
['ed8t.py', '0.25', '.625,.625'] 6.999547243118286
['ed8t.py', '0.25', '.875,.125'] 7.940225601196289
['ed8t.py', '0.25', '.875,.375'] 5.395843029022217
['ed8t.py', '0.25', '.875,.625'] 8.351655006408691
['ed8t.py', '0.25', '.875,.875'] 7.797801494598389
~~~~

### 2026-12-24T04:33:27Z tool call: Bash

~~~~
cd HOME cat > map.py <<'E'
import pickle,glob,numpy as np,sys
T=.25; D=[]
for f in glob.glob('tw_0.25_*.pkl'):
  r=pickle.load(open(f,'rb')); a,b=f[8:-4].split(','); 
  full={}
  for (u,d),v in r.items():
    full[u,d]=full[d,u]=v
    # particle-hole: F(8-u,8-d)=F(u,d)+8*(8-u-d) per U ; same K,Q   (theta maps twist to itself: K,Q invariant)
  for (u,d),v in list(full.items()):
    if u+d<8: full[8-d,8-u]=(v[0]+8*(8-u-d),)+v[1:]
  D.append((1 if a==b else 2,full))
def Q(mu,h,k=2):
  s=w=0
  for g,full in D:
    ks=list(full); e=np.array([-(full[q][0]-mu*(q[0]+q[1])-h*(q[0]-q[1]))/T for q in ks]); p=np.exp(e-e.max()); p/=p.sum(); s+=g*p@np.array([[full[q][1],full[q][2],(q[0]+q[1])/8,(q[0]-q[1])/8] for q in ks]); w+=g
  return s/w
hs=[0,.25,.5,.75,1,1.25,1.5,2,3,4]
for lab,i in (('Q',1),('K',0),('n',2),('m',3)):
  print(lab,'h=',hs)
  for mu in (-3,-2,-1,-.5,0,.5,1,1.5,2,2.5,3,3.5,4): print('%5.1f '%mu,' '.join('%.3f'%Q(mu,h)[i] for h in hs))
E
python map.py
~~~~

### 2026-12-24T04:33:32Z output

~~~~
Q h= [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 4]
 -3.0  0.429 0.440 0.477 0.520 0.554 0.586 0.626 0.721 0.785 0.721
 -2.0  0.793 0.789 0.787 0.784 0.774 0.774 0.780 0.785 0.721 0.548
 -1.0  1.027 1.008 0.975 0.960 0.901 0.801 0.776 0.721 0.548 0.275
 -0.5  1.080 1.055 0.998 0.938 0.819 0.760 0.722 0.626 0.431 0.168
  0.0  1.097 1.070 0.990 0.871 0.750 0.679 0.627 0.548 0.275 0.054
  0.5  1.065 1.029 0.946 0.810 0.664 0.590 0.548 0.431 0.168 0.009
  1.0  0.969 0.956 0.899 0.744 0.589 0.509 0.432 0.275 0.054 0.001
  1.5  0.850 0.867 0.827 0.664 0.487 0.359 0.277 0.168 0.009 0.000
  2.0  0.712 0.736 0.696 0.540 0.348 0.235 0.171 0.054 0.001 0.000
  2.5  0.597 0.599 0.548 0.424 0.260 0.142 0.064 0.009 0.000 0.000
  3.0  0.562 0.552 0.494 0.385 0.229 0.093 0.023 0.002 0.000 0.000
  3.5  0.556 0.544 0.485 0.378 0.224 0.083 0.016 0.000 0.000 0.000
  4.0  0.555 0.543 0.484 0.377 0.223 0.081 0.015 0.000 0.000 0.000
K h= [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 4]
 -3.0  0.430 0.441 0.477 0.520 0.554 0.586 0.626 0.721 0.785 0.721
 -2.0  0.799 0.793 0.790 0.785 0.775 0.775 0.780 0.785 0.721 0.548
 -1.0  1.057 1.031 0.985 0.967 0.907 0.802 0.776 0.721 0.548 0.275
 -0.5  1.124 1.092 1.019 0.953 0.824 0.761 0.722 0.626 0.431 0.168
  0.0  1.157 1.124 1.031 0.896 0.757 0.681 0.627 0.548 0.275 0.054
  0.5  1.148 1.105 1.004 0.844 0.674 0.592 0.549 0.431 0.168 0.009
  1.0  1.097 1.061 0.975 0.790 0.604 0.512 0.433 0.275 0.054 0.001
  1.5  1.049 1.021 0.932 0.731 0.515 0.366 0.278 0.168 0.009 0.000
  2.0  1.011 0.978 0.865 0.655 0.396 0.247 0.173 0.054 0.001 0.000
  2.5  0.978 0.933 0.799 0.594 0.337 0.163 0.068 0.009 0.000 0.000
  3.0  0.967 0.916 0.777 0.576 0.322 0.121 0.028 0.002 0.000 0.000
  3.5  0.965 0.914 0.773 0.573 0.319 0.112 0.021 0.001 0.000 0.000
  4.0  0.965 0.913 0.773 0.573 0.319 0.111 0.020 0.000 0.000 0.000
n h= [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 4]
 -3.0  0.129 0.136 0.154 0.173 0.191 0.211 0.240 0.320 0.500 0.680
 -2.0  0.268 0.268 0.276 0.300 0.332 0.362 0.394 0.500 0.680 0.811
 -1.0  0.420 0.422 0.432 0.447 0.481 0.556 0.607 0.680 0.811 0.919
 -0.5  0.486 0.488 0.492 0.522 0.595 0.642 0.680 0.760 0.860 0.954
  0.0  0.554 0.565 0.595 0.641 0.682 0.722 0.760 0.811 0.919 0.985
  0.5  0.641 0.665 0.703 0.731 0.762 0.790 0.811 0.860 0.954 0.998
  1.0  0.755 0.768 0.785 0.800 0.815 0.833 0.860 0.919 0.985 1.000
  1.5  0.851 0.846 0.845 0.854 0.867 0.893 0.919 0.954 0.998 1.000
  2.0  0.928 0.917 0.909 0.916 0.927 0.940 0.954 0.985 1.000 1.000
  2.5  0.981 0.977 0.973 0.974 0.974 0.976 0.986 0.998 1.000 1.000
  3.0  0.997 0.996 0.996 0.996 0.995 0.995 0.998 1.000 1.000 1.000
  3.5  1.000 0.999 0.999 0.999 0.999 0.999 1.000 1.000 1.000 1.000
  4.0  1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000
m h= [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 4]
 -3.0  0.000 0.067 0.123 0.162 0.187 0.210 0.239 0.320 0.500 0.680
 -2.0  0.000 0.101 0.153 0.215 0.292 0.349 0.390 0.500 0.680 0.811
 -1.0  -0.000 0.119 0.260 0.320 0.398 0.542 0.606 0.680 0.811 0.919
 -0.5  0.000 0.123 0.279 0.388 0.554 0.637 0.679 0.760 0.860 0.954
  0.0  -0.000 0.143 0.328 0.505 0.648 0.716 0.760 0.811 0.919 0.985
  0.5  -0.000 0.209 0.407 0.575 0.721 0.783 0.810 0.860 0.954 0.998
  1.0  0.000 0.274 0.450 0.621 0.765 0.823 0.858 0.919 0.985 1.000
  1.5  -0.000 0.286 0.469 0.645 0.797 0.879 0.917 0.954 0.998 1.000
  2.0  -0.000 0.261 0.476 0.665 0.836 0.921 0.950 0.985 1.000 1.000
  2.5  -0.000 0.237 0.477 0.673 0.847 0.940 0.979 0.997 1.000 1.000
  3.0  0.000 0.231 0.476 0.674 0.844 0.948 0.989 0.999 1.000 1.000
  3.5  -0.000 0.230 0.476 0.674 0.843 0.950 0.991 1.000 1.000 1.000
  4.0  -0.000 0.230 0.476 0.674 0.843 0.950 0.991 1.000 1.000 1.000
~~~~

### 2026-12-24T04:33:54Z tool call: Bash

~~~~
cd HOME cat t3.py t4.py dq.py | grep -v '^$' | cut -c1-900; cat conf_test.json; sed -n 1,40p t5.py | cut -c1-900; python3 cores.py status | tail -25
~~~~

### 2026-12-24T04:33:57Z output

~~~~
from t2 import *
def spread(t): 
  xs=sorted(p[0] for p in t); ys=sorted(p[1] for p in t); m=len(t)//2; return sum(abs(x-xs[m]) for x in xs)+sum(abs(y-ys[m]) for y in ys)
def setS(sel,Rb,R1=6,R2=3,m5=0):
  S=fam(R1,0,R2); B=ball(Rb); d=[Ec(x,y,z) for x in B for y in B for z in B if sel(x,y,z) and (x,y,z)!=((0,0),)*3]
  if m5: d+=[EEc(*t) for t in tup(5,m5)]
  S['a1/2']+=d; S['c1/2']+=[conj(p) for p in d]; print('Ec count',len(d)); return S
if __name__=='__main__':
  w=sys.argv[1]; it=int(sys.argv[2])
  sels={'A':(lambda x,y,z:(lambda s:s<=2 and max(n1(x),n1(y),n1(z))<=[5,4,3][s])(spread((x,y,z))),5),'A3':(lambda x,y,z:(lambda s:s<=3 and max(n1(x),n1(y),n1(z))<=[5,4,3,2][s])(spread((x,y,z))),5),
   'sp1c':(lambda x,y,z:spread((x,y,z))<=1,4),'S4':(lambda x,y,z:n1(x)+n1(y)+n1(z)<=4,4),
   'sp1':(lambda x,y,z:spread((x,y,z))<=1,2),'sp1b':(lambda x,y,z:spread((x,y,z))<=1,3),
   'sp2':(lambda x,y,z:spread((x,y,z))<=2,2),'sp2o':(lambda x,y,z:spread((x,y,z))<=2 and max(n1(x),n1(y),n1(z))<=2 and min(n1(x),n1(y),n1(z))<=1,2),
   'mx4':(lambda x,y,z:max(n1(x),n1(y),n1(z))<=2 and n1(x)+n1(y)+n1(z)<=4,2),'S3':(lambda x,y,z:n1(x)+n1(y)+n1(z)<=3,3),
   'z0':(lambda x,y,z:n1(z)<=1 and n1(x)<=2 and n1(y)<=2 and spread((x,y))<=1,2),
   'S5':(lambda x,y,z:n1(x)+n1(y)+n1(z)<=5,5)}
  s,R=sels[w]; run(w,setS(s,R),it,gpu=len(sys.argv)>3)
from t3 import *
import itertools
def msites(k,s): # k-tuples with spread<=s containing... canonical up to translation: first site of median at origin -> all tuples in ball(s) with spread<=s, translation-reduced
  B=ball(s); out={}
  for t in itertools.product(B,repeat=k):
    if spread(t)<=s:
      a=min(p[0] for p in t);b=min(p[1] for p in t); key=tuple((p[0]-a,p[1]-b) for p in t); out.setdefault(key,t)
  return list(out)
def shifted(k,s,ro):  # all translates with every site inside the ball ro (l1)
  T=[]
  for t in msites(k,s):
    for w in ball(ro+2*s):
      u=tuple((p[0]+w[0],p[1]+w[1]) for p in t)
      if max(n1(p) for p in u)<=ro: T.append(u)
  return sorted(set(T))
def comp(spec,R1=6,R2=3):
  """spec: dict family->[(spread,offset ball)], union"""
  S=fam(R1,0,R2)
  def add(names,f,k):
    pass
  F3={'Ec':(Ec,3,'a1/2'),'EEc':(EEc,5,'a1/2'),'quart':(quart,3,'a3/2'),'ED0':(ED0,4,'p0'),'ED1':(ED1,4,'p1'),'EE':(EE,4,'n0'),'TE':(TE,4,'n1'),'ccc':(ccc,3,'m3')}
  cj={'a1/2':'c1/2','a3/2':'c3/2','p0':'q0','p1':'q1','m3':'p3'}; cnt={}
  for nm,l in spec.items():
    f,k,sec=F3[nm]; T=set()
    for s,ro in l: T|=set(shifted(k,s,ro))
    x=[f(*t) for t in sorted(T)]; cnt[nm]=len(x); S.setdefault(sec,[]); S[sec]+=x
    if sec in cj: S.setdefault(cj[sec],[]); S[cj[sec]]+=[conj(p) for p in x]
  print('counts',cn
[... 4442 characters omitted ...]
t(w)*fixed[a]
        else: e[var[a]]=e.get(var[a],0)+v*float(w)
    e={a:v for a,v in e.items() if abs(v)>1e-12}
    if e: 
      i=len(b); b.append(-c)
      for a,v in e.items(): R.append(i);Cc.append(a);V.append(v)
    elif abs(c)>1e-12: print('inconsistent',r)
  return sp.csr_matrix((V,(R,Cc)),shape=(len(b),len(var))),np.array(b)
if __name__=='__main__':
  P=make(comp(eval(sys.argv[2])),sys.argv[1],verbose=False); bl,c,c0,var=assemble(P); rel=relations(P,4); Bm,Bb=assembleB(P,rel,var); print('rows',Bm.shape,flush=True)
  import gc; gc.collect(); r=admm(bl,c,c0,iters=int(sys.argv[3]),B=Bm,Bb=Bb,verbose=100,tmax=float(sys.argv[4]) if len(sys.argv)>4 else 1e9); np.savez(sys.argv[1]+'_X.npz',X=r['X'],z=r['z'],off=r['off']); print({k:v for k,v in r.items() if k in('primal','dual','lb','it','t')})
core cpus         use%  holder
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-24T04:34:58Z tool call: Bash

~~~~
mkdir -p HOME cd HOME cp ../../H6/release/search/*.py .; cp ../../H6/release/search/gen.cpp gen2.cpp
python3 - <<'E'
s=open('gen2.cpp').read()
s=s.replace("for(int f=0;f<2;f++){\n    Mon q=m;","for(int f=0;f<1;f++){\n    Mon q=m;"); assert "f<1" in s
i=s.index("  // close the monomial set under SU(2)"); j=s.index("  FILE*h=fopen(argv[3]")
new='''  // state with rotations about the z axis only; components of spin >= 2 set to zero: omega(ad_{S+}^2 A)=0 for every A with S_z=-2 obtained from a listed monomial
  FILE*r=fopen(argv[2],"w"); unordered_map<K,int,HK> seen;
  auto low=[](const Op&o){return (o.t==0&&o.s==0)||(o.t==1&&o.s==1);};      // S_z of this factor can be lowered
  for(size_t i=0;i<mons.size();i++){Mon m=mons[i];
    for(size_t p=0;p<m.size();p++)if(low(m[p]))for(size_t p2=p+1;p2<m.size();p2++)if(low(m[p2])){Mon A=m;A[p].s^=1;A[p2].s^=1;Mon As=A;if(!sortm(As))continue;shift(As);K k=pack(As);if(seen.count(k))continue;seen[k]=1;
      map<int,int> rel;for(size_t q=0;q<As.size();q++)for(size_t q2=q+1;q2<As.size();q2++){int sg=1;for(size_t w:{q,q2}){if(As[w].t==0&&As[w].s==1);else if(As[w].t==1&&As[w].s==0)sg=-sg;else sg=0;}if(!sg)continue;Mon B=As;B[q].s^=1;B[q2].s^=1;int s=sortm(B);if(!s)continue;auto c=canon(B);if(c.second)rel[c.first]+=sg*s*c.second;}
      for(auto it=rel.begin();it!=rel.end();)if(!it->second)it=rel.erase(it);else ++it;
      if(rel.size()){fprintf(r,"%zu",rel.size());for(auto&e:rel)fprintf(r," %d %d",e.first,e.second);fprintf(r,"\\n");}}}
  fclose(r);
'''
s=s[:i]+new+s[j:]; s=s.replace("after SU(2) closure","after closure"); open('gen2.cpp','w').write(s)
b=open('build.py').read()
b=b.replace("[f'{D}/gen',","[f'{D}/gen2',").replace("for f in(0,1):\n        q=[(o[0]^hc,o[1]^f","for f in(0,):\n        q=[(o[0]^hc,o[1]^f"); assert "for f in(0,)" in b
open('build.py','w').write(b)
E
g++ -O2 -o gen2 gen2.cpp && echo ok; sed -n 1,3p t2.py | cut -c1-200; grep -n "comp(" *.py | head
cat > cnt.py <<'E'
import sys,time
from dr import *
t0=time.time()
flip=lambda p:[(c,[(o[0],1-o[1],o[2],o[3]) for o in m]) for c,m in p]
def spinsets(SEC,AUX):
  S={};A={}
  for k,v in SEC.items():
    if k in('n0','p0','q0'): S[k]=v
    else: S[k+'|u']=v; S[k+'|d']=[flip(p) for p in v]
  for k,v in AUX.items(): A[k+'|u']=v; A[k+'|d']=[flip(p) for p in v]
  return S,A
if __name__=='__main__':
  st,CH=sys.argv[1],sys.argv[2]; S,A=spinsets(comp(SETS[st]),charged(*eval(CH))); P=make(S,'c'+st,verbose=False,aux=A,comm=commp); print('mons',len(P['mons']),'free',len(P['free']),'t %.0f'%(time.time()-t0))
  print([(b[0],b[1],len(b[2])) for b in P['blocks'] if b[1] in('A1','E') and ':G' not in b[0] and ':R' not in b[0]]); rel=relations(P,4); print('t %.0f'%(time.time()-t0))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ulimit -v 4000000; time timeout 118 nice -n 10 $P cnt.py M "(1,[(0,1),(1,1)])"
~~~~

### 2026-12-24T04:35:11Z output

~~~~
gen2.cpp: In function ‘int main(int, char**)’:
gen2.cpp:44:37: warning: ignoring return value of ‘int scanf(const char*, ...)’ declared with attribute ‘warn_unused_result’ [-Wunused-result]
   44 |   for(int b=0;b<nb;b++){int ty;scanf("%d",&ty);int ng;scanf("%d",&ng);vector<pair<int,int>> chi(ng);for(auto&c:chi)scanf("%d %d",&c.first,&c.second);int n;scanf("%d",&n);vector<Poly> O(ty==1?2*n:n);
      |                                ~~~~^~~~~~~~
gen2.cpp:44:60: warning: ignoring return value of ‘int scanf(const char*, ...)’ declared with attribute ‘warn_unused_result’ [-Wunused-result]
   44 |   for(int b=0;b<nb;b++){int ty;scanf("%d",&ty);int ng;scanf("%d",&ng);vector<pair<int,int>> chi(ng);for(auto&c:chi)scanf("%d %d",&c.first,&c.second);int n;scanf("%d",&n);vector<Poly> O(ty==1?2*n:n);
      |                                                       ~~~~^~~~~~~~
gen2.cpp:44:121: warning: ignoring return value of ‘int scanf(const char*, ...)’ declared with attribute ‘warn_unused_result’ [-Wunused-result]
   44 |   for(int b=0;b<nb;b++){int ty;scanf("%d",&ty);int ng;scanf("%d",&ng);vector<pair<int,int>> chi(ng);for(auto&c:chi)scanf("%d %d",&c.first,&c.second);int n;scanf("%d",&n);vector<Poly> O(ty==1?2*n:n);
      |                                                                                                                    ~~~~^~~~~~~~~~~~~~~~~~~~~~
gen2.cpp:44:161: warning: ignoring return value of ‘int scanf(const char*, ...)’ declared with attribute ‘warn_unused_result’ [-Wunused-result]
   44 |   for(int b=0;b<nb;b++){int ty;scanf("%d",&ty);int ng;scanf("%d",&ng);vector<pair<int,int>> chi(ng);for(auto&c:chi)scanf("%d %d",&c.first,&c.second);int n;scanf("%d",&n);vector<Poly> O(ty==1?2*n:n);
      |                                                                                                                                                            ~~~~^~~~~~~
gen2.cpp:45:31: warning: ignoring return value of ‘int scanf(const char*, ...)’ declared with attribute ‘warn_unused_result’ [-Wunused-result]
   45 |     for(auto&p:O){int nt;scanf("%d",&nt);p.resize(nt);for(auto&t:p){int k;scanf("%d %d",&t.c,&k);t.m.resize(k);for(auto&o:t.m){int a,s,x,y;scanf("%d %d %d %d",&a,&s,&x,&y);o={(int8_t)a,(int8_t)s,(int8_t)x,(int8_t)y};}}}
      |                          ~~~~^~~~~~~~
gen2.cpp:45:80: warning: ignoring return value of ‘int scanf(const char*, ...)’ declared with attribute ‘warn_unused_result’ [-Wunused-result]
   45 |     for(auto&p:O){int nt;scanf("%d",&nt);p.resize(nt);for(auto&t:p){int k;scanf("%d %d",&t.c,&k);t.m.resize(k);for(auto&o:t.m){int a,s,x,y;scanf("%d %d %d %d",&a,&s,&x,&y);o={(in
[... 2274 characters omitted ...]
[st]),tag,verbose=False,aux=charged(*CH),comm=commp); rel=relations(P,4); tr=np.fromfile(f"{D}/{tag}.bin",dtype=np.int32).reshape(-1,5); stt=np.searchsorted(tr[:,0],np.arange(len(P['blocks'])+1)); H={}
t4.py:16:def comp(spec,R1=6,R2=3):
t4.py:31:  run(name,comp(spec,**kw),it,gpu=False)
t5.py:17:  P=make(comp(eval(sys.argv[2])),sys.argv[1],verbose=False); bl,c,c0,var=assemble(P); rel=relations(P,4); Bm,Bb=assembleB(P,rel,var); print('rows',Bm.shape,flush=True)
counts {'Ec': 617}
mons 30827 free 23602 t 6
[('a1/2|u', 'A1', 118), ('a1/2|u', 'E', 175), ('a1/2|d', 'A1', 118), ('a1/2|d', 'E', 175), ('c1/2|u', 'A1', 118), ('c1/2|u', 'E', 175), ('c1/2|d', 'A1', 118), ('c1/2|d', 'E', 175), ('n0', 'A1', 25), ('n0', 'E', 32), ('n1|u', 'A1', 24), ('n1|u', 'E', 32), ('n1|d', 'A1', 24), ('n1|d', 'E', 32), ('p0', 'A1', 14), ('p0', 'E', 16), ('p1|u', 'A1', 10), ('p1|u', 'E', 16), ('p1|d', 'A1', 10), ('p1|d', 'E', 16), ('q0', 'A1', 14), ('q0', 'E', 16), ('q1|u', 'A1', 10), ('q1|u', 'E', 16), ('q1|d', 'A1', 10), ('q1|d', 'E', 16), ('a1/2e|u:C', 'A1', 10), ('a1/2e|u:C', 'E', 8), ('a1/2e|d:C', 'A1', 10), ('a1/2e|d:C', 'E', 8), ('c1/2e|u:C', 'A1', 10), ('c1/2e|u:C', 'E', 8), ('c1/2e|d:C', 'A1', 10), ('c1/2e|d:C', 'E', 8)]
stationarity relations 186 skipped (outside the moment set) 3762
t 10

real	0m10.726s
user	0m10.139s
sys	0m0.471s
~~~~

### 2026-12-24T04:35:44Z tool call: Bash

~~~~
cd HOME cat > hrun.py <<'E'
"""hrun.py: relaxation with mu_up = mu+h, mu_down = mu-h (no spin rotation symmetry; moments of spin 0 and 1).  Floating point.
usage: hrun.py CONF OUT a4096 "T,mu,h;..." rounds iters        blocks: every operator for spin up and spin down; triplets only in the combinations free of spin 2"""
import sys,os,json,pickle,math,time
from dr import *
from dr3 import more5
from solve2 import Prob
import kms
SH=34; QC=1<<24; ETA=1e-9; up=lambda v:math.ceil(v*QC)/QC
flip=lambda p:[(c,[(o[0],1-o[1],o[2],o[3]) for o in m]) for c,m in p]
SPIN0=('n0','p0','q0')
def spinsets(SEC,AUX):
  S={};A={}
  for k,v in SEC.items():
    if k in SPIN0: S[k]=v
    else: S[k+'|u']=v; S[k+'|d']=[flip(p) for p in v]
  for k,v in AUX.items(): A[k+'|u']=v; A[k+'|d']=[flip(p) for p in v]
  return S,A
def cblock(H_,m,T,mu,Z,x0):
  G,Cc,R=[H_[q] for q in 'GCR']; one=np.eye(m); w0=WN[0]; c=x0-ETA+w0; ex=math.exp(x0); O=Cc*.5+up(mu-T*c)*G+up(T*w0*ex)*R
  for s,w,z in zip(SN[1:],WN[1:],Z):
    z=np.where(abs(z)<1e-10,0,z); y=one-z; k=lambda a:sp.csr_matrix(np.kron(a.T,a.T)); zz=k(z); O=O+up(T*w/s)*(k(y)@G)+up(-T*w)*(zz@G)+up(T*w*ex)*(zz@R)
  return O
sg=lambda base:1 if base[0]=='a' else -1
spin=lambda base:1 if base.endswith('|u') else -1
class Model:
  def __init__(M,cf,al):
    tag=cf['tag']+'_%d'%os.getpid(); os.environ['X5']=repr(cf.get('X5',[])); os.environ['L5']=repr(cf.get('L5',[])); st=cf['st']; t0=time.time()
    SEC=comp({**SETS[st[0]],**eval(st[1:] or '{}')}); AUX=charged(*eval(cf['CH'])); more5(SEC,AUX); SEC,AUX=spinsets(SEC,AUX); P=M.P=make(SEC,tag,verbose=False,aux=AUX,comm=commp); rel=relations(P,4)
    print('blocks',max(len(b[2]) for b in P['blocks']),'moments',len(P['mons']),'free',len(P['free']),'t %.0f'%(time.time()-t0),flush=True)
    tr=np.fromfile(f"{D}/{tag}.bin",dtype=np.int32).reshape(-1,5); stt=np.searchsorted(tr[:,0],np.arange(len(P['blocks'])+1)); nm_=len(P['mons']); H=M.H={}; S={}
    for b,(nm,ir,rp) in enumerate(P['blocks']):
      t=tr[stt[b]:stt[b+1]]; m=len(rp); X=fullm(sp.csr_matrix((t[:,4].astype(float),(t[:,1].astype(np.int64)*m+t[:,2],t[:,3])),shape=(m*m,nm_)),m)
      if ':' in nm: base,q=nm.split(':'); H.setdefault((base,ir),{})[q]=X; H[base,ir]['m']=m
      else: S[nm,ir]=(m,X)
    for x in ('in','bin','rel','mon'):
      if os.path.exists(f'{D}/{tag}.{x}'): os.remove(f'{D}/{tag}.{x}')
    i1=mid(P,())[0]; var=M.var={k:i for i,k in enumerate([k for k in P['free'] if k!=i1])}; R_=[];C_=[];V_=[]; const=M.const=np.zeros(nm_)
    for k,e in P['full'].items():
      for a,b in e.items():
        if a==i1: const[k]+=float(b)
        else: R_.append(k);C_.append(var[a]);V_.append(float(b))
    Ex=M.Ex=sp.csr_matrix((V_,(R_,C_)),shape=(nm_,len(var))); M.SOS=[]
    for (nm,ir),(m,X) in S.items():
      if nm[:-2] in('n1','p1','q1'): X=1.25*X+.25*S[nm[:-1]+('d' if nm[-1]=='u' else 'u'),ir][1]
      M.SOS.append(M.scaled(nm,ir,m,X))
    M.keys=sorted(H); Bm,Bb=assembleB(P,rel,var,n=0); u,s,vt=np.linalg.svd(Bm.toarray(),full_matrices=False); r=int((s>1e-8*s.max()).sum()); M.B=sp.csr_matrix(np.where(abs(vt[:r])<1e-12,0,vt[:r])); M.b=(u[:,:r].T@Bb)/s[:r]
    tb=table(1,False); f=lambda s:(C(s,(0,0)),A(s,(1,0))); M.hop=M.lin({f(0):2.,f(1):2.}); M.L=M.lin(tb['Lxx'][0]); M.M2=M.lin(tb['Mxx'][0,0]); M.nu,M.nd=[M.lin({(C(s,(0,0)),A(s,(0,0))):1.}) for s in (0,1)]; M.D=M.lin({((0,0,0,0),(0,1,0,0),(1,0,0,0),(1,1,0,0)):-1.})
    ob=[(M.hop,2.),(M.L,4*al),(M.M2,2*al*al)]; M.cQ=-sum(f*v[0] for v,f in ob); M.cQ0=-sum(f*v[1] for v,f in ob); print('model t %.0f relations %d'%(time.time()-t0,r),flush=True)
  def lin(M,d):
    v=np.zeros(M.Ex.shape[1]); k0=0.
    for k,w in d.items():
      if not k: k0+=w; continue
      i=mid(M.P,k); v+=w*i[1]*np.asarray(M.Ex[i[0]].todense()).ravel(); k0+=w*i[1]*M.const[i[0]]
    return v,k0
  def scaled(M,kind,ir,m,O): dg=np.array(abs(O[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); O=(sp.diags(sc*np.triu(np.ones((m,m))).ravel())@O).tocsr(); O.eliminate_zeros(); return [kind,ir,m,(O@M.Ex).tocsr(),O@M.const,s]
  def eblock(M,rec,T,mu,h):
    (base,ir),x0,Z=rec; H=M.H[base,ir]; ms=sg(base)*(mu+spin(base)*h)
    O=cblock(H,H['m'],T,ms,Z,x0) if Z is not None else H['C']*.5+up(ms-T*(1+x0-ETA))*H['G']+up(T*math.exp(x0))*H['R']; return M.scaled('e',ir,H['m'],O)
def tangents(M,val,X0,keys):
  nw=[]
  for k in keys:
    h=M.H[k]; m=h['m']; G_,R=[(h[q]@val).reshape(m,m) for q in 'GR']; e=2e-4*np.trace(G_+R)/m
    for x0 in X0: nw.append((k,float(x0),tang(G_+e*np.eye(m),R+e*np.eye(m),x0,0)))
  return nw
def solve_point(M,cf,T,mu,h,rounds,iters,recs=None,start=None,keys=None,lab='',tmax=1e9):
  t0=time.time(); xs=cf.get('xs',[-6,-4,-2,0,2,4,6]); X0=cf.get('X0',[-2,0,2]); keys=keys or M.keys; recs=list(recs) if recs else [(k,float(x),None) for k in keys for x in xs]; pr=Prob(len(M.var),M.B,M.b); ne=len(M.SOS)
  for b in M.SOS: pr.add(b)
  dims=[]
  def put(l):
    for q in l: b=M.eblock(q,T,mu,h); pr.add(b); dims.append(b[2])
  put(recs); r=start; ev=lambda v,z:v[0]@z+v[1]
  for rd in range(rounds+1):
    if rd:
      z=r['z']; val=M.Ex@z+M.const; o=r['off']; w_=[r['X'][o[ne+i]:o[ne+i+1]][[int(j*(2*m-j+1)//2) for j in range(m)]].sum() for i,m in enumerate(dims)]; kp=[i for i,v in enumerate(w_) if v>1e-3]
      Xs=np.concatenate([r['X'][:o[ne]]]+[r['X'][o[ne+i]:o[ne+i+1]] for i in kp]); pr.drop([ne+i for i in range(len(dims)) if i not in set(kp)]); recs=[recs[i] for i in kp]; dims[:]=[dims[i] for i in kp]; nw=tangents(M,val,X0,keys); put(nw); recs+=nw
      kw=dict(X=np.concatenate([Xs,np.zeros(pr.off()[-1]-len(Xs))]),z=r['z'],sig=r['sig'])
    else: kw=dict(z=r['z'],X=r['X'],sig=r['sig']) if r and len(r['X'])==pr.off()[-1] else {}
    r=pr.run(M.cQ,M.cQ0,iters=iters*(2 if rd==rounds else 1),tol=2e-6,tmax=tmax,**kw); z=r['z']
    print('MID%s T %g mu %g h %g round %d blocks %d kappa %.4f/%.4f K %.4f L %.3f M %.2f nu %.4f nd %.4f D %.4f t %.0f'%(lab,T,mu,h,rd,len(pr.F),-r['primal'],-r['dual'],2*ev(M.hop,z),2*ev(M.L,z),2*ev(M.M2,z),ev(M.nu,z),ev(M.nd,z),ev(M.D,z),time.time()-t0),flush=True)
  return r,recs,pr,dims
def main():
  cf=json.load(open(sys.argv[1])); OUT=sys.argv[2]; a4=int(sys.argv[3]); pts=[tuple(map(float,c.split(','))) for c in sys.argv[4].split(';')]; rounds,iters=int(sys.argv[5]),int(sys.argv[6]); os.makedirs(OUT,exist_ok=True); M=Model(cf,a4/4096); recs=start=None
  for T,mu,h in pts:
    r,recs,pr,dims=solve_point(M,cf,T,mu,h,rounds,iters,recs if os.environ.get('WARM') else None); pickle.dump(dict(recs=recs,X=r['X'],z=r['z'],sig=r['sig'],off=r['off'],primal=r['primal'],dual=r['dual'],T=T,mu=mu,h=h,dims=dims),open(OUT+'/p_%g_%g_%g.pkl'%(T,mu,h),'wb'))
if __name__=='__main__': main()
E
cat ../../H6/release/search/conf_test.json; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ulimit -v 6000000; time timeout 118 nice -n 10 $P hrun.py conf_test.json ../t0 -160 "0.25,1,0" 0 200
~~~~

### 2026-12-24T04:35:47Z output

~~~~
Exit code 1
{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"cr1"}
Traceback (most recent call last):
  File "HOME", line 85, in <module>
    if __name__=='__main__': main()
                             ^^^^^^
  File "HOME", line 82, in main
    cf=json.load(open(sys.argv[1])); OUT=sys.argv[2]; a4=int(sys.argv[3]); pts=[tuple(map(float,c.split(','))) for c in sys.argv[4].split(';')]; rounds,iters=int(sys.argv[5]),int(sys.argv[6]); os.makedirs(OUT,exist_ok=True); M=Model(cf,a4/4096); recs=start=None
                 ^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'conf_test.json'

real	0m0.944s
user	0m0.747s
sys	0m0.197s
~~~~

### 2026-12-24T04:35:49Z tool call: Bash

~~~~
cd HOME cp ../../H6/release/search/*.json .; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ulimit -v 6000000; time timeout 118 nice -n 10 $P hrun.py conf_test.json ../t0 -160 "0.25,1,0" 0 200 2>&1 | tail -12
~~~~

### 2026-12-24T04:37:01Z output

~~~~
counts {'Ec': 617}
stationarity relations 186 skipped (outside the moment set) 3762
blocks 175 moments 30827 free 23602 t 12
model t 19 relations 175
  run 400 iterations, primal 1.345602 dual 1.325753 pr 8.8e-04 dr 2.8e-04 sig 2.2, nnz 2M, factor 3s, total 43s
MID T 0.25 mu 1 h 0 round 0 blocks 149 kappa 1.3456/1.3258 K 1.3502 L 0.752 M 35.48 nu 0.3423 nd 0.3423 D 0.0427 t 48

real	1m8.338s
user	1m7.041s
sys	0m1.151s
~~~~

### 2026-12-24T04:37:09Z tool call: Bash

~~~~
cd PRIVATE_REPO export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; S=HOME cat > $S/scan1.sh <<E
cd $S; exec python hrun.py conf_test.json ../scan1 -160 "0.25,1,0.5;0.25,1,0.25;0.25,1,1;0.25,2,0.5;0.25,2,1;0.25,0,0.5;0.25,0,1;0.25,3,0.5;0.25,3,1;0.25,2,0.25;0.25,3,0.25;0.25,1,0;0.25,2,0;0.25,3,0" 2 300 > ../scan1.log 2>&1
E
chmod +x $S/scan1.sh
[line removed: private text]
sleep 45; cat $S/../scan1.ledger; tail -3 $S/../scan1.log
~~~~

### 2026-12-24T04:37:55Z output

~~~~
Exit code 1
tail: cannot open 'HOME' for reading: No such file or directory
~~~~

### 2026-12-24T04:37:58Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ulimit -v 6000000; for h in 0.5; do timeout 118 nice -n 10 $P hrun.py conf_test.json ../t0 -160 "0.25,1,$h" 1 220 2>&1 | grep -v "^  run" | tail -2; done; cat ../scan1.ledger; tail -3 ../scan1.log
~~~~

### 2026-12-24T04:39:38Z output

~~~~
Exit code 1
MID T 0.25 mu 1 h 0.5 round 0 blocks 149 kappa 1.3594/1.3324 K 1.3558 L 0.694 M 37.90 nu 0.3422 nd 0.3380 D 0.0427 t 35
MID T 0.25 mu 1 h 0.5 round 1 blocks 127 kappa 1.3102/1.3021 K 1.3270 L 0.844 M 32.20 nu 0.3371 nd 0.3294 D 0.0347 t 84
tail: cannot open '../scan1.log' for reading: No such file or directory
~~~~

### 2026-12-24T04:40:30Z tool call: Bash

~~~~
[line removed: private text]
cd HOME python3 - <<'E'
s=open('gen2.cpp').read()
s=s.replace('for(size_t p=0;p<m.size();p++)if(low(m[p]))for(size_t p2','if(!getenv("NOREL"))for(size_t p=0;p<m.size();p++)if(low(m[p]))for(size_t p2'); assert 'NOREL' in s; open('gen2.cpp','w').write(s)
s=open('hrun.py').read()
s=s.replace('''def spinsets(SEC,AUX):
  S={};A={}
  for k,v in SEC.items():
    if k in SPIN0: S[k]=v''','''os.environ['NOREL']='1'
def T1ops(spec):
  """spin raising operators c+_x,up c_y,down: on sites of a box or ball (spin density) and on bonds inside (spin current)"""
  kind,r,rc=spec; s=[(x,y) for x in range(-3,4) for y in range(-3,4) if (max(abs(x),abs(y))<=r if kind=='box' else abs(x)+abs(y)<=r)]; out=[T1(x,x) for x in s]
  cs=[x for x in s if abs(x[0])+abs(x[1])<=rc]; return out+[T1(x,(x[0]+d[0],x[1]+d[1])) for x in cs for d in ((1,0),(-1,0),(0,1),(0,-1)) if (x[0]+d[0],x[1]+d[1]) in cs]
def spinsets(SEC,AUX,cf={}):
  S={};A={}
  if cf.get('T1S'): t=T1ops(cf['T1S']); AUX=dict(AUX); AUX['t1e']=t; SEC=dict(SEC); SEC['n1']=SEC['n1']+t
  for k,v in SEC.items():
    if k=='n0': S[k]=[one()]+[[t] for p in v[1:] for t in p]                   # c+_x,s c_y,s for each spin
    elif k in('p0','q0'): S[k]=[[t] for p in v for t in p]''')
s=s.replace("SEC,AUX=spinsets(SEC,AUX)","SEC,AUX=spinsets(SEC,AUX,cf)")
s=s.replace("      if nm[:-2] in('n1','p1','q1'): X=1.25*X+.25*S[nm[:-1]+('d' if nm[-1]=='u' else 'u'),ir][1]\n","")
s=s.replace("ms=sg(base)*(mu+spin(base)*h)","ms=sg(base)*(mu+spin(base)*h) if base[0]!='t' else -2*h*spin(base)")
s=s.replace("KEYS","")
open('hrun.py','w').write(s)
E
sed -n '/^os.environ/,/^def cblock/p' hrun.py | tail -12
g++ -O2 -o gen2 gen2.cpp 2>/dev/null; echo '{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"h2","T1S":["box",1,1]}' > h2.json; echo '{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"h0"}' > h0.json
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ulimit -v 6000000;  timeout 118 nice -n 10 $P hrun.py h2.json ../t0 -160 "0.25,1,0.5" 1 200 2>&1 | tail -12
~~~~

### 2026-12-24T04:42:13Z output

~~~~
[line removed: private text]
  kind,r,rc=spec; s=[(x,y) for x in range(-3,4) for y in range(-3,4) if (max(abs(x),abs(y))<=r if kind=='box' else abs(x)+abs(y)<=r)]; out=[T1(x,x) for x in s]
  cs=[x for x in s if abs(x[0])+abs(x[1])<=rc]; return out+[T1(x,(x[0]+d[0],x[1]+d[1])) for x in cs for d in ((1,0),(-1,0),(0,1),(0,-1)) if (x[0]+d[0],x[1]+d[1]) in cs]
def spinsets(SEC,AUX,cf={}):
  S={};A={}
  if cf.get('T1S'): t=T1ops(cf['T1S']); AUX=dict(AUX); AUX['t1e']=t; SEC=dict(SEC); SEC['n1']=SEC['n1']+t
  for k,v in SEC.items():
    if k=='n0': S[k]=[one()]+[[t] for p in v[1:] for t in p]                   # c+_x,s c_y,s for each spin
    elif k in('p0','q0'): S[k]=[[t] for p in v for t in p]
    else: S[k+'|u']=v; S[k+'|d']=[flip(p) for p in v]
  for k,v in AUX.items(): A[k+'|u']=v; A[k+'|d']=[flip(p) for p in v]
  return S,A
def cblock(H_,m,T,mu,Z,x0):
counts {'Ec': 617}
stationarity relations 186 skipped (outside the moment set) 3765
blocks 175 moments 29187 free 29187 t 9
model t 15 relations 186
  run 200 iterations, primal 1.363556 dual 1.335697 pr 1.6e-03 dr 4.5e-04 sig 1.5, nnz 2M, factor 3s, total 28s
MID T 0.25 mu 1 h 0.5 round 0 blocks 205 kappa 1.3636/1.3357 K 1.3581 L 0.674 M 38.05 nu 0.3428 nd 0.3385 D 0.0432 t 31
  run 400 iterations, primal 1.312277 dual 1.303147 pr 5.8e-04 dr 1.4e-04 sig 2.2, nnz 2M, factor 2s, total 49s
MID T 0.25 mu 1 h 0.5 round 1 blocks 152 kappa 1.3123/1.3031 K 1.3282 L 0.836 M 32.39 nu 0.3372 nd 0.3296 D 0.0350 t 83
~~~~

### 2026-12-24T04:42:19Z tool call: Bash

~~~~
cd HOME echo '{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"h3","T1S":["box",2,2]}' > h3.json;  echo '{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"h4","T1S":["box",3,1]}' > h4.json
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ulimit -v 6000000; for c in h3 h4; do timeout 118 nice -n 10 $P hrun.py $c.json ../t0 -160 "0.25,1,0.5" 1 200 2>&1 | grep "MID\|free\|rror"; done
~~~~

### 2026-12-24T04:43:07Z output

~~~~
Command was moved to the background (ID: byrt56cuj) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PRIVATE_REPO directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-24T04:43:07Z message from the lead agent

~~~~
New since your start: a rented CPU machine, ssh server3, 32 threads, 62 GB (rules at the end of work/BRIEF.md; copy with HOME push H6n/...). You may use what is free there, up to 4 cores and 10 GB, for floating-point trials of both parts (field h different from 0; T below 0.25 with larger operator sets). So the limit of two-minute runs no longer holds for you on that machine. The rule about the plan stays: no production run of a two-dimensional cover before I have seen the plan with its cost.
~~~~

### 2026-12-24T04:43:10Z agent

~~~~
The rented machine lifts the two-minute limit, so I'm reading its rules first, then moving the trials there.
~~~~

### 2026-12-24T04:43:11Z tool call: Bash

~~~~
tail -30 HOME echo ----; cat HOME ls HOME echo ----; cat SCRATCH
~~~~

### 2026-12-24T04:43:12Z tool call: Bash

~~~~
timeout 40 ssh -o BatchMode=yes server3 'hostname; nproc; free -g | head -2; uptime; ls; ls work 2>/dev/null; which python3 g++; ps -eo pid,user,pcpu,rss,etime,args --sort=-pcpu | head -25'
~~~~

### 2026-12-24T04:43:13Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T04:43:14Z output

~~~~
server3
32
               total        used        free      shared  buff/cache   available
Mem:              62           1          53           0           8          61
 04:45:49 up 4 min,  2 users,  load average: 0.70, 0.54, 0.24
[rows withheld: folder or process list]
/usr/bin/python3
/usr/bin/g++
[rows withheld: folder or process list]
~~~~

### 2026-12-24T04:43:37Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T04:43:46Z output

~~~~
blocks 175 moments 29479 free 29479 t 9
MID T 0.25 mu 1 h 0.5 round 0 blocks 219 kappa 1.3636/1.3357 K 1.3581 L 0.674 M 38.06 nu 0.3428 nd 0.3385 D 0.0432 t 30
[row withheld: process or commit list]
[... 1065 characters omitted ...]
000000; for c in h3 h4; do timeout 118 nice -n 10 $P hrun.py $c.json ../t0 -160 "0.25,1,0.5" 1 200 2>&1 | grep "MID\|free\|rror"; done' < /dev/null && pwd -P >| TMPFILE
[row withheld: process or commit list]
build.py
cellrun3.py
cellrun5.py
cM.bin
cM.in
cM.mon
cM.rel
cnt.py
comm.py
conf_B.json
conf_test.json
dq.py
dr3.py
dr.py
fastblock.py
gen2
gen2.cpp
h0.json
h2.json
h3.json
h4.json
hrun.py
kms.py
mt.py
scan1.sh
solve2.py
solve.py
t1.py
t2.py
t3.py
t4.py
t5.py
tab_1_0.pkl
model name	: AMD EPYC-Rome Processor
core cpus         use%  holder
[row withheld: process or commit list]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-24T04:43:54Z tool call: Bash

~~~~
cat > HOME <<'E'
#!/bin/bash
# launch.sh NAME MEM_GB COMMAND...   detached service on one core, output in ../log/NAME.log
n=$1; m=$2; shift 2; W=WORKDIR/work/H6n; mkdir -p $W/log; cd PRIVATE_REPO
[line removed: private text]
E
chmod +x HOME HOME push H6n/s
ssh server3 'cd HOME P=python
./launch.sh a 2 "$P hrun.py h0.json ../scan -160 \"0.25,1,0;0.25,1,0.25;0.25,1,0.5;0.25,1,0.75;0.25,1,1;0.25,1,1.5;0.25,1,2\" 3 300"
./launch.sh b 2 "$P hrun.py h0.json ../scan -160 \"0.25,2,0;0.25,2,0.5;0.25,2,0.75;0.25,2,1;0.25,2,1.5;0.25,2,2;0.25,2,3\" 3 300"
./launch.sh c 2 "$P hrun.py h0.json ../scan -160 \"0.25,0,0;0.25,0,0.5;0.25,0,1;0.25,0,1.5;0.25,0,2;0.25,0,3\" 3 300"
./launch.sh d 2 "$P hrun.py h0.json ../scan -160 \"0.25,3,0;0.25,3,0.5;0.25,3,1;0.25,3,1.5;0.25,3,2;0.25,3,3\" 3 300"
[line removed: private text]
~~~~

### 2026-12-24T04:44:19Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T04:44:22Z tool call: Bash (Wait for the four field scans on server3)

~~~~
timeout 7000 ssh server3 'cd HOME until [ $(grep -l "^EXIT" log/{a,b,c,d}.log 2>/dev/null | wc -l) = 4 ]; do sleep 20; done; grep -h "round 3\|EXIT" log/{a,b,c,d}.log'
~~~~

### 2026-12-24T04:44:24Z tool call: Bash

~~~~
sleep 60; ssh server3 'cd HOME grep -h MID log/*.log'; cat SCRATCH grep -n "Fixed (N_up\|N_up\|field" HOME HOME HOME | cut -c1-600
~~~~

### 2026-12-24T04:44:24Z output

~~~~
Command running in background with ID: bge7qjfts. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T04:44:50Z output

~~~~
Command was moved to the background (ID: bqwyudv8s) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
~~~~

### 2026-12-24T04:44:50Z message from the lead agent

~~~~
All 16 cores of server3 are taken, and H13, which has a fixed share there, has none. Please go down to 2 cores now: stop the two of your four trials that tell you least, or let two end if they need less than 10 minutes, and queue them behind the others in your own two claims.
~~~~

### 2026-12-24T04:44:53Z agent

~~~~
Going down to two cores: I keep the scans at mu = 1 and 2, the hard region, and stop those at mu = 0 and 3 to queue behind them.
~~~~

### 2026-12-24T04:44:58Z tool call: Bash

~~~~
[line removed: private text]
[line removed: private text]
P=python; mkdir -p ../log/old; mv ../log/c.log ../log/d.log ../log/old/ 2>/dev/null
W=WORKDIR/work/H6n
cat > queue.sh <<"E"
#!/bin/bash
# queue.sh PREV NAME MEM CMD: starts NAME through launch.sh when the log of PREV has its EXIT line (no core is held while waiting)
p=$1; shift; until grep -q "^EXIT" ../log/$p.log 2>/dev/null; do sleep 20; done; exec ./launch.sh "$@"
E
chmod +x queue.sh
[line removed: private text]
[line removed: private text]
[line removed: private text]
~~~~

### 2026-12-24T04:45:06Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T04:45:35Z tool call: Bash

~~~~
cd HOME cat PLAN.md; grep -n "point 1\|^1\. \|24 two-body\|best cost" log.md | cut -c1-1500
~~~~

### 2026-12-24T04:45:35Z output

~~~~
# H6, round 2: plan for review

**Question.** Prove |<Δ†_iΔ_j>| <= C r^(-η), η > 1/4, C independent of L, for all T >= 0.25 (then lower), grand canonical and at fixed N, all fillings, U = 8, even L. Present result: T >= 0.275, grand canonical. Accepted from others: 0.29649 (#5393) and 0.28470 (#5449), both also at fixed N and fixed (N_up,N_down).

**What the studies of today say**
- Exponent 4T/(πκ). At T = 0.25 we need κ < 1.2732.
- Undressed step: κ is the kinetic energy; true values up to 1.215 (Qin et al. 2016, Table III; own Monte Carlo at T = 0.25: 1.206(20) at n = 0.57). It cannot go below T = 0.239, and at T = 0.25 the relaxation would have to be exact to 5 %. Today it is off by 9 % at n = 0.6 and by 40 % at half filling.
- Where the slack is: the relaxed states have too much hopping and too much double occupancy (μ = 0: K 1.30 and D 0.028 against 1.206(20) and 0.0190(3) from Monte Carlo; μ = 4: 1.34 and 0.11 to 0.14 against 0.969(12) and 0.057). All squares of three-fermion operators on an 8-site torus still leave an excess of 0.1; more squares do not help there. What helps: the matrix form of the energy-entropy inequality (its lowest eigenvalue was -4.7 at the old optimum), more charged operators in it, longer range.
- New: two changes of the proof, below, that remove the floor and the ensemble restriction.

## Route A (T = 0.25 and lower): dressed gauge step — `dressed.md`
Rotate with exp(Σφ_in_i) exp(aΣ∇φ·B), B a local neutral operator. κ becomes κ_Q = <K> + 2a<[B,J]> + a²<[B,[H,B]]>, the twist cost after a local relaxation of the current. This is the paramagnetic term that the review asks for, with an explicit operator, so it is a proof and not an estimate.
The angular part, which used 80 % of its allowance at T = 0.25, becomes almost free when the bonds are grouped in large blocks instead of four matchings (0.81βq² instead of 4βq²). So only the average over both directions enters, for the dressed operator too.
Exact clusters (8 to 12 sites, few random twists, T = 0.25): one operator lowers the cost by 4 % at n = 0.5, 6 to 7 % at 0.6, 11 to 12 % at 0.75, 27 to 29 % at 0.89; all 24 two-body operators on 2×2 and 3×1 by 7 to 8, 10 to 13, 15 to 17, 30 to 31 %. The absolute values scatter by 10 % between shapes and twists (n = 0.6: kinetic energy 1.09 and 1.20 in two samples), so only the ratios are used.
Relaxation with one operator, T = 0.25, floating point, primal/dual value of the solver (not converged to the last digit, needed 1.2732):

| μ | set, tangent rounds | κ_Q | undressed, best today |
|---|---|---|---|
| 0 | M, 1 | 1.269 / 1.263 | 1.314 / 1.311 |
| 0.5 | M, 1 | 1.282 / 1.274 | |
| 1.5 | M, 2 | 1.2
[... 5192 characters omitted ...]
gainst Qin et al. 2016 (opened). Density 7/8: E = -0.766(1), D = 0.0403(2), so the kinetic energy is 0.766 + 8·0.0403 = 1.088. Half filling, 16×16 periodic: K = -244.76/256, so 0.956. Table III: 1.165, 1.215, 1.194 at n = 0.5, 0.6, 0.75. The reviewer's numbers are right (ground state). Own determinant Monte Carlo at T = 0.25, 6×6, time step 0.1: 1.070(5) at n = 0.43, 1.159(11) at 0.49, 1.206(20) at 0.57, 0.919(9) at 0.996. So the floor of the *undressed* step is T ≈ 0.239. The floor does not hold for the dressed step (`dressed.md`): there the kinetic energy is replaced by the static twist cost after a local relaxation of the current. Exact small clusters, T = 0.25, few random twists: 1.181 → 1.135 (one operator) → 1.095 (all 24 or 15 spin-singlet operators; n = 0.5, 4×3); 1.088 → 1.012 → 0.942 (n = 0.6, 10 sites); 1.073 → 0.944 → 0.891 (n = 0.75, 8 sites); 1.042 → 0.756 → 0.732 (n = 0.89, 3×3). An earlier sample gave 1.146/1.102/1.053, 1.199/1.122/1.078, 1.139/1.011/0.967, 1.027/0.734/0.708. The spread is up to 10 %, the ratios agree better.
8:5. *Below the floor.* The dressing is the paramagnetic term, with an explicit operator instead of a Falk-Bruch bound. The exact cluster values in point 1 are the test asked for: kinetic energy, best one-operator cost, best cost with all 24 two-body operators on 2×2 and 3×1.
~~~~

### 2026-12-24T04:46:29Z tool call: Bash

~~~~
cd HOME cat > resp.py <<'E'
"""Best twist cost K - L.M^-1.L on the 8-site torus with one boundary phase, for sets of local spin-singlet operators B_a (uniform sums, odd along e_1, Hermitian).
usage: resp.py T1,T2 th1,th2  -> pickle with F, K, L_a, M_ab per sector.  Random vectors."""
import sys; sys.argv[1:],av=['0.25','0,0'],sys.argv[1:]
import io,contextlib
src=open('ed8t.py').read().split('res={}; t0')[0]; exec(src)
TS=[float(v) for v in av[0].split(',')]; TW=[float(v)*np.pi for v in av[1].split(',')]; NR=int(av[2]) if len(av)>2 else 6
o=(0,0)
def orb(term):                                                    # term: tuple of (x,y) pairs, product of E_xy; odd under reflection along e1, even along e2, plus Hermitian conjugate
  out={}
  for rx in (1,-1):
    for ry in (1,-1):
      t=tuple(((rx*p[0],ry*p[1]),(rx*q[0],ry*q[1])) for p,q in term); 
      for hc in (0,1):
        u=tuple((q,p) for p,q in t[::-1]) if hc else t; out[u]=out.get(u,0)+rx
  return {k:v for k,v in out.items() if v}
def canon(u):                                                     # up to translations and order (for the test of linear dependence only)
  a=min(p[0] for e in u for p in e); b=min(p[1] for e in u for p in e); return tuple(sorted(((p[0]-a,p[1]-b),(q[0]-a,q[1]-b)) for p,q in u))
def family(sites,k):
  E=[(x,y) for x in sites for y in sites]; seen=set(); out=[]
  for t in itertools.combinations_with_replacement(E,k):
    ob=orb(t); c={}
    for u,v in ob.items(): z=canon(u); c[z]=c.get(z,0)+v
    c={a:b for a,b in c.items() if b}
    if not c: continue
    kk=frozenset(c.items()); 
    if kk in seen or frozenset((a,-b) for a,b in c.items()) in seen: continue
    seen.add(kk); out.append(ob)
  return out
sq=[(0,0),(1,0),(0,1),(1,1)]; ln=[(0,0),(1,0),(2,0)]; bd=[(0,0),(1,0)]
one=[orb((((0,0),(0,0)),((0,0),(1,0))))]; two=family(sq,2)+family(ln,2); tb=family(bd,3)
FAM=[('one',one),('two',two),('tb',tb)]; OPS=[p for _,f in FAM for p in f]; print('operators',[len(f) for _,f in FAM],flush=True)
def E_(nu,nd):
  su,hu,mu_=O[nu]; sd,hd,md=O[nd]; Iu=sp.identity(len(su)); Id=sp.identity(len(sd)); c={}
  def f(x,y):                                                     # E_xy with the phase of the straight path; exact because every path in a small cluster is a sum of steps
    k=(x,y)
    if k not in c:
      d=(x[0]-y[0],x[1]-y[1]); p=np.exp(1j*(TW[0]*d[0]+TW[1]*d[1])); i,j=idx[red(*x)],idx[red(*y)]
      a,b=(mu_[i],md[i]) if i==j else (hu(i,j),hd(i,j)); c[k]=(p*(sp.kron(a,Id)+sp.kron(Iu,b))).tocsr()
    return c[k]
  return f
def sector(nu,nd):
  f=E_(nu,nd); n=len(O[nu][0])*len(O[nd][0]); mv=lambda x,v:(x[0]+v[0],x[1]+v[1]); sh=lambda t,v:tuple((mv(p,v),mv(q,v)) for p,q in t)
  F1=sum(f(mv((0,0),s),mv((1,0),s)) for s in sites); F2=sum(f(mv((0,0),s),mv((0,1),s)) for s in sites); K1=F1+F1.conj().T; K2=F2+F2.conj().T; J1=(F1-F1.conj().T).tocsr()
  nuu=O[nu][2]; ndd=O[nd][2]; H=(U*sum(sp.kron(nuu[i],ndd[i]) for i in range(S))-K1-K2).tocsr(); e0=-20.
  X=np.eye(n) if n<=NR*3 else rng.choice([-1.,1.],(n,NR)); X=X.astype(complex); out={}
  def appl(ob,Y):
    r=0
    for t,v in ob.items():
      for s in sites:
        Z=Y
        for p,q in sh(t,s)[::-1]: Z=f(p,q)@Z
        r=r+v*Z
    return r
  Y=X; b0=0.
  for T in sorted(TS,reverse=True):
    Y=expm_multiply(-(1/T-b0)/2*(H-e0*sp.identity(n)),Y); b0=1/T; z=(abs(Y)**2).sum(); ip=lambda a,b:(a.conj()*b).sum().real/z/S; HY=H@Y; JY=J1@Y
    BY=[appl(b,Y) for b in OPS]; BHY=[appl(b,HY) for b in OPS]; HB=[H@b for b in BY]; m=len(OPS); L=np.array([2*ip(b,JY) for b in BY]); M=np.array([[2*ip(BY[i],HB[j])-ip(BY[i],BHY[j])-ip(BHY[j],BY[i]) for j in range(m)] for i in range(m)]); M=(M+M.T)/2
    out[T]=(e0-T*np.log(z*n/X.shape[1]/1.) if n>NR*3 else e0-T*np.log(z),ip(Y,(K1+K2)@Y)/1.,ip(Y,K1@Y),L,M)
  return out
res={}; t0=time.time()
for nu in range(S+1):
  for nd in range(nu+1):
    if 0<nu+nd<=S: res[nu,nd]=sector(nu,nd)
pickle.dump(res,open('resp_%s_%s.pkl'%(av[0],av[1]),'wb')); print(av,'t %.0f'%(time.time()-t0))
E
sed -n 1,12p ed8t.py | head -5 | cut -c1-200; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; time timeout 115 nice -n 10 python resp.py 0.25,0.2 .125,.375 4
~~~~

### 2026-12-24T04:46:45Z output

~~~~
"""8-site torus (2,2),(2,-2): <Q>/site and <K>/site per sector (Nu,Nd), then in the ensemble (mu,h).  Floating point, random vectors for large sectors."""
import numpy as np,scipy.sparse as sp,itertools,sys,pickle,time
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
T=float(sys.argv[1]); TW=[float(v)*np.pi for v in sys.argv[2].split(',')]; a=-160/4096; U=8.; rng=np.random.default_rng(1)
operators [1, 16, 4]
['0.25,0.2', '.125,.375', '4'] t 14

real	0m15.146s
user	0m14.813s
sys	0m0.320s
~~~~

### 2026-12-24T04:47:00Z tool call: Bash

~~~~
cd HOME cat SCRATCH sed -i 's|z\*n/X.shape\[1\]/1.|z/X.shape[1]|' resp.py; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python
cat > respmap.py <<'E'
import pickle,glob,numpy as np,sys
def load(T):
  D=[]
  for f in glob.glob('resp_*_*,*.pkl'):
    r=pickle.load(open(f,'rb')); a,b=f[:-4].split('_')[-1].split(','); D.append((1.,{k:v[T] for k,v in r.items()}))
  return D
SETS={'one':[0],'two':list(range(1,17)),'two+3body':list(range(0,21))}
def ev(D,T,mu,h=0.):
  acc=0;w=0
  for g,r in D:
    ks=[(k,s) for k in r for s in ((1,-1) if k[0]!=k[1] else (1,))]; F=np.array([r[k][0]-mu*(k[0]+k[1])-h*s*(k[0]-k[1]) for k,s in ks]+[0.]); 
    # sectors above half filling through particle-hole: F(8-u,8-d)=F(u,d)+8(8-u-d), same K, L -> L , M -> M for the set only if it is closed under it (used for one, two)
    ph=[(k,s) for k,s in ks if sum(k)<8]; F2=np.array([r[k][0]+8*(8-sum(k))-mu*(16-sum(k))-h*s*(k[0]-k[1]) for k,s in ph]+[8*8-16*mu])
    al=np.concatenate([F,F2]); p=np.exp(-(al-al.min())/T); p/=p.sum(); vs=[r[k] for k,s in ks]+[None]+[r[k] for k,s in ph]+[None]; ns=[sum(k) for k,s in ks]+[0]+[16-sum(k) for k,s in ph]+[16]
    m=len(vs[0][3]); q=[0.,np.zeros(m),np.zeros((m,m)),0.]
    for x,v,n in zip(p,vs,ns):
      q[3]+=x*n/8
      if v: q[0]+=x*v[1]; q[1]+=x*v[3]; q[2]+=x*v[4]
    acc=[a+g*b for a,b in zip(acc,q)] if w else [g*b for b in q]; w+=g
  return [a/w for a in acc]
for T in (.25,.2):
  D=load(T); print('T',T,'twists',len(D),'need',16*T/np.pi)
  for mu in (-3,-2,-1.5,-1,-.5,0,.5,1,1.5,2,3,4):
    K,L,M,n=ev(D,T,mu); s=' '.join('%s %.3f'%(k,K-2*L[i]@np.linalg.pinv(M[np.ix_(i,i)],rcond=1e-3,hermitian=True)@L[i]) for k,i in SETS.items()); print('mu %5.1f n %.3f K %.3f best: %s | gain %s'%(mu,n,K,s,' '.join('%.3f'%(2*L[i]@np.linalg.pinv(M[np.ix_(i,i)],rcond=1e-3,hermitian=True)@L[i]/K) for i in SETS.values())))
E
rm -f resp_*.pkl; time (for t in .125,.375 .375,.125 .625,.375 .375,.625 .875,.375; do timeout 60 nice -n 10 $P resp.py 0.25,0.2 $t 6; done | grep t) && $P respmap.py
~~~~

### 2026-12-24T04:48:20Z output

~~~~
blocks 175 moments 29479 free 29479 t 9
MID T 0.25 mu 1 h 0.5 round 0 blocks 219 kappa 1.3636/1.3357 K 1.3581 L 0.674 M 38.06 nu 0.3428 nd 0.3385 D 0.0432 t 30
MID T 0.25 mu 1 h 0.5 round 1 blocks 158 kappa 1.3123/1.3031 K 1.3282 L 0.836 M 32.39 nu 0.3372 nd 0.3295 D 0.0350 t 91
blocks 175 moments 29491 free 29491 t 10
MID T 0.25 mu 1 h 0.5 round 0 blocks 219 kappa 1.3636/1.3357 K 1.3581 L 0.674 M 38.06 nu 0.3428 nd 0.3385 D 0.0432 t 33
MID T 0.25 mu 1 h 0.5 round 1 blocks 159 kappa 1.3123/1.3031 K 1.3282 L 0.836 M 32.39 nu 0.3372 nd 0.3296 D 0.0350 t 90

[exited with code 0]
operators [1, 16, 4]
['0.25,0.2', '.125,.375', '6'] t 15
operators [1, 16, 4]
['0.25,0.2', '.375,.125', '6'] t 16
operators [1, 16, 4]
['0.25,0.2', '.625,.375', '6'] t 15
operators [1, 16, 4]
['0.25,0.2', '.375,.625', '6'] t 15
operators [1, 16, 4]
['0.25,0.2', '.875,.375', '6'] t 16

real	1m19.825s
user	1m17.636s
sys	0m2.471s
T 0.25 twists 5 need 1.2732395447351628
mu  -3.0 n 0.113 K 0.365 best: one 0.364 two 0.364 two+3body 0.364 | gain 0.002 0.003 0.003
mu  -2.0 n 0.280 K 0.797 best: one 0.787 two 0.773 two+3body 0.773 | gain 0.012 0.030 0.030
mu  -1.5 n 0.360 K 0.949 best: one 0.925 two 0.887 two+3body 0.887 | gain 0.025 0.065 0.065
mu  -1.0 n 0.434 K 1.069 best: one 1.031 two 0.974 two+3body 0.974 | gain 0.035 0.089 0.089
mu  -0.5 n 0.488 K 1.125 best: one 1.073 two 1.010 two+3body 1.010 | gain 0.046 0.102 0.102
mu   0.0 n 0.561 K 1.157 best: one 1.087 two 1.033 two+3body 1.033 | gain 0.061 0.107 0.108
mu   0.5 n 0.654 K 1.157 best: one 1.060 two 1.020 two+3body 1.017 | gain 0.084 0.118 0.121
mu   1.0 n 0.756 K 1.123 best: one 0.970 two 0.939 two+3body 0.934 | gain 0.136 0.163 0.168
mu   1.5 n 0.847 K 1.083 best: one 0.827 two 0.800 two+3body 0.790 | gain 0.236 0.262 0.271
mu   2.0 n 0.919 K 1.045 best: one 0.650 two 0.614 two+3body 0.598 | gain 0.378 0.413 0.428
mu   3.0 n 0.995 K 0.980 best: one 0.404 two 0.343 two+3body 0.341 | gain 0.588 0.650 0.652
mu   4.0 n 1.000 K 0.975 best: one 0.389 two 0.325 two+3body 0.323 | gain 0.601 0.667 0.668
T 0.2 twists 5 need 1.0185916357881302
mu  -3.0 n 0.105 K 0.347 best: one 0.347 two 0.346 two+3body 0.346 | gain 0.002 0.003 0.003
mu  -2.0 n 0.275 K 0.794 best: one 0.786 two 0.773 two+3body 0.773 | gain 0.011 0.027 0.027
mu  -1.5 n 0.359 K 0.958 best: one 0.933 two 0.888 two+3body 0.888 | gain 0.027 0.073 0.073
mu  -1.0 n 0.437 K 1.088 best: one 1.047 two 0.981 two+3body 0.981 | gain 0.037 0.098 0.098
mu  -0.5 n 0.484 K 1.138 best: one 1.084 two 1.010 two+3body 1.009 | gain 0.048 0.113 0.113
mu   0.0 n 0.553 K 1.173 best: one 1.103 two 1.041 two+3body 1.041 | gain 0.060 0.113 0.113
mu   0.5 n 0.644 K 1.180 best: one 1.086 two 1.048 two+3body 1.045 | gain 0.079 0.112 0.114
mu   1.0 n 0.752 K 1.138 best: one 0.992 two 0.961 two+3body 0.956 | gain 0.129 0.156 0.161
mu   1.5 n 0.851 K 1.094 best: one 0.828 two 0.800 two+3body 0.790 | gain 0.243 0.269 0.279
mu   2.0 n 0.927 K 1.061 best: one 0.631 two 0.588 two+3body 0.572 | gain 0.405 0.446 0.461
mu   3.0 n 0.998 K 1.007 best: one 0.403 two 0.326 two+3body 0.321 | gain 0.600 0.676 0.681
mu   4.0 n 1.000 K 1.005 best: one 0.397 two 0.319 two+3body 0.314 | gain 0.605 0.683 0.688
~~~~

### 2026-12-24T04:48:48Z tool call: Bash

~~~~
cd HOME cat > drude.py <<'E'
"""Floor of the method on the 8-site torus: K minus the full static response of the uniform current without the conserved part (all operators B allowed). Exact, by momentum blocks."""
import sys; av=sys.argv[1:]; sys.argv[1:]=['0.25','0,0']
src=open('ed8t.py').read().split('res={}; t0')[0]; exec(src)
TS=[float(v) for v in av[0].split(',')]; TW=[float(v)*np.pi for v in av[1].split(',')]
def perm1(n,v):
  st=O[n][0]; ix={s:k for k,s in enumerate(st)}; p=[nb(i,v) for i in range(S)]; to=[];sg=[]
  for s in st:
    l=[p[i] for i in range(S) if s>>i&1]; q=sum(1<<i for i in l); inv=sum(1 for a in range(len(l)) for b in range(a+1,len(l)) if l[a]>l[b]); to.append(ix[q]); sg.append((-1)**inv)
  return np.array(to,int),np.array(sg,float)
ks=[]
for a_ in range(8):
  for b_ in range(8):
    k=np.array([a_,b_])*np.pi/4
    if all(abs(np.exp(1j*k@np.array(w))-1)<1e-9 for w in ((2,2),(2,-2))): ks.append(k)
assert len(ks)==8
def sector(nu,nd):
  du,dd=len(O[nu][0]),len(O[nd][0]); n=du*dd; hu=O[nu][1]; hd=O[nd][1]; Iu=sp.identity(du); Id=sp.identity(dd); F=[]
  for d,th in zip(((1,0),(0,1)),TW):
    p=np.exp(1j*th); F.append((p*(sp.kron(sum(hu(i,nb(i,d)) for i in range(S)),Id)+sp.kron(Iu,sum(hd(i,nb(i,d)) for i in range(S))))).tocsr())
  K1,K2=[f+f.conj().T for f in F]; J=(F[0]-F[0].conj().T).tocsr(); H=(U*sum(sp.kron(O[nu][2][i],O[nd][2][i]) for i in range(S))-K1-K2).tocsr()
  tr=[(perm1(nu,v),perm1(nd,v)) for v in sites]; idx0=np.arange(n); im=[]
  for (tu,su),(td,sd) in tr: im.append(((tu[:,None]*dd+td[None,:]).ravel(),(su[:,None]*sd[None,:]).ravel()))
  rep=np.min([a for a,_ in im],axis=0); reps=np.unique(rep); E=[];KK=[];KT=[];Jm=[]
  for k in ks:
    R=[];C=[];V=[]
    for (a,s),v in zip(im,sites): R.append(a[reps]);C.append(np.arange(len(reps)));V.append(s[reps]*np.exp(-1j*k@np.array(v)))
    P=sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,len(reps))); nr=np.sqrt(np.array(abs(P).power(2).sum(0)).ravel()); kp=nr>1e-9; P=(P[:,kp]@sp.diags(1/nr[kp])).tocsr()
    if not kp.any(): continue
    e,v=eigh((P.conj().T@H@P).toarray()); PJ=P.conj().T@J@P; PK=P.conj().T@K1@P; PK2=P.conj().T@(K1+K2)@P; E.append(e); KK.append(np.einsum('ij,ij->j',v.conj(),PK@v).real); KT.append(np.einsum('ij,ij->j',v.conj(),PK2@v).real); Jm.append(abs(v.conj().T@(PJ@v))**2)
  e0=min(e.min() for e in E); out={}
  for T in TS:
    z=sum(np.exp(-(e-e0)/T).sum() for e in E); k1=kt=x=0.
    for e,a,b,j in zip(E,KK,KT,Jm):
      p=np.exp(-(e-e0)/T)/z; k1+=p@a; kt+=p@b; de=e[None,:]-e[:,None]; dp=p[:,None]-p[None,:]; m=abs(de)>1e-7; x+=(j[m]*dp[m]/de[m]).sum()
    out[T]=(e0-T*np.log(z),kt/S,k1/S,np.array([x/S]),np.array([[1.]]))
  return out
res={}; t0=time.time()
for nu in range(S+1):
  for nd in range(nu+1):
    if 0<nu+nd<=S: res[nu,nd]=sector(nu,nd)
pickle.dump(res,open('drude_%s_%s.pkl'%(av[0],av[1]),'wb')); print(av,len(res),'t %.0f'%(time.time()-t0))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; time timeout 118 nice -n 10 $P drude.py 0.25,0.2 .125,.375
~~~~

### 2026-12-24T04:49:00Z output

~~~~
['0.25,0.2', '.125,.375'] 24 t 12

real	0m12.232s
user	0m9.480s
sys	0m2.641s
~~~~

### 2026-12-24T04:49:08Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; for t in .375,.125 .625,.375 .375,.625 .875,.375; do timeout 60 nice -n 10 $P drude.py 0.25,0.2 $t >/dev/null; done
cat > drmap.py <<'E'
import pickle,glob,numpy as np
for T in (.25,.2):
  print('T',T,'need %.4f'%(16*T/np.pi))
  for mu in (-3,-2,-1.5,-1,-.5,0,.5,1,1.5,2,3,4):
    a=[]
    for f in glob.glob('drude_*_*,*.pkl'):
      r=pickle.load(open(f,'rb')); F=[0.];K=[0.];X=[0.];N=[0]
      for k,v in r.items():
        v=v[T]
        for s in range(2 if k[0]!=k[1] else 1):
          F.append(v[0]-mu*sum(k));K.append(v[1]);X.append(v[3][0]);N.append(sum(k))
          if sum(k)<8: F.append(v[0]+8*(8-sum(k))-mu*(16-sum(k)));K.append(v[1]);X.append(v[3][0]);N.append(16-sum(k))
      F.append(64-16*mu);K.append(0.);X.append(0.);N.append(16); F=np.array(F); p=np.exp(-(F-F.min())/T); p/=p.sum(); a.append((p@N/8,p@K,p@K-2*p@X))
    print('mu %5.1f n %.3f K %.3f floor %.3f'%((mu,)+tuple(np.mean(a,0))))
E
$P drmap.py
~~~~

### 2026-12-24T04:49:48Z output

~~~~
T 0.25 need 1.2732
mu  -3.0 n 0.118 K 0.381 floor 0.380
mu  -2.0 n 0.271 K 0.781 floor 0.755
mu  -1.5 n 0.350 K 0.931 floor 0.848
mu  -1.0 n 0.431 K 1.060 floor 0.918
mu  -0.5 n 0.493 K 1.124 floor 0.936
mu   0.0 n 0.565 K 1.159 floor 0.921
mu   0.5 n 0.657 K 1.160 floor 0.770
mu   1.0 n 0.756 K 1.123 floor 0.497
mu   1.5 n 0.845 K 1.081 floor 0.452
mu   2.0 n 0.927 K 1.042 floor 0.319
mu   3.0 n 0.997 K 1.001 floor 0.097
mu   4.0 n 1.000 K 0.999 floor 0.088
T 0.2 need 1.0186
mu  -3.0 n 0.110 K 0.363 floor 0.362
mu  -2.0 n 0.267 K 0.779 floor 0.757
mu  -1.5 n 0.351 K 0.943 floor 0.853
mu  -1.0 n 0.434 K 1.081 floor 0.929
mu  -0.5 n 0.489 K 1.140 floor 0.945
mu   0.0 n 0.557 K 1.175 floor 0.954
mu   0.5 n 0.647 K 1.183 floor 0.866
mu   1.0 n 0.751 K 1.139 floor 0.461
mu   1.5 n 0.850 K 1.093 floor 0.446
mu   2.0 n 0.939 K 1.058 floor 0.297
mu   3.0 n 0.999 K 1.024 floor 0.084
mu   4.0 n 1.000 K 1.023 floor 0.080
~~~~

### 2026-12-24T04:49:53Z tool call: Bash

~~~~
ssh server3 'cd HOME grep -h "round 3" log/*.log; for l in a b c d; do tail -1 log/$l.log 2>/dev/null | cut -c1-120; done'
~~~~

### 2026-12-24T04:49:54Z output

~~~~
MID T 0.25 mu 1 h 0 round 3 blocks 153 kappa 1.3004/1.2974 K 1.3238 L 0.888 M 30.11 nu 0.3333 nd 0.3333 D 0.0343 t 82
MID T 0.25 mu 1 h 0.25 round 3 blocks 151 kappa 1.2988/1.2956 K 1.3217 L 0.888 M 30.45 nu 0.3346 nd 0.3291 D 0.0334 t 82
MID T 0.25 mu 1 h 0.5 round 3 blocks 157 kappa 1.2940/1.2908 K 1.3172 L 0.905 M 31.10 nu 0.3358 nd 0.3263 D 0.0320 t 83
MID T 0.25 mu 2 h 0 round 3 blocks 177 kappa 1.3211/1.3160 K 1.3449 L 0.980 M 34.61 nu 0.3685 nd 0.3685 D 0.0469 t 82
MID T 0.25 mu 2 h 0.5 round 3 blocks 169 kappa 1.2950/1.2839 K 1.3253 L 1.163 M 39.74 nu 0.4080 nd 0.3634 D 0.0476 t 83
MID T 0.25 mu 2 h 0.75 round 3 blocks 172 kappa 1.2682/1.2523 K 1.3044 L 1.312 M 43.46 nu 0.4251 nd 0.3668 D 0.0468 t 84
MID T 0.25 mu 1 h 0.75 round 2 blocks 144 kappa 1.2950/1.2895 K 1.3174 L 0.929 M 32.94 nu 0.3455 nd 0.3281 D 0.0323 t 50
MID T 0.25 mu 2 h 1 round 2 blocks 153 kappa 1.2621/1.2455 K 1.3002 L 1.351 M 44.18 nu 0.4269 nd 0.3705 D 0.0466 t 50
~~~~

### 2026-12-24T04:50:40Z tool call: Bash

~~~~
cd HOME cat > corner.py <<'E'
"""corner.py CONF PKL a4096 "T,mu,h;..." iters [sym]     keeps the energy-entropy vectors of a solved point and completes the identity at other points (T,mu,h).
sym: average with the spin-flipped certificate, so that a cell -h0 <= h <= h0 needs only the corners with h = h0.  Floating point; prints primal/dual and dual + rest."""
from hrun import *
def pull(H_,Fj,T,mu,x0):
  g=lambda a:(a.T@a).ravel(); f=Fj[:,0]; Y=g(f); ex=math.exp(x0)
  if Fj.shape[1]==1: return H_['C'].T@Y*.5+up(mu-T*(1+x0-ETA))*(H_['G'].T@Y)+up(T*ex)*(H_['R'].T@Y)
  w0=WN[0]; a=up(mu-T*(x0-ETA+w0))*Y; b=up(T*w0*ex)*Y
  for j,(s,w) in enumerate(zip(SN[1:],WN[1:])): z=Fj[:,1+j]; gz=g(z); a=a+up(T*w/s)*g(f-z)+up(-T*w)*gz; b=b+up(T*w*ex)*gz
  return H_['C'].T@Y*.5+H_['G'].T@a+H_['R'].T@b
def tri(m): ii,jj=np.triu_indices(m); return ii,jj,np.where(ii==jj,1.,np.sqrt(2.)),ii*m+jj
class Corners:
  def __init__(C,M):
    C.M=M; C.GB=[M.scaled('G',k[1],M.H[k]['m'],M.H[k]['G']) for k in M.keys]; C.sos=M.SOS+C.GB; n=len(M.var); use=np.zeros(n,bool)
    for b in C.sos: use[np.unique(b[3].indices)]=True
    C.use=use; Bd=M.B.toarray(); u,s,_=np.linalg.svd(Bd[:,~use],full_matrices=True) if (~use).any() else (np.eye(len(Bd)),np.zeros(0),0); r=int((s>1e-9*max(1,s.max(initial=0))).sum()); U_=u[:,r:]; B2=U_.T@Bd[:,use]; b2=U_.T@M.b; u,s,vt=np.linalg.svd(B2,full_matrices=False); r=int((s>1e-8*s.max(initial=1)).sum()); b2=(u[:,:r].T@b2)/s[:r]; B2=vt[:r].copy(); B2[abs(B2)<1e-12]=0
    print('variables in squares',int(use.sum()),'of',n,'relations',r,flush=True); C.Q=Prob(int(use.sum()),sp.csr_matrix(B2),b2)
    for b in C.sos: C.Q.add(b[:3]+[b[3][:,use]]+b[4:])
    C.pinvB=np.linalg.pinv(M.B.T.toarray(),rcond=1e-10)
  def load(C,recs,X,off,dims,scales):
    M=C.M; ne=len(M.SOS); C.Fs=[]
    for q,(rec,m) in enumerate(zip(recs,dims)):
      ii,jj,w,_=tri(m); v=X[off[ne+q]:off[ne+q+1]]/w; Y=np.zeros((m,m)); Y[ii,jj]=v; Y[jj,ii]=v; e,Q=np.linalg.eigh(Y); e=np.maximum(e,0); k=e>1e-9*max(1e-3,e.max())
      if not k.any(): continue
      F0=(Q[:,k]*np.sqrt(e[k])).T*scales[q]; Z=rec[2]; C.Fs.append((rec[0],rec[1],np.stack([F0]+([F0@np.where(abs(y)<1e-10,0,y).T for y in Z] if Z is not None else []),axis=1)))
  def symm(C): s=lambda k:(k[0][:-1]+('d' if k[0][-1]=='u' else 'u'),k[1]); C.Fs=[(k,x,F/math.sqrt(2)) for k,x,F in C.Fs]+[(s(k),x,F/math.sqrt(2)) for k,x,F in C.Fs]
  def vE(C,T,mu,h): return sum(pull(C.M.H[k],F,T,sg(k[0])*(mu+spin(k[0])*h) if k[0][0]!='t' else -2*h*spin(k[0]),x) for k,x,F in C.Fs)
  def At(C,X): off=C.Q.off(); return sum(b[3][tri(b[2])[3]].T@(X[off[i]:off[i+1]]*tri(b[2])[2]) for i,b in enumerate(C.sos))
  def start(C,T,mu,h,X,z,sig):
    M=C.M; n0=sum(b[2]*(b[2]+1)//2 for b in M.SOS); C.X=np.concatenate([X[:n0],np.zeros(sum(b[2]*(b[2]+1)//2 for b in C.GB))]); C.z=z[C.use]; C.sig=sig; C.l0=C.pinvB@(M.cQ-M.Ex.T@C.vE(T,mu,h)-C.At(C.X))
  def run(C,T,mu,h,iters):
    M=C.M; v=C.vE(T,mu,h); cc=M.cQ-M.Ex.T@v; cc0=M.cQ0-v@M.const; c1=cc-M.B.T@C.l0; q=C.Q.run(c1[C.use],cc0+C.l0@M.b,iters=iters,tol=1e-6,X=C.X,z=C.z,sig=C.sig)
    for f,k in((3.,150),(3.,150)): q=C.Q.run(c1[C.use],cc0+C.l0@M.b,iters=k,adapt=10**9,tol=1e-9,X=q['X'],z=q['z'],sig=q['sig']/f)
    X=q['X']; r0=cc-C.At(X); lm=C.pinvB@r0; res=r0-M.B.T@lm; off=C.Q.off(); du=cc0-sum(X[off[i]:off[i+1]]@(b[4][tri(b[2])[3]]*tri(b[2])[2]) for i,b in enumerate(C.sos))+lm@M.b; C.X=X; C.z=q['z']; C.sig=q['sig']*9
    return -q['primal'],-du,abs(res).sum()
def main():
  cf=json.load(open(sys.argv[1])); t0=time.time(); d=pickle.load(open(sys.argv[2],'rb')); M=Model(cf,int(sys.argv[3])/4096); C=Corners(M); sc=[M.eblock(r,d['T'],d['mu'],d['h'])[5] for r in d['recs']]
  C.load(d['recs'],d['X'],d['off'],d['dims'],sc)
  if 'sym' in sys.argv: C.symm()
  C.start(d['T'],d['mu'],d['h'],d['X'],d['z'],d['sig'])
  for c in sys.argv[4].split(';'):
    T,mu,h=map(float,c.split(',')); p,du,r=C.run(T,mu,h,int(sys.argv[5])); print('CORNER from (%g,%g,%g)%s at T %g mu %g h %g primal/dual %.4f/%.4f rest %.4f estimate %.4f t %.0f'%(d['T'],d['mu'],d['h'],' sym' if 'sym' in sys.argv else '',T,mu,h,p,du,r,du+r,time.time()-t0),flush=True)
if __name__=='__main__': main()
E
HOME pull H6n/scan H6n/log; ls ../scan
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; time timeout 118 nice -n 10 $P corner.py h0.json ../scan/p_0.25_1_0.pkl -160 "0.25,1,0;0.25,1,0.5" 200 2>&1 | grep -v "^  run"
~~~~

### 2026-12-24T04:52:39Z output

~~~~
p_0.25_1_0.25.pkl
p_0.25_1_0.5.pkl
p_0.25_1_0.75.pkl
p_0.25_1_0.pkl
p_0.25_2_0.5.pkl
p_0.25_2_0.75.pkl
p_0.25_2_0.pkl
p_0.25_2_1.pkl
counts {'Ec': 617}
stationarity relations 186 skipped (outside the moment set) 3762
blocks 175 moments 29183 free 29183 t 9
model t 15 relations 186
variables in squares 29139 of 29182 relations 186
CORNER from (0.25,1,0) at T 0.25 mu 1 h 0 primal/dual 1.2976/1.2970 rest 0.0025 estimate 1.2994 t 75
CORNER from (0.25,1,0) at T 0.25 mu 1 h 0.5 primal/dual 1.2974/1.2969 rest 0.0015 estimate 1.2985 t 116

real	1m57.599s
user	1m51.406s
sys	0m6.038s
~~~~

### 2026-12-24T04:52:48Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; timeout 119 nice -n 10 $P corner.py h0.json ../scan/p_0.25_1_0.pkl -160 "0.25,1,1;0.25,1,1.5" 160 2>&1 | grep CORNER; HOME push H6n/s
~~~~

### 2026-12-24T04:54:41Z output

~~~~
CORNER from (0.25,1,0) at T 0.25 mu 1 h 1 primal/dual 1.2978/1.2971 rest 0.0030 estimate 1.3001 t 68
CORNER from (0.25,1,0) at T 0.25 mu 1 h 1.5 primal/dual 1.2977/1.2972 rest 0.0021 estimate 1.2992 t 111
~~~~

### 2026-12-24T04:55:01Z agent

~~~~
The vectors found at h = 0 give the same bound at h = 1.5, with no loss. That is too good to accept unchecked, so I'm testing the functional on known states and at very large h before building on it.
~~~~

### 2026-12-24T04:55:08Z tool call: Bash

~~~~
cd HOME cat > t_odd.py <<'E'
from corner import *
cf=json.load(open('h0.json')); d=pickle.load(open('../scan/p_0.25_1_0.pkl','rb')); M=Model(cf,-160/4096); C=Corners.__new__(Corners); C.M=M
sc=[M.eblock(r,d['T'],d['mu'],d['h'])[5] for r in d['recs']]; C.load(d['recs'],d['X'],d['off'],d['dims'],sc)
v0=C.vE(.25,1,0); vh=C.vE(.25,1,1.); vm=C.vE(.25,2,0); od=vh-v0; ev=vm-v0
wt={}
for k,x,F in C.Fs: wt[k[0],k[1]]=wt.get((k[0],k[1]),0)+(F[:,0]**2).sum()
print({k:round(v,3) for k,v in wt.items()})
def show(v,t):
  o=np.argsort(-abs(v))[:12]; print(t,'sum|.| %.3f'%abs(v).sum()); [print('   %9.4f'%v[i],M.P['mons'][i]) for i in o]
show(od,'d/dh'); show(ev,'d/dmu')
# product states: every site has occupations with probabilities; translation invariant Gaussian without hopping: <monomial> = product of densities if diagonal
def prod(nu,nd):
  r=np.zeros(len(M.P['mons']))
  for i,m in enumerate(M.P['mons']):
    c=[o[1:] for o in m if o[0]==0]; a=[o[1:] for o in m if o[0]==1]
    if sorted(c)==sorted(a):
      # sign: c+_1..c+_k c_k'.. -> prod n times permutation sign
      p=1.; sgn=1; aa=list(a)
      for o in reversed(c):
        j=aa.index(o); sgn*=(-1)**j; aa.pop(j); p*=(nu if o[0]==0 else nd)
      r[i]=sgn*p
  return r
q=-(M.cQ)
for nu,nd in ((.5,.5),(.34,.34),(1,0),(.7,0),(.6,.1),(0,1)):
  w=prod(nu,nd); print('product state',nu,nd,'sum E(h=0) %.4f  E(h=1) %.4f  E(h=3) %.4f  E(h=-1) %.4f (kappa must exceed Q+E, Q=0 here)'%(v0@w,vh@w,C.vE(.25,1,3.)@w,C.vE(.25,1,-1.)@w))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; timeout 118 nice -n 10 $P t_odd.py 2>&1 | tail -40
~~~~

### 2026-12-24T04:55:26Z output

~~~~
counts {'Ec': 617}
stationarity relations 186 skipped (outside the moment set) 3762
blocks 175 moments 29183 free 29183 t 8
model t 15 relations 186
{('a1/2e|d', 'A1'): np.float64(0.105), ('a1/2e|d', 'B1'): np.float64(0.028), ('a1/2e|d', 'E'): np.float64(0.005), ('a1/2e|u', 'A1'): np.float64(0.105), ('a1/2e|u', 'B1'): np.float64(0.028), ('a1/2e|u', 'E'): np.float64(0.005)}
d/dh sum|.| 2.162
     -0.4171 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 1), (1, 1, 0, 1))
      0.4171 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 1), (1, 1, 0, 0), (1, 0, 0, 1), (1, 1, 0, 1))
      0.0987 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 1), (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 0, 1))
     -0.0987 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 1, 0, 0), (1, 0, 0, 1))
     -0.0763 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 1))
     -0.0763 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, 0, 0, 1))
     -0.0681 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 1, 1))
     -0.0681 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, 0, 1, 1))
     -0.0652 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (1, 0, 0, 0), (1, 0, 0, 2), (1, 1, 0, 2))
      0.0652 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 2), (1, 1, 0, 0), (1, 0, 0, 2), (1, 1, 0, 2))
      0.0488 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 1), (1, 1, 0, 2))
      0.0488 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 1), (1, 1, 0, 0), (1, 1, 0, 1), (1, 0, 0, 2))
d/dmu sum|.| 5.502
     -1.6534 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0))
      0.7120 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 1))
     -0.7120 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, 0, 0, 1))
      0.4133 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 0, 1), (1, 1, 0, 1))
      0.4133 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 1), (1, 1, 0, 0), (1, 0, 0, 1), (1, 1, 0, 1))
      0.1803 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 1, 0, 1))
      0.0958 ((0, 0, 0, 0), (0, 1, 0, 1), (1, 1, 0, 0), (1, 0, 1, 0))
      0.0681 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 1, 1))
     -0.0681 ((0, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, 0, 1, 1))
      0.0652 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (1, 0, 0, 0), (1, 0, 0, 2), (1, 1, 0, 2))
      0.0652 ((0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 2), (1, 1, 0, 0), (1, 0, 0, 2), (1, 1, 0, 2))
     -0.0518 ((0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 0, 0), (1, 1, 0, 1))
product state 0.5 0.5 sum E(h=0) -2.8375  E(h=1) -2.8375  E(h=3) -2.8375  E(h=-1) -2.8375 (kappa must exceed Q+E, Q=0 here)
product state 0.34 0.34 sum E(h=0) -1.3125  E(h=1) -1.3125  E(h=3) -1.3125  E(h=-1) -1.3125 (kappa must exceed Q+E, Q=0 here)
product state 1 0 sum E(h=0) 0.0467  E(h=1) 0.0626  E(h=3) 0.0944  E(h=-1) 0.0308 (kappa must exceed Q+E, Q=0 here)
product state 0.7 0 sum E(h=0) 0.0356  E(h=1) 0.0458  E(h=3) 0.0664  E(h=-1) 0.0253 (kappa must exceed Q+E, Q=0 here)
product state 0.6 0.1 sum E(h=0) -0.6633  E(h=1) -0.6530  E(h=3) -0.6323  E(h=-1) -0.6736 (kappa must exceed Q+E, Q=0 here)
product state 0 1 sum E(h=0) 0.0467  E(h=1) 0.0308  E(h=3) -0.0010  E(h=-1) 0.0626 (kappa must exceed Q+E, Q=0 here)
~~~~

### 2026-12-24T04:56:18Z tool call: Bash

~~~~
[line removed: private text]
cd s; cat > cor1.sh <<"E"
P=python
$P corner.py h0.json ../scan/p_0.25_1_0.pkl -160 "0.25,1,0;0.25,1,3;0.25,1,6;0.25,1,12;0.25,0.5,3;0.25,1.5,3" 250
$P corner.py h0.json ../scan/p_0.25_2_0.pkl -160 "0.25,2,0;0.25,2,1;0.25,2,3;0.25,1.5,3;0.25,2.5,3;0.25,2,6" 250
$P corner.py h0.json ../scan/p_0.25_3_0.pkl -160 "0.25,3,0;0.25,3,0.5;0.25,3,1;0.25,3,2;0.25,3,4" 250
E
cat > cor0.sh <<"E"
P=python
$P corner.py h0.json ../scan/p_0.25_0_0.pkl -160 "0.25,0,0;0.25,0,1;0.25,0,3;0.25,0,6" 250
$P hrun.py h0.json ../scan -160 "0.25,4,0;0.25,1.5,0;0.2,1,0;0.2,0,0" 3 300
$P corner.py h0.json ../scan/p_0.25_4_0.pkl -160 "0.25,4,0;0.25,4,0.5;0.25,4,1;0.25,4,2;0.25,4,4" 250
E
[line removed: private text]
~~~~

### 2026-12-24T04:56:19Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T04:56:21Z tool call: Bash

~~~~
ssh server3 'cd HOME grep -h "round 3" log/a.log log/b.log | cut -c1-170'
~~~~

### 2026-12-24T04:56:22Z output

~~~~
MID T 0.25 mu 1 h 0 round 3 blocks 153 kappa 1.3004/1.2974 K 1.3238 L 0.888 M 30.11 nu 0.3333 nd 0.3333 D 0.0343 t 82
MID T 0.25 mu 1 h 0.25 round 3 blocks 151 kappa 1.2988/1.2956 K 1.3217 L 0.888 M 30.45 nu 0.3346 nd 0.3291 D 0.0334 t 82
MID T 0.25 mu 1 h 0.5 round 3 blocks 157 kappa 1.2940/1.2908 K 1.3172 L 0.905 M 31.10 nu 0.3358 nd 0.3263 D 0.0320 t 83
MID T 0.25 mu 1 h 0.75 round 3 blocks 161 kappa 1.2865/1.2823 K 1.3129 L 0.985 M 33.13 nu 0.3499 nd 0.3274 D 0.0314 t 83
MID T 0.25 mu 1 h 1 round 3 blocks 163 kappa 1.2731/1.2661 K 1.3041 L 1.091 M 35.56 nu 0.3697 nd 0.3272 D 0.0307 t 84
MID T 0.25 mu 1 h 1.5 round 3 blocks 172 kappa 1.2128/1.1900 K 1.2539 L 1.241 M 36.55 nu 0.4351 nd 0.2900 D 0.0262 t 85
MID T 0.25 mu 1 h 2 round 3 blocks 177 kappa 0.9874/0.9550 K 1.0166 L 0.791 M 21.38 nu 0.6146 nd 0.1446 D 0.0158 t 85
MID T 0.25 mu 2 h 0 round 3 blocks 177 kappa 1.3211/1.3160 K 1.3449 L 0.980 M 34.61 nu 0.3685 nd 0.3685 D 0.0469 t 82
MID T 0.25 mu 2 h 0.5 round 3 blocks 169 kappa 1.2950/1.2839 K 1.3253 L 1.163 M 39.74 nu 0.4080 nd 0.3634 D 0.0476 t 83
MID T 0.25 mu 2 h 0.75 round 3 blocks 172 kappa 1.2682/1.2523 K 1.3044 L 1.312 M 43.46 nu 0.4251 nd 0.3668 D 0.0468 t 84
MID T 0.25 mu 2 h 1 round 3 blocks 173 kappa 1.2362/1.2166 K 1.2806 L 1.478 M 46.57 nu 0.4408 nd 0.3705 D 0.0458 t 84
MID T 0.25 mu 2 h 1.5 round 3 blocks 171 kappa 1.1525/1.1285 K 1.2210 L 1.893 M 52.01 nu 0.4737 nd 0.3691 D 0.0418 t 84
MID T 0.25 mu 2 h 2 round 3 blocks 174 kappa 1.0277/0.9688 K 1.1273 L 2.241 M 49.48 nu 0.5520 nd 0.3052 D 0.0342 t 84
MID T 0.25 mu 2 h 3 round 3 blocks 184 kappa 0.3909/0.2877 K 0.4190 L 0.607 M 12.67 nu 0.8590 nd 0.0734 D 0.0085 t 86
~~~~

### 2026-12-24T04:56:30Z tool call: Bash

~~~~
cd HOME cat > s/inspect_cert.py <<'E'
import numpy as np,json,glob,sys
ops=json.load(open(sys.argv[1]+'/ops.json')); B=ops['blocks']; ee=[(i,b['name'],b['irrep'],len(b['ops'])) for i,b in enumerate(B) if b['kind']=='eeb']; print(ee)
for fn in sorted(glob.glob(sys.argv[1]+'/k_*.npz')):
  z=np.load(fn); w={}
  for q,(b,x4) in enumerate(z['eblocks']): R=z[f'E{q}']/2.**34; k=B[b]['name'][:4]; w[k]=w.get(k,0)+(R[:,0]**2).sum()
  print(fn.split('/')[-1],'eeb blocks',len(z['eblocks']),{k:round(float(v),4) for k,v in w.items()},'R shapes',[z[f'E{q}'].shape for q in range(3)])
E
python3 -V >/dev/null; P=python; nice -n 10 $P s/inspect_cert.py ../H6/release/cert/a; nice -n 10 $P s/inspect_cert.py ../H6/release/cert/b
~~~~

### 2026-12-24T04:56:31Z output

~~~~
[(40, 'a1/2e', 'A1', 38), (41, 'a1/2e', 'A2', 8), (42, 'a1/2e', 'B1', 34), (43, 'a1/2e', 'B2', 10), (44, 'a1/2e', 'E', 44), (45, 'c1/2e', 'A1', 38), (46, 'c1/2e', 'A2', 8), (47, 'c1/2e', 'B1', 34), (48, 'c1/2e', 'B2', 10), (49, 'c1/2e', 'E', 44)]
k_0.25_0.319_-1_0.25.npz eeb blocks 104 {'a1/2': 0.3926, 'c1/2': 0.0261} R shapes [(2, 1, 38), (2, 1, 38), (1, 1, 38)]
k_0.25_0.319_0.25_0.75.npz eeb blocks 111 {'a1/2': 0.4691, 'c1/2': 0.0076} R shapes [(2, 1, 38), (2, 1, 38), (2, 1, 34)]
k_0.25_0.319_0.75_1.25.npz eeb blocks 153 {'a1/2': 0.5019, 'c1/2': 0.0423} R shapes [(2, 1, 38), (2, 1, 38), (2, 1, 34)]
k_0.25_0.319_1.25_1.75.npz eeb blocks 117 {'a1/2': 0.4512, 'c1/2': 0.1032} R shapes [(2, 1, 38), (3, 1, 38), (1, 1, 38)]
k_0.25_0.319_1.75_2.25.npz eeb blocks 111 {'a1/2': 0.4548, 'c1/2': 0.1408} R shapes [(2, 1, 38), (3, 1, 38), (2, 1, 38)]
k_0.25_0.319_2.25_3.npz eeb blocks 134 {'a1/2': 0.5394, 'c1/2': 0.1928} R shapes [(2, 1, 38), (3, 1, 38), (1, 1, 38)]
k_0.25_0.319_3_4.npz eeb blocks 133 {'a1/2': 0.5254, 'c1/2': 0.2152} R shapes [(3, 1, 38), (3, 1, 38), (2, 1, 38)]
[(40, 'a1/2e', 'A1', 10), (41, 'a1/2e', 'B1', 8), (42, 'a1/2e', 'E', 8), (43, 'c1/2e', 'A1', 10), (44, 'c1/2e', 'B1', 8), (45, 'c1/2e', 'E', 8)]
k_0.25_0.319_-99_-1.npz eeb blocks 25 {'a1/2': 0.2307} R shapes [(1, 1, 10), (1, 1, 10), (1, 1, 10)]
~~~~

### 2026-12-24T04:56:56Z tool call: Bash

~~~~
cd HOME find . -name "mid_*.pkl" -size +1k | xargs ls -la 2>/dev/null | head -40; grep -n "SETS\|spec" search/README.md 2>/dev/null; ls -d dr chk/* | head -30
~~~~

### 2026-12-24T04:56:56Z output

~~~~
-rw-rw-r-- 1 USER USER  7587122 Dec 23 15:58 ./chk/B4/mid_0.25_1.5_-144.pkl
-rw-rw-r-- 1 USER USER 10861885 Dec 23 16:33 ./chk/B5/mid_0.25_2_-160.pkl
-rw-rw-r-- 1 USER USER 10861885 Dec 23 16:59 ./chk/E2E/mid_0.25_2_-160.pkl
-rw-rw-r-- 1 USER USER 12520344 Dec 23 19:14 ./chk/P/mid_0.25_-0.25_-160.pkl
-rw-rw-r-- 1 USER USER 13532594 Dec 23 18:57 ./chk/P/mid_0.25_0.5_-160.pkl
-rw-rw-r-- 1 USER USER 11990209 Dec 23 17:26 ./chk/P/mid_0.25_1.5_-160.pkl
-rw-rw-r-- 1 USER USER 16646320 Dec 23 18:59 ./chk/P/mid_0.25_1_-160.pkl
-rw-rw-r-- 1 USER USER 13505111 Dec 23 18:24 ./chk/P/mid_0.25_2.6_-160.pkl
-rw-rw-r-- 1 USER USER 12305674 Dec 23 17:18 ./chk/P/mid_0.25_2_-160.pkl
-rw-rw-r-- 1 USER USER 13505111 Dec 23 18:45 ./chk/P/mid_0.25_3.5_-160.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 15:30 ./chk/t4/mid_0.2525_1.5_-144.pkl
-rw-rw-r-- 1 USER USER   946174 Dec 23 16:38 ./chk/t5/mid_0.25_-0.25_-160.pkl
-rw-rw-r-- 1 USER USER   861051 Dec 23 15:48 ./chk/t5/mid_0.25_0_-144.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 15:35 ./chk/t5/mid_0.25_1.5_-144.pkl
-rw-rw-r-- 1 USER USER   925144 Dec 23 15:45 ./chk/t5/mid_0.25_3_-144.pkl
-rw-rw-r-- 1 USER USER   737309 Dec 23 16:35 ./chk/t5/mid_0.2638_-1_-160_low.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 16:39 ./chk/t6/mid_0.25_1.5_-144.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 17:32 ./chk/t7/mid_0.25_1.5_-144.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 16:32 ./review_F/src/t4/mid_0.2525_1.5_-144.pkl
-rw-rw-r-- 1 USER USER   861051 Dec 23 16:32 ./review_F/src/t5/mid_0.25_0_-144.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 16:32 ./review_F/src/t5/mid_0.25_1.5_-144.pkl
-rw-rw-r-- 1 USER USER   925144 Dec 23 16:32 ./review_F/src/t5/mid_0.25_3_-144.pkl
-rw-rw-r-- 1 USER USER   766679 Dec 23 16:50 ./review_F/src/t6/mid_0.25_1.5_-144.pkl
chk/A
chk/B
chk/B4
chk/B5
chk/E2E
chk/L
chk/P
chk/X
chk/Y
chk/__pycache__
chk/angular.py
chk/angular_output.txt
chk/check_dressed.py
chk/conf_A.json
chk/conf_B.json
chk/conf_test.json
chk/nodes.py
chk/part_alg.py
chk/part_cell.py
chk/part_head.py
chk/part_new.py
chk/part_spin.py
chk/seed_1.5_r3.pkl
chk/seed_P1.5.pkl
chk/seed_P2.pkl
chk/t1
chk/t4
chk/t5
chk/t6
chk/t7
~~~~

### 2026-12-24T04:57:53Z tool call: Bash

~~~~
cd HOME cat > pmodel.py <<'E'
"""pmodel.py: moments for states with rotations about the z axis only, spin 0 and 1 parts, in variables even and odd under spin flip.
The blocks for spin down are images of those for spin up, so only the latter are generated."""
import os
os.environ.pop('NOREL',None)
from corner import *
import subprocess,build
os.environ.pop('NOREL',None)                                  # hrun sets it; here the relations for spin >= 2 are used
def canon_py(m):
  best=None;bs=0
  for hc in (0,1):
    q0=[(o[0]^hc,o[1],o[2],o[3]) for o in (m[::-1] if hc else m)]
    for g in range(8):
      a,b,c,d=build.G[g]; q=[(o[0],o[1],a*o[2]+b*o[3],c*o[2]+d*o[3]) for o in q0]; x0=min(o[2] for o in q); y0=min(o[3] for o in q); q=[((o[0],o[2]-x0,o[3]-y0,o[1])) for o in q]; s=1
      for i in range(1,len(q)):
        j=i
        while j>0 and q[j]<q[j-1]: q[j],q[j-1]=q[j-1],q[j]; s=-s; j-=1
      if best is None or q<best: best,bs=q,s
  return tuple((o[0],o[3],o[1],o[2]) for o in best),bs
def generate(sectors,aux,tag,comm):
  bl=[]
  for nm,ps in sectors.items():
    ps=indep(ps)
    for ir in IR:
      r=orbits(ps,ir)
      if r: bl.append((nm,ir,r,0))
  for nm,ps in aux.items():
    ps=indep(ps)
    for ir in IR:
      r=orbits(ps,ir)
      if r: bl+=[(nm+t,ir,r,k) for t,k in ((':G',0),(':C',1),(':R',2))]
  txt=[str(len(bl))]
  for nm,ir,r,ty in bl:
    H=IR[ir]; txt.append(f'{ty} '+f'{len(H)} '+' '.join(f'{g} {c}' for g,c in H)+f' {len(r)}')
    for p in (r if ty!=1 else r+[comm(p) for p in r]): txt.append(f'{len(p)} '+' '.join(f'{c} {len(m)} '+' '.join('%d %d %d %d'%o for o in m) for c,m in p))
  open(f'{D}/{tag}.in','w').write('\n'.join(txt)+'\n'); r=subprocess.run([f'{D}/gen2',f'{tag}.bin',f'{tag}.rel',f'{tag}.mon'],stdin=open(f'{D}/{tag}.in'),capture_output=True,text=True,cwd=D)
  if r.returncode: raise SystemExit(r.stderr)
  mons=[]
  for l in open(f'{D}/{tag}.mon'): v=list(map(int,l.split())); mons.append(tuple(tuple(v[1+4*i:5+4*i]) for i in range(v[0])))
  rel=[]
  for l in open(f'{D}/{tag}.rel'): v=list(map(int,l.split())); rel.append({v[1+2*i]:v[2+2*i] for i in range(v[0])})
  return bl,mons,rel
def eliminate(rels):
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items() if v}; out={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,F(0))+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      else: out[k]=f
    return out
  seen=set()
  for x in rels:
    x={k:v for k,v in x.items() if v}
    if not x: continue
    q=tuple(sorted(x.items()))
    if q in seen: continue
    seen.add(q); r=reduce(x)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  return reduce,piv
class PModel(Model):
  def __init__(M,cf,al):
    t0=time.time(); tag=cf['tag']+'_p%d'%os.getpid(); os.environ['X5']=repr(cf.get('X5',[])); os.environ['L5']=repr(cf.get('L5',[])); st=cf['st']
    SEC=comp({**SETS[st[0]],**eval(st[1:] or '{}')}); AUX=charged(*eval(cf['CH'])); more5(SEC,AUX); M.SEC=SEC; bl,mons,rel=generate(SEC,AUX,tag,commp); print('blocks',max(len(b[2]) for b in bl),'monomials',len(mons),'relations',len(rel),'t %.0f'%(time.time()-t0),flush=True)
    ix={m:i for i,m in enumerate(mons)}; J=[];S=[]; i=0
    while i<len(mons):
      m=mons[i]
      if not m: J.append(i);S.append(1); i+=1; continue
      c,s=canon_py([(o[0],1-o[1],o[2],o[3]) for o in m])
      if c not in ix: ix[c]=len(mons); mons.append(c)
      J.append(ix[c]);S.append(s); i+=1
    J=np.array(J);S=np.array(S); n=M.nm=len(mons); assert (J[J]==np.arange(n)).all(); print('with spin flip',n,'t %.0f'%(time.time()-t0),flush=True)
    P=M.P=dict(mons=mons,blocks=[b[:3] for b in bl]); rep=np.minimum(np.arange(n),J)
    def par(i):                                                # monomial i = c_e e_rep + c_o o_rep
      if J[i]==i: return (1,0) if S[i]>0 else (0,1)
      return (1,1) if rep[i]==i else (int(S[i]),-int(S[i]))
    PR=[par(i) for i in range(n)]
    def split(r):
      e={};o={}
      for k,v in r.items():
        a,b=PR[k]; q=int(rep[k])
        if a: e[q]=e.get(q,0)+a*v
        if b: o[q]=o.get(q,0)+b*v
      return {k:v for k,v in e.items() if v},{k:v for k,v in o.items() if v}
    sp_=[split(r) for r in rel]; re_,pe=eliminate([a for a,_ in sp_]); ro_,po=eliminate([b for _,b in sp_]); del sp_
    reps=np.unique(rep); fe=[int(k) for k in reps if PR[k][0] and k not in pe]; fo=[int(k) for k in reps if PR[k][1] and k not in po]; assert mons[0]==() and fe[0]==0; M.fe=fe[1:]; M.fo=fo
    ve={k:i for i,k in enumerate(M.fe)}; vo={k:len(ve)+i for i,k in enumerate(fo)}; M.var={**{('e',k):i for k,i in ve.items()},**{('o',k):i for k,i in vo.items()}}; M.ne=len(ve); R_=[];C_=[];V_=[]; const=M.const=np.zeros(n)
    Fe={int(k):re_({int(k):1}) for k in reps if PR[k][0]}; Fo={int(k):ro_({int(k):1}) for k in reps if PR[k][1]}
    for k in range(n):
      a,b=PR[k]; q=int(rep[k])
      if a:
        for c,v in Fe[q].items():
          if c==0: const[k]+=a*float(v)
          else: R_.append(k);C_.append(ve[c]);V_.append(a*float(v))
      if b:
        for c,v in Fo[q].items(): R_.append(k);C_.append(vo[c]);V_.append(b*float(v))
    Ex=M.Ex=sp.csr_matrix((V_,(R_,C_)),shape=(n,len(M.var))); print('variables even',len(ve),'odd',len(vo),'t %.0f'%(time.time()-t0),flush=True); Pm=sp.csr_matrix((S.astype(float),(np.arange(n),J)),shape=(n,n))
    tr=np.fromfile(f"{D}/{tag}.bin",dtype=np.int32).reshape(-1,5); stt=np.searchsorted(tr[:,0],np.arange(len(bl)+1)); H=M.H={}; M.SOS=[]; M.sosname=[]
    for b,(nm,ir,rp,ty) in enumerate(bl):
      t=tr[stt[b]:stt[b+1]]; m=len(rp); X=fullm(sp.csr_matrix((t[:,4].astype(float),(t[:,1].astype(np.int64)*m+t[:,2],t[:,3])),shape=(m*m,n)),m)
      if ':' in nm:
        base,q=nm.split(':')
        for sfx,Y in (('|u',X),('|d',X@Pm)): H.setdefault((base+sfx,ir),{})[q]=Y; H[base+sfx,ir]['m']=m
      elif nm in SPIN0: M.SOS.append(M.scaled(nm,ir,m,X)); M.sosname.append((nm,ir))
      else:
        Y=X@Pm; a,b_=(1.25,.25) if nm in('n1','p1','q1') else (1.,0.)
        for sfx,Z in (('|u',a*X+b_*Y),('|d',a*Y+b_*X)): M.SOS.append(M.scaled(nm+sfx,ir,m,Z)); M.sosname.append((nm+sfx,ir))
    del tr
    for x in ('in','bin','rel','mon'):
      if os.path.exists(f'{D}/{tag}.{x}'): os.remove(f'{D}/{tag}.{x}')
    M.keys=sorted(H); rl=relations(P,4); rows=[];bb=[]
    for r in rl:
      v=np.zeros(len(M.var)); k0=0.; seen=0
      row=sum(w*Ex[k] for k,w in r.items()); k0=sum(w*const[k] for k,w in r.items()); e=row[:,:M.ne]; o=row[:,M.ne:]
      if abs(e).sum()>1e-9: rows.append(sp.hstack([e,sp.csr_matrix((1,o.shape[1]))]));bb.append(-k0)
      if abs(o).sum()>1e-9: rows.append(sp.hstack([sp.csr_matrix((1,e.shape[1])),o]));bb.append(0.)
    Bm=sp.vstack(rows).tocsr(); G=(Bm@Bm.T).toarray(); w,U_=np.linalg.eigh(G); k=w>1e-9*w[-1]; Bq=np.asarray((Bm.T@U_[:,k]).T)/np.sqrt(w[k])[:,None]; Bq[abs(Bq)<1e-12]=0; M.B=sp.csr_matrix(Bq); M.b=(U_[:,k].T@np.array(bb))/np.sqrt(w[k])
    tb=table(1,False); f=lambda s:(C(s,(0,0)),A(s,(1,0))); M.hop=M.lin({f(0):2.,f(1):2.}); M.L=M.lin(tb['Lxx'][0]); M.M2=M.lin(tb['Mxx'][0,0]); M.nu,M.nd=[M.lin({(C(s,(0,0)),A(s,(0,0))):1.}) for s in (0,1)]; M.D=M.lin({((0,0,0,0),(0,1,0,0),(1,0,0,0),(1,1,0,0)):-1.})
    ob=[(M.hop,2.),(M.L,4*al),(M.M2,2*al*al)]; M.cQ=-sum(f*v[0] for v,f in ob); M.cQ0=-sum(f*v[1] for v,f in ob); print('model t %.0f relations %d nnz squares %.1fM'%(time.time()-t0,int(k.sum()),sum(b[3].nnz for b in M.SOS)/1e6),flush=True)
if __name__=='__main__':                                      # test on the small set against corner.py
  cf=json.load(open(sys.argv[1])); t0=time.time(); M=PModel(cf,int(sys.argv[2])/4096); import resource; print('peak MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
  if len(sys.argv)>3:
    T,mu,h=map(float,sys.argv[3].split(',')); solve_point(M,cf,T,mu,h,int(sys.argv[4]),int(sys.argv[5]))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; timeout 118 nice -n 10 $P pmodel.py h0.json -160 0.25,1,0.5 0 300 2>&1 | tail -20
~~~~

### 2026-12-24T04:59:18Z output

~~~~
counts {'Ec': 617}
blocks 175 monomials 30194 relations 16113 t 3
with spin flip 30827 t 5
variables even 9183 odd 14418 t 7
stationarity relations 186 skipped (outside the moment set) 3762
model t 13 relations 175 nnz squares 2.8M
peak MB 266
  run 600 iterations, primal 1.326074 dual 1.312545 pr 5.0e-04 dr 2.2e-04 sig 3.4, nnz 3M, factor 2s, total 67s
MID T 0.25 mu 1 h 0.5 round 0 blocks 149 kappa 1.3261/1.3125 K 1.3378 L 0.810 M 33.74 nu 0.3389 nd 0.3356 D 0.0385 t 72
~~~~

### 2026-12-24T04:59:23Z tool call: Bash

~~~~
HOME push H6n/s/pmodel.py; ssh server3 'cd HOME grep -h "mu 1 h 0.5 round" log/a.log | cut -c1-90; for l in c d e f; do echo "== $l"; grep -h "round 3\|CORNER\|EXIT\|rror" log/$l.log 2>/dev/null | cut -c1-175; done; free -g | head -2'
~~~~

### 2026-12-24T04:59:25Z output

~~~~
MID T 0.25 mu 1 h 0.5 round 0 blocks 149 kappa 1.3480/1.3251 K 1.3491 L 0.734 M 36.85 nu 0
MID T 0.25 mu 1 h 0.5 round 1 blocks 127 kappa 1.3122/1.3044 K 1.3286 L 0.839 M 32.28 nu 0
MID T 0.25 mu 1 h 0.5 round 2 blocks 144 kappa 1.3012/1.2972 K 1.3218 L 0.876 M 31.40 nu 0
MID T 0.25 mu 1 h 0.5 round 3 blocks 157 kappa 1.2940/1.2908 K 1.3172 L 0.905 M 31.10 nu 0
== c
MID T 0.25 mu 0 h 0 round 3 blocks 145 kappa 1.2767/1.2743 K 1.3034 L 0.909 M 29.04 nu 0.3211 nd 0.3211 D 0.0274 t 82
MID T 0.25 mu 0 h 0.5 round 3 blocks 148 kappa 1.2684/1.2658 K 1.2931 L 0.876 M 28.65 nu 0.3207 nd 0.3033 D 0.0241 t 83
MID T 0.25 mu 0 h 1 round 3 blocks 152 kappa 1.2494/1.2471 K 1.2712 L 0.772 M 25.25 nu 0.3119 nd 0.2746 D 0.0192 t 83
== d
MID T 0.25 mu 3 h 0 round 3 blocks 187 kappa 1.3080/1.2947 K 1.3353 L 1.221 M 44.59 nu 0.4325 nd 0.4325 D 0.0747 t 85
MID T 0.25 mu 3 h 0.5 round 3 blocks 177 kappa 1.2624/1.2425 K 1.3006 L 1.452 M 49.36 nu 0.4755 nd 0.4050 D 0.0713 t 86
== e
== f
               total        used        free      shared  buff/cache   available
Mem:              62          17          34           0          11          45
~~~~

### 2026-12-24T04:59:45Z tool call: Bash

~~~~
cd HOME cat > big.py <<'E'
"""big.py CONF CERTDIR FILE a4096 "ic:T,mu,h;..." iters [VAL.pkl]
takes the energy-entropy vectors of a released certificate file (h=0, integer arrays) for both spins and completes the identity at (T,mu,h).
ic: corner of the file whose squares start the iteration (same T and mu, h=0).  VAL.pkl: moments of the solved centre (val0.py) as start.  Floating point."""
from pmodel import *
class BigCorners(Corners):
  def cert(C,DIR,fn):
    M=C.M; z=np.load(DIR+'/'+fn); ops=json.load(open(DIR+'/ops.json'))['blocks']; C.names=[(b['name'],b['irrep'],b['kind']) for b in ops]
    mine={(nm,ir,'eeb'):r for nm,ir,r in M.P['blocks'] if nm.endswith(':C') for nm in [nm[:-2]]}; 
    for b in ops:
      if b['kind']=='eeb': r=mine[b['name'],b['irrep'],'eeb']; assert [[[int(c),[list(map(int,o)) for o in m]] for c,m in p] for p in r]==b['ops'],'operators differ'
    C.Fs=[]; C.zc=z
    for q,(b,x4) in enumerate(z['eblocks']):
      nm,ir,_=C.names[b]; Fj=z[f'E{q}']/2.**SH/math.sqrt(2)
      for s in ('|u','|d'): C.Fs.append(((nm+s,ir),x4/4.,Fj))
  def startX(C,ic):
    """squares of corner ic, half for each spin (one third for triplets)"""
    M=C.M; z=C.zc; pos={}; X=[np.zeros(b[2]*(b[2]+1)//2) for b in C.sos]
    for i,(nm,ir) in enumerate(M.sosname): pos[nm,ir,'sos']=i
    for i,k in enumerate(M.keys): pos[k[0],k[1],'eeb']=len(M.SOS)+i
    for q,b in enumerate(z[f'blocks{ic}']):
      nm,ir,kind=C.names[b]; R=z[f'R{ic}_{q}'][:,0]/2.**SH; tg=[(nm,1.)] if nm in SPIN0 else [(nm+s,1/3 if nm in('n1','p1','q1') else .5) for s in ('|u','|d')]
      for t,w in tg: i=pos[t,ir,kind]; m=C.sos[i][2]; ii,jj,wt,_=tri(m); Y=R/C.sos[i][5]; X[i]=(Y.T@Y)[ii,jj]*wt*w
    C.X=np.concatenate(X)
def zstart(M,fn):
  d=pickle.load(open(fn,'rb')); v=d['val']; ix=d['ix']; z=np.zeros(len(M.var)); miss=0
  for k,i in M.var.items():
    if k[0]!='e': continue
    m=M.P['mons'][k[1]]; best=None
    for f in (0,1):
      c,s=canon_py([(o[0],o[1]^f,o[2],o[3]) for o in m])
      if c in ix: best=s*v[ix[c]]; break
    if best is None: miss+=1
    else: z[i]=best
  print('start moments missing',miss,flush=True); return z
def main():
  cf=json.load(open(sys.argv[1])); t0=time.time(); M=PModel(cf,int(sys.argv[4])/4096); C=BigCorners(M); C.cert(sys.argv[2],sys.argv[3]); print('ready t %.0f'%(time.time()-t0),flush=True); z0=zstart(M,sys.argv[7]) if len(sys.argv)>7 else np.zeros(len(M.var)); last=None
  for c in sys.argv[5].split(';'):
    ic,c=c.split(':'); T,mu,h=map(float,c.split(','))
    if ic!=last: C.startX(int(ic)); C.z=z0[C.use]; C.sig=float(os.environ.get('SIG','1')); C.l0=C.pinvB@(M.cQ-M.Ex.T@C.vE(T,mu,0.)-C.At(C.X)); last=ic
    p,du,r=C.run(T,mu,h,int(sys.argv[6])); import resource; print('CORNER %s T %g mu %g h %g need %.4f primal/dual %.5f/%.5f rest %.4f estimate %.5f sig %.2g t %.0f peak %d MB'%(sys.argv[3],T,mu,h,16*T/math.pi,p,du,r,du+r,C.sig,time.time()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024),flush=True)
if __name__=='__main__': main()
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; timeout 118 nice -n 10 $P big.py h0.json ../../H6/release/cert/b k_0.25_0.319_-99_-1.npz -160 "0:0.25,-1,0;0:0.25,-1,3" 120 2>&1 | tail -12
~~~~

### 2026-12-24T05:01:10Z output

~~~~
stationarity relations 186 skipped (outside the moment set) 3762
model t 12 relations 175 nnz squares 2.8M
variables in squares 23464 of 23601 relations 172
ready t 17
  run 120 iterations, primal 1.243773 dual 1.241613 pr 3.8e-04 dr 1.2e-04 sig 1.5, nnz 3M, factor 1s, total 11s
  run 150 iterations, primal 1.242821 dual 1.241264 pr 2.1e-04 dr 9.5e-06 sig 0.5, nnz 3M, factor 0s, total 11s
  run 150 iterations, primal 1.242659 dual 1.241240 pr 1.8e-04 dr 2.1e-06 sig 0.17, nnz 3M, factor 0s, total 12s
CORNER k_0.25_0.319_-99_-1.npz T 0.25 mu -1 h 0 need 1.2732 primal/dual 1.24266/1.24124 rest 0.0008 estimate 1.24202 sig 1.5 t 51 peak 460 MB
  run 120 iterations, primal 1.265356 dual 1.265241 pr 4.7e-04 dr 1.8e-04 sig 1.5, nnz 3M, factor 0s, total 11s
  run 150 iterations, primal 1.265139 dual 1.264787 pr 3.2e-04 dr 1.5e-05 sig 0.5, nnz 3M, factor 0s, total 12s
  run 150 iterations, primal 1.265095 dual 1.264709 pr 2.9e-04 dr 2.3e-06 sig 0.17, nnz 3M, factor 0s, total 10s
CORNER k_0.25_0.319_-99_-1.npz T 0.25 mu -1 h 3 need 1.2732 primal/dual 1.26509/1.26471 rest 0.0014 estimate 1.26609 sig 1.5 t 84 peak 460 MB
~~~~

### 2026-12-24T05:01:24Z tool call: Bash

~~~~
cd HOME cat > val0.py <<'E'
"""moments at the solved centres of the released cells (even under spin flip), for the start of big.py.  run inside a copy of the released search folder: val0.py CONF OUT.pkl MID.pkl..."""
import sys,json,os,pickle
from dr import *
from dr3 import more5
cf=json.load(open(sys.argv[1])); tag='v0_%d'%os.getpid(); os.environ['X5']=repr(cf.get('X5',[])); os.environ['L5']='[]'; st=cf['st']
SEC=comp({**SETS[st[0]],**eval(st[1:] or '{}')}); AUX=charged(*eval(cf['CH'])); more5(SEC,AUX); P=make(SEC,tag,verbose=False,aux=AUX,comm=commp); print('moments',len(P['mons']),len(P['free']),flush=True)
i1=mid(P,())[0]; free=[k for k in P['free'] if k!=i1]; var={k:i for i,k in enumerate(free)}; ix={m:i for i,m in enumerate(P['mons'])}
for x in ('in','bin','rel','mon'):
  if os.path.exists(f'{D}/{tag}.{x}'): os.remove(f'{D}/{tag}.{x}')
for fn in sys.argv[3:]:
  z=pickle.load(open(fn,'rb'))['z']; assert len(z)==len(free),(len(z),len(free)); val=np.array([sum(float(b)*(1. if a==i1 else z[var[a]]) for a,b in P['full'][k].items()) for k in range(len(P['mons']))]); pickle.dump(dict(ix=ix,val=val),open(sys.argv[2]+'/val_'+os.path.basename(fn)[4:],'wb')); print(fn,flush=True)
E
HOME push H6n/s H6/release/cert H6/release/search H6/chk/P; ssh server3 'cd HOME ls H6/chk/P | head -30; mkdir -p H6n/s0 H6n/val; cp H6/release/search/* H6n/s0/; cp H6n/s/val0.py H6n/s0/; cd H6n/s0; g++ -O2 -o gen gen.cpp 2>/dev/null; cd ../s; g++ -O2 -o gen2 gen2.cpp 2>/dev/null
[line removed: private text]
cat > g.sh <<"E"
P=python
(cd ../s0; $P val0.py conf_B.json ../val ../../H6/chk/P/mid_*.pkl)
$P big.py conf_B.json ../../H6/release/cert/a k_0.25_0.319_1.25_1.75.npz -160 "0:0.25,1.25,0;0:0.25,1.25,1;0:0.25,1.25,2;0:0.25,1.25,3" 200 ../val/val_0.25_1.5_-160.pkl
E
[line removed: private text]
~~~~

### 2026-12-24T05:01:41Z output

~~~~
k_0.25_0.319_0.25_0.75.npz
k_0.25_0.319_0.75_1.25.npz
k_0.25_0.319_-1_0.25.npz
k_0.25_0.319_1.25_1.75.npz
k_0.25_0.319_1.75_2.25.npz
k_0.25_0.319_2.25_3.npz
k_0.25_0.319_3_4.npz
mid_0.25_-0.25_-160.pkl
mid_0.25_0.5_-160.pkl
mid_0.25_1_-160.pkl
mid_0.25_1.5_-160.pkl
mid_0.25_2_-160.pkl
mid_0.25_2.6_-160.pkl
mid_0.25_3.5_-160.pkl
ops.json
seed.pkl
[line removed: private text]
MID T 0.25 mu 0 h 0 round 3 blocks 145 kappa 1.2767/1.2743 K 1.3034 L 0.909 M 29.04 nu 0.3211 nd 0.3211 D 0.0274 t 82
MID T 0.25 mu 0 h 0.5 round 3 blocks 148 kappa 1.2684/1.2658 K 1.2931 L 0.876 M 28.65 nu 0.3207 nd 0.3033 D 0.0241 t 83
MID T 0.25 mu 0 h 1 round 3 blocks 152 kappa 1.2494/1.2471 K 1.2712 L 0.772 M 25.25 nu 0.3119 nd 0.2746 D 0.0192 t 83
MID T 0.25 mu 0 h 1.5 round 3 blocks 161 kappa 1.1840/1.1733 K 1.2035 L 0.627 M 19.29 nu 0.3867 nd 0.1946 D 0.0138 t 82
MID T 0.25 mu 3 h 0 round 3 blocks 187 kappa 1.3080/1.2947 K 1.3353 L 1.221 M 44.59 nu 0.4325 nd 0.4325 D 0.0747 t 85
MID T 0.25 mu 3 h 0.5 round 3 blocks 177 kappa 1.2624/1.2425 K 1.3006 L 1.452 M 49.36 nu 0.4755 nd 0.4050 D 0.0713 t 86
MID T 0.25 mu 3 h 1 round 3 blocks 173 kappa 1.1809/1.1596 K 1.2427 L 1.876 M 55.54 nu 0.4898 nd 0.4151 D 0.0660 t 83
MID T 0.25 mu 3 h 1.5 round 3 blocks 168 kappa 1.0916/1.0679 K 1.1828 L 2.378 M 62.02 nu 0.5006 nd 0.4236 D 0.0601 t 83
~~~~

### 2026-12-24T05:01:44Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T05:01:46Z tool call: Bash (Wait for the large-set field test on server3)

~~~~
timeout 14000 ssh server3 'cd HOME until grep -q "^EXIT" log/g.log 2>/dev/null; do sleep 30; done; cat log/g.log; echo; cat log/e.log | grep "CORNER\|EXIT"'
~~~~

### 2026-12-24T05:01:47Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T05:01:47Z output

~~~~
Command running in background with ID: bb4c60sre. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T05:02:33Z agent

~~~~
While the large-set test runs, I'm writing up what can be proved without any computing: the sectors with |N_up - N_down| <= 1, by a weight on the total spin.
~~~~

### 2026-12-24T05:02:54Z tool call: Bash

~~~~
cat > HOME <<'E'
# Sectors with |N_↑ - N_↓| <= 1: the exponent 1/4 for T >= 0.25, no new certificates

Notation and numbering as in proof.md of the released package. Not yet read by a second agent.

**Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the released theorem) such that for all T >= T*, all even L, all i, j and all (N_↑, N_↓) with |N_↑ - N_↓| <= 1, |<Δ†_iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). As in Section 5, C exists by compactness and has no value.

**Idea.** H_b commutes with spin rotations. Every multiplet of total spin S has exactly one state in the sector, so the sector trace weighs a multiplet with 1, the trace over all S_z with 2S+1. A weight that is close to 1/(2S+1) for large S and varies slowly with S changes the local inequalities by an arbitrarily small amount, and it compares with the sector trace within a constant factor.

## 1. The weight

Fix N. Let m = 0 for even N and m = 1/2 for odd N. By spin flip it is enough to treat the sector N_↑ - N_↓ = 2m. Let 𝓗_N be the space of N particles (all S_z), Ŝ >= 0 the operator with Ŝ(Ŝ+1) = total spin squared, and for a number K >= 1

    g_K(Ŝ) = K/(2Ŝ + K).

H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. Let M be spin symmetric, neutral and positive. On total spin S its trace over 𝓗_N is 2S+1 times its trace over the states with S_z = m, because S - m is an integer >= 0. As 1 <= (2S+1)K/(2S+K) <= K for all S >= 0,

    Tr_{N,m} M <= Tr_N g_K(Ŝ) M <= K Tr_{N,m} M.                                                                 (B1)

## 2. The rotation

(1) of Section 1 holds in the sector. With (B1) for M = e^{-βS} and M = e^{-βH}

    |Tr_{N,m} Δ†_xΔ_y e^{-βH}| <= 2 (R/a_0)^{-4q} Tr_N g_K(Ŝ)e^{-βS},      Tr_N g_K(Ŝ)e^{-βH} <= K Tr_{N,m} e^{-βH}.

So it is enough to bound Tr_N g_K(Ŝ)e^{-βS} / Tr_N g_K(Ŝ)e^{-βH} for one fixed K, by the power of R/a_0 that Section 1 finds. Let <.>_{b,N,K} be the state with density matrix proportional to g_K(Ŝ)e^{-βH_b} on 𝓗_N. As g_K(Ŝ) commutes with H_b and S, it is e^{-β H'} with H' = H_b - T ln g_K(Ŝ), and

- S = H_1 + O(1) gives Tr_N g_K e^{-βS} <= O(1) Tr_N g_K e^{-βH_1};
- (4) holds with <.>_{b,N,K}, and <[W,H_b]>_{b,N,K} = 0 because the state commutes with H_b, so the term with [W,H] is O(1) as before;
- the angular part: the Proposition of Section 2 holds in the sector (N_↑,N_↓), so by (B1) Tr_N g_K e^{-βH_0} <= K Tr_{N,m} e^{-βH_0} <= K C(λ_0) Tr_{N,m} e^{-βH} <= K C(λ_0) Tr_N g_K e^{-βH}.

For T >= 0.319 the first part of (5) is an operator inequality, so it holds in this state, and any K, for example K = 1, will do. (There the released argument also works in every sector (N_↑, N_↓) without this step.) For T* <= T <= 0.319 the theorem follows with q = λ/8 from

**Theorem F'.** There are K and C' such that for all T in [T*, 0.319], 0 < q <= 1, 0 <= b <= 1, even L, all N and all x, y with r >= 8a_0:  <Rad>_{b,N,K} <= κ̃(T) Σ_iw_i + C'.

## 3. Proof of Theorem F'

Suppose it is false. Then for every k = 1, 2, ... it fails for K = k and C' = k: there are parameters with <Rad>_{b_k,N_k,K=k} > κ̃(T_k)W_k + k. Define ω as in Step 1 of Section 5 from these states. We show (T), (E) and (E') for ω. After that the proof of Theorem F uses only these three properties and ω(Q) >= κ̃(T), and it applies word for word.

(T) is clear. For (E) and (E') apply Lemma 1, and its scalar form, to the Hamiltonian H' = H_b - T ln g_K(Ŝ) on 𝓗_N. The only new term on the left side is -T<B†[ln g_K(Ŝ), B]>.

**Lemma B.** Let B be a neutral local operator, a polynomial in the c†, c of degree at most D. Then ‖[ln g_K(Ŝ), B]‖ <= (D+1)(D/K)‖B‖ on 𝓗_N, for all N and L.

*Proof.* c†_xσ and c_xσ are components of spinors, so B is a sum of tensor operators of rank at most D/2. With P_S the projection on total spin S, P_{S'}BP_S = 0 unless |S'-S| <= D/2. For neutral B, S' - S = δ is an integer. So [ln g_K(Ŝ), B] = Σ_δ Σ_S (ln g_K(S+δ) - ln g_K(S)) P_{S+δ}BP_S, a sum over at most D+1 values of δ. For fixed δ the terms with different S have orthogonal ranges and orthogonal supports, so the norm of the sum over S is at most ‖B‖ max_S |ln(2S+K) - ln(2S+2δ+K)| <= ‖B‖·2|δ|/K <= ‖B‖ D/K, as both arguments are at least K. ∎

So the new term is at most T(D+1)(D/K)‖B‖² for the translated operators τ_iB, uniformly in i, N and L. It tends to zero, because K = k → ∞. The replacement of H_b by H is as in Step 1. So (E) and (E') hold for ω, for all B, B_1..B_n in 𝒜 and all real x. ∎

## Remarks

- Nothing is assumed about the distribution of the total spin. In particular it is not needed that small total spin is rare.
- In ω the operators B may change S_z. That is why one chemical potential serves both spins (Step 4), as at fixed N.
- |N_↑ - N_↓| = 2m > 1: the sector contains only S >= m. For bounded m, (B1) becomes Tr_{N,m}M <= Tr_N g_K M <= K Tr_{N,m_0}M with m_0 = 0 or 1/2, so one needs in addition Tr_{N,m_0}e^{-βH} <= C_m Tr_{N,m}e^{-βH}. This is not proved here. For m of the order L² the weight of the multiplets with S >= m has an edge, which acts like a field, and the argument does not apply. These sectors need certificates at two chemical potentials (PLAN.md).
E
ssh server3 'tail -c 600 HOME 2>/dev/null; free -g | sed -n 2p'
~~~~

### 2026-12-24T05:02:55Z output

~~~~
Mem:              62          15          34           0          13          47
~~~~

### 2026-12-24T05:03:39Z agent

~~~~
The balanced sector is written up. Next the changed checker, so that a certificate from the pilot can be tested exactly rather than only in floating point.
~~~~

### 2026-12-24T05:04:24Z tool call: Bash

~~~~
cd HOME mkdir -p chk; cp ../H6/release/angular.py chk/; cat > chk/mk.py <<'E'
# builds check_field.py from the released checker by named replacements, so that every difference is visible here
s=open('../../H6/release/check_dressed.py').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
i=s.index('"""'); j=s.index('"""',i+3)+3
s=s[:i]+'''"""Exact check of upper bounds kappa on the dressed kinetic density Q (as in check_dressed.py) in states with two chemical potentials, one for each
spin: H - mu_u N_u - mu_d N_d, hopping 1, U = 8, for all (T, mu_u, mu_d) in the cells of a cover.          usage: check_field.py CERTDIR [CERTDIR ..]

Symmetries used: translations, D4, complex conjugation, spin rotations about the z axis.  No spin flip, no other spin rotations.
File f_*.npz: strip [T1,T2]; vertices v_1..v_n in the plane (mu_u,mu_d); directions in which the cell is unbounded; energy-entropy vectors E{q} with a
spin label (0 up, 1 down), the same at all vertices; for each c = 2v+t (vertex v, temperature T_{t+1}) squares R{c}_{q} and multipliers lam{c}.
At each c the program verifies in integers   -Q = sum of squares + sum of energy-entropy expressions + sum_A lam_A [H,A] + r_1 + sum_m r_m m   modulo
translations, D4, complex conjugation and operators of total spin >= 2 (see spin_reduction), and kappa_c = -r_1 + (5/3) sum |r_m|.
An operator of the 'eeb' blocks changes N_u by -ch and leaves N_d; its spin-flipped image changes N_d.  The expression for spin s contains +ch mu_s P+P, so it is
affine in (T,mu_u,mu_d), and a cell may be unbounded towards mu_s = -infinity (+infinity) if all its expressions for spin s have ch = +1 (-1).
Cover: the plane is reduced to mu_u >= mu_d, mu_u + mu_d <= 8 by spin flip and by the particle-hole map."""'''+s[j:]
rep('def poly(p):','''def flips(p): 
  o={}
  for (P,Q),c in p.items(): A,s=srt([a^1 for a in P]); B,t=srt([a^1 for a in Q]); o[A,B]=s*t*c
  return o
def lower(p):
  """[S-,p], S- = sum c+_d c_u:  c+_u -> c+_d,  c_d -> -c_u"""
  o={}
  for (P,Q),c in p.items():
    for i,a in enumerate(P):
      if not a&1:
        A,s=srt(P[:i]+(a^1,)+P[i+1:])
        if s: o[A,Q]=o.get((A,Q),0)+s*c
    for i,a in enumerate(Q):
      if a&1:
        B,s=srt(Q[:i]+(a^1,)+Q[i+1:])
        if s: o[P,B]=o.get((P,B),0)-s*c
  return {k:v for k,v in o.items() if v}
def poly(p):''')
rep('      for f in(0,1):\n        A2,s=srt([(o-d)^f for o in A1]); B2,t=srt([(o-d)^f for o in B1]);','      for f in(0,):\n        A2,s=srt([(o-d)^f for o in A1]); B2,t=srt([(o-d)^f for o in B1]);')
# operators: charges for each spin, spin-flipped images, lowered partners of the operators that raise S_z by one
i=s.index("    ops=[poly(p) for p in b['ops']]; q="); j=s.index("    out.append(e); print(f\"  block")
s=s[:i]+'''    ops=[poly(p) for p in b['ops']]; cnt=lambda l,s_:sum(1 for a in l if a&1==s_); q={(cnt(P,0)-cnt(Q,0),cnt(P,1)-cnt(Q,1)) for p in ops for P,Q in p}; need(len(q)==1,'charge'); q=q.pop(); L=[adj(p) for p in ops]; Rg=[[act(a,p) for a in g] for p in ops]; chi=[ch[a] for a in g]
    e=dict(kind=b['kind'],n=len(ops),q=q,G=pairs(L,Rg,chi),two=q[0]!=q[1])     # change of (N_u, N_d); two: the spin-flipped block is different
    if abs(q[0]-q[1])==2:                                       # triplets: 4 P+P + (S-P)+(S-P), for every matrix a sum of squares
      l=[lower(p) if q[0]>q[1] else flips(lower(flips(p))) for p in ops]; need(all(l),'lowered operator'); G2=pairs([adj(p) for p in l],[[act(a,p) for a in g] for p in l],chi); G1=e['G']; e['G']=[np.concatenate([G1[t],G2[t]]) for t in range(3)]+[np.concatenate([4*G1[3],G2[3]])]
    if b['kind']=='eeb': need(q in((-1,0),(1,0)),'charge of an energy-entropy block'); e['ch']=-q[0]; C=[comH(p,U) for p in ops]; e['C']=pairs(L,[[act(a,p) for a in g] for p in C],chi); e['R']=pairs(L,Rg,chi,True)
'''+s[j:]
rep("need(all(len(P)==len(Q) for P,Q in p),'neutral operators only')","need(all(len(P)==len(Q) and sum(a&1 for a in P)==sum(a&1 for a in Q) for P,Q in p),'neutral operators only')")
rep("  return out,st,[collect(p) for p in dressed(U)]","""  D_=[collect(p) for p in dressed(U)]
  for e in out:
    if e['two']: e['F']={k:flip_entries(e[k]) for k in('G','C','R') if k in e}
  return out,st,D_
def flip_entries(e):
  \"\"\"entries of the block with all spins exchanged\"\"\"
  I,J,K,V=e; ks=np.unique(K); to=np.zeros(ks.max()+1 if len(ks) else 1,np.int64); sg=to.copy()
  for k in ks.tolist(): P,Q=next(iter(flips({mons[k]:1}).items()))[0],0; (A,B),c=next(iter(flips({mons[k]:1}).items())); i,s=canon((A,B)); need(s!=0,'flip'); to[k]=i; sg[k]=s*c
  return [I,J,to[K],V*sg[K]]""")
s=s.replace("P,Q=next(iter(flips({mons[k]:1}).items()))[0],0; ","")
# relations of spin >= 2
i=s.index("# ---------------------------------------------------------------- spin rotations"); j=s.index("  while k<len(mons):"); k=s.index("      r=red(r)\n")
head=s[i:j]; head=head.replace(head[:head.index('\n')],"# ---------------------------------------------------------------- spin >= 2: ad_{S+}^2 A for S_z(A) = -2 has no part of spin 0 or 1; S+ = sum c+_u c_d")
s=s[:i]+head+'''  while k<len(mons):
    P,Q=mons[k]; k+=1; fl=[i for i in range(len(P)) if not P[i]&1]+[len(P)+i for i in range(len(Q)) if Q[i]&1]
    for i,i2 in ((a,b) for a in fl for b in fl if a<b):          # lower two spins to get A with S_z = -2
      l=list(P+Q); l[i]^=1; l[i2]^=1; A,s=srt(l[:len(P)]); B,t=srt(l[len(P):])
      if not s*t: continue
      a=min(o>>8 for o in A+B)-64; b=min((o>>1)&127 for o in A+B)-64; d=(a<<8)+(b<<1); A=tuple(o-d for o in A);B=tuple(o-d for o in B)
      if (A,B) in seen: continue
      seen.add((A,B)); r={}; n=len(A); up_=[(j,1) for j in range(n) if A[j]&1]+[(n+j,-1) for j in range(len(B)) if not B[j]&1]
      for x,(j1,s1) in enumerate(up_):
        for j2,s2 in up_[x+1:]:
          l=list(A+B); l[j1]^=1; l[j2]^=1; A2,s=srt(l[:n]); B2,t=srt(l[n:])
          if s*t:
            q,u=canon((A2,B2))
            if u: r[q]=r.get(q,0)+s1*s2*s*t*u
'''+s[k:]
# expressions and squares with a spin label
rep("def eeb(e,R,x,T,mu,n):","def part(e,k,s): return e[k] if s==0 else e['F'][k]\ndef eeb(e,s,R,x,T,mu,n):")
rep("  return contract(e['C'],YC,n)+contract(e['G'],YG,n)+contract(e['R'],YR,n)","  return contract(part(e,'C',s),YC,n)+contract(part(e,'G',s),YG,n)+contract(part(e,'R',s),YR,n)")
rep("return -r1+tot,float(tot)","return -r1+F(5,3)*tot,float(tot)")
i=s.index("def square(z,name,e):"); j=s.index("def folder(DIR):")
s=s[:i]+'''def square(z,name,e,s): R=vectors(z,name,e); need(R.shape[1]==1,'shape'); return contract(part(e,'G',s),gram(R[:,0])*QC,len(mons))
DIRS=((-1,0),(1,0),(0,-1),(0,1))
def cell(fn,BL,ST,Q,full):
  """returns the strip, a, the vertices, the directions, [(T_c, kappa_c)], the largest rest"""
  z=np.load(fn,allow_pickle=False); T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
  V=ints(z,'vertices',2); need(V.shape[1]==2 and 1<=len(V)<=20,'vertices'); V=[(F(x,1000),F(y,1000)) for x,y in V.tolist()]; need(all(abs(x)<50 and abs(y)<50 for x,y in V),'vertices')
  D=ints(z,'unbounded',1).tolist(); need(len(set(D))==len(D) and all(0<=d<4 for d in D),'directions')      # indices into DIRS
  B=ints(z,'eblocks',2); need(B.shape[1]==3 and len(B)<=5000,'blocks'); out=[]; mt=0.; use=[set(),set()]
  for b,x4,s in B.tolist(): need(0<=b<len(BL) and BL[b]['kind']=='eeb' and s in(0,1),'block'); use[s].add(BL[b]['ch'])
  for d in D: v=DIRS[d]; s=0 if v[0] else 1; need(use[s]<={-(v[0]+v[1])},'unbounded direction')               # towards -infinity only ch = +1
  E=[vectors(z,f'E{q}',BL[b]) for q,(b,_,_) in enumerate(B.tolist())]
  for iv,v in enumerate(V):
    for it,T in enumerate((T1,T2)):
      c=2*iv+it; r=res.copy(); S=ints(z,f'blocks{c}',2); need(len(S)<=5000 and (S.shape[1]==2 or not len(S)),'blocks')
      for q,(b,x4,s) in enumerate(B.tolist()): r-=eeb(BL[b],s,E[q],F(x4,4),T,v[s],n)
      for q,(b,s) in enumerate(S.tolist()): need(0<=b<len(BL) and s in((0,1) if BL[b]['two'] else (0,)),'block'); r-=square(z,f'R{c}_{q}',BL[b],s)
      k,tot=finish(r,ints(z,f'lam{c}',1),ST,full); out.append((T,k)); mt=max(mt,tot)
  sym=sorted((b,x4,s,E[q].tobytes()) for q,(b,x4,s) in enumerate(B.tolist()))==sorted((b,x4,1-s,E[q].tobytes()) for q,(b,x4,s) in enumerate(B.tolist()))   # the same for both spins: valid at the mirrored vertices too
  return (T1,T2),a,V,D,out,mt,sym
'''+s[j:]
i=s.index("def folder(DIR):"); j=s.index("AMAX=200")
s=s[:i]+'''def folder(DIR):
  ids.clear(); mons.clear(); memo.clear(); canon(((),())); BL,ST,Q=load_ops(DIR); full=spin_reduction(); print(f'{len(BL)} blocks, {len(mons)} moments, {sum(len(v)==1 and v.get(k)==1 for k,v in enumerate(full))} independent, t={time.time()-t0:.0f}s',flush=True); done=[]
  for fn in sorted(glob.glob(os.path.join(DIR,'f_*.npz'))):
    t,a,V,D,k,tot,sym=cell(fn,BL,ST,Q,full); done.append((t,a,V,D,k,sym)); print(os.path.basename(fn),'T [%g,%g]'%t,'vertices',' '.join('(%g,%g)'%v for v in V),'unbounded',[DIRS[d] for d in D],'both spins alike' if sym else '','a = %d/4096'%a,'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*float(T)/math.pi-v for T,v in k),'t=%.0fs'%(time.time()-t0),flush=True)
  return done
'''+s[j:]
i=s.index("def verdict(done,norms=None):"); j=s.index("  # rotation with q = lam/8")
s=s[:i]+'''BOX=F(100)
def hull(V):
  """convex hull, counterclockwise, exact"""
  V=sorted(set(V)); cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
  if len(V)<3: return V
  def half(l):
    h=[]
    for p in l:
      while len(h)>1 and cr(h[-2],h[-1],p)<=0: h.pop()
      h.append(p)
    return h[:-1]
  return half(V)+half(V[::-1])
def region(V,D,sym):
  """the cell cut to the box |mu| <= BOX: hull of the vertices moved to the edge of the box along the unbounded directions.  All vertices lie inside the box (|.| < 50),
  so a cell that reaches an edge of the box is unbounded in that direction, and what is covered in the box is covered outside too"""
  P=list(V)
  for d in D: v=DIRS[d]; P+=[(v[0]*BOX if v[0] else x,v[1]*BOX if v[1] else y) for x,y in P]
  if sym: P+=[(y,x) for x,y in P]
  return hull(P)
def clip(P,a,b,c):
  """part of the convex polygon P with a x + b y <= c"""
  o=[]; f=lambda p:a*p[0]+b*p[1]-c
  for p,q in zip(P,P[1:]+P[:1]):
    u,v=f(p),f(q)
    if u<=0: o.append(p)
    if (u<0<v) or (v<0<u): t=u/(u-v); o.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
  return o
area=lambda P:abs(sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(P,P[1:]+P[:1]))) if len(P)>2 else 0
def uncovered(cells):
  """convex pieces of positive area of {u >= d, u + d <= 8} in the box outside all cells and their mirror images.  Cells are closed, so a rest of area zero is covered"""
  rest=[hull([(-BOX,-BOX),(BOX,-BOX),(BOX,8-BOX),(F(4),F(4))])]
  for C in cells+[hull([(y,x) for x,y in C]) for C in cells]:
    if len(C)<3: continue
    nw=[]
    for P in rest:
      for p,q in zip(C,C[1:]+C[:1]):                             # inside: left of every edge p -> q
        a,b=q[1]-p[1],p[0]-q[0]; c=a*p[0]+b*p[1]; out=clip(P,-a,-b,-c)
        if area(out)>0: nw.append(out)
        P=clip(P,a,b,c)
        if area(P)==0: break
    rest=nw
  return rest
def verdict(done,norms=None):
  """cover of the (mu_u,mu_d) plane in one strip [T1,T2] with T2 >= 0.319 and with one amplitude"""
  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); good=[]; cells=[]
  need(done and len({c[0] for c in done})==1 and len({c[1] for c in done})==1,'exactly one strip and one amplitude needed'); (T1,T2),a=done[0][:2]
  for _,_,V,D,k,sym in done:
    if not all(0<v<16*T/PI_HI for T,v in k): print('not closed: vertices',' '.join('(%g,%g)'%v for v in V)); continue
    good+=k; cells.append(region(V,D,sym))
  rest=uncovered(cells)
  for P in rest[:20]: print('not covered:',' '.join('(%g,%g)'%(float(x),float(y)) for x,y in P))
  need(T2>=F(319,1000) and not rest,'NO COMPLETE COVER')
'''+s[j:]
rep("for all mu and {float(T1):g}","for all mu_up, mu_down and {float(T1):g}")
open('check_field.py','w').write(s)
E
cd chk && python3 mk.py && python3 -m py_compile check_field.py && wc -l check_field.py && diff <(cat ../../H6/release/check_dressed.py) check_field.py | grep -c '^[<>]'; sed -n '/^def load_ops/,/^# ---/p' check_field.py | cut -c1-260
~~~~

### 2026-12-24T05:04:24Z output

~~~~
364 check_field.py
196
def load_ops(DIR):
  z=json.load(open(os.path.join(DIR,'ops.json'))); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in range(8)]
  for b in z['blocks']:
    need(b['kind'] in('sos','eeb'),'kind'); H=b['H']; g=[h[0] for h in H]; ch=dict(map(tuple,H)); need(len(set(g))==len(g) and 0 in g and all(type(a) is int and 0<=a<8 and c in(1,-1) for a,c in H),'group')
    for a in g:
      for c in g: e=next(i for i in range(8) if (M[i]==M[a]@M[c]).all()); need(e in ch and ch[e]==ch[a]*ch[c],'not a group with a character')
    ops=[poly(p) for p in b['ops']]; cnt=lambda l,s_:sum(1 for a in l if a&1==s_); q={(cnt(P,0)-cnt(Q,0),cnt(P,1)-cnt(Q,1)) for p in ops for P,Q in p}; need(len(q)==1,'charge'); q=q.pop(); L=[adj(p) for p in ops]; Rg=[[act(a,p) for a in g] for p in ops]; chi=[
    e=dict(kind=b['kind'],n=len(ops),q=q,G=pairs(L,Rg,chi),two=q[0]!=q[1])     # change of (N_u, N_d); two: the spin-flipped block is different
    if abs(q[0]-q[1])==2:                                       # triplets: 4 P+P + (S-P)+(S-P), for every matrix a sum of squares
      l=[lower(p) if q[0]>q[1] else flips(lower(flips(p))) for p in ops]; need(all(l),'lowered operator'); G2=pairs([adj(p) for p in l],[[act(a,p) for a in g] for p in l],chi); G1=e['G']; e['G']=[np.concatenate([G1[t],G2[t]]) for t in range(3)]+[np.concatenate
    if b['kind']=='eeb': need(q in((-1,0),(1,0)),'charge of an energy-entropy block'); e['ch']=-q[0]; C=[comH(p,U) for p in ops]; e['C']=pairs(L,[[act(a,p) for a in g] for p in C],chi); e['R']=pairs(L,Rg,chi,True)
    out.append(e); print(f"  block {len(out)}/{len(z['blocks'])} {e['kind']} {e['n']} operators, {len(mons)} moments t={time.time()-t0:.0f}s",file=sys.stderr,flush=True)
  st=[]
  for m in z['stationary']: p=poly([[1,m]]); need(all(len(P)==len(Q) and sum(a&1 for a in P)==sum(a&1 for a in Q) for P,Q in p),'neutral operators only'); st.append(collect(comH(p,U)))
  D_=[collect(p) for p in dressed(U)]
  for e in out:
    if e['two']: e['F']={k:flip_entries(e[k]) for k in('G','C','R') if k in e}
  return out,st,D_
def flip_entries(e):
  """entries of the block with all spins exchanged"""
  I,J,K,V=e; ks=np.unique(K); to=np.zeros(ks.max()+1 if len(ks) else 1,np.int64); sg=to.copy()
  for k in ks.tolist(): (A,B),c=next(iter(flips({mons[k]:1}).items())); i,s=canon((A,B)); need(s!=0,'flip'); to[k]=i; sg[k]=s*c
  return [I,J,to[K],V*sg[K]]
# ---------------------------------------------------------------- spin >= 2: ad_{S+}^2 A for S_z(A) = -2 has no part of spin 0 or 1; S+ = sum c+_u c_d
~~~~

### 2026-12-24T04:57:54Z context limit reached

~~~~
The harness replaced the earlier conversation by a summary (left out here).
~~~~

### 2026-12-24T05:04:26Z agent

~~~~
The c and d scans have finished, so next I'll check them and the state of the queue. Then I'll test the new checker on a small certificate.
~~~~

### 2026-12-24T05:04:29Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T05:04:29Z tool call: Bash

~~~~
cd HOME cat s/corner.py | cut -c1-260; echo; ls ../H6/release ../H6/release/search; sed -n '1,60p' ../H6/release/test_dressed.py 2>/dev/null | cut -c1-240
~~~~

### 2026-12-24T05:04:32Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T05:04:32Z output

~~~~
"""corner.py CONF PKL a4096 "T,mu,h;..." iters [sym]     keeps the energy-entropy vectors of a solved point and completes the identity at other points (T,mu,h).
sym: average with the spin-flipped certificate, so that a cell -h0 <= h <= h0 needs only the corners with h = h0.  Floating point; prints primal/dual and dual + rest."""
from hrun import *
def pull(H_,Fj,T,mu,x0):
  g=lambda a:(a.T@a).ravel(); f=Fj[:,0]; Y=g(f); ex=math.exp(x0)
  if Fj.shape[1]==1: return H_['C'].T@Y*.5+up(mu-T*(1+x0-ETA))*(H_['G'].T@Y)+up(T*ex)*(H_['R'].T@Y)
  w0=WN[0]; a=up(mu-T*(x0-ETA+w0))*Y; b=up(T*w0*ex)*Y
  for j,(s,w) in enumerate(zip(SN[1:],WN[1:])): z=Fj[:,1+j]; gz=g(z); a=a+up(T*w/s)*g(f-z)+up(-T*w)*gz; b=b+up(T*w*ex)*gz
  return H_['C'].T@Y*.5+H_['G'].T@a+H_['R'].T@b
def tri(m): ii,jj=np.triu_indices(m); return ii,jj,np.where(ii==jj,1.,np.sqrt(2.)),ii*m+jj
class Corners:
  def __init__(C,M):
    C.M=M; C.GB=[M.scaled('G',k[1],M.H[k]['m'],M.H[k]['G']) for k in M.keys]; C.sos=M.SOS+C.GB; n=len(M.var); use=np.zeros(n,bool)
    for b in C.sos: use[np.unique(b[3].indices)]=True
    C.use=use; Bd=M.B.toarray(); u,s,_=np.linalg.svd(Bd[:,~use],full_matrices=True) if (~use).any() else (np.eye(len(Bd)),np.zeros(0),0); r=int((s>1e-9*max(1,s.max(initial=0))).sum()); U_=u[:,r:]; B2=U_.T@Bd[:,use]; b2=U_.T@M.b; u,s,vt=np.linalg.svd(B2,full_ma
    print('variables in squares',int(use.sum()),'of',n,'relations',r,flush=True); C.Q=Prob(int(use.sum()),sp.csr_matrix(B2),b2)
    for b in C.sos: C.Q.add(b[:3]+[b[3][:,use]]+b[4:])
    C.pinvB=np.linalg.pinv(M.B.T.toarray(),rcond=1e-10)
  def load(C,recs,X,off,dims,scales):
    M=C.M; ne=len(M.SOS); C.Fs=[]
    for q,(rec,m) in enumerate(zip(recs,dims)):
      ii,jj,w,_=tri(m); v=X[off[ne+q]:off[ne+q+1]]/w; Y=np.zeros((m,m)); Y[ii,jj]=v; Y[jj,ii]=v; e,Q=np.linalg.eigh(Y); e=np.maximum(e,0); k=e>1e-9*max(1e-3,e.max())
      if not k.any(): continue
      F0=(Q[:,k]*np.sqrt(e[k])).T*scales[q]; Z=rec[2]; C.Fs.append((rec[0],rec[1],np.stack([F0]+([F0@np.where(abs(y)<1e-10,0,y).T for y in Z] if Z is not None else []),axis=1)))
  def symm(C): s=lambda k:(k[0][:-1]+('d' if k[0][-1]=='u' else 'u'),k[1]); C.Fs=[(k,x,F/math.sqrt(2)) for k,x,F in C.Fs]+[(s(k),x,F/math.sqrt(2)) for k,x,F in C.Fs]
  def vE(C,T,mu,h): return sum(pull(C.M.H[k],F,T,sg(k[0])*(mu+spin(k[0])*h) if k[0][0]!='t' else -2*h*spin(k[0]),x) for k,x,F in C.Fs)
  def At(C,X): off=C.Q.off(); return sum(b[3][tri(b[2])[3]].T@(X[off[i]:off[i+1]]*tri(b[2])[2]) for i,b in enumerate(C.sos))
  def start(C,T,mu,h,X,z,sig):
    M=C.M; n0=sum(b[2]*(b[2]+1)//2 for b in M.SOS); C.X=np.concatenate([X[:n0],np.zeros(sum(b[2]*(b[2]+1)//2 for b in C.GB))]); C.z=z[C.us
[... 4226 characters omitted ...]
) or len(Pd)!=len(Qd): return 0.
  sg=ck.srt([ (p&1,i) for i,p in enumerate(P)])[1]*ck.srt([(q&1,i) for i,q in enumerate(Q)])[1]*(-1)**(len(Pd)*len(Qu))
  for A,B in((Pu,Qu),(Pd,Qd)):
    k=len(A)
    if k: r*=np.linalg.det(np.array([[g[(p>>8)-(q>>8),((p>>1)&127)-((q>>1)&127)] for q in B] for p in A]))*(-1)**(k*(k-1)//2)
  return sg*r
ck.ids.clear(); ck.mons.clear(); ck.memo.clear(); ck.canon(((),())); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); g=green(.4,-1.); E=np.array([expect(m,g) for m in ck.mons]); w=0
keys=random.sample(list(ck.memo),4000)
for k in keys: i,s=ck.memo[k]; w=max(w,abs(expect(k,g)-(s*E[i] if s else 0)))
v=max(abs(E[k]-sum(float(b)*E[a_] for a_,b in r.items())) for k,r in enumerate(full)); print('2 symmetry orbits, largest error %.1e; spin relations %.1e; mean |<m>| %.3f, max %.3f'%(w,v,abs(E).mean(),abs(E).max())); assert w<1e-10 and v<1e-
z=json.load(open(os.path.join(D,'ops.json'))); lo=9.; cnt=0; tight=9.; F=ck.F; one=float(1<<(2*ck.SH+ck.QB))
for T,mu in((.25,-3.),(.25,1.),(.28,3.5),(.6,0.),(20.,3.)):       # at T = 20 the best vectors must bring the expression near 0 on the scale T
  g=green(T,mu); val={}
  def ev(v): return sum(float(F(int(x),1<<(2*ck.SH+ck.QB)))*val.setdefault(k,expect(ck.mons[k],g)) for k,x in enumerate(v) if x)
  def M(e,n):
    o=np.zeros((n,n)); I_,J_,K_,V_=e
~~~~

### 2026-12-24T05:04:35Z agent

~~~~
The spin-resolved large-set model builds in 25 s. Before writing the certificate export, I need the exact file format the checker expects.
~~~~

### 2026-12-24T05:04:36Z tool call: Bash

~~~~
cd HOME grep -n "^def \|^[A-Z].*=" check_field.py | cut -c1-200; sed -n '/^def vectors/,/^def square/p' check_field.py | cut -c1-330; sed -n '/^def start/,/^def /p' check_field.py | cut -c1-300; sed -n '/^def finish/,/^def /p' check_field.py | cut -c1-330
~~~~

### 2026-12-24T05:04:37Z tool call: Bash

~~~~
cd HOME cat README.md | head -60; grep -n "savez\|lam\|SH\b\|QB" cellrun5.py cellrun3.py | cut -c1-260 | head -50; python3 - <<'E'
import json
d=json.load(open('HOME')); print(d.keys(),len(d['stationary'])); print({k:(v if k!='ops' else len(v)) for k,v in d['blocks'][0].items()}); print(d['stationary'][:3]); print([(b['name'],b['irrep'],b['kind'],len(b['ops'])) for b in d['blocks']])
E
~~~~

### 2026-12-24T05:04:38Z output

~~~~
8:At each c the program verifies in integers   -Q = sum of squares + sum of energy-entropy expressions + sum_A lam_A [H,A] + r_1 + sum_m r_m m   modulo
12:Cover: the plane is reduced to mu_u >= mu_d, mu_u + mu_d <= 8 by spin flip and by the particle-hole map."""
16:LIM=9                                                           # largest coordinate in ops.json; keys hold coordinates up to 63, see orb and the test in canon
19:def need(c,msg):
22:D4=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
24:def rot(o,g): a,b,c,d=D4[g]; x=(o>>8)-64; y=((o>>1)&127)-64; return ((a*x+b*y+64)<<8)|((c*x+d*y+64)<<1)|(o&1)
25:def srt(l):
33:def mul(P1,Q1,P2,Q2,c,out):
47:def flips(p): 
51:def lower(p):
64:def poly(p):                                                   # file format: list of [coefficient, [[0 creation|1 annihilation, spin, x, y],..]]
73:def act(g,p):
77:def adj(p): 
81:def comH(p,U):
93:def canon(m):
116:def collect(d):
123:def pairs(L,Rg,chi,swap=False):
138:def commute(p,q):
146:def holes(p):
151:def origin(p):
158:def dressed(U=8):
163:def load_ops(DIR):
181:def flip_entries(e):
187:def spin_reduction():
218:NODES=[(68017262110716296804891,112042129608723518830747),(217897625985930322468173,183835679917660287067516),(426297125152415358408451,227590891079414246438484),(661468146166783212908926,23669085
219:S_=[F(a,1<<80) for a,_ in NODES]; W_=[F(b,1<<80) for _,b in NODES]; W0=F(1,64); ETA=F(1,10**9)
220:def quadrature():
240:def exp_up(x):
245:def gram(R):
247:def contract(e,Y,n):
254:def part(e,k,s): return e[k] if s==0 else e['F'][k]
255:def eeb(e,s,R,x,T,mu,n):
263:def ints(z,name,ndim): v=z[name]; need(v.dtype==np.int64 and v.ndim==ndim and (v.size==0 or max(int(v.max()),-int(v.min()))<2**42),name); return v
264:def start(z,Q):
270:def vectors(z,name,e): R=ints(z,name,3); need(R.shape[0]<=400 and R.shape[2]==e['n'],name); return R
271:def finish(res,lam,ST,full):
280:def square(z,name,e,s): R=vectors(z,name,e); need(R.shape[1]==1,'shape'); return contract(part(e,'G',s),gram(R[:,0])*QC,len(mons))
281:DIRS=((-1,0),(1,0),(0,-1),(0,1))
282:def cell(fn,BL,ST,Q,full):
299:def folder(DIR):
304:AMAX=200                                                        # |a| <= 200/4096 = 0.0488, the range of the angular norm bound (angular.py)
305:BOX=F(100)
306:def hull(V):
317:def region(V,D,sym):
324:def clip(P,a,b,c):
333:def uncovered(cells):
347:def verdict(done,norms=None):
def vectors(z,name,e): R=ints(z,name,3); need(R.shape[0]<=400 and R.shape[2]==e['n'],name); return R
def finish(res,lam,ST,full):
  """subtract the commutators, reduce by spin rotations and return kappa = -r_1 + sum 
[... 290 characters omitted ...]
.pop(ids[(),()],0))/one; tot=sum(abs(v) for v in fin.values())/one; return -r1+F(5,3)*tot,float(tot)
def square(z,name,e,s): R=vectors(z,name,e); need(R.shape[1]==1,'shape'); return contract(part(e,'G',s),gram(R[:,0])*QC,len(mons))
def start(z,Q):
  """the operator -Q; Q = 2(K_1 + D_11) after the D4 average"""
  a=int(ints(z,'a',0)); need(abs(a)<=AMAX,'a'); res=np.zeros(len(mons),object)                        # amplitude a/4096
  for d,f in zip(Q,(F(1),F(-2*a,AQ),F(a*a,AQ*AQ))):
    for k,v in d.items(): w=2*f*v*(1<<(2*SH+QB)); need(w.denominator==1,'scale'); res[k]-=int(w)
  return a,res
def vectors(z,name,e): R=ints(z,name,3); need(R.shape[0]<=400 and R.shape[2]==e['n'],name); return R
def finish(res,lam,ST,full):
  """subtract the commutators, reduce by spin rotations and return kappa = -r_1 + sum |r_m| and the second term"""
  one=1<<(2*SH+QB); need(lam.shape==(len(ST),),'lam'); fin={}
  for l,s in zip(lam.tolist(),ST):
    for k,v in s.items(): res[k]-=l*v<<(SH+QB)
  for k in range(len(mons)):
    if res[k]:
      for i,b in full[k].items(): fin[i]=fin.get(i,0)+b*res[k]
  r1=F(fin.pop(ids[(),()],0))/one; tot=sum(abs(v) for v in fin.values())/one; return -r1+F(5,3)*tot,float(tot)
def square(z,name,e,s): R=vectors(z,name,e); need(R.shape[1]==1,'shape'); return contract(part(e,'G',s),gram(R[:,0])*QC,len(mons))
~~~~

### 2026-12-24T05:04:38Z output

~~~~
# Search code

Floating-point search for the certificates. It is research code, given for reading. **No statement depends on it**: `check_dressed.py` tests the files it writes with integers.

- `cellrun5.py`: the driver. It solves the relaxation at the centre of a cell in rounds, adds tangents of the energy-entropy inequality at the present state after each round, then completes one identity at each corner and writes `k_*.npz`.
- `solve2.py`, `solve.py`: splitting method for the semidefinite programs. `fastblock.py`: dense assembly, needs more memory; the production ran with `SPARSE=1`.
- `mt.py`: matrix form of the energy-entropy inequality and its tangents. `dr.py`, `dr3.py`, `dq.py`: operators and the dressed density. `kms.py`, `build.py`, `comm.py`, `t1.py` to `t5.py`, `gen.cpp`: moments, symmetries, commutators.
- `conf_B.json`: operator set of `cert/a`; `conf_test.json`: small set, used for `cert/b` and `test_data`.

Example (small set, minutes on one core; `gen.cpp` must be compiled to `gen` first):

    python cellrun5.py conf_test.json out -144 ".25,.275,1,2,.25,1.5" 2 300

The large set needs about 3 GB and between 32 and 74 minutes per cell on one core. The cells were started from the state of a neighbouring cell. A new run gives other numbers in the last digits.
cellrun5.py:12:SH=34; QC=1<<24; ETA=1e-9; up=lambda v:math.ceil(v*QC)/QC
cellrun5.py:16:    z=np.where(abs(z)<1e-10,0,z); y=one-z; k=lambda a:sp.csr_matrix(np.kron(a.T,a.T)); zz=k(z); O=O+up(T*w/s)*(k(y)@G)+up(-T*w)*(zz@G)+up(T*w*ex)*(zz@R)
cellrun5.py:19:  g=lambda a:(a.T@a).ravel(); f=Fj[:,0]; Y=g(f); ex=math.exp(x0)
cellrun5.py:35:  del tr; keys=sorted(H); tb=table(1,False); i1=mid(P,())[0]; names=[]; sg=lambda base:1 if base[0]=='a' else -1; n0=mid(P,((0,0,0,0),(1,0,0,0)))[0]
cellrun5.py:54:  hop=lin({(C(0,(0,0)),A(0,(1,0))):4.}); L=lin(tb['Lxx'][0]); M=lin(tb['Mxx'][0,0]); ob=[(hop,2.),(L,4*al),(M,2*al*al)]; cQ=-sum(f*v[0] for v,f in ob); cQ0=-sum(f*v[1] for v,f in ob); ev=lambda v,z:v[0]@z+v[1]
cellrun5.py:87:    save=lambda rd:(pickle.dump(dict(recs=recs,rd=rd,X=r['X'],z=r['z'],sig=r['sig'],off=r['off'],p=r['primal'],d=r['dual']),open(mf+'~','wb')),os.replace(mf+'~',mf))
cellrun5.py:112:      Fj=np.stack([F0]+([F0@np.where(abs(y)<1e-10,0,y).T for y in Z] if Z is not None else []),axis=1); I_=np.rint(Fj*2.**SH).astype(np.int64)
cellrun5.py:113:      arr[f'E{len(meta)}']=I_; meta.append([names.index((base,ir,'eeb')),int(round(4*x0))]); Fs.append((rec[0],x0,I_/2.**SH))
cellrun5.py:114:    if new and not low: pickle.dump([recs[i] for i in sorted(sorted((i for i in range(len(recs)) if recs[i][2] is not None),key=lambda i:-wt[i])[:3*len(keys)*2])],
[... 1770 characters omitted ...]
 0], [0, 1, 0, 0], [1, 0, 0, 0], [1, 1, 0, 6]], [[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0], [1, 1, 0, 2]], [[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0], [1, 1, 1, 3]]]
[('a1/2', 'A1', 'sos', 118), ('a1/2', 'A2', 'sos', 59), ('a1/2', 'B1', 'sos', 105), ('a1/2', 'B2', 'sos', 70), ('a1/2', 'E', 'sos', 175), ('c1/2', 'A1', 'sos', 118), ('c1/2', 'A2', 'sos', 59), ('c1/2', 'B1', 'sos', 105), ('c1/2', 'B2', 'sos', 70), ('c1/2', 'E', 'sos', 175), ('n0', 'A1', 'sos', 25), ('n0', 'A2', 'sos', 9), ('n0', 'B1', 'sos', 21), ('n0', 'B2', 'sos', 11), ('n0', 'E', 'sos', 32), ('n1', 'A1', 'sos', 24), ('n1', 'A2', 'sos', 9), ('n1', 'B1', 'sos', 21), ('n1', 'B2', 'sos', 11), ('n1', 'E', 'sos', 32), ('p0', 'A1', 'sos', 14), ('p0', 'A2', 'sos', 4), ('p0', 'B1', 'sos', 11), ('p0', 'B2', 'sos', 6), ('p0', 'E', 'sos', 16), ('p1', 'A1', 'sos', 10), ('p1', 'A2', 'sos', 5), ('p1', 'B1', 'sos', 10), ('p1', 'B2', 'sos', 5), ('p1', 'E', 'sos', 16), ('q0', 'A1', 'sos', 14), ('q0', 'A2', 'sos', 4), ('q0', 'B1', 'sos', 11), ('q0', 'B2', 'sos', 6), ('q0', 'E', 'sos', 16), ('q1', 'A1', 'sos', 10), ('q1', 'A2', 'sos', 5), ('q1', 'B1', 'sos', 10), ('q1', 'B2', 'sos', 5), ('q1', 'E', 'sos', 16), ('a1/2e', 'A1', 'eeb', 10), ('a1/2e', 'B1', 'eeb', 8), ('a1/2e', 'E', 'eeb', 8), ('c1/2e', 'A1', 'eeb', 10), ('c1/2e', 'B1', 'eeb', 8), ('c1/2e', 'E', 'eeb', 8)]
~~~~

### 2026-12-24T05:05:12Z tool call: Bash

~~~~
cd HOME sed -n 163,180p check_field.py | cut -c1-900; grep -n "highest\|purity\|pure" check_field.py mk.py | head; sed -n 187,217p check_field.py
~~~~

### 2026-12-24T05:05:12Z output

~~~~
def load_ops(DIR):
  z=json.load(open(os.path.join(DIR,'ops.json'))); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in range(8)]
  for b in z['blocks']:
    need(b['kind'] in('sos','eeb'),'kind'); H=b['H']; g=[h[0] for h in H]; ch=dict(map(tuple,H)); need(len(set(g))==len(g) and 0 in g and all(type(a) is int and 0<=a<8 and c in(1,-1) for a,c in H),'group')
    for a in g:
      for c in g: e=next(i for i in range(8) if (M[i]==M[a]@M[c]).all()); need(e in ch and ch[e]==ch[a]*ch[c],'not a group with a character')
    ops=[poly(p) for p in b['ops']]; cnt=lambda l,s_:sum(1 for a in l if a&1==s_); q={(cnt(P,0)-cnt(Q,0),cnt(P,1)-cnt(Q,1)) for p in ops for P,Q in p}; need(len(q)==1,'charge'); q=q.pop(); L=[adj(p) for p in ops]; Rg=[[act(a,p) for a in g] for p in ops]; chi=[ch[a] for a in g]
    e=dict(kind=b['kind'],n=len(ops),q=q,G=pairs(L,Rg,chi),two=q[0]!=q[1])     # change of (N_u, N_d); two: the spin-flipped block is different
    if abs(q[0]-q[1])==2:                                       # triplets: 4 P+P + (S-P)+(S-P), for every matrix a sum of squares
      l=[lower(p) if q[0]>q[1] else flips(lower(flips(p))) for p in ops]; need(all(l),'lowered operator'); G2=pairs([adj(p) for p in l],[[act(a,p) for a in g] for p in l],chi); G1=e['G']; e['G']=[np.concatenate([G1[t],G2[t]]) for t in range(3)]+[np.concatenate([4*G1[3],G2[3]])]
    if b['kind']=='eeb': need(q in((-1,0),(1,0)),'charge of an energy-entropy block'); e['ch']=-q[0]; C=[comH(p,U) for p in ops]; e['C']=pairs(L,[[act(a,p) for a in g] for p in C],chi); e['R']=pairs(L,Rg,chi,True)
    out.append(e); print(f"  block {len(out)}/{len(z['blocks'])} {e['kind']} {e['n']} operators, {len(mons)} moments t={time.time()-t0:.0f}s",file=sys.stderr,flush=True)
  st=[]
  for m in z['stationary']: p=poly([[1,m]]); need(all(len(P)==len(Q) and sum(a&1 for a in P)==sum(a&1 for a in Q) for P,Q in p),'neutral operators only'); st.append(collect(comH(p,U)))
  D_=[collect(p) for p in dressed(U)]
  for e in out:
    if e['two']: e['F']={k:flip_entries(e[k]) for k in('G','C','R') if k in e}
  return out,st,D_
def spin_reduction():
  piv={}; seen=set(); k=0
  def red(r):
    r={a:F(b) for a,b in r.items() if b}; o={}
    while r:
      a=max(r); f=r.pop(a)
      if a in piv:
        for c,d in piv[a].items():
          t=r.get(c,0)+f*d
          if t: r[c]=t
          else: r.pop(c,None)
      else: o[a]=f
    return o
  while k<len(mons):
    P,Q=mons[k]; k+=1; fl=[i for i in range(len(P)) if not P[i]&1]+[len(P)+i for i in range(len(Q)) if Q[i]&1]
    for i,i2 in ((a,b) for a in fl for b in fl if a<b):          # lower two spins to get A with S_z = -2
      l=list(P+Q); l[i]^=1; l[i2]^=1; A,s=srt(l[:len(P)]); B,t=srt(l[len(P):])
      if not s*t: continue
      a=min(o>>8 for o in A+B)-64; b=min((o>>1)&127 for o in A+B)-64; d=(a<<8)+(b<<1); A=tuple(o-d for o in A);B=tuple(o-d for o in B)
      if (A,B) in seen: continue
      seen.add((A,B)); r={}; n=len(A); up_=[(j,1) for j in range(n) if A[j]&1]+[(n+j,-1) for j in range(len(B)) if not B[j]&1]
      for x,(j1,s1) in enumerate(up_):
        for j2,s2 in up_[x+1:]:
          l=list(A+B); l[j1]^=1; l[j2]^=1; A2,s=srt(l[:n]); B2,t=srt(l[n:])
          if s*t:
            q,u=canon((A2,B2))
            if u: r[q]=r.get(q,0)+s1*s2*s*t*u
      r=red(r)
      if r: a=max(r); f=r.pop(a); piv[a]={c:-d/f for c,d in r.items()}
  return [red({i:1}) for i in range(len(mons))]
# ---------------------------------------------------------------- the quadrature: ln(1/r) + ETA >= W0(1-r) + sum W_j(1-r)/(1-S_j+S_j r)
~~~~

### 2026-12-24T05:05:26Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('mk.py').read()
a="    e=dict(kind=b['kind'],n=len(ops),q=q,G=pairs(L,Rg,chi),two=q[0]!=q[1])"
assert s.count(a)==1
s=s.replace(a,"""    sz=q[0]-q[1]; need(abs(sz)<=2,'spin'); need(not any(lower(p) if sz<=0 else flips(lower(flips(p))) for p in ops),'not of pure spin')     # extreme weight: spin |sz|/2, so P+P has spin <= |sz| and the sums below have no part of spin >= 2
"""+a)
s=s.replace("File f_*.npz:","""Dropping spin >= 2: P(A) = (average of 1+3cos(theta) over all rotations of A) keeps the parts of spin 0 and 1 (S_z = 0) and removes the rest; |P(A)| <= 5/3 |A|.
All squares and expressions used have spin <= 1, which load_ops tests, and [H,A] may be replaced by [H,P(A)], so P applied to the identity bounds the rest by 5/3 sum |r_m|.
File f_*.npz:""")
open('mk.py','w').write(s)
E
python3 mk.py && sed -n '/^def verdict/,$p' check_field.py | cut -c1-260
sed -n '/^def exp_up/,/^def ints/p' check_field.py | cut -c1-300; sed -n '/^def srt/,/^def mul/p' check_field.py
~~~~

### 2026-12-24T05:05:27Z tool call: Bash

~~~~
cd HOME sed -n '/def scaled/,/^  def /p' hrun.py | cut -c1-400; grep -n "def relations" -A25 *.py | cut -c1-260 | head -50; sed -n 116,131p ../../H6/release/search/cellrun5.py | cut -c1-700; grep -n "^import\|^from\|^SH\|SPIN0" hrun.py corner.py | head -20
~~~~

### 2026-12-24T05:05:27Z output

~~~~
def verdict(done,norms=None):
  """cover of the (mu_u,mu_d) plane in one strip [T1,T2] with T2 >= 0.319 and with one amplitude"""
  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); good=[]; cells=[]
  need(done and len({c[0] for c in done})==1 and len({c[1] for c in done})==1,'exactly one strip and one amplitude needed'); (T1,T2),a=done[0][:2]
  for _,_,V,D,k,sym in done:
    if not all(0<v<16*T/PI_HI for T,v in k): print('not closed: vertices',' '.join('(%g,%g)'%v for v in V)); continue
    good+=k; cells.append(region(V,D,sym))
  rest=uncovered(cells)
  for P in rest[:20]: print('not covered:',' '.join('(%g,%g)'%(float(x),float(y)) for x,y in P))
  need(T2>=F(319,1000) and not rest,'NO COMPLETE COVER')
  # rotation with q = lam/8 for T1 <= T <= T2: kappa <= 16 T/(pi lam) gives the exponent 4q - pi kappa q^2/T >= lam/4; angular condition 2 (q^2/4) N/T < 1/pi, strongest at T1
  import angular; nb=angular.bound(abs(a),norms); lam=min(min(16*T/(PI_HI*v) for T,v in good),F(11,10)); al=128*T1/(PI_HI*lam*lam); need(lam>1 and nb<al,'angular part')
  print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')
  print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there')
  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
if __name__=='__main__':
  try: quadrature(); verdict([c for d in sys.argv[1:] for c in folder(d)])
  except Bad as e: print('REJECTED:',e); sys.exit(1)
def exp_up(x):
  """rational upper bound of e^x"""
  need(abs(x)<=12,'x'); y=abs(x)/16; s=t=F(1)
  for k in range(1,16): t=t*y/k; s+=t
  lo=s**16; hi=(s+2*t*y/16)**16; r=hi if x>=0 else 1/lo; return F(math.ceil(r*(1<<60)),1<<60)       # y <= 3/4: the rest of the series is below 2 t y/16
def gram(R):
  a=R>>17; b=R-(a<<17); m=a.T@b; O=lambda v:v.astype(object); return (O(a.T@a)<<34)+(O(m+m.T)<<17)+O(b.T@b)      # R^T R, all sums below 2^63
def contract(e,Y,n):
  """sum over the entries (i,j,k,v) of Y_ij v into place k; Y has Python integers, split into 30-bit parts"""
  I,J,K,V=e; o=np.zeros(n,object)
  if not len(V): return o
  need(int(abs(V).sum())<2**31,'integer range'); sg=np.where(Y<0,-1,1).astype(np.int64); A=abs(Y); sh=0
  while A.any(): v=np.zeros(n,np.int64); np.add.at(v,K,((A&(2**30-1)).astype(np.int64)*sg)[I,J]*V); o=o+v.astype(object)*(1<<sh); A=A>>30; sh+=30
  return o
def part(e,k,s): return e[k] if s==0 else e['F'][k]
def eeb(e,s,R,x,T,mu,n):
  """coefficients (times 2^(2 SH + QB), rounded up) of the energy-entropy expression at (T,mu) for the vectors f = R[:,0], z_j = R[:,j]"""
  need(R.shape[1] in(1,1+len(S_)),'shape'); ex=exp_up(x); up=lambda v:math.ceil(v*QC); Y=gram(R[:,0]); YC=Y*QC; m=e['ch']*mu
  if R.shape[1]==1: YG=Y*up(m-T*(1+x-ETA)); YR=Y*up(T*ex)          # one vector: u ln(u/v) >= (1+x)u - e^x v, weakened by eta
  else:
    YG=Y*up(m-T*(x-ETA+W0)); YR=Y*up(T*W0*ex)
    for j in range(len(S_)): Zj=gram(R[:,1+j]); YG=YG+gram(R[:,0]-R[:,1+j])*up(T*W_[j]/S_[j])+Zj*up(-T*W_[j]); YR=YR+Zj*up(T*W_[j]*ex)
  return contract(part(e,'C',s),YC,n)+contract(part(e,'G',s),YG,n)+contract(part(e,'R',s),YR,n)
def ints(z,name,ndim): v=z[name]; need(v.dtype==np.int64 and v.ndim==ndim and (v.size==0 or max(int(v.max()),-int(v.min()))<2**42),name); return v
def srt(l):
  """sorted tuple and sign of the permutation; sign 0 for a repeated entry"""
  l=list(l); s=1
  for i in range(1,len(l)):
    j=i
    while j and l[j]<l[j-1]: l[j],l[j-1]=l[j-1],l[j]; s=-s; j-=1
    if j and l[j]==l[j-1]: return None,0
  return tuple(l),s
def mul(P1,Q1,P2,Q2,c,out):
~~~~

### 2026-12-24T05:05:28Z output

~~~~
  def scaled(M,kind,ir,m,O): dg=np.array(abs(O[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); O=(sp.diags(sc*np.triu(np.ones((m,m))).ravel())@O).tocsr(); O.eliminate_zeros(); return [kind,ir,m,(O@M.Ex).tocsr(),O@M.const,s]
  def eblock(M,rec,T,mu,h):
comm.py:26:def relations(P,maxlen=4,U=8,maxspread=99):
comm.py-27-  mid(P,()); cache={}; R=[]; n0=0; P['relmon']=[]
comm.py-28-  def cid(m):
comm.py-29-    if m not in cache:
comm.py-30-      try: cache[m]=mid(P,m)
comm.py-31-      except KeyError: cache[m]=None
comm.py-32-    return cache[m]
comm.py-33-  for k,m in enumerate(P['mons']):
comm.py-34-    if len(m)>maxlen or len(m)<2 or spread([o[2:] for o in m])>maxspread: continue
comm.py-35-    r={}; ok=True
comm.py-36-    for q,v in commH(m,U).items():
comm.py-37-      i=cid(q)
comm.py-38-      if i is None: ok=False; break
comm.py-39-      r[i[0]]=r.get(i[0],0)+v*i[1]
comm.py-40-    if not ok: n0+=1; continue
comm.py-41-    r={a:b for a,b in r.items() if b}
comm.py-42-    if r: R.append(r); P['relmon'].append(m)
comm.py-43-  print('stationarity relations',len(R),'skipped (outside the moment set)',n0,flush=True); return R
    At=lambda bs,X:(lambda off:sum(b[3][tri(b)[3]].T@(X[off[i]:off[i+1]]*tri(b)[2]) for i,b in enumerate(bs)))(np.cumsum([0]+[b[2]*(b[2]+1)//2 for b in bs]))
    pinvB=np.linalg.pinv(Bm0.T.toarray(),rcond=1e-10) if pinvB is None else pinvB
    v0=vE(T0,mu0); l0=pinvB@(cQ-Ex.T@v0-At(SOS,r['X'][:r['off'][ne]])); Xw=np.concatenate([r['X'][:r['off'][ne]],np.zeros(sum(b[2]*(b[2]+1)//2 for b in GB))]); zw=r['z'][use]; sig=r['sig']*27; est=[]
    for ic,(T,mu) in enumerate(((T1,m2),(T2,m2)) if low else ((T1,m1),(T1,m2),(T2,m1),(T2,m2))):
      v=vE(T,mu); cc=cQ-Ex.T@v; cc0=cQ0-v@const; c1_=cc-Bm0.T@l0; q=Q2.run(c1_[use],cc0+l0@Bb0,iters=iters,tol=1e-6,X=Xw,z=zw,sig=sig)
      for f,k in((3.,150),(3.,150),(3.,300)): q=Q2.run(c1_[use],cc0+l0@Bb0,iters=k,adapt=10**9,tol=1e-9,X=q['X'],z=q['z'],sig=q['sig']/f)
      Xp=[]; mt_=[]
      for i,b in enumerate(sos2):
        e,Q=psd(q['X'],q['off'],i,b); ii,jj,w,_=tri(b); Xp.append(((Q*e)@Q.T)[ii,jj]*w)
        if not len(e): continue
        F0=(Q*np.sqrt(e)).T*b[5]; F0=np.linalg.qr(F0,mode='r') if len(e)>.6*b[2] else F0; j=names.index((b[0],b[1],'sos')) if i<len(SOS) else names.index((*keys[i-len(SOS)],'eeb'))
        arr[f'R{ic}_{len(mt_)}']=np.rint(F0[:,None,:]*2.**SH).astype(np.int64); mt_.append(j)
      Xp=np.concatenate(Xp); r0=cc-At(sos2,Xp); lm=pinvB@r0; res=r0-Bm0.T@lm; du=cc0-Xp@np.concatenate([b[4][tri(b)[3]]*tri(b)[2] for b in sos2])+lm@Bb0; arr[f'blocks{ic}']=np.array(mt_,dtype=np.int64); arr[f'lam{ic}']=np.rint(lm*2.**SH).astype(np.int64); est.append((T,mu,-du+abs(res).sum()))
      print('CORNER T %g mu %g need %.4f primal/dual %.5f/%.5f |r|_1 %.5f estimate %.5f margin %.5f t %.0f'%(T,mu,16*T/math.pi,-q['primal'],-q['dual'],abs(res).sum(),est[-1][2],16*T/math.pi-est[-1][2],time.time()-t0),flush=True)
    np.savez_compressed(fn,cell=np.array(ce),a=np.array(a4,dtype=np.int64),eblocks=np.array(meta,dtype=np.int64).reshape(-1,2),**arr)
    print('CELL4',ce,'a',a4,'margin %.5f'%min(16*T/math.pi-k for T,_,k in est),'size %.1f MB'%(os.path.getsize(fn)/1e6),'t %.0f'%(time.time()-t0),flush=True)
hrun.py:3:import sys,os,json,pickle,math,time
hrun.py:4:from dr import *
hrun.py:5:from dr3 import more5
hrun.py:6:from solve2 import Prob
hrun.py:7:import kms
hrun.py:8:SH=34; QC=1<<24; ETA=1e-9; up=lambda v:math.ceil(v*QC)/QC
hrun.py:10:SPIN0=('n0','p0','q0')
corner.py:3:from hrun import *
~~~~

### 2026-12-24T05:06:04Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('pmodel.py').read()
a="rl=relations(P,4); rows=[];bb=[]\n    for r in rl:"
assert s.count(a)==1; s=s.replace(a,"rl=relations(P,4); rows=[];bb=[]; M.rowmap=[]\n    for kr,r in enumerate(rl):")
a="if abs(e).sum()>1e-9: rows.append"; assert s.count(a)==1; s=s.replace(a,"if abs(e).sum()>1e-9: M.rowmap.append((kr,0)); rows.append")
a="if abs(o).sum()>1e-9: rows.append"; assert s.count(a)==1; s=s.replace(a,"if abs(o).sum()>1e-9: M.rowmap.append((kr,1)); rows.append")
a="M.b=(U_[:,k].T@np.array(bb))/np.sqrt(w[k])"; assert s.count(a)==1; s=s.replace(a,a+"; M.lamT=U_[:,k]/np.sqrt(w[k])")
a="bl.append((nm,ir,r,0))"
open('pmodel.py','w').write(s)
b=open('big.py').read()
a="nm,ir,_=C.names[b]; Fj=z[f'E{q}']/2.**SH/math.sqrt(2)"; assert b.count(a)==1
b=b.replace(a,"nm,ir,_=C.names[b]; Fj=np.rint(z[f'E{q}']/math.sqrt(2))/2.**SH      # integers again, as they will stand in the file")
open('big.py','w').write(b)
E
cat > wcert.py <<'E'
"""wcert.py: writes integer certificates f_*.npz and ops.json for chk/check_field.py from a BigCorners object.
usage: wcert.py CONF CERTDIR FILE a4096 OUTDIR NAME "mu_u,mu_d;.." "directions" iters [VAL.pkl]      squares at every vertex start from corner ic = 0/1 of FILE (T1/T2)"""
from big import *
def write_ops(M,out):
  bl=[]; C=M.P
  for nm,ir,r in C['blocks']:
    if nm.endswith((':G',':R')): continue
    bl.append(dict(kind='eeb' if nm.endswith(':C') else 'sos',name=nm.split(':')[0],H=[[int(g),int(c)] for g,c in IR[ir]],irrep=ir,ops=[[[int(c),[list(map(int,o)) for o in m]] for c,m in p] for p in r]))
  st=[tuple(tuple(map(int,o)) for o in m) for m in C['relmon']]; M.stat=list(dict.fromkeys(st+[tuple((o[0],1-o[1],o[2],o[3]) for o in m) for m in st])); M.bidx={(b['name'],b['irrep'],b['kind']):i for i,b in enumerate(bl)}
  json.dump(dict(U=8,blocks=bl,stationary=[[list(o) for o in m] for m in M.stat]),open(out+'/ops.json','w'))
class Writer(BigCorners):
  def open(C,out,a4,strip,verts,dirs):
    os.makedirs(out,exist_ok=True); write_ops(C.M,out); meta=[]; C.arr=dict(strip=np.array(strip),a=np.array(a4,dtype=np.int64),vertices=np.rint(np.array(verts)*1000).astype(np.int64).reshape(-1,2),unbounded=np.array(dirs,dtype=np.int64))
    for q,(k,x,F_) in enumerate(C.Fs): I_=np.rint(F_*2.**SH).astype(np.int64); assert abs(I_/2.**SH-F_).max()<1e-15; C.arr[f'E{q}']=I_; meta.append([C.M.bidx[k[0][:-2],k[1],'eeb'],int(round(4*x)),'ud'.index(k[0][-1])])
    C.arr['eblocks']=np.array(meta,dtype=np.int64).reshape(-1,3)
  def store(C,c,T,mu,h):
    """squares and multipliers of the last run; returns the estimate of kappa for the rounded data"""
    M=C.M; v=C.vE(T,mu,h); cc=M.cQ-M.Ex.T@v; cc0=M.cQ0-v@M.const; off=C.Q.off(); mt=[]; Xp=[]
    for i,b in enumerate(C.sos):
      m=b[2]; ii,jj,w,_=tri(m); Y=np.zeros((m,m)); y=C.X[off[i]:off[i+1]]/w; Y[ii,jj]=y; Y[jj,ii]=y; e,Q=np.linalg.eigh(Y); k=e>1e-10*max(1e-3,e.max()); e=e[k];Q=Q[:,k]; Xp.append(((Q*e)@Q.T)[ii,jj]*w)
      if not len(e): continue
      nm,ir=M.sosname[i] if i<len(M.SOS) else M.keys[i-len(M.SOS)]; kind='sos' if i<len(M.SOS) else 'eeb'; s='ud'.index(nm[-1]) if '|' in nm else 0; base=nm.split('|')[0]; F0=(Q*np.sqrt(e)).T*b[5]*(.5 if base in('n1','p1','q1') else 1.)
      F0=np.linalg.qr(F0,mode='r') if len(e)>.6*m else F0; C.arr[f'R{c}_{len(mt)}']=np.rint(F0[:,None,:]*2.**SH).astype(np.int64); mt.append([M.bidx[base,ir,kind],s])
    X=np.concatenate(Xp); r0=cc-C.At(X); lm=C.pinvB@r0; res=r0-M.B.T@lm; du=cc0-X@np.concatenate([b[4][tri(b[2])[3]]*tri(b[2])[2] for b in C.sos])+lm@M.b; lr=M.lamT@lm; pos={m:i for i,m in enumerate(M.stat)}; L=np.zeros(len(M.stat)); st=M.P['relmon']
    for (kr,o),x in zip(M.rowmap,lr): m=tuple(tuple(map(int,q)) for q in st[kr]); f=tuple((q[0],1-q[1],q[2],q[3]) for q in m); L[pos[m]]+=x/2; L[pos[f]]+=x/2*(-1 if o else 1)
    C.arr[f'blocks{c}']=np.array(mt,dtype=np.int64).reshape(-1,2); C.arr[f'lam{c}']=np.rint(L*2.**SH).astype(np.int64); return -du,abs(res).sum()
  def close(C,fn): np.savez_compressed(fn,**C.arr); print('wrote',os.path.basename(fn),'%.1f MB'%(os.path.getsize(fn)/1e6),flush=True)
def main():
  cf=json.load(open(sys.argv[1])); t0=time.time(); a4=int(sys.argv[4]); M=PModel(cf,a4/4096); C=Writer(M); C.cert(sys.argv[2],sys.argv[3]); z0=zstart(M,sys.argv[10]) if len(sys.argv)>10 else np.zeros(len(M.var))
  V=[tuple(map(float,v.split(','))) for v in sys.argv[7].split(';')]; D_=[int(x) for x in sys.argv[8].split(',') if x]; Ts=(float(os.environ.get('T1','.25')),float(os.environ.get('T2','.319'))); C.open(sys.argv[5],a4,Ts,V,D_); worst=9
  for it,T in enumerate(Ts):
    C.startX(it); C.z=z0[C.use]; C.sig=1.; mu0=float(C.zc['cell'][3]) if 'cell' in C.zc.files and len(C.zc['cell'])>3 else V[0][0]; C.l0=C.pinvB@(M.cQ-M.Ex.T@C.vE(T,V[0][0]/2+V[0][1]/2,V[0][0]/2-V[0][1]/2)-C.At(C.X))
    for iv,(u,d) in enumerate(V):
      p,du,r=C.run(T,(u+d)/2,(u-d)/2,int(sys.argv[9])); k,r=C.store(2*iv+it,T,(u+d)/2,(u-d)/2); m=16*T/math.pi-k-5/3*r; worst=min(worst,m); print('VERTEX %s T %g (%g,%g) primal/dual %.5f/%.5f bound %.5f + 5/3*%.5f margin %.5f t %.0f'%(sys.argv[6],T,u,d,p,du,k,r,m,time.time()-t0),flush=True)
  C.close(sys.argv[5]+'/f_'+sys.argv[6]+'.npz'); print('worst margin %.5f'%worst)
if __name__=='__main__': main()
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; mkdir -p ../t; timeout 118 nice -n 10 $P wcert.py h0.json ../../H6/release/cert/b k_0.25_0.319_-99_-1.npz -160 ../t/b1 quad "-1,-1" "0,2" 100 2>&1 | tail -9
~~~~

### 2026-12-24T05:07:09Z output

~~~~
  run 150 iterations, primal 1.243091 dual 1.241308 pr 2.5e-04 dr 1.0e-05 sig 0.5, nnz 3M, factor 0s, total 9s
  run 150 iterations, primal 1.242857 dual 1.241270 pr 2.1e-04 dr 2.1e-06 sig 0.17, nnz 3M, factor 0s, total 9s
VERTEX quad T 0.25 (-1,-1) primal/dual 1.24286/1.24127 bound 1.24127 + 5/3*0.00086 margin 0.03054 t 38
  run 100 iterations, primal 1.242597 dual 1.240067 pr 5.5e-04 dr 2.0e-04 sig 1.5, nnz 3M, factor 0s, total 6s
  run 150 iterations, primal 1.241057 dual 1.239360 pr 2.5e-04 dr 1.1e-05 sig 0.5, nnz 3M, factor 0s, total 10s
  run 150 iterations, primal 1.240835 dual 1.239323 pr 2.1e-04 dr 2.1e-06 sig 0.17, nnz 3M, factor 0s, total 10s
VERTEX quad T 0.319 (-1,-1) primal/dual 1.24084/1.23932 bound 1.23932 + 5/3*0.00086 margin 0.38390 t 64
wrote f_quad.npz 0.6 MB
worst margin 0.03054
~~~~

### 2026-12-24T05:07:11Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; nice -n 10 timeout 600 /usr/bin/time -f "%es %MkB" $P check_field.py ../t/b1 2>&1 | grep -v "  block" | cut -c1-400; tail -5 ../log/g.log | cut -c1-200
~~~~

### 2026-12-24T05:08:01Z output

~~~~
46 blocks, 30827 moments, 23602 independent, t=45s
f_quad.npz T [0.25,0.319] vertices (-1,-1) unbounded [(-1, 0), (0, -1)] both spins alike a = -160/4096 kappa <= 1.242818 1.240864 residual 9.3e-04 margin 0.03042 t=49s
not covered: (-1,-100) (100,-100) (100,-92) (4,4) (-1,-1)
REJECTED: NO COMPLETE COVER
Command exited with non-zero status 1
48.86s 254020kB
blocks 362 monomials 107711 relations 57790 t 8
with spin flip 109526 t 15
variables even 31410 odd 50840 t 18
stationarity relations 562 skipped (outside the moment set) 4266
model t 25 relations 512 nnz squares 14.5M
~~~~

### 2026-12-24T05:08:14Z tool call: Bash

~~~~
cd HOME sed -n '/^def solve_point/,$p' hrun.py | cut -c1-420; cat launch.sh queue.sh; ssh server3 'tail -4 HOME | cut -c1-200; grep CORNER HOME | cut -c1-160'
~~~~

### 2026-12-24T05:08:15Z output

~~~~
def solve_point(M,cf,T,mu,h,rounds,iters,recs=None,start=None,keys=None,lab='',tmax=1e9):
  t0=time.time(); xs=cf.get('xs',[-6,-4,-2,0,2,4,6]); X0=cf.get('X0',[-2,0,2]); keys=keys or M.keys; recs=list(recs) if recs else [(k,float(x),None) for k in keys for x in xs]; pr=Prob(len(M.var),M.B,M.b); ne=len(M.SOS)
  for b in M.SOS: pr.add(b)
  dims=[]
  def put(l):
    for q in l: b=M.eblock(q,T,mu,h); pr.add(b); dims.append(b[2])
  put(recs); r=start; ev=lambda v,z:v[0]@z+v[1]
  for rd in range(rounds+1):
    if rd:
      z=r['z']; val=M.Ex@z+M.const; o=r['off']; w_=[r['X'][o[ne+i]:o[ne+i+1]][[int(j*(2*m-j+1)//2) for j in range(m)]].sum() for i,m in enumerate(dims)]; kp=[i for i,v in enumerate(w_) if v>1e-3]
      Xs=np.concatenate([r['X'][:o[ne]]]+[r['X'][o[ne+i]:o[ne+i+1]] for i in kp]); pr.drop([ne+i for i in range(len(dims)) if i not in set(kp)]); recs=[recs[i] for i in kp]; dims[:]=[dims[i] for i in kp]; nw=tangents(M,val,X0,keys); put(nw); recs+=nw
      kw=dict(X=np.concatenate([Xs,np.zeros(pr.off()[-1]-len(Xs))]),z=r['z'],sig=r['sig'])
    else: kw=dict(z=r['z'],X=r['X'],sig=r['sig']) if r and len(r['X'])==pr.off()[-1] else {}
    r=pr.run(M.cQ,M.cQ0,iters=iters*(2 if rd==rounds else 1),tol=2e-6,tmax=tmax,**kw); z=r['z']
    print('MID%s T %g mu %g h %g round %d blocks %d kappa %.4f/%.4f K %.4f L %.3f M %.2f nu %.4f nd %.4f D %.4f t %.0f'%(lab,T,mu,h,rd,len(pr.F),-r['primal'],-r['dual'],2*ev(M.hop,z),2*ev(M.L,z),2*ev(M.M2,z),ev(M.nu,z),ev(M.nd,z),ev(M.D,z),time.time()-t0),flush=True)
  return r,recs,pr,dims
def main():
  cf=json.load(open(sys.argv[1])); OUT=sys.argv[2]; a4=int(sys.argv[3]); pts=[tuple(map(float,c.split(','))) for c in sys.argv[4].split(';')]; rounds,iters=int(sys.argv[5]),int(sys.argv[6]); os.makedirs(OUT,exist_ok=True); M=Model(cf,a4/4096); recs=start=None
  for T,mu,h in pts:
    r,recs,pr,dims=solve_point(M,cf,T,mu,h,rounds,iters,recs if os.environ.get('WARM') else None); pickle.dump(dict(recs=recs,X=r['X'],z=r['z'],sig=r['sig'],off=r['off'],primal=r['primal'],dual=r['dual'],T=T,mu=mu,h=h,dims=dims),open(OUT+'/p_%g_%g_%g.pkl'%(T,mu,h),'wb'))
if __name__=='__main__': main()
#!/bin/bash
# launch.sh NAME MEM_GB COMMAND...   detached service on one core, output in ../log/NAME.log
n=$1; m=$2; shift 2; W=WORKDIR/work/H6n; mkdir -p $W/log; cd PRIVATE_REPO
[line removed: private text]
cat: queue.sh: No such file or directory
  run 150 iterations, primal 1.253509 dual 1.247990 pr 2.8e-05 dr 6.4e-07 sig 0.11, nnz 15M, factor 0s, total 29s
CORNER k_0.25_0.319_1.25_1.75.npz T 0.25 mu 1.25 h 0 need 1.2732 primal/dual 1.25351/1.24799 rest 0.0021 estimate 1.25008 sig 1 t 179 peak 3317 MB
  run 200 iterations, primal 1.254958 dual 1.248808 pr 1.0e-04 dr 2.9e-05 sig 1.5, nnz 15M, factor 0s, total 38s
  run 150 iterations, primal 1.255727 dual 1.248778 pr 7.7e-05 dr 3.0e-06 sig 0.5, nnz 15M, factor 0s, total 29s
CORNER from (0.25,1,0) at T 0.25 mu 1 h 0 primal/dual 1.2975/1.2969 rest 0.0024 estimate 1.2993 t 36
CORNER from (0.25,1,0) at T 0.25 mu 1 h 3 primal/dual 1.2985/1.2979 rest 0.0043 estimate 1.3022 t 60
CORNER from (0.25,1,0) at T 0.25 mu 1 h 6 primal/dual 1.3015/1.3009 rest 0.0047 estimate 1.3057 t 85
CORNER from (0.25,1,0) at T 0.25 mu 1 h 12 primal/dual 1.3135/1.3124 rest 0.0062 estimate 1.3187 t 109
CORNER from (0.25,1,0) at T 0.25 mu 0.5 h 3 primal/dual 1.2867/1.2868 rest 0.0058 estimate 1.2926 t 133
CORNER from (0.25,1,0) at T 0.25 mu 1.5 h 3 primal/dual 1.3117/1.3114 rest 0.0036 estimate 1.3150 t 158
CORNER from (0.25,2,0) at T 0.25 mu 2 h 0 primal/dual 1.3168/1.3159 rest 0.0028 estimate 1.3188 t 36
CORNER from (0.25,2,0) at T 0.25 mu 2 h 1 primal/dual 1.3171/1.3163 rest 0.0021 estimate 1.3184 t 60
CORNER from (0.25,2,0) at T 0.25 mu 2 h 3 primal/dual 1.3206/1.3198 rest 0.0033 estimate 1.3232 t 85
~~~~

### 2026-12-24T05:08:39Z tool call: Bash

~~~~
cd HOME cat > quad.py <<'E'
"""quad.py CONF a4096 OUTDIR NAME "mu_u,mu_d" rounds iters citers     certificate for the quadrant mu_u >= u, mu_d <= d: only raising operators for spin up, only lowering
operators for spin down.  One search at T1, then the identity at (T1,u,d) and (T2,u,d) with the same vectors.  Writes f_NAME.npz for chk/check_field.py."""
from wcert import *
def main():
  cf=json.load(open(sys.argv[1])); t0=time.time(); a4=int(sys.argv[2]); M=PModel(cf,a4/4096); u,d=map(float,sys.argv[5].split(',')); rounds,iters,ci=map(int,sys.argv[6:9]); T1,T2=.25,.319
  keys=[k for k in M.keys if (k[0][0],k[0][-1]) in (('c','u'),('a','d'))]; mu,h=(u+d)/2,(u-d)/2; r,recs,pr,dims=solve_point(M,cf,T1,mu,h,rounds,iters,keys=keys)
  C=Writer(M); C.load(recs,r['X'],r['off'],dims,[M.eblock(q,T1,mu,h)[5] for q in recs]); C.Fs=[(k,x,np.rint(F_*2.**SH)/2.**SH) for k,x,F_ in C.Fs]; print('vectors',len(C.Fs),{s:sum(1 for k,_,_ in C.Fs if k[0][-1]==s) for s in 'ud'},flush=True)
  C.open(sys.argv[3],a4,(T1,T2),[(u,d)],[1,2]); C.start(T1,mu,h,r['X'],r['z'],r['sig']); worst=9
  for it,T in enumerate((T1,T2)):
    p,du,_=C.run(T,mu,h,ci); k,rs=C.store(it,T,mu,h); m=16*T/math.pi-k-5/3*rs; worst=min(worst,m); print('VERTEX %s T %g (%g,%g) primal/dual %.5f/%.5f bound %.5f + 5/3*%.5f margin %.5f t %.0f'%(sys.argv[4],T,u,d,p,du,k,rs,m,time.time()-t0),flush=True)
  C.close(sys.argv[3]+'/f_'+sys.argv[4]+'.npz')
if __name__=='__main__': main()
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; timeout 119 nice -n 10 $P quad.py h0.json -160 ../t/q1 q5_1 "5,1" 1 100 100 2>&1 | grep -v "  run" | tail -8 | cut -c1-230
~~~~

### 2026-12-24T05:10:10Z output

~~~~
model t 10 relations 175 nnz squares 2.8M
MID T 0.25 mu 3 h 2 round 0 blocks 107 kappa 1.3440/1.2174 K 1.3386 L 1.321 M 71.13 nu 0.4533 nd 0.4239 D 0.0700 t 9
MID T 0.25 mu 3 h 2 round 1 blocks 115 kappa 1.1630/1.0870 K 1.2295 L 2.137 M 65.86 nu 0.4854 nd 0.4242 D 0.0608 t 24
variables in squares 23464 of 23601 relations 172
vectors 44 {'u': 23, 'd': 21}
VERTEX q5_1 T 0.25 (5,1) primal/dual 1.33203/1.08274 bound 1.08274 + 5/3*0.00362 margin 0.18446 t 65
VERTEX q5_1 T 0.319 (5,1) primal/dual 1.57399/1.08949 bound 1.08949 + 5/3*0.00221 margin 0.53148 t 90
wrote f_q5_1.npz 0.5 MB
~~~~

### 2026-12-24T05:10:10Z agent

~~~~
You've hit your 5-hour limit · resets 2am (America/New_York)
~~~~

### 2026-12-24T07:42:13Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
Resume your work where it stopped (the usage limit has reset). You were about to write the certificate export for the spin-resolved model and needed the file format that the checker expects: it is in the public package, HOME (checker and certificates). Your services on server3 have ended, logs H6n/log/e.log and g.log (05:14 UTC) are pulled to this computer. You may take 4 cores and 10 GB there. Report first: what the trials say about (a) both spin numbers fixed and (b) T below 0.25, with the plan and its cost before any two-dimensional cover.

Address this before completing your current task.
~~~~

### 2026-12-24T07:42:25Z agent

~~~~
Export and checker already work on the small set, so first I'll read the finished field trials and check that the quadrant file passes the exact checker.
~~~~

### 2026-12-24T07:42:27Z tool call: Bash

~~~~
cd HOME date; ls -la log t t/* | head -40; echo; grep "CORNER\|EXIT\|rror\|round 3" log/e.log | cut -c1-170; echo == g; grep "CORNER\|EXIT\|rror" log/g.log | cut -c1-200; ls log/f.log 2>/dev/null; ssh server3 'systemctl --user list-units "openrsi-*" --no-legend | cut -c1-70; free -g | sed -n 2p; cd PRIVATE_REPO && python3 compute/cores.py status | head -30'
~~~~

### 2026-12-24T07:42:28Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ls HOME diff -q HOME ../../H6/release/check_dressed.py; nice -n 10 timeout 118 $P check_field.py ../t/q1 2>&1 | grep -v "  block" | cut -c1-400
~~~~

### 2026-12-24T07:42:36Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T07:43:30Z output

~~~~
README.md
angular.py
cert
check_dressed.py
check_output.txt
log.md
proof.md
requirements.txt
search
test_data
test_dressed.py
test_output.txt
trace
46 blocks, 30827 moments, 23602 independent, t=50s
f_q5_1.npz T [0.25,0.319] vertices (5,1) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.088045 1.092685 residual 3.2e-03 margin 0.18519 t=54s
not covered: (7,1) (4,4) (1,1)
not covered: (-100,-100) (5,-100) (5,1) (1,1)
REJECTED: NO COMPLETE COVER
~~~~

### 2026-12-24T07:44:09Z tool call: Bash

~~~~
cd HOME grep "k_0.25" ../H6/release/check_output.txt | cut -c1-260; cat > chk/geom.py <<'E'
# exact test that the planned cells cover the plane, with the cover code of check_field.py (no certificates involved)
import sys; sys.argv=['x']; import check_field as ck; F=ck.F
H=F(2); ms=[F(-1),F(1,4),F(3,4),F(5,4),F(7,4),F(9,4),F(3),F(4)]
strips=[([(m+H,m-H) for m in (a,b)],[],True) for a,b in zip(ms,ms[1:])]
low=[([(-1+H,-1-H)],[0,2],True)]
quads=[([(F(u),F(d))],[1,2],False) for u,d in ((1,-2),(2,-1),(3,0),(4,1),(5,2))]
C=lambda l:[ck.region(V,D,s) for V,D,s in l]
print('not covered by the full plan:',ck.uncovered(C(strips+low+quads)))
for i in range(len(strips+low+quads)):
  l=strips+low+quads; print('without cell',i,'pieces left',len(ck.uncovered(C(l[:i]+l[i+1:]))))
E
cd chk; python geom.py
~~~~

### 2026-12-24T07:44:26Z output

~~~~
not covered by the full plan: []
without cell 0 pieces left 6
without cell 1 pieces left 5
without cell 2 pieces left 4
without cell 3 pieces left 3
without cell 4 pieces left 3
without cell 5 pieces left 3
without cell 6 pieces left 3
without cell 7 pieces left 2
without cell 8 pieces left 2
without cell 9 pieces left 3
without cell 10 pieces left 3
without cell 11 pieces left 2
without cell 12 pieces left 1
~~~~

### 2026-12-24T07:44:29Z tool call: Bash

~~~~
cd HOME cut -c1-250 ../H6/release/check_output.txt; cat s/big.py | sed -n '/^def main/,$p' | cut -c1-200; cat s/h2.json s/h3.json | cut -c1-600
~~~~

### 2026-12-24T07:44:29Z output

~~~~
$ python check_dressed.py cert/a cert/b
50 blocks, 54892 moments, 31411 independent, t=158s
T [0.25,0.319] mu [-1,0.25] a = -160/4096 kappa <= 1.200893 1.247835 1.230663 1.250272 residual 1.7e-04 margin 0.02540 t=186s
T [0.25,0.319] mu [0.25,0.75] a = -160/4096 kappa <= 1.242546 1.248477 1.241582 1.247260 residual 1.6e-04 margin 0.02476 t=213s
T [0.25,0.319] mu [0.75,1.25] a = -160/4096 kappa <= 1.249331 1.242713 1.244236 1.237795 residual 2.6e-04 margin 0.02391 t=253s
T [0.25,0.319] mu [1.25,1.75] a = -160/4096 kappa <= 1.250274 1.233824 1.242288 1.227304 residual 2.5e-03 margin 0.02297 t=288s
T [0.25,0.319] mu [1.75,2.25] a = -160/4096 kappa <= 1.237067 1.217710 1.228734 1.212179 residual 3.7e-03 margin 0.03617 t=326s
T [0.25,0.319] mu [2.25,3] a = -160/4096 kappa <= 1.201516 1.177782 1.191757 1.175360 residual 3.2e-04 margin 0.07172 t=364s
T [0.25,0.319] mu [3,4] a = -160/4096 kappa <= 1.176800 1.204031 1.169341 1.208799 residual 3.6e-04 margin 0.06921 t=406s
46 blocks, 15476 moments, 9184 independent, t=440s
T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239211 residual 8.2e-05 margin 0.03206 t=441s
angular part: N <= 6.370 for |a| = 160/4096, allowed 9.822
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
def main():
  cf=json.load(open(sys.argv[1])); t0=time.time(); M=PModel(cf,int(sys.argv[4])/4096); C=BigCorners(M); C.cert(sys.argv[2],sys.argv[3]); print('ready t %.0f'%(time.time()-t0),flush=True); z0=zstart(M,
  for c in sys.argv[5].split(';'):
    ic,c=c.split(':'); T,mu,h=map(float,c.split(','))
    if ic!=last: C.startX(int(ic)); C.z=z0[C.use]; C.sig=float(os.environ.get('SIG','1')); C.l0=C.pinvB@(M.cQ-M.Ex.T@C.vE(T,mu,0.)-C.At(C.X)); last=ic
    p,du,r=C.run(T,mu,h,int(sys.argv[6])); import resource; print('CORNER %s T %g mu %g h %g need %.4f primal/dual %.5f/%.5f rest %.4f estimate %.5f sig %.2g t %.0f peak %d MB'%(sys.argv[3],T,mu,h,16*
if __name__=='__main__': main()
{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"h2","T1S":["box",1,1]}
{"st":"M","CH":"(1,[(0,1),(1,1)])","X5":[],"tag":"h3","T1S":["box",2,2]}
~~~~

### 2026-12-24T07:44:47Z tool call: Bash

~~~~
cd HOME cat > s/p1.sh <<'E'
P=python; A=../../H6/release/cert/a
$P big.py conf_B.json $A k_0.25_0.319_-1_0.25.npz -160 "1:0.25,0.25,2;0:0.25,-1,2" 250 ../val/val_0.25_-0.25_-160.pkl
$P big.py conf_B.json $A k_0.25_0.319_0.75_1.25.npz -160 "0:0.25,0.75,2" 250 ../val/val_0.25_1_-160.pkl
E
cat > s/p2.sh <<'E'
P=python; A=../../H6/release/cert/a
$P big.py conf_B.json $A k_0.25_0.319_0.25_0.75.npz -160 "0:0.25,0.75,2" 250 ../val/val_0.25_0.5_-160.pkl
mkdir -p ../t/opsB; $P - <<'Q'
import json,os
from wcert import *
M=PModel(json.load(open('conf_B.json')),-160/4096); write_ops(M,'../t/opsB')
Q
cd ../chk; /usr/bin/time -f "%es %MkB" $P check_field.py ../t/opsB
E
sed -i 's/"0:0.25,0.75,2" 250 ..\/val\/val_0.25_0.5/"1:0.25,0.75,2" 250 ..\/val\/val_0.25_0.5/' s/p2.sh
cat > s/p3.sh <<'E'
P=python
$P quad.py h0.json -160 ../t/q2 a "1,-2" 2 250 250
$P quad.py h0.json -160 ../t/q2 b "2,-1" 2 250 250
$P wcert.py h0.json ../../H6/release/cert/b k_0.25_0.319_-99_-1.npz -160 ../t/q3 low "1,-3" "0,2" 250
cd ../chk; for d in q2 q3; do $P check_field.py ../t/$d; done
E
cat > s/p4.sh <<'E'
P=python
$P hrun.py h0.json ../scan -160 "0.2,1,0;0.2,0,0;0.2,0.5,0" 3 300
E
HOME push H6n/s H6n/chk 2>&1 | tail -1
[line removed: private text]
~~~~

### 2026-12-24T07:44:52Z tool call: Bash (Wait for the four pilot runs on server3)

~~~~
timeout 7000 ssh server3 'cd HOME for l in p1 p2 p3 p4; do until grep -q "^EXIT" $l.log 2>/dev/null; do sleep 15; done; done; for l in p1 p2 p3 p4; do echo "== $l"; grep -v "  run\|  block" $l.log | cut -c1-260; done'
~~~~

### 2026-12-24T07:45:09Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T07:45:18Z output

~~~~
Command running in background with ID: bst9jd1cm. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T07:45:24Z agent

~~~~
While the pilots run, I'll write the changed Section 5 for two chemical potentials, starting from the released text.
~~~~

### 2026-12-24T07:45:24Z tool call: Bash

~~~~
cd HOME grep -n "^#" proof.md; awk '/^## 5/,/^## 6/' proof.md
~~~~

### 2026-12-24T07:45:24Z output

~~~~
1:# Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L
18:## 1. The rotation
77:## 2. The angular part
105:## 3. Local inequalities in the states <.>_b
147:## 4. The certificates
187:## 5. Fixed particle number
301:## 6. What each part rests on
318:## Appendix A. Weights and the angular kernel
322:### A.1 The sums of weights
326:### A.2 The exponential moment
## 5. Fixed particle number

The certificates of Section 4 add inequalities for operators that lower N and for operators that raise N at one common chemical potential. In a sector of fixed N these operators connect different sectors, and no chemical potential is given. This section shows that in the limit of large r every translation-invariant component of the sector state has a chemical potential of its own, and that this one number serves all operators of the certificates.

**Notation.** <.>_{b,N} is the Gibbs state of H_b (Section 1) at temperature T on the sector of N particles (all values of S_z). 𝒜 is the algebra of local operators on Z² that commute with N ("neutral" operators). For local O put δ(O) = [H,O], where only the terms of H that touch O contribute. 𝒱 is the space of all local operators that lower N by one. The operators of the certificates that change N by one lie in 𝒱 or are adjoints of elements of 𝒱. Put

    f(u,v) = u ln(u/v) = sup_x [(1+x)u - e^x v]   for u, v >= 0,   f(0,v) = 0,  f(u,0) = +∞ for u > 0.

Then f(u,v) >= u - v, and f(ab,cd) = b f(a,c) + a f(b,d) for a, b, c, d > 0. Let I = [T*,0.319], and let κ(T) be the largest bound κ(T,μ) of (10) over all cells and μ <= 4. All cells have the temperature range I. For fixed T the bound (10) is affine in μ on a cell, so κ(T) is the largest of finitely many affine functions of T. In particular it is continuous. κ(T) < κ̃(T) := 16T/(πλ) with the λ that the program prints, which is slightly smaller than the one of Section 4.

**Theorem F.** There is C' such that for all T in I, 0 < q <= 1, 0 <= b <= 1, all even L, all N and all x, y with r >= 8a_0

    <Rad>_{b,N} <= κ̃(T) Σ_i w_i + C'.

This is the first part of (5) at fixed N. The second part was shown in Section 2, and (1) and (4) hold at fixed N after summation over the sectors with N_↑ + N_↓ = N. So Section 1 gives the theorem at fixed N for T* <= T <= 0.319, and for T >= 0.319 it follows from the operator inequality there. The amplitude a is part of the rotation, and it is fixed before the limit below is taken. That is why all cells use the same a.

*Proof.* Suppose that there is no such C'. We construct a state on 𝒜 that contradicts the certificates.

**Step 1: a limit state.** For every 
[... 11713 characters omitted ...]
ugation. It maps spin rotations to spin rotations: θ∘α_U = α_Ū∘θ, where α_U is the rotation by U and Ū is the complex conjugate matrix. So ω_s∘θ is again invariant under all of these. θ exchanges operators that lower and that raise N, so θ(X)† is in 𝒱 for X in 𝒱. On local operators θ(δ(O)) = δ(θ(O)) - 8[N,θ(O)]. Let ω' = ω_s∘θ, X, X_j in 𝒱 and Z = θ(X)†, Z_j = θ(X_j)†. Then

    ω'(X†δ(X)) + (8-μ_s) ω'(X†X) = ω_s(Zδ(Z†)) - μ_s ω_s(ZZ†) >= T Λ_x(Z†; Z_1†..Z_n†) in ω_s = T Λ_x(X; X_1..X_n) in ω'.

This is the first inequality of (12) for ω' at 8-μ_s, and the second follows in the same way from the first for ω_s. So ω' satisfies all inputs of the certificates at 8-μ_s < 4, and ω_s(Q) = ω'(Q) <= κ(T).

So ω_s(Q) <= κ(T) for almost every s. Integrate over s: ω(Q) <= κ(T) < κ̃(T). This contradicts Step 1. ∎

**Remarks.**

- *The constant is not explicit.* The proof is by contradiction and compactness. It shows that C' exists, uniformly in L, N and T, but it gives no value and no method to compute one.
- *What is not covered.* For a sector of fixed N_↑ and N_↓ the same steps give two numbers μ_↑ and μ_↓, which can differ. Our certificates use spin rotations and one chemical potential, so they do not apply. Our result covers the sum over all S_z at fixed N, and every mixture of such states.

## 6. What each part rests on
~~~~

### 2026-12-24T07:46:10Z tool call: Bash

~~~~
cd HOME cat > section5_spin.md <<'E'
# Section 5 for fixed N_↑ and N_↓ (changes against the released proof.md)

Conditional on a certificate set that `chk/check_field.py` accepts for the whole (μ_↑,μ_↓) plane. That set does not exist yet (PLAN.md). Not yet read by a second agent. Numbering as in the released text.

**Setting.** <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓). Section 1, formulas (1) and (4), and the angular part (Section 2) hold in every such sector, because all operators in them commute with N_↑ and N_↓ and the estimates are operator inequalities or hold sector by sector. 𝒜 is now the algebra of local operators that commute with N_↑ and with N_↓. 𝒱_σ is the space of local operators that lower N_σ by one and leave N_{-σ}.

**Steps 1 to 3** apply word for word with this 𝒜. (In Step 1 the operators B no longer change S_z, and the state is in general not invariant under spin rotations. Neither was used there.)

**Step 4, for each spin.** Let ω_s be a component and n_σ its density of spin σ.

*n_σ is 0 or 1 for some σ.* If n_σ = 0, ω_s has no particle of spin σ in any finite region. Every term of J, [B̂,J] and [B̂,[H,B]] contains operators of both spins in normal order, so their means vanish, and ω_s(Q) is the mean kinetic density of the other species, at most 8/π² < 0.811: translation-invariant states of one species have the one-particle occupation 0 <= n(k) <= 1, and the mean of (2cos k_x + 2cos k_y)_+ over the zone is 8/π². If n_σ = 1, θ (which leaves Q unchanged) maps this case to n_σ = 0. 0.811 is below every κ̃(T), T >= T*.

*0 < n_σ < 1 for both σ.* Then <c†_σc_σ> > 0 and <c_σc†_σ> > 0 for both σ. Fix σ. For X, X_j, R in 𝒱_σ the operators X R_v†, X_jR_v† are in 𝒜, so (11), the definitions of μ_R and ν_Y, Lemma 2 and Lemma 3 hold with 𝒱_σ for 𝒱 (Lemma 3 starts from X = c_σ, and δ maps 𝒱_σ to itself). This gives a number μ_{σ,s} with (12) for all X, X_j in 𝒱_σ. The two numbers for σ = ↑, ↓ are independent. No inequality is needed that mixes 𝒱_↑ and 𝒱_↓.

**Step 5.** Extend ω_s by zero to local operators that change N_↑ or N_↓ (a state, as before; it is invariant under rotations about z). Average over D4 and complex conjugation only. The result satisfies stationarity and, for X in 𝒱_σ, Lemma 1 at (T,μ_↑,s,μ_↓,s).

*The certificates without spin symmetry.* The identity that the checker verifies is

    -Q = Σ squares + Σ energy-entropy expressions at (T,μ_↑,μ_↓) + Σ_A λ_A[H,A] + r + s,

where s is a combination of operators ad(S⁺)²A with S_z(A) = -2, that is of parts with total spin >= 2 (up to translations, D4, complex conjugation). For O that commutes with S_z let P(O) be the average of α_U(O) over all spin rotations U with the weight 1 + 3cos θ_U, θ_U the angle by which U turns the z axis, followed by the average over rotations about z. The part of O of total spin l is multiplied by ∫_{-1}^{1}(1+3c)P_l(c)dc/2, which is 1 for l = 0 and l = 1 and 0 for l >= 2. As ∫_{-1}^{1}|1+3c|dc/2 = 5/3, ‖P(O)‖ <= (5/3)‖O‖. P commutes with δ. Apply P to the identity:

- Q is invariant under spin rotations, so P(Q) = Q.
- Squares X†X and XX† with X of pure spin 0 or 1/2 have total spin <= 1. For X of spin 1 and S_z = ±1 the checker uses 4X†X + (ad(S^∓)X)†(ad(S^∓)X), whose part of spin 2 cancels: with T_m the components, X = T_{±1}, ad(S^∓)X = √2T_0, and T_m†T_m = c_0 + m c_1 + (3m²-2)c_2 with c_l of spin l. So P leaves all squares unchanged, and they have nonnegative mean. That every operator has pure spin is checked by ad(S^∓)X = 0 at the extreme weight.
- The energy-entropy expressions contain only X†[H,X], X†X, XX† for X of spin 1/2, so they are unchanged.
- P([H,A]) = [H,P(A)], mean zero. P(s) = 0. |mean of P(r)| <= (5/3)Σ|r_m| without the constant term.

So ω_s(Q) <= -r_1 + (5/3)Σ|r_m| =: κ_c at the point c = (T,μ_↑,μ_↓). (P is used on operators. ω_s need not be symmetric.)

*Cells.* With the same vectors in the energy-entropy expressions the expressions are affine in (T,μ_↑,μ_↓). If the identity is known at the vertices of a convex set, averaging gives it inside with the average bound. The expression for X in 𝒱_σ contains +μ_σX†X, the one for adjoints -μ_σXX†. So if all expressions for spin σ are of the first kind, lowering μ_σ adds a square, and the bound holds for all smaller μ_σ; if all are of the second kind, for all larger μ_σ.

*The region.* Spin flip exchanges μ_↑ and μ_↓ and leaves Q unchanged. θ maps (μ_↑,μ_↓) to (8-μ_↑,8-μ_↓), by the computation of Step 5 for each spin. So it is enough to cover μ_↑ >= μ_↓, μ_↑ + μ_↓ <= 8.

The end of the proof is as before. **Result, if the certificates exist:** the theorem holds in every sector (N_↑,N_↓), uniformly in L, N_↑, N_↓, with a constant that is not explicit. The same certificates cover the grand canonical state with any field along z: there Section 3 applies directly with μ_σ = μ ± h, and the constant is explicit as in the released theorem.
E
cat > chk/polar.py <<'E'
import sys; D=sys.argv[1]; sys.argv=['x']; import check_field as ck
d=ck.dressed(8)
for n,p in zip(('K','-2a[B,J]','a^2[B,[H,B]]'),d): c=ck.collect(p) if not isinstance(p,dict) else p; print(n,'terms',len(p),'with one spin only',sum(1 for (P,Q),v in p.items() if v and len({a&1 for a in P+Q})==1),'constant',p.get(((),()),0))
E
cd chk; python polar.py x; grep -n "def dressed" -A5 check_field.py | cut -c1-300
~~~~

### 2026-12-24T07:46:11Z output

~~~~
K terms 4 with one spin only 4 constant 0
-2a[B,J] terms 40 with one spin only 0 constant 0
a^2[B,[H,B]] terms 1500 with one spin only 0 constant 0
160:def dressed(U=8):
161-  """polynomials K_1, [B^,J], [B^,[H,B]]"""
162-  B=poly([[g,[[0,s,*i],[0,1-s,*z],[1,1-s,*z],[1,s,*j]]] for s in(0,1) for i,j in(((0,0),(1,0)),((1,0),(0,0))) for g,z in((1,(1,0)),(-1,(0,0)))])
163-  need(adj(B)==B,'B is not Hermitian'); J=poly([[g,[[0,s,*i],[1,s,*j]]] for s in(0,1) for g,i,j in((1,(0,0),(1,0)),(-1,(1,0),(0,0)))])
164-  K=poly([[1,[[0,s,*i],[1,s,*j]]] for s in(0,1) for i,j in(((0,0),(1,0)),((1,0),(0,0)))]); r=(K,commute(B,J),commute(B,comH(B,U))); need(all(origin(holes(p))==origin(p) for p in r),'not invariant under particles <-> holes'); return r
165-def load_ops(DIR):
~~~~

### 2026-12-24T07:47:15Z tool call: Bash

~~~~
cd HOME cat > test_field.py <<'E'
#!/usr/bin/env python3
"""Tests of the parts of check_field.py that differ from the released checker.   usage: test_field.py CERTDIR   (a folder with ops.json and f_*.npz)
1 the spin >= 2 reduction against P in a polarised free-fermion state (average over spin rotations with weight 1+3cos);
2 all squares are >= 0 and all energy-entropy expressions >= 0 in polarised thermal states, for both spins, and a wrong field is noticed;
3 the full identity: kappa_c >= mean of Q, and -Q = squares + expressions + rest numerically;  4 altered files are rejected or give another bound; 5 cover code."""
import sys,os,shutil,tempfile,subprocess,random,json,glob,numpy as np
D=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.argv=['x']; import check_field as ck
F=ck.F; random.seed(3); rng=np.random.default_rng(3); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons; one=float(1<<(2*ck.SH+ck.QB))
def green(T,mu,N=64): k=2*np.pi*np.arange(N)/N; e=-2*np.cos(k)[:,None]-2*np.cos(k)[None,:]; return np.fft.fft2(1/(np.exp((e-mu)/T)+1)).real/N**2
def mean(m,gu,gd,c=1.):
  """<c+_P c_Q> in the state with <c+_u c_u>=gu, <c+_d c_d>=gd turned about the y axis by the angle with cosine c"""
  P,Q_=m; k=len(P)
  if k!=len(Q_): return 0.
  if not k: return 1.
  C=np.sqrt((1+c)/2); S=np.sqrt(max(0,(1-c)/2)); u=np.array([[C,-S],[S,C]]); G=np.empty((k,k))
  for i,p in enumerate(P):
    for j,q in enumerate(Q_): d=((p>>8)-(q>>8),((p>>1)&127)-((q>>1)&127)); a,b=p&1,q&1; G[i,j]=u[a,0]*u[b,0]*gu[d]+u[a,1]*u[b,1]*gd[d]
  return np.linalg.det(G)*(-1)**(k*(k-1)//2)
x,w=np.polynomial.legendre.leggauss(8)
def means(T,mu,md):
  gu,gd=green(T,mu),green(T,md); E=np.array([mean(m,gu,gd) for m in mons]); return E,gu,gd
# 1
E,gu,gd=means(.5,.7,-1.5); ks=random.sample(range(len(mons)),2500); PE={k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in ks}; need={i for k in ks for i in full[k]}-set(PE); PE.update({k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in need})
e1=max(abs(PE[k]-sum(float(b)*PE[i] for i,b in full[k].items())) for k in ks); e0=max(abs(E[k]-sum(float(b)*E[i] for i,b in full[k].items())) for k in ks); nz=sum(1 for k in ks if full[k]!={k:1}); print('1 spin reduction: %d of %d monomials reduced, error in P(state) %.1e, in the state itself %.1e'%(nz,len(ks),e1,e0)); assert e1<1e-10 and nz>100 and e0>1e-4
# 2, U = 8 does not enter the means: for free fermions use the commutator without U.  Rebuild with comH at U = 0 for the energy-entropy blocks
ops=[b for b in json.load(open(D+'/ops.json'))['blocks'] if b['kind']=='eeb']; eb=[e for e in BL if e['kind']=='eeb']; n0=len(mons)
for b,e in zip(ops,eb): g=[h[0] for h in b['H']]; chi=[h[1] for h in b['H']]; o=[ck.poly(p) for p in b['ops']]; e['C0']=ck.pairs([ck.adj(p) for p in o],[[ck.act(a,p) for a in g] for p in (ck.comH(q,0) for q in o)],chi); e['C0F']=ck.flip_entries(e['C0'])
def val(v): return sum(float(F(int(q),1<<(2*ck.SH+ck.QB)))*E[k] for k,q in enumerate(v) if q)
lo=9.; bad=9.; cnt=0
for T,mu,md in((.25,1.,-2.),(.319,5.,0.),(.6,-3.,2.)):
  E,gu,gd=means(T,mu,md)
  for e in eb:
    for s,m in((0,mu),(1,md)):
      sv=(e['C'],e['F']['C']); e['C'],e['F']['C']=e['C0'],e['C0F']
      for _ in range(3):
        R=np.rint(rng.normal(size=(1,1,e['n']))*2.**(ck.SH-3)).astype(np.int64); L=[]
        for x0 in (F(-6),F(-4),F(-2),F(0),F(2),F(4),F(6)): L.append(val(ck.eeb(e,s,R,x0,F(T).limit_denominator(1000),F(m),len(mons)))); 
        lo=min(lo,min(L)); bad=min(bad,min(val(ck.eeb(e,s,R,x0,F(T).limit_denominator(1000),F(m)-6*e['ch'],len(mons))) for x0 in (F(-2),F(0),F(2)))); cnt+=1
      e['C'],e['F']['C']=sv
sq=min(val(ck.contract(ck.part(e,'G',s),ck.gram(np.rint(rng.normal(size=(1,e['n']))*2.**(ck.SH-3)).astype(np.int64))*ck.QC,len(mons))) for e in BL for s in((0,1) if e['two'] else (0,)))
print('2 %d vectors: smallest energy-entropy value %.2e (chemical potential shifted by 6: %.2e); smallest square %.2e'%(cnt,lo,bad,sq)); assert lo>-1e-6 and bad<-1e-3 and sq>-1e-9
# 4
def run(change=None,ops=None):
  t=tempfile.mkdtemp(); shutil.copy(D+'/ops.json',t); fn=sorted(glob.glob(D+'/f_*.npz'))[0]; z=dict(np.load(fn))
  if change: change(z)
  np.savez(t+'/f_x.npz',**z)
  if ops: o=json.load(open(t+'/ops.json')); ops(o); json.dump(o,open(t+'/ops.json','w'))
  r=subprocess.run([sys.executable,HERE+'/check_field.py',t],capture_output=True,text=True).stdout.splitlines(); shutil.rmtree(t); l=[a for a in r if 'kappa <=' in a]; return (l[0].split('kappa <=')[1].split('residual')[0].split() if l else None),r[-1]
def both(z): z['unbounded']=np.array([0,1,2,3])
def vert(z): z['vertices']=z['vertices']+np.array([[3000,3000]])
def swap(z): b=z['eblocks'].copy(); b[:,2]=1-b[:,2]; z['eblocks']=b
def vec(z): a=z['E0'].copy(); a[0,0,0]+=1<<33; z['E0']=a
def lam(z): a=z['lam0'].copy(); a[0]+=1<<32; z['lam0']=a
def spin32(o): b=next(b for b in o['blocks'] if b['kind']=='eeb'); b['ops'][-1]=[[1,[[0,1,0,0],[1,0,1,0],[1,0,2,0]]]]
ref=run(); print('4 reference',*ref)
for f in (both,vert,swap,vec,lam): r=run(f); print('  ',f.__name__,*r); assert r[1].startswith('REJECTED') and r[0]!=ref[0]
r=run(None,spin32); print('   operator that is not of pure spin:',*r); assert 'pure spin' in r[1]
# 5
sq_=lambda a,b,c,d:ck.hull([(F(a),F(c)),(F(b),F(c)),(F(b),F(d)),(F(a),F(d))]); big=ck.BOX
assert not ck.uncovered([sq_(-big,big,-big,big)]) and ck.uncovered([sq_(-big,big,-big,0),sq_(-big,big,F(1,10**6),big)]) and not ck.uncovered([sq_(-big,big,-big,0),sq_(-big,big,0,big)]); print('5 cover code: a strip of width 1e-6 is found'); print('ALL TESTS PASSED')
E
[line removed: private text]
~~~~

### 2026-12-24T07:47:30Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T07:47:32Z agent

~~~~
The p3 run failed because the machine still has an older `pmodel.py`, so my push didn't update that file. I need to know why before trusting anything else there.
~~~~

### 2026-12-24T07:47:34Z tool call: Bash

~~~~
cat HOME cd HOME ls -la --time-sync 2>/dev/null; stat -c '%y %s %n' s/pmodel.py s/big.py s/wcert.py; grep -c lamT s/pmodel.py; ssh server3 'date; cd HOME stat -c "%y %s %n" s/pmodel.py s/big.py s/wcert.py; grep -c lamT s/pmodel.py; grep -c "np.rint(z" s/big.py'; grep -n "lamT\|rowmap" s/pmodel.py | cut -c1-160
~~~~

### 2026-12-24T07:47:35Z output

~~~~
#!/bin/bash
# sync.sh push|pull <path>...   rsync between equal paths below HOME Never deletes.
set -euo pipefail
W=HOME dir=${1:-}; shift || true
[[ $dir = push || $dir = pull ]] && [ $# -gt 0 ] || { echo "usage: sync.sh push|pull <path>..." >&2; exit 2; }
EX=(); for p in '*.pdf' papers lit ext trace '*.pem' .env '*.tex' '*.bib' '*.bbl' '*.sty' '*.cls' '*.bst' __pycache__; do EX+=(--exclude="$p"); done
src=()
for a in "$@"; do
  case $a in /*) f=$a;; *) if [ -e "$a" ]; then f=$PWD/$a; else f=$W/$a; fi;; esac
  f=$(realpath -m -s "$f"); [[ $f = $W/* ]] || { echo "not below $W: $a" >&2; exit 2; }
  if [ $dir = push ]; then src+=("$W/./${f#$W/}"); else src+=("server3:$W/./${f#$W/}"); fi
done
if [ $dir = push ]; then exec rsync -azR --partial "${EX[@]}" "${src[@]}" "server3:$W/"
else exec rsync -azR --partial "${EX[@]}" "${src[@]}" "$W/"; fi
2026-12-23 23:57:53.072995832 -0500 7831 s/pmodel.py
2026-12-23 23:59:45.532968597 -0500 2974 s/big.py
2026-12-24 00:06:04.892886313 -0500 4274 s/wcert.py
0
Thu Dec 24 07:50:10 AM UTC 2026
2026-12-24 04:57:53.072995832 +0000 7831 s/pmodel.py
2026-12-24 04:59:45.532968597 +0000 2974 s/big.py
2026-12-24 05:06:04.892886313 +0000 4274 s/wcert.py
0
0
~~~~

### 2026-12-24T07:47:45Z tool call: Bash

~~~~
cd HOME grep -c relmon comm.py; python3 - <<'E'
s=open('pmodel.py').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
r("rl=relations(P,4); rows=[];bb=[]\n    for r in rl:","rl=relations(P,4); rows=[];bb=[]; M.rowmap=[]\n    for kr,r in enumerate(rl):")
r("if abs(e).sum()>1e-9: rows.append","if abs(e).sum()>1e-9: M.rowmap.append((kr,0)); rows.append")
r("if abs(o).sum()>1e-9: rows.append","if abs(o).sum()>1e-9: M.rowmap.append((kr,1)); rows.append")
r("M.b=(U_[:,k].T@np.array(bb))/np.sqrt(w[k])","M.b=(U_[:,k].T@np.array(bb))/np.sqrt(w[k]); M.lamT=U_[:,k]/np.sqrt(w[k])")
open('pmodel.py','w').write(s); s=open('big.py').read()
r("nm,ir,_=C.names[b]; Fj=z[f'E{q}']/2.**SH/math.sqrt(2)","nm,ir,_=C.names[b]; Fj=np.rint(z[f'E{q}']/math.sqrt(2))/2.**SH      # integers again, as they will stand in the file")
open('big.py','w').write(s)
E
mkdir -p ../src_backup && cp *.py *.sh *.json *.cpp ../chk/*.py ../*.md ../src_backup/; HOME push H6n/s H6n/chk
[line removed: private text]
~~~~

### 2026-12-24T07:47:47Z tool call: Bash (Run the tests of the changed checker)

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; (time nice -n 10 timeout 590 python test_field.py ../t/b1 2>&1 | grep -v "  block" | cut -c1-300) 2>&1 | grep -v "^user\|^sys"
~~~~

### 2026-12-24T07:48:05Z output

~~~~
Exit code 2
2
pmodel.py:1
wcert.py:1
[line removed: private text]
~~~~

### 2026-12-24T07:48:05Z output

~~~~
Command running in background with ID: b1guaj4pr. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
Session cwd remains PRIVATE_REPO directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-24T07:48:08Z agent

~~~~
That test will take more than two minutes, and longer local runs must go through the core ledger. I'm stopping my own run and restarting it properly.
~~~~

### 2026-12-24T07:48:08Z tool call: ToolSearch

~~~~
{
 "query": "select:TaskStop"
}
~~~~

### 2026-12-24T07:48:08Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T07:48:09Z tool call: Bash

~~~~
cd PRIVATE_REPO && python3 compute/cores.py status | tail -3; cat HOME 2>/dev/null | head -5
~~~~

### 2026-12-24T07:48:12Z output

~~~~
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
# Log, second round (2026-12-23)

## Answers to REVIEW1.md
1. *Floor.* Checked against Qin et al. 2016 (opened). Density 7/8: E = -0.766(1), D = 0.0403(2), so the kinetic energy is 0.766 + 8·0.0403 = 1.088. Half filling, 16×16 periodic: K = -244.76/256, so 0.956. Table III: 1.165, 1.215, 1.194 at n = 0.5, 0.6, 0.75. The reviewer's numbers are right (ground state). Own determinant Monte Carlo at T = 0.25, 6×6, time step 0.1: 1.070(5) at n = 0.43, 1.159(11) at 0.49, 1.206(20) at 0.57, 0.919(9) at 0.996. So the floor of the *undressed* step is T ≈ 0.239. The floor does not hold for the dressed step (`dressed.md`): there the kinetic energy is replaced by the static twist cost after a local relaxation of the current. Exact small clusters, T = 0.25, few random twists: 1.181 → 1.135 (one operator) → 1.095 (all 24 or 15 spin-singlet operators; n = 0.5, 4×3); 1.088 → 1.012 → 0.942 (n = 0.6, 10 sites); 1.073 → 0.944 → 0.891 (n = 0.75, 8 sites); 1.042 → 0.756 → 0.732 (n = 0.89, 3×3). An earlier sample gave 1.146/1.102/1.053, 1.199/1.122/1.078, 1.139/1.011/0.967, 1.027/0.734/0.708. The spread is up to 10 %, the ratios agree better.
2. *Density 7/8 only.* Possible in the grand canonical ensemble. Not chosen as main route: (i) with the dressing the hardest μ is 1 to 2, exactly where density 7/8 sits, so the restriction saves little; (ii) the relaxation allows n = 0.73 at μ = 2, where the true density is about 0.93, so certified brackets of μ would be wide; (iii) at fixed N the local chemical potential of a limit state is not known a priori, all μ are needed. Kept as fallback.
~~~~

### 2026-12-24T07:48:14Z agent

~~~~
No local core is free, so the test goes to server3 in place of the short T = 0.20 run.
~~~~

### 2026-12-24T07:48:14Z tool call: TaskStop

~~~~
{
 "task_id": "b1guaj4pr"
}
~~~~

### 2026-12-24T07:48:16Z output

~~~~
{"message":"Successfully stopped task: b1guaj4pr (cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; (time nice -n 10 timeout 590 python test_field.py ../t/b1 2>&1 | grep -v \"  block\" | cut -c1-300) 2>&1 | grep -v \"^user\\|^sys\")","task_id":"b1guaj4pr","task_type":"local_bash","command":"cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; (time nice -n 10 timeout 590 python test_field.py ../t/b1 2>&1 | grep -v \"  block\" | cut -c1-300) 2>&1 | grep -v \"^user\\|^sys\""}
~~~~

### 2026-12-24T07:48:16Z tool call: Bash

~~~~
ssh server3 'cd HOME grep "round 3\|EXIT" ../log/p4.log | cut -c1-150; cat > tst.sh <<"E"
until grep -q "^EXIT" ../log/p4.log; do sleep 5; done
cd ../chk; /usr/bin/time -f "%es %MkB" python test_field.py ../t/b1
E
./launch.sh tst 1 bash tst.sh; grep "CORNER\|EXIT" ../log/p[12].log | cut -c1-200; free -g | sed -n 2p'
~~~~

### 2026-12-24T07:48:17Z tool call: Bash (Wait for the checker tests and the quadrant pilots on server3)

~~~~
timeout 7000 ssh server3 'cd HOME for l in tst p3; do until grep -q "^EXIT" $l.log 2>/dev/null; do sleep 10; done; echo "== $l"; grep -v "  run\|  block" $l.log | cut -c1-300; done'
~~~~

### 2026-12-24T07:48:19Z output

~~~~
MID T 0.2 mu 1 h 0 round 3 blocks 153 kappa 1.2992/1.2962 K 1.3237 L 0.894 M 29.70 nu 0.3333 nd 0.3333 D 0.0343 t 84
MID T 0.2 mu 0 h 0 round 3 blocks 145 kappa 1.2764/1.2738 K 1.3039 L 0.914 M 28.72 nu 0.3216 nd 0.3216 D 0.0276 t 84
[line removed: private text]
../log/p1.log:CORNER k_0.25_0.319_-1_0.25.npz T 0.25 mu 0.25 h 2 need 1.2732 primal/dual 1.24975/1.24960 rest 0.0012 estimate 1.25082 sig 1.5 t 189 peak 3337 MB
../log/p2.log:CORNER k_0.25_0.319_0.25_0.75.npz T 0.25 mu 0.75 h 2 need 1.2732 primal/dual 1.24898/1.24855 rest 0.0011 estimate 1.24967 sig 2.2 t 188 peak 3318 MB
Mem:              62          18          24           0          20          44
~~~~

### 2026-12-24T07:48:19Z output

~~~~
Command running in background with ID: b3v7vrua6. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T07:48:35Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('wcert.py').read(); i=s.index("  for it,T in enumerate(Ts):\n    C.startX(it)"); j=s.index("  C.close(sys.argv[5]")
s=s[:i]+'''  low=C.zc['blocks0'].shape and 'blocks2' not in C.zc.files
  for it,T in enumerate(Ts):
    for iv,(u,d) in enumerate(V):
      m0,h=(u+d)/2,(u-d)/2; C.startX(it if low else 2*it+iv); C.z=z0[C.use]; C.sig=1.; C.l0=C.pinvB@(M.cQ-M.Ex.T@C.vE(T,m0,0.)-C.At(C.X))      # start: squares of the released corner at the same (T,m), h = 0
      p,du,r=C.run(T,m0,h,int(sys.argv[9])); k,r=C.store(2*iv+it,T,m0,h); m=16*T/math.pi-k-5/3*r; worst=min(worst,m); print('VERTEX %s T %g (%g,%g) primal/dual %.5f/%.5f bound %.5f + 5/3*%.5f margin %.5f t %.0f'%(sys.argv[6],T,u,d,p,du,k,r,m,time.time()-t0),flush=True)
'''+s[j:]
s=s.replace("squares at every vertex start from corner ic = 0/1 of FILE (T1/T2)","the vertices are (m1+H,m1-H);(m2+H,m2-H) for a released cell [m1,m2], or one vertex for the half-infinite cell")
open('wcert.py','w').write(s)
E
python3 -m py_compile wcert.py; cat > prod.sh <<'E'
# prod.sh PART      NOT TO BE STARTED before the plan is approved.   Part 1..3 of the cover; every finished file is kept, so a restart skips it
P=python; A=../../H6/release/cert/a; B=../../H6/release/cert/b; O=../cover; mkdir -p $O/a $O/b
big(){ [ -e $O/a/f_$1.npz ] || $P wcert.py conf_B.json $A k_0.25_0.319_$2.npz -160 $O/a $1 "$3" "" 400 ../val/val_0.25_$4_-160.pkl; }
quad(){ [ -e $O/b/f_$1.npz ] || $P quad.py h0.json -160 $O/b $1 "$2" 2 300 300; }
case $1 in
1) big s1 -1_0.25 "1,-3;2.25,-1.75" -0.25; big s2 0.25_0.75 "2.25,-1.75;2.75,-1.25" 0.5; big s3 0.75_1.25 "2.75,-1.25;3.25,-0.75" 1; big s4 1.25_1.75 "3.25,-0.75;3.75,-0.25" 1.5;;
2) big s5 1.75_2.25 "3.75,-0.25;4.25,0.25" 2; big s6 2.25_3 "4.25,0.25;5,1" 2.6; big s7 3_4 "5,1;6,2" 3.5;;
3) [ -e $O/b/f_low.npz ] || $P wcert.py h0.json $B k_0.25_0.319_-99_-1.npz -160 $O/b low "1,-3" "0,2" 300; quad q1 1,-2; quad q2 2,-1; quad q3 3,0; quad q4 4,1; quad q5 5,2;;
esac
E
cp wcert.py prod.sh ../src_backup/; python3 - <<'E'
import numpy as np
z=np.load('HOME') if False else None
E
python -c "
import numpy as np
for f in ('a/k_0.25_0.319_-1_0.25','b/k_0.25_0.319_-99_-1'): z=np.load('HOME'+f+'.npz'); print([k for k in z.files if not k[0] in 'ER'],z['cell'] if 'cell' in z.files else '')"
~~~~

### 2026-12-24T07:48:38Z output

~~~~
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
['cell', 'a', 'eblocks', 'blocks0', 'lam0', 'blocks1', 'lam1', 'blocks2', 'lam2', 'blocks3', 'lam3'] [ 0.25   0.319 -1.     0.25 ]
['cell', 'a', 'eblocks', 'blocks0', 'lam0', 'blocks1', 'lam1'] [  0.25    0.319 -99.     -1.   ]
~~~~

### 2026-12-24T07:48:42Z tool call: Bash

~~~~
sleep 100; tail -c 2500 SCRATCH
~~~~

### 2026-12-24T07:50:23Z output

~~~~
(Bash completed with no output)
~~~~

### 2026-12-24T07:50:27Z agent

~~~~
While these finish, I'll record the log with the reasons for the longer runs.
~~~~

### 2026-12-24T07:50:34Z tool call: Bash

~~~~
cd HOME cat > log.md <<'E'
# Log H6n (extension of the pair-decay theorem)

**Longer runs and why** (all on the rented machine, claimed through its ledger; first 4, then 2, now 4 cores)
- a, b, c, d: small set, spin-resolved, T = 0.25, mu = 0..3, h = 0..3 (about 85 s a point). Question: does the bound rise with the field? No, at every mu tried it falls.
- e: vectors found at h = 0, identity completed at h up to 12. Question: how far do fixed vectors reach? Loss 0.002 to 0.004 at h = 3, 0.015 at h = 12.
- g, p1, p2: the same with the released large-set vectors, h = 1, 2, 3 at the tight corners. Floating point, no certificate written.
- p3: small-set cells for large h. p4: T = 0.20. tst: tests of the changed checker (more than 2 min because every altered file needs a full check).

**Mistakes found**
- A run at mu = 1 with the wrong normalisation of a random-vector trace (ed/resp.py): fixed, repeated.
- The changed checker first dropped spin >= 2 without testing that the operators have pure spin. The step is wrong without that test. Now tested exactly (load_ops, "not of pure spin").
- 2026-12-24: a pull of the whole folder from the rented machine put old versions of s/pmodel.py and s/big.py over newer ones. p3 stopped at the first store and was repeated. p1 and p2 ran with the old big.py, which differs only by the rounding of the vectors to 2^-34. Copies of all sources: src_backup/. Pull only log/, scan/, t/, cover/.
- A test run of the checker was started here outside the ledger, stopped after about a minute and moved.
E
sleep 60; ssh server3 'cd HOME for l in p1 p2 p3 tst; do echo "== $l"; grep "VERTEX\|CORNER\|kappa <=\|EXIT\|rror\|kB\|^[1-5] \|^   \|REJ\|not cov" $l.log | grep -v "  run\|block" | cut -c1-230 | tail -12; done'
~~~~

### 2026-12-24T07:51:36Z output

~~~~
== p1
CORNER k_0.25_0.319_-1_0.25.npz T 0.25 mu 0.25 h 2 need 1.2732 primal/dual 1.24975/1.24960 rest 0.0012 estimate 1.25082 sig 1.5 t 189 peak 3337 MB
CORNER k_0.25_0.319_-1_0.25.npz T 0.25 mu -1 h 2 need 1.2732 primal/dual 1.20432/1.20420 rest 0.0013 estimate 1.20549 sig 1.5 t 293 peak 3337 MB
== p2
CORNER k_0.25_0.319_0.25_0.75.npz T 0.25 mu 0.75 h 2 need 1.2732 primal/dual 1.24898/1.24855 rest 0.0011 estimate 1.24967 sig 2.2 t 188 peak 3318 MB
REJECTED: exactly one strip and one amplitude needed
143.91s 930228kB
EXIT 1
== p3
    p,du,_=C.run(T,mu,h,ci); k,rs=C.store(it,T,mu,h); m=16*T/math.pi-k-5/3*rs; worst=min(worst,m); print('VERTEX %s T %g (%g,%g) primal/dual %.5f/%.5f bound %.5f + 5/3*%.5f margin %.5f t %.0f'%(sys.argv[4],T,u,d,p,du,k,rs,m,time.t
                                  ^^^^^^^^^^^^^^^^^^
    X=np.concatenate(Xp); r0=cc-C.At(X); lm=C.pinvB@r0; res=r0-M.B.T@lm; du=cc0-X@np.concatenate([b[4][tri(b[2])[3]]*tri(b[2])[2] for b in C.sos])+lm@M.b; lr=M.lamT@lm; pos={m:i for i,m in enumerate(M.stat)}; L=np.zeros(len(M.stat
                                                                                                                                                              ^^^^^^
AttributeError: 'PModel' object has no attribute 'lamT'
    if __name__=='__main__': main()
                             ^^^^^^
    p,du,_=C.run(T,mu,h,ci); k,rs=C.store(it,T,mu,h); m=16*T/math.pi-k-5/3*rs; worst=min(worst,m); print('VERTEX %s T %g (%g,%g) primal/dual %.5f/%.5f bound %.5f + 5/3*%.5f margin %.5f t %.0f'%(sys.argv[4],T,u,d,p,du,k,rs,m,time.t
                                  ^^^^^^^^^^^^^^^^^^
    X=np.concatenate(Xp); r0=cc-C.At(X); lm=C.pinvB@r0; res=r0-M.B.T@lm; du=cc0-X@np.concatenate([b[4][tri(b[2])[3]]*tri(b[2])[2] for b in C.sos])+lm@M.b; lr=M.lamT@lm; pos={m:i for i,m in enumerate(M.stat)}; L=np.zeros(len(M.stat
                                                                                                                                                              ^^^^^^
AttributeError: 'PModel' object has no attribute 'lamT'
== tst
~~~~

### 2026-12-24T07:51:38Z agent

~~~~
The large-set checker loads in 144 s with 0.93 GB, so its cost is known. The p3 log still shows the old error, so I'm checking whether the restart actually began.
~~~~

### 2026-12-24T07:51:40Z tool call: Bash

~~~~
ssh server3 'cd HOME date; ls -la --time-style=full-iso ../log/p3.log ../log/tst.log ../log/p4.log; systemctl --user list-units "openrsi-*" --no-legend | cut -c1-60; cd PRIVATE_REPO python3 compute/cores.py status | tail -17; grep -c "" HOME grep -n "round 0" HOME | cut -c1-100; ps aux | grep -c "quad.py\|wcert.py\|check_field"'; ls -la SCRATCH | tail -5
~~~~

### 2026-12-24T07:51:46Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T07:51:50Z agent

~~~~
The machine is full, so p3 is queued for a core. The quadrant pilots fit the short local limit at reduced effort (about 90 s each), so I'll run them here one at a time and drop p3 from the queue.
~~~~

### 2026-12-24T07:51:51Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T07:51:53Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; nice -n 10 timeout 119 $P quad.py h0.json -160 ../t/q2 b "2,-1" 1 100 100 2>&1 | grep "MID\|VERTEX\|wrote" | cut -c1-200
~~~~

### 2026-12-24T07:51:54Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; nice -n 10 timeout 119 $P wcert.py h0.json ../../H6/release/cert/b k_0.25_0.319_-99_-1.npz -160 ../t/q2 low "1,-3" "0,2" 150 2>&1 | grep "MID\|VERTEX\|wrote" | cut -c1-200
~~~~

### 2026-12-24T07:53:37Z output

~~~~
MID T 0.25 mu -0.5 h 1.5 round 0 blocks 107 kappa 1.3098/1.2670 K 1.2664 L 0.513 M 54.69 nu 0.3044 nd 0.2599 D 0.0163 t 13
MID T 0.25 mu -0.5 h 1.5 round 1 blocks 117 kappa 1.2221/1.1971 K 1.1991 L 0.424 M 36.76 nu 0.2974 nd 0.2099 D 0.0118 t 27
VERTEX a T 0.25 (1,-2) primal/dual 1.28875/1.19394 bound 1.19394 + 5/3*0.00170 margin 0.07647 t 70
VERTEX a T 0.319 (1,-2) primal/dual 1.37547/1.19188 bound 1.19188 + 5/3*0.00117 margin 0.43082 t 96
wrote f_a.npz 0.6 MB
~~~~

### 2026-12-24T07:55:28Z output

~~~~
MID T 0.25 mu 0.5 h 1.5 round 0 blocks 107 kappa 1.3622/1.3273 K 1.3265 L 0.671 M 57.74 nu 0.3255 nd 0.3180 D 0.0287 t 10
MID T 0.25 mu 0.5 h 1.5 round 1 blocks 115 kappa 1.2942/1.2670 K 1.2885 L 0.828 M 46.14 nu 0.3431 nd 0.2926 D 0.0225 t 28
VERTEX b T 0.25 (2,-1) primal/dual 1.42477/1.26503 bound 1.26503 + 5/3*0.00250 margin 0.00403 t 77
VERTEX b T 0.319 (2,-1) primal/dual 1.57237/1.26054 bound 1.26054 + 5/3*0.00183 margin 0.36106 t 110
wrote f_b.npz 0.5 MB
~~~~

### 2026-12-24T07:56:58Z output

~~~~
VERTEX low T 0.25 (1,-3) primal/dual 1.25261/1.25154 bound 1.25154 + 5/3*0.00125 margin 0.01962 t 58
VERTEX low T 0.319 (1,-3) primal/dual 1.25058/1.24956 bound 1.24956 + 5/3*0.00117 margin 0.37313 t 89
wrote f_low.npz 0.6 MB
~~~~

### 2026-12-24T07:57:00Z agent

~~~~
All three hold, (2,-1) narrowly at one refinement round. I'll look up what two rounds gave there and then run the exact checker on these files.
~~~~

### 2026-12-24T07:57:02Z tool call: Bash

~~~~
cd HOME ssh server3 'grep "mu 0.5 h 1.5 round\|mu -0.5 h 1.5 round" HOME | cut -c1-110; tail -5 HOME | cut -c1-250; grep "CORNER\|EXIT" HOME | cut -c1-190'; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 118 python check_field.py ../t/q2 2>&1 | grep -v "  block" | cut -c1-330
~~~~

### 2026-12-24T07:58:11Z output

~~~~
MID T 0.25 mu -0.5 h 1.5 round 0 blocks 107 kappa 1.2661/1.2332 K 1.2356 L 0.510 M 46.11 nu 0.2958 nd 0.2439 D
MID T 0.25 mu -0.5 h 1.5 round 1 blocks 112 kappa 1.1984/1.1799 K 1.1809 L 0.405 M 32.24 nu 0.3009 nd 0.1968 D
MID T 0.25 mu -0.5 h 1.5 round 2 blocks 126 kappa 1.1639/1.1533 K 1.1527 L 0.374 M 26.48 nu 0.3270 nd 0.1691 D
MID T 0.25 mu 0.5 h 1.5 round 0 blocks 107 kappa 1.3230/1.2996 K 1.3070 L 0.818 M 52.35 nu 0.3294 nd 0.3172 D 
MID T 0.25 mu 0.5 h 1.5 round 1 blocks 110 kappa 1.2714/1.2480 K 1.2772 L 0.886 M 41.56 nu 0.3567 nd 0.2829 D 
MID T 0.25 mu 0.5 h 1.5 round 2 blocks 122 kappa 1.2370/1.2201 K 1.2508 L 0.929 M 38.53 nu 0.4012 nd 0.2517 D 
                                                                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
Command exited with non-zero status 1
194.92s 261448kB
EXIT 1
CORNER k_0.25_0.319_-1_0.25.npz T 0.25 mu 0.25 h 2 need 1.2732 primal/dual 1.24975/1.24960 rest 0.0012 estimate 1.25082 sig 1.5 t 189 peak 3337 MB
CORNER k_0.25_0.319_-1_0.25.npz T 0.25 mu -1 h 2 need 1.2732 primal/dual 1.20432/1.20420 rest 0.0013 estimate 1.20549 sig 1.5 t 293 peak 3337 MB
CORNER k_0.25_0.319_0.75_1.25.npz T 0.25 mu 0.75 h 2 need 1.2732 primal/dual 1.25069/1.25024 rest 0.0014 estimate 1.25160 sig 2.2 t 185 peak 3326 MB
EXIT 0
46 blocks, 30827 moments, 23602 independent, t=54s
f_a.npz T [0.25,0.319] vertices (1,-2) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.196527 1.193582 residual 1.6e-03 margin 0.07671 t=58s
f_b.npz T [0.25,0.319] vertices (2,-1) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.268737 1.263112 residual 2.2e-03 margin 0.00450 t=62s
f_low.npz T [0.25,0.319] vertices (1,-3) unbounded [(-1, 0), (0, -1)] both spins alike a = -160/4096 kappa <= 1.253246 1.251148 residual 1.0e-03 margin 0.01999 t=67s
not covered: (9,-1) (7,1) (1,1) (1,-1)
not covered: (7,1) (6,2) (2,2) (1,1)
not covered: (6,2) (4,4) (2,2)
not covered: (1,1) (-1,-1) (1,-1)
not covered: (2,-1) (1,-1) (1,-2) (2,-2)
not covered: (1,-1) (-1,-1) (0,-2) (1,-2)
not covered: (1,-3) (1,-2) (0,-2)
REJECTED: NO COMPLETE COVER
~~~~

### 2026-12-24T07:58:12Z agent

~~~~
The exact checker accepts all three cells. But one of my own tests of the checker fails with an assertion, which matters more, so I'm reading that now.
~~~~

### 2026-12-24T07:58:13Z tool call: Bash

~~~~
HOME pull H6n/log; cd HOME grep -v "  block" log/tst.log | cut -c1-400; head -30 log/p2.log | grep -v "  run" | cut -c1-200; tail -12 log/p2.log | cut -c1-160
~~~~

### 2026-12-24T07:58:15Z output

~~~~
1 spin reduction: 531 of 2500 monomials reduced, error in P(state) 8.3e-17, in the state itself 1.1e-01
2 108 vectors: smallest energy-entropy value 1.33e-04 (chemical potential shifted by 6: -5.00e+00); smallest square 3.04e-03
4 reference ['1.242818', '1.240864'] REJECTED: NO COMPLETE COVER
   both None REJECTED: unbounded direction
   vert ['21.194471', '21.192518'] REJECTED: NO COMPLETE COVER
   swap ['1.242818', '1.240864'] REJECTED: NO COMPLETE COVER
Traceback (most recent call last):
  File "HOME", line 56, in <module>
    for f in (both,vert,swap,vec,lam): r=run(f); print('  ',f.__name__,*r); assert r[1].startswith('REJECTED') and r[0]!=ref[0]
                                                                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
Command exited with non-zero status 1
194.92s 261448kB
EXIT 1
counts {'Ec': 1333, 'ED0': 37, 'ED1': 37}
X5 18 pe
blocks 362 monomials 107711 relations 57790 t 8
with spin flip 109526 t 15
variables even 31410 odd 50840 t 18
stationarity relations 562 skipped (outside the moment set) 4266
model t 25 relations 512 nnz squares 14.5M
variables in squares 71086 of 82250 relations 482
ready t 72
start moments missing 0
CORNER k_0.25_0.319_0.25_0.75.npz T 0.25 mu 0.75 h 2 need 1.2732 primal/dual 1.24898/1.24855 rest 0.0011 estimate 1.24967 sig 2.2 t 188 peak 3318 MB
counts {'Ec': 1333, 'ED0': 37, 'ED1': 37}
X5 18 pe
blocks 362 monomials 107711 relations 57790 t 9
with spin flip 109526 t 15
variables even 31410 odd 50840 t 18
stationarity relations 562 skipped (outside the moment set) 4266
model t 26 relations 512 nnz squares 14.5M
  block 1/50 sos 225 operators, 45215 moments t=28s
  block 2/50 sos 139 operators, 45217 moments t=31s
  block 3/50 sos 212 operators, 45217 moments t=37s
  block 4/50 sos 150 operators, 45217 moments t=40s
  block 5/50 sos 362 operators, 45217 moments t=54s
  block 6/50 sos 225 operators, 45575 moments t=75s
  block 7/50 sos 139 operators, 45575 moments t=78s
  block 8/50 sos 212 operators, 45575 moments t=84s
  block 9/50 sos 150 operators, 45575 moments t=88s
  block 44/50 eeb 10 operators, 52787 moments t=106s
  block 45/50 eeb 44 operators, 52787 moments t=108s
  block 46/50 eeb 38 operators, 52857 moments t=111s
  block 47/50 eeb 8 operators, 52857 moments t=111s
  block 48/50 eeb 34 operators, 52857 moments t=113s
  block 49/50 eeb 10 operators, 52857 moments t=113s
  block 50/50 eeb 44 operators, 52857 moments t=114s
50 blocks, 109526 moments, 82251 independent, t=143s
REJECTED: exactly one strip and one amplitude needed
Command exited with non-zero status 1
143.91s 930228kB
EXIT 1
~~~~

### 2026-12-24T07:58:25Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('test_field.py').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
r("3 the full identity: kappa_c >= mean of Q, and -Q = squares + expressions + rest numerically;  4 altered files are rejected or give another bound; 5 cover code.","3 altered files are rejected or give another bound (use a file whose vectors differ for the two spins); 4 cover code.")
r("# 4\ndef run","# 3\ndef run")
r("def vec(z):","def swap2(z): swap(z); z['unbounded']=np.zeros(0,np.int64)\ndef vec(z):")
r("ref=run(); print('4 reference',*ref)","fn=sorted(glob.glob(D+'/f_*.npz'))[0]; z=np.load(fn); assert len(z['vertices'])==1 and z['vertices'][0,0]!=z['vertices'][0,1]; ref=run(); print('3 reference',*ref,flush=True); assert ref[0]")
r("for f in (both,vert,swap,vec,lam): r=run(f); print('  ',f.__name__,*r); assert","for f in (both,vert,swap,swap2,vec,lam): r=run(f); print('  ',f.__name__,*r,flush=True); assert")
r("# 5\n","# 4\n"); r("print('5 cover code","print('4 cover code")
open('test_field.py','w').write(s)
E
mkdir -p ../t/asym; cp ../t/q2/ops.json ../t/q2/f_a.npz ../t/asym/; cp test_field.py ../src_backup/; HOME push H6n/chk H6n/t H6n/s
ssh server3 'cd HOME cat > tst.sh <<"E"
cd ../chk; /usr/bin/time -f "%es %MkB" python test_field.py ../t/asym
E
./launch.sh tst2 1 bash tst.sh'
~~~~

### 2026-12-24T07:58:27Z tool call: Bash (Wait for the repeated checker tests on server3)

~~~~
timeout 7000 ssh server3 'cd HOME until grep -q "^EXIT" tst2.log 2>/dev/null; do sleep 10; done; grep -v "  block" tst2.log | cut -c1-300'
~~~~

### 2026-12-24T07:58:44Z tool call: Bash

~~~~
cat > HOME <<'E'
# Plan: the pair-decay theorem for every sector (N_up, N_down), T >= 0.25

**Question.** The released theorem (T >= 0.25, exponent 1/4) covers the grand canonical state and fixed N, not fixed N_up and N_down. What is missing is an upper bound of the dressed kinetic density Q for two chemical potentials: kappa(T,mu_up,mu_down) < 16T/pi for all mu_up, mu_down (`section5_spin.md`). At T = 0.25 the limit is 1.27324.

## What the trials say

1. *A field does not make the bound worse.* Small set, solved anew at every point: at mu = 0, 1, 2, 3 the bound falls with the field h (mu_up = mu+h, mu_down = mu-h), for example at mu = 1 from 1.297 (h = 0) to 1.191 (h = 1.5).
2. *The released vectors of the energy-entropy terms stay good in a field.* Only the squares are solved again. Released large set, T = 0.25, value including 5/3 of the rest:

| cell, corner mu | released, h = 0 | h = 2 | margin at h = 2 |
|---|---|---|---|
| [-1,.25], .25 | 1.2478 | 1.2516 | 0.022 |
| [.25,.75], .75 | 1.2485 | 1.2504 | 0.023 |
| [.75,1.25], .75 | 1.2493 | 1.2526 | 0.021 |
| [1.25,1.75], 1.25 | 1.2503 | 1.2552 | 0.018 |
| [1.25,1.75], 1.25, h = 3 | | 1.2588 | 0.014 |

3. *At large field cheap cells suffice.* With only raising operators for up and only lowering operators for down, one point (u,d) covers the whole quadrant mu_up >= u, mu_down <= d.

So no fine two-dimensional grid is needed. Each released cell is stretched to the strip |h| <= 2.

## The cover: 13 cells

- 7 strips, one per released large-set cell [m1,m2]: vertices (m1+2,m1-2), (m2+2,m2-2). With the same vectors for both spins the certificate also holds at the mirrored vertices, so on the whole strip |h| <= 2.
- 1 half-infinite cell from the released small-set cell, vertex (1,-3), all mu below it.
- 5 small-set quadrants with vertices (1,-2), (2,-1), (3,0), (4,1), (5,2).

`chk/geom.py` runs the exact cover code of the checker on this list: nothing is left uncovered, and every one of the 13 cells is needed.

Already through the exact checker as pilots: (1,-3) 1.25325, (1,-2) 1.19653, (2,-1) 1.26874 (one refinement round; two rounds gave 1.220 in floating point), (5,1) 1.08805.

## Cost (measured)

| Part | Runs | Core-hours | Memory |
|---|---|---|---|
| 7 strips, 4 identities each (two vertices, two temperatures) | about 9 min each | 1.1 | 3.4 GB each |
| 5 quadrants, half-infinite cell | about 3 min each | 0.3 | 0.5 GB |
| Exact check, both folders | about 10 min | 0.2 | about 1 GB (loading alone measured: 0.93) |

Together about 1.6 core-hours; under an hour of wall time on 3 cores and 7.5 GB. Script: `s/prod.sh`, parts 1 to 3, restartable. The first estimate was 20 to 100 core-hours.

## Acceptance rule, fixed now

- `chk/check_field.py cover/a cover/b` ends with ACCEPTED: exact integers, all 13 cells below 16T/pi, complete cover, one amplitude, angular part. Otherwise the result is a fail and is reported as one.
- `chk/test_field.py` passes. It must reject or change the bound of every altered file.
- Repair allowed once per cell without a new plan: more iterations or refinement rounds, or splitting the cell. A change of the cover, the operators or the rule needs a new plan.

## What would show that the choice is wrong

- A strip vertex above 1.2732. Not yet tried: the corners in [1.75,4] at h = 2 (released margins there 0.036 to 0.072), all corners at T = 0.319 (margin above 0.37), and mu = 4 with mu_up = 6.
- A flaw in the step from rotations about all axes to one axis. The checker drops parts of spin >= 2 by a weighted average that costs a factor 5/3 on the rest. This is new and is the first thing a reviewer should attack, together with the cover code and the ch rule for unbounded cells.

## Without any computation

`balanced.md` proves the sectors |N_up - N_down| <= 1 for T >= 0.25 from the released certificates alone. It is a paper proof that nobody else has read. It stands even if the cover fails.

## Lower temperature (part B; numerical, no proof)

- The present bound hardly moves with T: small set at T = 0.20: 1.296 (mu = 1), 1.274 (mu = 0); at T = 0.25: 1.297, 1.274. The limit falls as 16T/pi to 1.0186 at 0.20. The released certificates would close down to T = 0.2455 at best.
- Lowest cost any relaxation could prove, from an exact 8-site cluster with random boundary phases, raised by 4 % to match Monte Carlo at one point: 1.15 with the present single operator, 1.09 with 20 two- and three-body operators, 0.99 with all local ones, at T = 0.20. That puts the lower ends at about T = 0.22, 0.21 and 0.195.
- So 0.20 needs both a dressing with far more operators and a relaxation within about 3 % of exact; the present gap is 10 % or more. More nodes or a larger moment set alone cannot reach it. No basis for a cost estimate yet. T = 0.24 needs 1.222 against the present 1.246 to 1.248 at mu near 1.
E
wc -w HOME
~~~~

### 2026-12-24T07:58:47Z output

~~~~
[line removed: private text]
~~~~

### 2026-12-24T07:58:49Z output

~~~~
Command running in background with ID: bfbt453ge. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T07:58:49Z output

~~~~
[row withheld: process or commit list]
~~~~

### 2026-12-24T07:58:59Z agent

~~~~
Checking the plan's numbers against the logs: the cost line should reflect the higher iteration count in the script, and I need to say that no large-set file has been through the exact checker yet.
~~~~

### 2026-12-24T07:59:03Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('PLAN.md').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
r("to 1.191 (h = 1.5)","to 1.190 (h = 1.5)")
r("| about 9 min each | 1.1 |","| 10 to 12 min each (pilots: 80 s to load, 95 to 110 s per identity; the script allows more iterations) | 1.4 |")
r("| Exact check, both folders | about 10 min | 0.2 | about 1 GB (loading alone measured: 0.93) |","| Exact check, both folders | about 12 min (measured: 144 s to load the large set, 4 s per small cell; the time per large cell is an estimate from the released run) | 0.2 | about 1 GB (loading: 0.93) |")
r("Together about 1.6 core-hours","Together about 2 core-hours")
r("## Cost (measured)","## Cost (from the pilots)")
r("and mu = 4 with mu_up = 6.","and mu = 4 with mu_up = 6. No large-set file has been written and checked exactly in the new format yet; the small-set pilots agree with the floating-point values to 1e-4.")
r("the present gap is 10 % or more","the present gap at T = 0.25 is about 10 %")
open('PLAN.md','w').write(s)
E
cp PLAN.md log.md src_backup/; grep -n "SH\b" s/quad.py | head -2; sed -n '/## Cost/,/## Accept/p' PLAN.md; ssh server3 'grep -v "  block" HOME | cut -c1-200'
~~~~

### 2026-12-24T07:59:05Z output

~~~~
7:  C=Writer(M); C.load(recs,r['X'],r['off'],dims,[M.eblock(q,T1,mu,h)[5] for q in recs]); C.Fs=[(k,x,np.rint(F_*2.**SH)/2.**SH) for k,x,F_ in C.Fs]; print('vectors',len(C.Fs),{s:sum(1 for k,_,_ in C.Fs if k[0][-1]==s) for s in 'ud'},flush=True)
## Cost (from the pilots)

| Part | Runs | Core-hours | Memory |
|---|---|---|---|
| 7 strips, 4 identities each (two vertices, two temperatures) | 10 to 12 min each (pilots: 80 s to load, 95 to 110 s per identity; the script allows more iterations) | 1.4 | 3.4 GB each |
| 5 quadrants, half-infinite cell | about 3 min each | 0.3 | 0.5 GB |
| Exact check, both folders | about 12 min (measured: 144 s to load the large set, 4 s per small cell; the time per large cell is an estimate from the released run) | 0.2 | about 1 GB (loading: 0.93) |

Together about 2 core-hours; under an hour of wall time on 3 cores and 7.5 GB. Script: `s/prod.sh`, parts 1 to 3, restartable. The first estimate was 20 to 100 core-hours.

## Acceptance rule, fixed now
grep: HOME No such file or directory
~~~~

### 2026-12-24T07:59:18Z tool call: Bash

~~~~
[line removed: private text]
s=open('PLAN.md').read(); a="the small-set pilots agree with the floating-point values to 1e-4."; assert s.count(a)==1
open('PLAN.md','w').write(s.replace(a,"for the five small-set pilots the exact value differs from the floating-point estimate by at most 0.0007."))
s=open('chk/test_field.py').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
r("usage: test_field.py CERTDIR ","usage: test_field.py CERTDIR [PART]    PART: 12, 4 or the name of one altered file (default: all) ")
r("D=sys.argv[1]; HERE","D=sys.argv[1]; PART=sys.argv[2] if len(sys.argv)>2 else ''; HERE")
r("BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons;","")
i=s.index("# 1\n"); j=s.index("# 3\ndef run"); body=s[i:j]
s=s[:i]+"if PART in('','12'):\n  BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons\n"+''.join('  '+l+'\n' if l else '\n' for l in body.rstrip('\n').split('\n'))+s[j:]
r("for f in (both,vert,swap,swap2,vec,lam): r=run(f)","for f in (both,vert,swap,swap2,vec,lam):\n  if PART not in('',f.__name__): continue\n  r=run(f)")
r("r=run(None,spin32); print('   operator that is not of pure spin:',*r); assert 'pure spin' in r[1]","if PART in('','spin32'): r=run(None,spin32); print('   operator that is not of pure spin:',*r); assert 'pure spin' in r[1]")
r("ref=run(); print('3 reference',*ref,flush=True); assert ref[0]","ref=run() if PART in('','ref') else (json.load(open(D+'/ref.json')) if os.path.exists(D+'/ref.json') else [['?']]); assert ref[0]\nif PART in('','ref'): print('3 reference',*ref,flush=True); json.dump(ref,open(D+'/ref.json','w'))")
r("print('ALL TESTS PASSED')","print('PASSED',PART or 'all')")
open('chk/test_field.py','w').write(s)
E
cd chk; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym 12 2>&1 | grep -v "  block" | cut -c1-250
~~~~

### 2026-12-24T07:59:19Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym ref 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:20Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym swap2 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:21Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym vec 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:22Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym lam 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:23Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym spin32 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:24Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym both 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:25Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym swap 2>&1 | cut -c1-250
~~~~

### 2026-12-24T07:59:26Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym vert 2>&1 | cut -c1-250
~~~~

### 2026-12-24T08:00:54Z output

~~~~
stopped
1 spin reduction: 531 of 2500 monomials reduced, error in P(state) 8.3e-17, in the state itself 1.1e-01
2 108 vectors: smallest energy-entropy value 1.33e-04 (chemical potential shifted by 6: -5.00e+00); smallest square 3.04e-03
4 cover code: a strip of width 1e-6 is found
PASSED 12
~~~~

### 2026-12-24T08:02:10Z output

~~~~
3 reference ['1.196527', '1.193582'] REJECTED: NO COMPLETE COVER
4 cover code: a strip of width 1e-6 is found
PASSED ref
~~~~

### 2026-12-24T08:03:13Z output

~~~~
   swap2 ['44.569787', '43.483760'] REJECTED: NO COMPLETE COVER
4 cover code: a strip of width 1e-6 is found
PASSED swap2
~~~~

### 2026-12-24T08:04:10Z output

~~~~
   vec ['60.368637', '58.800897'] REJECTED: NO COMPLETE COVER
4 cover code: a strip of width 1e-6 is found
PASSED vec
~~~~

### 2026-12-24T08:05:07Z output

~~~~
   lam ['14.529857', '1.193582'] REJECTED: NO COMPLETE COVER
4 cover code: a strip of width 1e-6 is found
PASSED lam
~~~~

### 2026-12-24T08:05:48Z output

~~~~
   operator that is not of pure spin: None REJECTED: charge
Traceback (most recent call last):
  File "HOME", line 63, in <module>
    if PART in('','spin32'): r=run(None,spin32); print('   operator that is not of pure spin:',*r); assert 'pure spin' in r[1]
                                                                                                           ^^^^^^^^^^^^^^^^^^^
AssertionError
~~~~

### 2026-12-24T08:06:41Z output

~~~~
   both None REJECTED: unbounded direction
4 cover code: a strip of width 1e-6 is found
PASSED both
~~~~

### 2026-12-24T08:07:37Z output

~~~~
   swap None REJECTED: unbounded direction
4 cover code: a strip of width 1e-6 is found
PASSED swap
~~~~

### 2026-12-24T08:08:31Z output

~~~~
   vert ['15.178211', '15.175285'] REJECTED: NO COMPLETE COVER
4 cover code: a strip of width 1e-6 is found
PASSED vert
~~~~

### 2026-12-24T08:08:39Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('test_field.py').read(); a="[[1,[[0,1,0,0],[1,0,1,0],[1,0,2,0]]]]"; assert s.count(a)==1
open('test_field.py','w').write(s.replace(a,"[[1,[[0,1,0,0],[1,1,1,0],[1,0,2,0]]]]      # c+_d c_d c_u on three sites: right charge, spin 1/2 and 3/2"))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym spin32 2>&1 | cut -c1-250; cp *.py ../PLAN.md ../src_backup/; cat >> ../log.md <<'E'
- Two failures of chk/test_field.py were faults of the tests: a spin swap on a file that is symmetric under it, and an altered operator with a wrong charge that was rejected before the spin test. Both replaced; all parts pass (12, ref, swap, swap2, both, vert, vec, lam, spin32, on t/asym), run one by one below two minutes.
E
[line removed: private text]
~~~~

### 2026-12-24T08:09:22Z output

~~~~
   operator that is not of pure spin: None REJECTED: not of pure spin
4 cover code: a strip of width 1e-6 is found
PASSED spin32
0
ls: cannot access 'HOME': No such file or directory
PLAN.md
balanced.md
chk
ed
log
log.md
s
s0
scan
scan1.ledger
section5_spin.md
src_backup
t
t0
val
~~~~

### 2026-12-24T08:09:29Z tool call: SubagentHandback

~~~~
**H6n: Part A needs only a small cover, about 2 core-hours. I have not started it and need your go-ahead.** Plan for the reviewer: `HOME`

**Part A, both spin numbers fixed, T >= 0.25**
- **Proved on paper, unreviewed:** all sectors with |N_up - N_down| <= 1, from the released certificates alone (`balanced.md`).
- **General sectors:** `section5_spin.md` has the changed proof, conditional on the new certificates.
- **Trials (floating point):** the released vectors barely lose in a field. The four corners tried at h = 2 give 1.250 to 1.255; 1.2732 is needed.
- **Cover:** 13 cells instead of a fine grid. The checker's exact cover code finds no gap.
- **Checker:** the changed one passes its altered-input tests. It accepted all five small-set pilots, four of them planned cells; the tightest gives 1.2687 and should improve with more refinement.

**Cost:** under an hour on 3 cores and 7.5 GB (`s/prod.sh`).

**Open steps**
- No large-set file has been through the new checker yet.
- The corners at mu >= 1.75 and h = 2 are untried.
- A reviewer should first attack the reduction to rotations about one axis (factor 5/3 on the rest).

**Part B, below 0.25 (numerical)**
- The small-set bound is about the same at T = 0.20 (1.296 at mu = 1), but 1.0186 is needed.
- Small-cluster estimates put the lowest reachable T near 0.22 with the present operator, 0.21 with 20 operators and 0.195 with all local ones.
- T = 0.20 therefore needs a much larger dressing and a relaxation within about 3 %. I have no cost basis.

**Please pull only `log/`, `scan/`, `t/` and `cover/`** from server3. A pull of H6n overwrote two newer source files; both are restored.

~~~~

### 2026-12-24T08:09:29Z output

~~~~
{"success":true,"message":"Report delivered to your caller."}
~~~~

### 2026-12-24T08:10:00Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
Very good plan, and sorry: the pull that overwrote your files was mine. sync.sh now keeps newer files; I will pull only log/, scan/, t/, cover/.
Go-ahead for Part A as planned, acceptance rule unchanged. Order: (1) first the strip you expect to be tightest among those untried (the corners in [1.75,4] at h = 2, with mu = 4 and mu_up = 6), written in the new format and through the exact checker, because no large-set file has been through it; (2) then the other strips and quadrants. server3 is full now: queue up to 3 claims, 7.5 GB; with one core it also ends this morning.
The Fable referee of your released H6 proof reads balanced.md and section5_spin.md at the same time, first the step to rotations about one axis with the factor 5/3. If they find a flaw there, stop the production.
[passage withheld for now: it is about other work that is not published yet]

Address this before completing your current task.
~~~~

### 2026-12-24T08:10:25Z tool call: Bash

~~~~
cd HOME cat HOME | grep -n "rsync" ; cat > prod.sh <<'E'
# prod.sh CELL...    production of the 13 cells of PLAN.md, in the given order; a finished cell is kept.  Every new file goes through the exact checker at once.
# Gate: s5 and s7 must pass before any other cell starts.  A cell that fails stops its queue and writes ../cover/FAILED.  ../cover/STOP stops everything before the next cell.
P=python; A=../../H6/release/cert/a; B=../../H6/release/cert/b; O=../cover; mkdir -p $O/a $O/b $O/chk
big(){ $P wcert.py conf_B.json $A k_0.25_0.319_$2.npz -160 $O/chk/$1 $1 "$3" "" 400 ../val/val_0.25_$4_-160.pkl; }
quad(){ $P quad.py h0.json -160 $O/chk/$1 $1 "$2" 2 300 300; }
for c in "$@"; do
  case $c in s*) d=a;; *) d=b;; esac
  [ -e $O/$d/f_$c.npz ] && continue
  case $c in s5|s7) ;; *) until { [ -e $O/a/f_s5.npz ] && [ -e $O/a/f_s7.npz ]; } || [ -e $O/STOP ] || [ -e $O/FAILED ]; do sleep 20; done;; esac
  if [ -e $O/STOP ] || [ -e $O/FAILED ]; then echo "stopped before $c"; exit 3; fi
  case $c in
  s1) big s1 -1_0.25 "1,-3;2.25,-1.75" -0.25;; s2) big s2 0.25_0.75 "2.25,-1.75;2.75,-1.25" 0.5;; s3) big s3 0.75_1.25 "2.75,-1.25;3.25,-0.75" 1;; s4) big s4 1.25_1.75 "3.25,-0.75;3.75,-0.25" 1.5;;
  s5) big s5 1.75_2.25 "3.75,-0.25;4.25,0.25" 2;; s6) big s6 2.25_3 "4.25,0.25;5,1" 2.6;; s7) big s7 3_4 "5,1;6,2" 3.5;;
  low) $P wcert.py h0.json $B k_0.25_0.319_-99_-1.npz -160 $O/chk/low low "1,-3" "0,2" 300;;
  q1) quad q1 1,-2;; q2) quad q2 2,-1;; q3) quad q3 3,0;; q4) quad q4 4,1;; q5) quad q5 5,2;;
  esac
  l=$($P ../chk/check_field.py $O/chk/$c 2>/dev/null | grep "^f_$c.npz"); echo "EXACT $l"; m=$(echo "$l" | sed -n 's/.*margin \([-0-9.]*\).*/\1/p')
  if [ -n "$m" ] && [ "$(echo "$m > 0" | bc)" = 1 ]; then cp $O/chk/$c/ops.json $O/$d/ && mv $O/chk/$c/f_$c.npz $O/$d/ && echo "PASSED $c margin $m"; else echo "FAILED $c"; echo "$c $l" >> $O/FAILED; exit 4; fi
done
E
bash -n prod.sh; HOME push H6n/s H6n/chk; ssh server3 'which bc; cd HOME md5sum pmodel.py big.py wcert.py quad.py prod.sh ../chk/check_field.py; ./launch.sh A 4 bash prod.sh s5 s3 s1; ./launch.sh B 4 bash prod.sh s7 s4 s2 s6; cd PRIVATE_REPO python3 compute/cores.py status | tail -1; ps aux | grep "cores.py run" | grep -v grep | grep -c wait'; md5sum pmodel.py big.py wcert.py quad.py prod.sh ../chk/check_field.py
~~~~

### 2026-12-24T08:10:31Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:10:41Z tool call: Bash

~~~~
[line removed: private text]
s=open('prod.sh').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
r("# Gate:","# Several copies may work on the same list: each cell is taken by one of them (lock ../cover/chk/CELL.lock; remove it by hand after a crash).\n# Gate:")
r("  [ -e $O/$d/f_$c.npz ] && continue\n","  [ -e $O/$d/f_$c.npz ] && continue\n  mkdir $O/chk/$c.lock 2>/dev/null || continue\n")
open('prod.sh','w').write(s)
E
sed -i 's/ exit 3; fi/ rmdir $O\/chk\/$c.lock; exit 3; fi/' prod.sh; bash -n prod.sh && grep -n "exit 3\|lock" prod.sh | cut -c1-160; HOME push H6n/s
[line removed: private text]
~~~~

### 2026-12-24T08:10:43Z tool call: Bash (Wait for the first two strips and their exact checks)

~~~~
timeout 21600 ssh -o ServerAliveInterval=60 server3 'cd HOME until { [ -e cover/a/f_s5.npz ] && [ -e cover/a/f_s7.npz ]; } || [ -e cover/FAILED ] || grep -q "^EXIT" log/A.log log/B.log 2>/dev/null; do sleep 20; done; date; cat cover/FAILED 2>/dev/null; grep -h "VERTEX\|EXACT\|PASSED\|FAILED\|rror\|EXIT" log/A.log log/B.log | cut -c1-260'
~~~~

### 2026-12-24T08:10:49Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T08:10:49Z output

~~~~
Command running in background with ID: b9ee89ww1. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T08:11:14Z agent

~~~~
Both strips are queued. While they wait for cores, I can start the reading for the Part B questions, beginning with the fast solver's log.
~~~~

### 2026-12-24T08:11:15Z tool call: Bash

~~~~
ls HOME HOME 2>/dev/null | head -30; f=$(ls HOME HOME 2>/dev/null | head -1); wc $f; cut -c1-900 $f | head -90
~~~~

### 2026-12-24T08:11:16Z tool call: Bash

~~~~
cd HOME sed -n 18,104p proof.md
~~~~

### 2026-12-24T08:11:16Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:11:16Z output

~~~~
## 1. The rotation

Let r = |x-y| >= 8a_0 with a large constant a_0 (for smaller r use ‖Δ_i‖ <= √2), R = r/4, distances by closest images. As r <= L/√2, the discs of radius R around x and y are disjoint. Let 0 < q <= 1, δ_g = q²/4,

    φ_i = q(ℓ(i-y) - ℓ(i-x)),   ℓ(z) = ln(R/max(a_0,|z|)) for |z| < R, 0 otherwise,
    w_i = Σ_{p=x,y} 1{a_0<|i-p|<R}/|i-p|²,   k_c(z) = 1{a_0<|z|<R}(z_1²-z_2²)/|z|⁴,   k_s(z) = 1{a_0<|z|<R} 2z_1z_2/|z|⁴.

The operator of the second rotation is

    B_1 = Σ_σ(c†_0σc_{e_1σ} + h.c.)(n_{e_1,-σ} - n_{0,-σ}),

and B_2 is its image under the exchange of the axes. Both are real, Hermitian, neutral and spin symmetric. For a real number a put

    X = Σ_i φ_i n_i,   Y = Σ_i Σ_μ d_{iμ} τ_iB_μ,   d_{iμ} = φ_{i+e_μ} - φ_i,   G = e^X e^{aY}.

φ is constant within distance a_0 of x and of y. So Y has no terms near the pair operators, e^{aY} commutes with them, and G Δ†_xΔ_y G⁻¹ = (R/a_0)^{-4q} Δ†_xΔ_y. Let Tr be the trace over a sector of given N_↑ and N_↓. By cyclicity Tr Δ†_xΔ_y e^{-βH} = (R/a_0)^{-4q} Tr Δ†_xΔ_y e^{-βGHG⁻¹}. For Hermitian M and skew-Hermitian J' the product formula and Hölder's inequality give ‖e^{M+J'}‖_1 <= lim_m ‖e^{M/m}‖_m^m = Tr e^M. So

    |Tr Δ†_xΔ_y e^{-βH}| <= 2 (R/a_0)^{-4q} Tr e^{-βS},      S = Hermitian part of GHG⁻¹.                    (1)

**Expansion of S.** GHG⁻¹ = Σ_{m,n} (a^n/(m!n!)) ad_X^m ad_Y^n H. H, X and Y are real symmetric matrices in the occupation basis, so a term with m+n odd is real antisymmetric and drops out of S:

    S = H + ½[X,[X,H]] + a[X,[Y,H]] + (a²/2)[Y,[Y,H]] + R_4,      R_4 = the terms with m+n = 4, 6, ...

*R_4 = O(1).* Three facts. (1) If O acts on s sites, [Y,O] is a sum of at most Cs terms, each with one factor d_{jμ}, norm at most C|d_{jμ}|‖O‖ and at most s+2 sites. So (a^n/n!) ad_Y^n applied to a term h_i of H at the site i is a sum of terms with total norm at most C^n times a product of n factors |d_j|, |j-i| <= Cn. (2) τ_jB_μ is a sum of two parts with [X,·] = ±d_{jμ}·, a hopping term has [X,·] = ±d_b·, the interaction commutes with X, and ad_X is a derivation. So every term of ad_Y^n h_i is a sum of parts that ad_X multiplies by numbers of absolute value at most (n+1) max|d|, the maximum taken over the bonds that occur in the term. The bound grows only linearly in n. (3) |d_j| <= Cq/max(a_0,|z_j|) with z_j the vector from the nearer centre, and d_j = 0 for |z_j| > R+1.

Let ϱ = |z_i|. For a_0 <= ϱ <= R+1 and n <= ϱ/(2C) all factors in the term (m,n) have |d_j| <= Cq/ϱ, so its norm is at most (Cq/ϱ)^n (C(n+1)q/ϱ)^m/m!, and the sum over m+n >= 4 is O(q⁴ϱ⁻⁴) if a_0 is so large that (Cq/a_0)e^{Cq/a_0} < 1/2. The terms with n > ϱ/(2C), es
[... 5544 characters omitted ...]
^{-βH+uA_p} <= C E_g Σ_n <n|e^{-βH}|n> L⁻²Σ_p exp( (uN(O)/ϑ)|Σ_ik(i-p)f_i(n)| ).

For ℓ large uN(O)/ϑ < 1/π, and Lemma A (Appendix A.2) bounds the average over p by a constant. (For L < ℓ² everything is bounded.)

*(ii) Two centres and two kernels.* A has four parts. Use convexity with the weights N(O_c)/(2(N(O_c)+N(O_s))) for k_c and N(O_s)/(2(N(O_c)+N(O_s))) for k_s, for each centre. Each part then appears alone, with u = βδ_g divided by its weight, so uN = 2βδ_g(N(O_c)+N(O_s)) in all four cases. ∎

**The condition.** For T* <= T <= 0.319 and q = λ/8 it reads N(O_c)+N(O_s) < 128T/(πλ²). It is strongest at the lowest temperature, and the program tests it at T* with the λ that it prints.

**The norm bound.** K_1-K_2: the one-body matrix h' on a rectangle has tr h' = 0 and tr h'² <= 4|Λ'|, so the norm is at most tr|h'| <= 2|Λ'|. For the terms with a, `angular.py` splits [B̂_μ,J_ν] and [B̂_μ,[H,B_ν]] into commutators of single terms (one bond or site of H, one bond of J, one translate of B). Each is an integer Hermitian matrix M on at most six sites, and ‖M‖ <= (largest row sum of |M^k|)^{1/k}, computed in integers. The program also tests that the pieces add up to the commutators. The sum is

    N(O_c)+N(O_s) <= 2 + 80.01|a| + 815.8a² <= 7.86   for |a| <= 200/4096.

For T >= 0.319 and a = 0 it is 2, see Section 1.
~~~~

### 2026-12-24T08:11:20Z tool call: Bash

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T08:11:20Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:11:24Z tool call: Bash

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T08:11:25Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:11:27Z agent

~~~~
There is no `log.md` on either machine, so I'll report that and take the timings from the solver's own run logs and problem sizes.
~~~~

### 2026-12-24T08:11:28Z tool call: Bash

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T08:11:29Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:11:46Z agent

~~~~
Timings exist in the run logs, which is enough for an estimate. Before the counting for Part B, I'll check whether the first strips have got cores.
~~~~

### 2026-12-24T08:11:47Z tool call: Bash

~~~~
ssh server3 'date; cd PRIVATE_REPO python3 compute/cores.py status | grep -c "H6n"; cat HOME 2>/dev/null | grep "ready\|VERTEX\|model\|rror" | cut -c1-200'; cd HOME wc -l resp.py respmap.py drude.py; cut -c1-220 resp.py | head -70
~~~~

### 2026-12-24T08:11:51Z output

~~~~
Thu Dec 24 08:14:23 AM UTC 2026
1
model t 26 relations 512 nnz squares 14.5M
  64 resp.py
  24 respmap.py
  41 drude.py
 129 total
"""Best twist cost K - L.M^-1.L on the 8-site torus with one boundary phase, for sets of local spin-singlet operators B_a (uniform sums, odd along e_1, Hermitian).
usage: resp.py T1,T2 th1,th2  -> pickle with F, K, L_a, M_ab per sector.  Random vectors."""
import sys; sys.argv[1:],av=['0.25','0,0'],sys.argv[1:]
import io,contextlib
src=open('ed8t.py').read().split('res={}; t0')[0]; exec(src)
TS=[float(v) for v in av[0].split(',')]; TW=[float(v)*np.pi for v in av[1].split(',')]; NR=int(av[2]) if len(av)>2 else 6
o=(0,0)
def orb(term):                                                    # term: tuple of (x,y) pairs, product of E_xy; odd under reflection along e1, even along e2, plus Hermitian conjugate
  out={}
  for rx in (1,-1):
    for ry in (1,-1):
      t=tuple(((rx*p[0],ry*p[1]),(rx*q[0],ry*q[1])) for p,q in term); 
      for hc in (0,1):
        u=tuple((q,p) for p,q in t[::-1]) if hc else t; out[u]=out.get(u,0)+rx
  return {k:v for k,v in out.items() if v}
def canon(u):                                                     # up to translations and order (for the test of linear dependence only)
  a=min(p[0] for e in u for p in e); b=min(p[1] for e in u for p in e); return tuple(sorted(((p[0]-a,p[1]-b),(q[0]-a,q[1]-b)) for p,q in u))
def family(sites,k):
  E=[(x,y) for x in sites for y in sites]; seen=set(); out=[]
  for t in itertools.combinations_with_replacement(E,k):
    ob=orb(t); c={}
    for u,v in ob.items(): z=canon(u); c[z]=c.get(z,0)+v
    c={a:b for a,b in c.items() if b}
    if not c: continue
    kk=frozenset(c.items()); 
    if kk in seen or frozenset((a,-b) for a,b in c.items()) in seen: continue
    seen.add(kk); out.append(ob)
  return out
sq=[(0,0),(1,0),(0,1),(1,1)]; ln=[(0,0),(1,0),(2,0)]; bd=[(0,0),(1,0)]
one=[orb((((0,0),(0,0)),((0,0),(1,0))))]; two=family(sq,2)+family(ln,2); tb=family(bd,3)
FAM=[('one',one),('two',two),('tb',tb)]; OPS=[p for _,f in FAM for p in f]; print('operators',[len(f) for _,f in FAM],flush=True)
def E_(nu,nd):
  su,hu,mu_=O[nu]; sd,hd,md=O[nd]; Iu=sp.identity(len(su)); Id=sp.identity(len(sd)); c={}
  def f(x,y):                                                     # E_xy with the phase of the straight path; exact because every path in a small cluster is a sum of steps
    k=(x,y)
    if k not in c:
      d=(x[0]-y[0],x[1]-y[1]); p=np.exp(1j*(TW[0]*d[0]+TW[1]*d[1])); i,j=idx[red(*x)],idx[red(*y)]
      a,b=(mu_[i],md[i]) if i==j else (hu(i,j),hd(i,j)); c[k]=(p*(sp.kron(a,Id)+sp.kron(Iu,b))).tocsr()
    return c[k]
  return f
def sector(nu,nd):
 
[... 64 characters omitted ...]
+v[0],x[1]+v[1]); sh=lambda t,v:tuple((mv(p,v),mv(q,v)) for p,q in t)
  F1=sum(f(mv((0,0),s),mv((1,0),s)) for s in sites); F2=sum(f(mv((0,0),s),mv((0,1),s)) for s in sites); K1=F1+F1.conj().T; K2=F2+F2.conj().T; J1=(F1-F1.conj().T).tocsr()
  nuu=O[nu][2]; ndd=O[nd][2]; H=(U*sum(sp.kron(nuu[i],ndd[i]) for i in range(S))-K1-K2).tocsr(); e0=-20.
  X=np.eye(n) if n<=NR*3 else rng.choice([-1.,1.],(n,NR)); X=X.astype(complex); out={}
  def appl(ob,Y):
    r=0
    for t,v in ob.items():
      for s in sites:
        Z=Y
        for p,q in sh(t,s)[::-1]: Z=f(p,q)@Z
        r=r+v*Z
    return r
  Y=X; b0=0.
  for T in sorted(TS,reverse=True):
    Y=expm_multiply(-(1/T-b0)/2*(H-e0*sp.identity(n)),Y); b0=1/T; z=(abs(Y)**2).sum(); ip=lambda a,b:(a.conj()*b).sum().real/z/S; HY=H@Y; JY=J1@Y
    BY=[appl(b,Y) for b in OPS]; BHY=[appl(b,HY) for b in OPS]; HB=[H@b for b in BY]; m=len(OPS); L=np.array([2*ip(b,JY) for b in BY]); M=np.array([[2*ip(BY[i],HB[j])-ip(BY[i],BHY[j])-ip(BHY[j],BY[i]) for j in range(m)] 
    out[T]=(e0-T*np.log(z/X.shape[1]) if n>NR*3 else e0-T*np.log(z),ip(Y,(K1+K2)@Y)/1.,ip(Y,K1@Y),L,M)
  return out
res={}; t0=time.time()
for nu in range(S+1):
  for nd in range(nu+1):
    if 0<nu+nd<=S: res[nu,nd]=sector(nu,nd)
pickle.dump(res,open('resp_%s_%s.pkl'%(av[0],av[1]),'wb')); print(av,'t %.0f'%(time.time()-t0))
~~~~

### 2026-12-24T08:11:56Z agent

~~~~
One job has a core and is running. In the meantime, here's a small count for question (a): the number of dressing operators on 2x3 and 3x3, and how many moments their double commutators need.
~~~~

### 2026-12-24T08:12:07Z tool call: Bash

~~~~
mkdir -p HOME cd HOME cat > cnt.py <<'E'
"""number of two-body dressing operators on a region (odd along e_1, even along e_2, Hermitian, spin singlet) and of the monomials in [B^,J] and [B^,[H,B]]; sampled, with the exact algebra of the checker"""
import sys,io,itertools,random,time,numpy as np
sys.path.insert(0,'../chk'); reg=sys.argv[1]; lim=float(sys.argv[2]); sys.argv=['x']; import check_field as ck
nx,ny=map(int,reg.split('x')); random.seed(1); t0=time.time()
sites=[(x,y) for x in range(nx) for y in range(ny)]
def orb(term):
  out={}
  for rx in (1,-1):
    for ry in (1,-1):
      t=tuple(((rx*p[0],ry*p[1]),(rx*q[0],ry*q[1])) for p,q in term)
      for hc in (0,1): u=tuple((q,p) for p,q in t[::-1]) if hc else t; out[u]=out.get(u,0)+rx
  return {k:v for k,v in out.items() if v}
def topoly(ob):
  o={}
  for t,v in ob.items():
    for sp in itertools.product((0,1),repeat=len(t)):
      cur={((),()):1}
      for (p,q),s in zip(t,sp):
        nw={}
        for (P,Q),c in cur.items(): ck.mul(P,Q,(ck.orb(s,*p),),(ck.orb(s,*q),),c,nw)
        cur=nw
      for k,c in cur.items(): o[k]=o.get(k,0)+v*c
  return {k:c for k,c in o.items() if c}
def key(p):
  d=ck.collect(p); return d
E=[(x,y) for x in sites for y in sites]; cand=[]; seen=set(); rows=[]
for t in itertools.combinations_with_replacement(E,2):
  ob=orb(t)
  if not ob: continue
  p=topoly(ob); c={}
  for (P,Q),v in p.items():                                       # translation class only
    l=P+Q; a=min(o>>8 for o in l)-64; b=min((o>>1)&127 for o in l)-64; d=(a<<8)+(b<<1); k=(tuple(o-d for o in P),tuple(o-d for o in Q)); c[k]=c.get(k,0)+v
  c={k:v for k,v in c.items() if v}
  if not c: continue
  s=min(c); f=frozenset((k,v*(1 if c[s]>0 else -1)) for k,v in c.items())
  if f in seen: continue
  seen.add(f); cand.append(p); rows.append(c)
ks={k:i for i,k in enumerate({k for r in rows for k in r})}
import scipy.sparse as sp_
M=sp_.csr_matrix(([v for r in rows for v in r.values()],([i for i,r in enumerate(rows) for _ in r],[ks[k] for r in rows for k in r])),shape=(len(rows),len(ks))); G=(M@M.T).toarray().astype(float); w=np.linalg.eigvalsh(G); print(reg,'candidates',len(cand),'independent',int((w>1e-9*w[-1]).sum()),'t %.0f'%(time.time()-t0),flush=True)
# monomials of the double commutators: random pairs, growth of the union
U=set(); n=0; hb={}; sz=[]
while time.time()-t0<lim:
  i,j=random.randrange(len(cand)),random.randrange(len(cand))
  if j not in hb: hb[j]=ck.comH(cand[j],8)
  d=ck.collect(ck.commute(cand[i],hb[j])); U|=set(d); n+=1; sz.append(max((len(ck.mons[k][0]) for k in d),default=0))
  if n in (5,10,20,40,80,160,320,640,1280,2560): print('pairs',n,'monomials',len(U),'per pair %.0f'%(len(U)/n),'largest number of creators',max(sz),'t %.0f'%(time.time()-t0),flush=True)
print('pairs',n,'monomials',len(U),'per pair %.0f'%(len(U)/n))
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; for r in 2x2 2x3 3x2; do nice -n 10 timeout 110 $P cnt.py $r 30 2>&1 | tail -9; done
~~~~

### 2026-12-24T08:12:08Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 118 python cnt.py 3x3 100 2>&1 | tail -9; ssh server3 'grep -h "VERTEX\|EXACT\|PASSED\|FAILED" HOME | cut -c1-200'
~~~~

### 2026-12-24T08:14:09Z output

~~~~
2x2 candidates 11 independent 11 t 0
pairs 5 monomials 8751 per pair 1750 largest number of creators 4 t 34
pairs 5 monomials 8751 per pair 1750
2x3 candidates 51 independent 51 t 1
pairs 3 monomials 12110 per pair 4037
Command did not complete within its 120s timeout and was moved to the background (ID: bdrla9qqm). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
~~~~

### 2026-12-24T08:15:57Z output

~~~~
3x3 candidates 237 independent 237 t 1
pairs 5 monomials 29114 per pair 5823 largest number of creators 4 t 106
pairs 5 monomials 29114 per pair 5823
VERTEX s5 T 0.25 (3.75,-0.25) primal/dual 1.29761/1.23731 bound 1.23731 + 5/3*0.00365 margin 0.02985 t 223
~~~~

### 2026-12-24T08:16:23Z tool call: Bash

~~~~
timeout 595 ssh server3 'cd HOME until [ -e cover/a/f_s5.npz ] || [ -e cover/FAILED ] || grep -q "^EXIT" log/A.log log/B.log 2>/dev/null; do sleep 10; done'; ssh server3 'cd HOME grep -h "VERTEX\|wrote\|EXACT\|PASSED\|FAILED\|rror\|EXIT" log/A.log log/B.log | cut -c1-330'
~~~~

### 2026-12-24T08:19:24Z output

~~~~
Command was moved to the background (ID: bx0ta8zla) after running for 180s. Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
~~~~

### 2026-12-24T08:19:32Z tool call: Bash

~~~~
cd HOME cat respmap.py | cut -c1-200; ls *.pkl | head -40; ls ../s/../ed | wc -l; python3 - <<'E'
s=open('resp.py').read()
a="FAM=[('one',one),('two',two),('tb',tb)]"; assert s.count(a)==1
s=s.replace(a,"r23=[(x,y) for x in range(3) for y in range(2)]; r32=[(y,x) for x,y in r23]\ndef new(f,old):\n  K=lambda ob:(lambda c:frozenset(c.items()))((lambda c:{a:b for a,b in c.items() if b})(__import__('functools').reduce(lambda c,kv:(c.__setitem__(canon(kv[0]),c.get(canon(kv[0]),0)+kv[1]) or c),ob.items(),{})))\n  neg=lambda k:frozenset((a,-b) for a,b in k); S0=set()\n  for ob in old: k=K(ob); S0|={k,neg(k)}\n  out=[]\n  for ob in f:\n    k=K(ob)\n    if k not in S0: S0|={k,neg(k)}; out.append(ob)\n  return out\nx23=new(family(r23,2),two); x32=new(family(r32,2),two+x23)\nFAM=[('one',one),('two',two),('x23',x23),('x32',x32)]")
s=s.replace("'resp_%s_%s.pkl'","'r23_%s_%s.pkl'")
s=s.replace("for nu in range(S+1):\n  for nd in range(nu+1):\n    if 0<nu+nd<=S:","ONLY=[tuple(map(int,q)) for q in av[3].split(',')] if len(av)>3 else None\nfor nu in range(S+1):\n  for nd in range(nu+1):\n    if 0<nu+nd<=S and (ONLY is None or (nu,nd) in ONLY):")
open('resp23.py','w').write(s)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 110 python resp23.py 0.2 0.3,0.7 2 11,20,21 2>&1 | tail -5
~~~~

### 2026-12-24T08:19:37Z output

~~~~
import pickle,glob,numpy as np,sys
def load(T):
  D=[]
  for f in glob.glob('resp_*_*,*.pkl'):
    r=pickle.load(open(f,'rb')); a,b=f[:-4].split('_')[-1].split(','); D.append((1.,{k:v[T] for k,v in r.items()}))
  return D
SETS={'one':[0],'two':list(range(1,17)),'two+3body':list(range(0,21))}
def ev(D,T,mu,h=0.):
  acc=0;w=0
  for g,r in D:
    ks=[(k,s) for k in r for s in ((1,-1) if k[0]!=k[1] else (1,))]; F=np.array([r[k][0]-mu*(k[0]+k[1])-h*s*(k[0]-k[1]) for k,s in ks]+[0.]); 
    # sectors above half filling through particle-hole: F(8-u,8-d)=F(u,d)+8(8-u-d), same K, L -> L , M -> M for the set only if it is closed under it (used for one, two)
    ph=[(k,s) for k,s in ks if sum(k)<8]; F2=np.array([r[k][0]+8*(8-sum(k))-mu*(16-sum(k))-h*s*(k[0]-k[1]) for k,s in ph]+[8*8-16*mu])
    al=np.concatenate([F,F2]); p=np.exp(-(al-al.min())/T); p/=p.sum(); vs=[r[k] for k,s in ks]+[None]+[r[k] for k,s in ph]+[None]; ns=[sum(k) for k,s in ks]+[0]+[16-sum(k) for k,s in ph]+[16]
    m=len(vs[0][3]); q=[0.,np.zeros(m),np.zeros((m,m)),0.]
    for x,v,n in zip(p,vs,ns):
      q[3]+=x*n/8
      if v: q[0]+=x*v[1]; q[1]+=x*v[3]; q[2]+=x*v[4]
    acc=[a+g*b for a,b in zip(acc,q)] if w else [g*b for b in q]; w+=g
  return [a/w for a in acc]
for T in (.25,.2):
  D=load(T); print('T',T,'twists',len(D),'need',16*T/np.pi)
  for mu in (-3,-2,-1.5,-1,-.5,0,.5,1,1.5,2,3,4):
    K,L,M,n=ev(D,T,mu); s=' '.join('%s %.3f'%(k,K-2*L[i]@np.linalg.pinv(M[np.ix_(i,i)],rcond=1e-3,hermitian=True)@L[i]) for k,i in SETS.items()); print('mu %5.1f n %.3f K %.3f best: %s | gain %s'%(mu,
drude_0.25,0.2_.125,.375.pkl
drude_0.25,0.2_.375,.125.pkl
drude_0.25,0.2_.375,.625.pkl
drude_0.25,0.2_.625,.375.pkl
drude_0.25,0.2_.875,.375.pkl
ed8_0.25.pkl
resp_0.25,0.2_.125,.375.pkl
resp_0.25,0.2_.375,.125.pkl
resp_0.25,0.2_.375,.625.pkl
resp_0.25,0.2_.625,.375.pkl
resp_0.25,0.2_.875,.375.pkl
tw_0.25_.125,.125.pkl
tw_0.25_.375,.125.pkl
tw_0.25_.375,.375.pkl
tw_0.25_.625,.125.pkl
tw_0.25_.625,.375.pkl
tw_0.25_.625,.625.pkl
tw_0.25_.875,.125.pkl
tw_0.25_.875,.375.pkl
tw_0.25_.875,.625.pkl
tw_0.25_.875,.875.pkl
28
operators [1, 16, 37, 40]
['0.2', '0.3,0.7', '2', '11,20,21'] t 4
~~~~

### 2026-12-24T08:19:42Z agent

~~~~
It's fast enough for sector-by-sector comparisons at the densities that matter (4 and 5 electrons, n about 0.5 to 0.63).
~~~~

### 2026-12-24T08:19:46Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; sed -n '/res\[/p;/out\[T\]/p' drude.py | cut -c1-300; time nice -n 10 timeout 118 $P resp23.py 0.25,0.2 .375,.125 3 22,31 2>&1 | tail -2; $P - <<'E'
import pickle,numpy as np
r=pickle.load(open('r23_0.25,0.2_.375,.125.pkl','rb')); o=pickle.load(open('resp_0.25,0.2_.375,.125.pkl','rb')); d=pickle.load(open('drude_0.25,0.2_.375,.125.pkl','rb'))
print({k:type(v) for k,v in list(d.items())[:2]}, list(d.values())[0] if len(str(list(d.values())[0]))<300 else '')
S={'one':[0],'two':list(range(1,17)),'2x3+3x2':list(range(0,94))}
for k in r:
  for T in (.25,.2):
    F_,K,_,L,M=r[k][T]; print(k,T,'K %.3f'%K,{n:round(K-2*L[i]@np.linalg.pinv(M[np.ix_(i,i)],rcond=1e-4,hermitian=True)@L[i],3) for n,i in S.items()},'old K %.3f'%o[k][T][1],'floor',d[k][T] if k in d else '')
E
~~~~

### 2026-12-24T08:19:52Z output

~~~~
    out[T]=(e0-T*np.log(z),kt/S,k1/S,np.array([x/S]),np.array([[1.]]))
    if 0<nu+nd<=S: res[nu,nd]=sector(nu,nd)
operators [1, 16, 37, 40]
['0.25,0.2', '.375,.125', '3', '22,31'] t 5

real	0m5.669s
user	0m5.377s
sys	0m0.167s
{(1, 0): <class 'dict'>, (1, 1): <class 'dict'>} {0.25: (np.float64(-2.7869602235345883), np.float64(0.32622205931852666), np.float64(0.16311102965926333), array([0.]), array([[1.]])), 0.2: (np.float64(-2.751850205443203), np.float64(0.3265500263329265), np.float64(0.16327501316646326), array([0.]), array([[1.]]))}
(2, 2) 0.25 K 1.142 {'one': np.float64(1.08), 'two': np.float64(0.959), '2x3+3x2': np.float64(0.913)} old K 1.163 floor (np.float64(-8.670793478973748), np.float64(1.1549665811738359), np.float64(0.5774832905869178), array([0.12826583]), array([[1.]]))
(2, 2) 0.2 K 1.156 {'one': np.float64(1.09), 'two': np.float64(0.951), '2x3+3x2': np.float64(0.909)} old K 1.167 floor (np.float64(-8.653799125216757), np.float64(1.1629227038293393), np.float64(0.5814613519146694), array([0.12979761]), array([[1.]]))
(3, 1) 0.25 K 1.031 {'one': np.float64(1.0), 'two': np.float64(0.96), '2x3+3x2': np.float64(0.863)} old K 1.027 floor (np.float64(-8.097093068309851), np.float64(1.02925402887105), np.float64(0.5146270144355252), array([0.09686735]), array([[1.]]))
(3, 1) 0.2 K 1.037 {'one': np.float64(1.008), 'two': np.float64(0.972), '2x3+3x2': np.float64(0.862)} old K 1.033 floor (np.float64(-8.049974294334875), np.float64(1.035604817396721), np.float64(0.5178024086983607), array([0.09611503]), array([[1.]]))
~~~~

### 2026-12-24T08:20:01Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; ssh server3 'grep -h "VERTEX\|EXACT\|PASSED\|FAILED\|rror" HOME | cut -c1-330'; mkdir -p r23; sed -i "s#'r23_%s_%s.pkl'#'r23/%s_%s_'+(av[3].replace(',','_') if len(av)>3 else 'all')+'.pkl'#" resp23.py; for ph in .375,.125; do time nice -n 10 timeout 100 $P resp23.py 0.2 $ph 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1; done
~~~~

### 2026-12-24T08:20:14Z output

~~~~
VERTEX s5 T 0.25 (3.75,-0.25) primal/dual 1.29761/1.23731 bound 1.23731 + 5/3*0.00365 margin 0.02985 t 223
VERTEX s5 T 0.25 (4.25,0.25) primal/dual 1.27972/1.21837 bound 1.21837 + 5/3*0.00380 margin 0.04852 t 359
VERTEX s5 T 0.319 (3.75,-0.25) primal/dual 1.29086/1.22975 bound 1.22975 + 5/3*0.00380 margin 0.38857 t 496
VERTEX s7 T 0.25 (5,1) primal/dual 1.18028/1.17872 bound 1.17872 + 5/3*0.00305 margin 0.08944 t 228
VERTEX s7 T 0.25 (6,2) primal/dual 1.20895/1.20578 bound 1.20578 + 5/3*0.00348 margin 0.06166 t 374
TypeError: not all arguments converted during string formatting

real	0m12.715s
user	0m12.348s
sys	0m0.229s
~~~~

### 2026-12-24T08:20:17Z agent

~~~~
The corner I could predict least (mu = 4, mu_up = 6) holds with margin 0.062. A small formatting error is stopping my test output, so I'm fixing that and running the phases.
~~~~

### 2026-12-24T08:20:20Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; grep -n "pickle.dump" resp23.py; python3 - <<'E'
import re
s=open('resp23.py').read(); i=s.index("pickle.dump(res,open("); j=s.index(",'wb'))",i); s=s[:i]+"pickle.dump(res,open('r23/%s_%s_%s.pkl'%(av[0],av[1],av[3].replace(',','_') if len(av)>3 else 'all')"+s[j:]; open('resp23.py','w').write(s)
E
for ph in .375,.125 .125,.375 .375,.625; do nice -n 10 timeout 30 $P resp23.py 0.2 $ph 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1; done; time nice -n 10 timeout 60 $P resp23.py 0.2 .375,.125 2 33,42 2>&1 | tail -1
~~~~

### 2026-12-24T08:20:21Z tool call: Bash

~~~~
timeout 175 ssh server3 'cd HOME until [ -e cover/a/f_s5.npz ] || [ -e cover/FAILED ] || grep -q "^EXIT" log/A.log log/B.log 2>/dev/null; do sleep 5; done'; ssh server3 'cd HOME date; grep -h "wrote\|EXACT\|PASSED\|FAILED\|rror\|EXIT" log/A.log log/B.log | cut -c1-430'
~~~~

### 2026-12-24T08:21:03Z output

~~~~
76:pickle.dump(res,open('r23/%s_%s_'+(av[3].replace(',','_') if len(av)>3 else 'all')+'.pkl'%(av[0],av[1]),'wb')); print(av,'t %.0f'%(time.time()-t0))
['0.2', '.375,.125', '2', '10,11,20,21,30,22,31,32,41,40'] t 12
['0.2', '.125,.375', '2', '10,11,20,21,30,22,31,32,41,40'] t 10
['0.2', '.375,.625', '2', '10,11,20,21,30,22,31,32,41,40'] t 11
['0.2', '.375,.125', '2', '33,42'] t 6

real	0m6.504s
user	0m6.268s
sys	0m0.210s
~~~~

### 2026-12-24T08:22:04Z output

~~~~
Command was moved to the background (ID: b0uxjwska) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
~~~~

### 2026-12-24T08:22:04Z message from the lead agent

~~~~
The referee finds both proofs correct (H6n/review/REVIEW.md): the factor 5/3, the passage to fixed N_up and N_down, symmetry and the 13 cells (checked with their own inequalities on 28,343 rational points), and balanced.md as a complete proof that also covers odd N. Go on with the production. Fixes: (1) section5_spin.md: "every term of J contains both spins" is wrong for J; it holds for B, hence for [B^,J] and [B^,[H,B]]. (2) Add the sentence on why P respects the identifications. (3) check_field.py: add an exact test that the three operators of Q are singlets. (4) balanced.md: say that the trace comparison needs Tr M_S >= 0. The factor 5/3 was far from attained in the referee's samples, so slack is there if a cell fails narrowly.
When the production has passed: build the package as an extension of the public folder H06-pair-decay-temperature (one combined theorem: exponent above 1/4 for T >= 0.25 in the grand canonical state, at fixed N and in every sector (N_up, N_down)), rerun everything from the clean folder, and draft a short comment for our issue #6249 that names the stronger statement. The numerical referee of H6 then recomputes the new cells independently.
~~~~

### 2026-12-24T08:22:07Z agent

~~~~
The referee confirms both proofs, so production goes on. I'll read the review itself before making the four fixes.
~~~~

### 2026-12-24T08:22:08Z tool call: Bash

~~~~
cat HOME ls -la HOME
~~~~

### 2026-12-24T08:22:09Z tool call: Bash

~~~~
ssh server3 'cd HOME date; grep -h "wrote\|EXACT\|PASSED\|FAILED\|rror\|EXIT" log/A.log log/B.log | cut -c1-430'; cd HOME && git -C . log --oneline -3 2>/dev/null; ls HOME sed -n 1,200p H06-pair-decay-temperature/README.md
~~~~

### 2026-12-24T08:22:09Z output

~~~~
# Referee report: `section5_spin.md`, `balanced.md`, cover plan (H6n)

Referee: the agent that refereed the released H6 proof; did not write these texts. Read: `section5_spin.md` (02:46), `balanced.md` (00:02), `PLAN.md` (02:59), `chk/check_field.py` (00:05; its diff against the released `check_dressed.py`, every changed line), `chk/geom.py`, `chk/polar.py`. Copies in `review/src/`. Not read: `chk/test_field.py`, `chk/mk.py`, the search programs, any certificate. Nothing outside `review/` was written.

## Verdict

| Item | Verdict |
|---|---|
| 1 dropping spin ≥ 2, factor 5/3 | **correct**; holds in any field; applies to every term the checker admits |
| 2 passage to fixed (N_↑,N_↓) | **correct**; no gap found |
| 3 symmetry reduction, unbounded cells, 13 cells | **correct**; the 13 cells cover the plane |
| 4 `balanced.md` | **complete proof**; covers odd N |

No flaw in item 1, so nothing to stop in the production run. Nothing must be fixed. Five things should be fixed in the texts (end of this report).

## 1. The map P and the factor 5/3

Re-derived.
- For an operator O that commutes with S_z, the part of total spin l is a component T_{l,0}. A rotation U turns it into Σ_m D^l_{m0}(U)T_{l,m}; the average about z keeps m = 0, and D^l_{00} = P_l(cos β). Under the Haar measure cos β is uniform on [−1,1]. So the factor is ½∫(1+3c)P_l(c)dc = 1, 1, 0 for l = 0, 1, ≥ 2, since 1+3c = P_0 + 3P_1. ½∫|1+3c|dc = ½(8/3 + 2/3) = 5/3, so ‖P(O)‖ ≤ (5/3)‖O‖. Correct.
- Why P may be applied to an identity that the program verifies only modulo translations, D4, transposition and neutrality. Let 𝒩 be the span of the differences O − τO, O − gO, O − O^T. The program shows Z := −Q − squares − expressions − Σλ[H,A] − r − s ∈ 𝒩, with s in the span of ad(S⁺)²A, S_z(A) = −2. P commutes with τ and g. P(O^T) = P(O)^T, because α_U(O^T) = (α_Ū(O))^T and the weight depends only on the angle of the z axis, which is the same for U and Ū. So P(𝒩) ⊂ 𝒩, and ω(P(Z)) = 0 for every state that is invariant under translations, D4 and conjugation. No spin symmetry of the state is used. (The text does not say this; see S2.)
- P(Q) = Q: Q is a singlet (exact test with the program's own routines, `t_q.py`). P(s) = 0: ad(S⁺)² maps T_{l,−2} to T_{l,0} with l ≥ 2. P([H,A]) = [H,P(A)] and P(A) commutes with N_↑, N_↓, so its mean vanishes by stationarity. |ω(P(m))| ≤ 5/3 for a monomial.
- Squares and expressions are unchanged by P because they have no part of spin ≥ 2. The program enforces this: every block has one value of (ΔN_↑,ΔN_↓), |2S_z| ≤ 2, and every operator must be an extreme weight vector ([S⁻,p] = 0 or [S⁺,p] = 0, exact), hence of pure spin |S_z| ∈ {0, ½,
[... 6897 characters omitted ...]
 for both spins.
- S3. `check_field.py`: add the exact test that K_1, [B̂,J], [B̂,[H,B]] are singlets ([S^±,p] = 0), next to the test for θ. It is true (`t_q.py`), but P(Q) = Q rests on it.
- S4. `balanced.md`: say that (B1) uses Tr M_S ≥ 0, and state the consequence for the block as above.
- S5. The pilot bound of the quadrant (2,−1) is 1.26874 against 1.27324. The factor 5/3 is far from attained in my samples (1.000 on monomials); if a cell fails by a little, a sharper bound of ‖P(m)‖ for monomials is the place to look. Not needed if the cells close.

## Files

`t_spin.py`, `t_q.py`, `t_cover.py`, `t_balanced.py` with their logs. Each ran on one thread, 4 to 13 seconds; no core of the ledger was free, and I ran them directly at low priority.
total 56
drwxrwxr-x  3 USER USER  4096 Dec 24 03:21 .
drwxrwxr-x 14 USER USER  4096 Dec 24 03:12 ..
-rw-rw-r--  1 USER USER 10849 Dec 24 03:21 REVIEW.md
drwxrwxr-x  2 USER USER  4096 Dec 24 03:11 src
-rw-rw-r--  1 USER USER  1529 Dec 24 03:18 t_balanced.log
-rw-rw-r--  1 USER USER  3787 Dec 24 03:18 t_balanced.py
-rw-rw-r--  1 USER USER  1169 Dec 24 03:18 t_cover.log
-rw-rw-r--  1 USER USER  3670 Dec 24 03:17 t_cover.py
-rw-rw-r--  1 USER USER   559 Dec 24 03:20 t_q.py
-rw-rw-r--  1 USER USER   637 Dec 24 03:17 t_spin.log
-rw-rw-r--  1 USER USER  5599 Dec 24 03:17 t_spin.py
~~~~

### 2026-12-24T08:22:10Z output

~~~~
Thu Dec 24 08:24:45 AM UTC 2026
wrote f_s5.npz 3.8 MB
85afeec Add H6: pair correlations decay at least as fast as r^(-1/4) for T >= 0.25
e58b8c4 Add H3: certified ceiling on uniform d-wave pair order
73c10bf Add H16: charge gap at half filling for U >= 15
H03-pair-order-ceiling
H06-pair-decay-temperature
H12-certified-4x4-energy
H13-energy-bounds
H16-charge-gap
README.md
# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, grand canonical and at fixed particle number

Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in two ensembles:

- grand canonical, for every chemical potential;
- fixed particle number N, for every N (the sum over all S_z).

The constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

The proof (`proof.md`) has five parts.

1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with finitely many nodes, proved in the text, for operators that add or remove one particle. It brings the temperature into the bound.
4. **Certificates for wide cells.** The inequalities are affine in (T,μ), so one set of vectors serves a whole rectangle, with one exact identity at each corner.
5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.

## Comparison with the earlier results

| | #5393 | #5449 | here |
|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | **0.25** |
| Fixed (N_↑,N_↓), unequal numbers included | yes |
[... 6831 characters omitted ...]
arxiv.org/abs/1612.02478 (Section 6, product formula and Hölder's inequality)
- H. Fawzi, O. Fawzi and S. O. Scalet, Certified algorithms for equilibrium states of local quantum Hamiltonians, Nat. Commun. (2024): https://doi.org/10.1038/s41467-024-51592-3 (energy-entropy balance inequalities; the matrix form is Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
- H. Araki and G. L. Sewell, KMS conditions and local thermodynamical stability of quantum lattice systems, Commun. Math. Phys. 52, 103 (1977): https://doi.org/10.1007/BF01625778 (abstract only; cited for the inequality by Fawzi, Fawzi and Scalet)
- T. Hazra, N. Verma and M. Randeria, Bounds on the superconducting transition temperature: Applications to twisted bilayer graphene and cold atoms, Phys. Rev. X 9, 031049 (2019): https://arxiv.org/abs/1811.12428 (the kinetic energy bounds the stiffness; equations (2) and (3))
- T. Koma and H. Tasaki, Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models, Phys. Rev. Lett. 68, 3248 (1992): https://arxiv.org/abs/cond-mat/9709068
- M. Qin, H. Shi and S. Zhang, Benchmark study of the two-dimensional Hubbard model with auxiliary-field quantum Monte Carlo method, Phys. Rev. B 94, 085103 (2016): https://doi.org/10.1103/PhysRevB.94.085103 (Table III, used only in `log.md`)
~~~~

### 2026-12-24T08:22:23Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
def sub(f,l):
  s=open(f).read()
  for a,b in l: assert s.count(a)==1,(f,a); s=s.replace(a,b)
  open(f,'w').write(s)
sub('section5_spin.md',[
("Every term of J, [B̂,J] and [B̂,[H,B]] contains operators of both spins in normal order, so their means vanish, and","Every term of B contains operators of both spins, and in normal order so does every term of [B̂,J] and [B̂,[H,B]] (counted: 40 and 1500 terms, no constant). So their means vanish, and"),
("P commutes with δ. Apply P to the identity:","P commutes with δ, and P(O) again commutes with N_↑ and N_↓. The identity is verified up to translations, D4 and transposition, that is up to a sum of differences O - τ_vO, O - gO, O - Oᵀ. P maps such differences to such differences: it commutes with translations and D4, and P(Oᵀ) = P(O)ᵀ, because α_U(Oᵀ) = (α_Ū(O))ᵀ, Ū the complex conjugate matrix, and U and Ū turn the z axis by the same angle. Their mean in ω_s vanishes. Apply P to the identity:"),
("- Q is invariant under spin rotations, so P(Q) = Q.","- Q is invariant under spin rotations (the program tests [S^±,·] = 0 for K_1, [B̂,J], [B̂,[H,B]]), so P(Q) = Q."),
("Not yet read by a second agent.","Checked by a second agent (review/REVIEW.md)."),
])
sub('balanced.md',[
("Notation and numbering as in proof.md of the released package. Not yet read by a second agent.","Notation and numbering as in proof.md of the released package. Checked by a second agent (review/REVIEW.md)."),
("Let M be spin symmetric, neutral and positive. On total spin S its trace over 𝓗_N is 2S+1 times its trace over the states with S_z = m, because S - m is an integer >= 0.","Let M be spin symmetric and neutral. On the states of total spin S it acts as M_S ⊗ 1, with 1 on the 2S+1 values of S_z, so its trace there is 2S+1 times its trace over the states with S_z = m; exactly one value S_z = m occurs for every S, because S - m is an integer >= 0. Suppose that Tr M_S >= 0 for every S. This holds for M = e^{-βS}, e^{-βH}, e^{-βH_0} and all other exponentials used here, which are positive."),
])
s=open('chk/mk.py').read(); a="rep('def poly(p):','''def flips(p):"; assert s.count(a)==1
s=s.replace("open('check_field.py','w').write(s)","""rep("  D_=[collect(p) for p in dressed(U)]\\n","  D_=dressed(U); need(not any(lower(p) or lower(flips(p)) for p in D_),'Q is not a singlet'); D_=[collect(p) for p in D_]          # [S-,p] = 0 and, by spin flip, [S+,p] = 0\\n")
open('check_field.py','w').write(s)""")
open('chk/mk.py','w').write(s)
E
cd chk; python3 mk.py; grep -n "singlet" check_field.py | cut -c1-220; grep -n "every positive\|as 1 <=\|As 1 <=" ../balanced.md; cat > tq.py <<'E'
import sys; sys.argv=['x']; import check_field as ck
d=ck.dressed(8); print('singlets:',[not(ck.lower(p) or ck.lower(ck.flips(p))) for p in d])
bad=dict(d[1]); k=next(k for k in bad if any(a&1 for a in k[0])); bad[k]+=1; print('altered operator is noticed:',bool(ck.lower(bad) or ck.lower(ck.flips(bad))))
E
python tq.py
ssh server3 'cd HOME date; grep -h "wrote\|EXACT\|PASSED\|FAILED\|rror\|EXIT\|VERTEX" log/A.log log/B.log | cut -c1-330'
~~~~

### 2026-12-24T08:22:27Z output

~~~~
180:  D_=dressed(U); need(not any(lower(p) or lower(flips(p)) for p in D_),'Q is not a singlet'); D_=[collect(p) for p in D_]          # [S-,p] = 0 and, by spin flip, [S+,p] = 0
15:H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. Let M be spin symmetric and neutral. On the states of total spin S it acts as M_S ⊗ 1, with 1 on the 2S+1 values of S_z, so its trace there is 2S+1 times its trace over the states with S_z = m; exactly one value S_z = m occurs for every S, because S - m is an integer >= 0. Suppose that Tr M_S >= 0 for every S. This holds for M = e^{-βS}, e^{-βH}, e^{-βH_0} and all other exponentials used here, which are positive. As 1 <= (2S+1)K/(2S+K) <= K for all S >= 0,
singlets: [True, True, True]
altered operator is noticed: True
Thu Dec 24 08:25:00 AM UTC 2026
VERTEX s5 T 0.25 (3.75,-0.25) primal/dual 1.29761/1.23731 bound 1.23731 + 5/3*0.00365 margin 0.02985 t 223
VERTEX s5 T 0.25 (4.25,0.25) primal/dual 1.27972/1.21837 bound 1.21837 + 5/3*0.00380 margin 0.04852 t 359
VERTEX s5 T 0.319 (3.75,-0.25) primal/dual 1.29086/1.22975 bound 1.22975 + 5/3*0.00380 margin 0.38857 t 496
VERTEX s5 T 0.319 (4.25,0.25) primal/dual 1.27258/1.21354 bound 1.21354 + 5/3*0.00412 margin 0.40425 t 632
wrote f_s5.npz 3.8 MB
VERTEX s7 T 0.25 (5,1) primal/dual 1.18028/1.17872 bound 1.17872 + 5/3*0.00305 margin 0.08944 t 228
VERTEX s7 T 0.25 (6,2) primal/dual 1.20895/1.20578 bound 1.20578 + 5/3*0.00348 margin 0.06166 t 374
VERTEX s7 T 0.319 (5,1) primal/dual 1.17300/1.17154 bound 1.17154 + 5/3*0.00190 margin 0.44995 t 513
~~~~

### 2026-12-24T08:22:39Z tool call: Bash

~~~~
cd HOME sed -n 1,17p proof.md; echo ------; sed -n 105,186p proof.md; echo -----; sed -n '/^## 6/,/^### A.1/p' proof.md; du -sh cert/*; cat log.md | head -60; cat requirements.txt; ls -la trace test_data search
~~~~

### 2026-12-24T08:22:39Z output

~~~~
# Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L

Conventions. Λ = (Z/LZ)², L even. K_b = Σ_σ (c†_xσ c_yσ + h.c.) for a bond b = {x,y}, H = -Σ_b K_b + 8 Σ_x n_x↑ n_x↓, T = 1/β. K_1 and K_2 are K_b for the bonds from the origin to e_1 and e_2. The d-wave pair operator is Δ_i = (4√2)⁻¹ Σ_e η_e (c_i↑ c_{i+e}↓ - c_i↓ c_{i+e}↑), e = ±e_1, ±e_2, with η = 1 for ±e_1 and -1 for ±e_2, so ‖Δ_i‖ <= √2. τ_v is the translation by v. An operator is neutral if it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ or N, in b in [0,1] and in T >= 0.25.

**Theorem.** Let T* = 0.25. There are constants C and η > 1/4 such that for all T >= T*, all even L and all i, j

- (grand canonical) |<Δ†_iΔ_j>| <= C (1+|i-j|)^{-η} for all real μ;
- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L².

C depends neither on L nor on μ or N. At fixed N the proof shows that C exists, by a compactness argument, and does not give a value for it.

Not covered: sectors in which N_↑ and N_↓ are both fixed. #5393 (T >= 0.29649) and #5449 (T >= 0.28470) prove the exponent 1/4 there. By averaging, their results also hold at fixed N and in the grand canonical ensemble.

**What is taken from others.** The isotropic logarithmic rotation, the split of its cost into a radial and an angular part, and the heat-flow bound of the angular part are from PC-4354 issue #5393 by Feng-Yuan Kuang (repository fykuang02/PC-4354-H6, commit 482a2b58b692, `submission/H6.tex`). The bound 16/π² used for T >= 0.319 is also from there. The method of the rotation goes back to McBryan and Spencer and to Koma and Tasaki (arXiv:cond-mat/9709068), the step with the product formula to Benassi, Fröhlich and Ueltschi (arXiv:1612.02478, Section 6). The energy-entropy inequality in matrix form is that of Fawzi, Fawzi and Scalet (doi 10.1038/s41467-024-51592-3; Theorem 3.4 in arXiv:2311.18706v3); we use a version with finitely many nodes and prove it. New here: a second, local two-body rotation (Section 1), the bound of the angular part on blocks (Section 2), certificates for the resulting cost at temperature T, valid on wide cells (Section 4), and the argument for fixed particle number (Section 5).

**Idea.** The rotation exp(Σφ_in_i) costs the kinetic energy. This is the cost of a rigid twist, the diamagnetic term of the superfluid stiffness. Hazra, Verma and Randeria (arXiv:1811.12428, equations (2) and (3)) bound the stiffness by this term and T_c by π/2 times the bound. For nearest-neighbour hopping on the square lat
[... 14837 characters omitted ...]
f_test.json
-rw-rw-r-- 1 USER USER  3882 Dec 23 21:45 dq.py
-rw-rw-r-- 1 USER USER  6613 Dec 23 21:45 dr.py
-rw-rw-r-- 1 USER USER  8939 Dec 23 21:45 dr3.py
-rw-rw-r-- 1 USER USER  1745 Dec 23 21:45 fastblock.py
-rw-rw-r-- 1 USER USER  5792 Dec 23 21:45 gen.cpp
-rw-rw-r-- 1 USER USER  7631 Dec 23 21:45 kms.py
-rw-rw-r-- 1 USER USER  3341 Dec 23 21:45 mt.py
-rw-rw-r-- 1 USER USER  4720 Dec 23 21:45 solve.py
-rw-rw-r-- 1 USER USER  3725 Dec 23 21:45 solve2.py
-rw-rw-r-- 1 USER USER  1253 Dec 23 21:45 t1.py
-rw-rw-r-- 1 USER USER  1330 Dec 23 21:45 t2.py
-rw-rw-r-- 1 USER USER  1337 Dec 23 21:45 t3.py
-rw-rw-r-- 1 USER USER  1532 Dec 23 21:45 t4.py
-rw-rw-r-- 1 USER USER  1109 Dec 23 21:45 t5.py

test_data:
total 668
drwxrwxr-x 2 USER USER   4096 Dec 23 21:45 .
drwxrwxr-x 6 USER USER   4096 Dec 23 21:58 ..
-rw-rw-r-- 1 USER USER 528404 Dec 23 21:45 k_0.25_0.275_1_2.npz
-rw-rw-r-- 1 USER USER 140721 Dec 23 21:45 ops.json

trace:
total 2580
drwxrwxr-x 2 USER USER    4096 Dec 23 21:59 .
drwxrwxr-x 6 USER USER    4096 Dec 23 21:58 ..
-rw-rw-r-- 1 USER USER 1695628 Dec 23 22:02 H6-author.md
-rw-rw-r-- 1 USER USER  386713 Dec 23 22:02 H6-proof-referee.md
-rw-rw-r-- 1 USER USER  530305 Dec 23 22:02 H6-referee.md
-rw-rw-r-- 1 USER USER   10692 Dec 23 22:02 H6-review-1.md
-rw-rw-r-- 1 USER USER    1086 Dec 23 22:02 README.md
~~~~

### 2026-12-24T08:22:44Z tool call: Bash

~~~~
timeout 170 ssh server3 'cd HOME until [ -e cover/a/f_s5.npz ] || [ -e cover/FAILED ] || grep -q "^EXIT" log/A.log log/B.log 2>/dev/null; do sleep 5; done; date; grep -h "EXACT\|PASSED\|FAILED\|rror\|EXIT" log/A.log log/B.log | cut -c1-430; ps aux | grep check_field | grep -v grep | head -3 | cut -c1-150'
~~~~

### 2026-12-24T08:24:46Z output

~~~~
Command did not complete within its 120s timeout and was moved to the background (ID: b8o2zg97p). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
~~~~

### 2026-12-24T08:25:22Z tool call: Bash

~~~~
mkdir -p HOME cd HOME cat > section6.md <<'E'
## 6. Fixed N_↑ and N_↓

In a sector of fixed N_↑ and N_↓ a component of the limit state has one chemical potential for each spin, and they can differ. The certificates of Section 4 use one chemical potential and rotations about all spin axes. This section uses a second set of certificates, `cert/c` and `cert/d`, for all pairs (μ_↑,μ_↓). `check_field.py` tests them.

**Theorem F″.** There is C' such that for all T in I, 0 < q <= 1, 0 <= b <= 1, all even L, all N_↑, N_↓ and all x, y with r >= 8a_0:  <Rad>_{b,N_↑,N_↓} <= κ̃(T) Σ_i w_i + C'.

Here <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓), and κ̃(T) = 16T/(πλ) with the λ that `check_field.py` prints. (1), (4) and the Proposition of Section 2 hold in every such sector. So Section 1 gives the theorem in every sector for T* <= T <= 0.319. For T >= 0.319 the operator inequality there holds in every sector.

*Proof.* 𝒜 is now the algebra of local operators that commute with N_↑ and with N_↓. 𝒱_σ is the space of local operators that lower N_σ by one and leave N_{-σ}.

**Steps 1 to 3** of Section 5 apply word for word with this 𝒜. In Step 1 the operators B no longer change S_z, and the state is in general not invariant under spin rotations. Neither was used there.

**Step 4, for each spin.** Let ω_s be a component and n_σ its density of spin σ.

*n_σ is 0 or 1 for some σ.* If n_σ = 0, ω_s has no particle of spin σ in any finite region. Every term of B contains operators of both spins, and in normal order so does every term of [B̂,J] and [B̂,[H,B]], and there is no constant term. So their means vanish, and ω_s(Q) is the mean kinetic density of the other species, at most 8/π² < 0.811, because the occupation of every momentum lies between 0 and 1 and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π². If n_σ = 1, θ, which leaves Q unchanged, maps this case to n_σ = 0. As λ <= 1.1, κ̃(T) >= 16·0.25/(1.1π) > 1.15 for T >= T*. So ω_s(Q) < κ̃(T).

*0 < n_σ < 1 for both σ.* Then <c†_σc_σ> > 0 and <c_σc†_σ> > 0 for both σ. Fix σ. For X, X_j, R in 𝒱_σ the operators XR_v† and X_jR_v† are in 𝒜, so (11), the definitions of μ_R and ν_Y, Lemma 2 and Lemma 3 hold with 𝒱_σ for 𝒱. (Lemma 3 starts from X = c_σ, and δ maps 𝒱_σ to itself.) This gives a number μ_{σ,s} with (12) for all X, X_j in 𝒱_σ. Nothing relates the two numbers, and no inequality is needed that mixes 𝒱_↑ and 𝒱_↓.

**Step 5.** Extend ω_s by zero to local operators that change N_↑ or N_↓. This is a state, as before. Average it over D4 and complex conjugation only. The result satisfies stationarity and, for X in 𝒱_σ, the inequalities of Lemma 1 with μ_{σ,s}.

*Certificates without spin symmetry.* At a point (T,μ_↑,μ_↓) `check_field.py` verifies an identity

    -Q = Σ squares + Σ_σ Σ_k E_{T,μ_σ}(P^k; P^k_j; x_k) + Σ_A λ_A[H,A] + r_1 + Σ_m r_m m + s                      (13)

up to translations, D4 and transposition, where P^k, P^k_j change N_σ by one and leave N_{-σ}, and s is a combination of operators ad(S⁺)²A with S_z(A) = -2. No spin flip and no other spin rotation is used. For O that commutes with N_↑ and N_↓ let P(O) be the average of the rotated operators α_U(O) over all spin rotations U with the weight 1 + 3cos θ_U, θ_U the angle by which U turns the z axis, followed by the average over rotations about z. The part of O of total spin l is multiplied by ½∫_{-1}^{1}(1+3c)P_l(c)dc, which is 1 for l = 0 and l = 1 and 0 for l >= 2. As ½∫_{-1}^{1}|1+3c|dc = 5/3, ‖P(O)‖ <= (5/3)‖O‖. P commutes with δ, and P(O) again commutes with N_↑ and N_↓. Apply P to (13):

- "Up to translations, D4 and transposition" means up to a sum of differences O - τ_vO, O - gO, O - Oᵀ. P maps such differences to such differences: it commutes with translations and D4, and P(Oᵀ) = P(O)ᵀ, because α_U(Oᵀ) = (α_Ū(O))ᵀ, and U and Ū turn the z axis by the same angle. Their means in ω_s vanish.
- Q is invariant under spin rotations (the program tests [S^±,·] = 0 for K_1, [B̂_1,J_1] and [B̂_1,[H,B_1]]), so P(Q) = Q.
- Squares X†X and XX† with X of pure spin 0 or 1/2 have total spin at most 1. For X of spin 1 and S_z = ±1 the program uses 4X†X + (ad(S^∓)X)†(ad(S^∓)X). Its part of spin 2 cancels: with the components T_m, X = T_{±1} and ad(S^∓)X = √2T_0, and T_m†T_m = c_0 + mc_1 + (3m²-2)c_2 with c_l of spin l. So P leaves all squares unchanged, and their means are nonnegative. That every operator has pure spin |S_z| is tested by ad(S^∓)X = 0.
- The expressions E contain only products of two operators of spin 1/2, so they are unchanged.
- P([H,A]) = [H,P(A)] has mean zero, P(s) = 0, and the mean of P(m) is at most 5/3 in absolute value.

So ω_s(Q) <= κ_c := -r_1 + (5/3)Σ_m|r_m| at the point c = (T,μ_↑,μ_↓). ω_s itself need not be invariant under spin rotations.

*Cells.* For fixed P^k, P^k_j, x_k the expressions are affine in (T,μ_↑,μ_↓). If (13) holds at the vertices of a convex set with the same list, averaging gives the bound inside, as in Section 4, with κ the same average of the κ_c. The expression for X in 𝒱_σ contains +μ_σX†X, and the one for an adjoint contains -μ_σXX†. So if all expressions for the spin σ are of the first kind, the cell extends to μ_σ → -∞, and if all are of the second kind, to μ_σ → +∞. If the list is the same for both spins, the spin-flipped identities hold at the mirrored vertices with the same list, so the cell contains their convex hull too.

*Region.* Spin flip exchanges μ_↑ and μ_↓ and leaves Q unchanged. θ maps (μ_↑,μ_↓) to (8-μ_↑,8-μ_↓), by the computation at the end of Section 5 for each spin. So it is enough to cover μ_↑ >= μ_↓, μ_↑+μ_↓ <= 8. The program subtracts all cells from this region with exact rational polygons and requires that nothing is left. There are 13 cells for T* <= T <= 0.319:

@@TABLE@@

The strips `s1` to `s7` use the vectors of the seven cells of `cert/a`, now for each spin, and only the squares and commutators are new. They cover |μ_↑-μ_↓| <= 4, -2 <= μ_↑+μ_↓ <= 8. The rest is covered by cells with one vertex.

So ω_s(Q) <= κ̃(T) with strict inequality for almost every s, and the proof ends as in Section 5. ∎

**Grand canonical state with a field.** For H - μ_↑N_↑ - μ_↓N_↓ Section 3 applies with μ_σ for μ: H_b commutes with N_↑ and N_↓, Ω is invariant up to O(1) under translations, D4 and transposition, and (13) gives <Rad>_b <= κ_c Σ_iw_i + O(1) by the same steps. So the bound holds for all real μ_↑, μ_↓, and here no limit argument is needed.

**Remark.** Averaging over sectors gives the results at fixed N and in the grand canonical ensemble again, also with a field. Sections 4 and 5 prove them with fewer certificates and more spin symmetry. Appendix B proves the case |N_↑-N_↓| <= 1 from the certificates of Section 4 alone.

E
sed -e 's/^# Sectors with.*$/## Appendix B. Sectors with |N_↑ - N_↓| <= 1 from the certificates of Section 4/' -e 's/^## \([123]\)\. /### B.\1 /' -e 's/^## Remarks/### Remarks/' ../balanced.md > appB.md; grep -n "^#\|proof.md\|PLAN\|review/\|Theorem B\|package" appB.md; tail -8 appB.md
~~~~

### 2026-12-24T08:25:38Z output

~~~~
1:## Appendix B. Sectors with |N_↑ - N_↓| <= 1 from the certificates of Section 4
3:Notation and numbering as in proof.md of the released package. Checked by a second agent (review/REVIEW.md).
5:**Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the released theorem) such that for all T >= T*, all even L, all i, j and all (N_↑, N_↓) with |N_↑ - N_↓| <= 1, |<Δ†_iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). As in Section 5, C exists by compactness and has no value.
9:### B.1 The weight
19:### B.2 The rotation
35:### B.3 Proof of Theorem F'
47:### Remarks
51:- |N_↑ - N_↓| = 2m > 1: the sector contains only S >= m. For bounded m, (B1) becomes Tr_{N,m}M <= Tr_N g_K M <= K Tr_{N,m_0}M with m_0 = 0 or 1/2, so one needs in addition Tr_{N,m_0}e^{-βH} <= C_m Tr_{N,m}e^{-βH}. This is not proved here. For m of the order L² the weight of the multiplets with S >= m has an edge, which acts like a field, and the argument does not apply. These sectors need certificates at two chemical potentials (PLAN.md).

So the new term is at most T(D+1)(D/K)‖B‖² for the translated operators τ_iB, uniformly in i, N and L. It tends to zero, because K = k → ∞. The replacement of H_b by H is as in Step 1. So (E) and (E') hold for ω, for all B, B_1..B_n in 𝒜 and all real x. ∎

### Remarks

- Nothing is assumed about the distribution of the total spin. In particular it is not needed that small total spin is rare.
- In ω the operators B may change S_z. That is why one chemical potential serves both spins (Step 4), as at fixed N.
- |N_↑ - N_↓| = 2m > 1: the sector contains only S >= m. For bounded m, (B1) becomes Tr_{N,m}M <= Tr_N g_K M <= K Tr_{N,m_0}M with m_0 = 0 or 1/2, so one needs in addition Tr_{N,m_0}e^{-βH} <= C_m Tr_{N,m}e^{-βH}. This is not proved here. For m of the order L² the weight of the multiplets with S >= m has an edge, which acts like a field, and the argument does not apply. These sectors need certificates at two chemical potentials (PLAN.md).
~~~~

### 2026-12-24T08:25:41Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T08:25:41Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T08:25:46Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T08:25:48Z tool call: Bash (Wait for all 13 cells of the cover)

~~~~
[line removed: private text]
~~~~

### 2026-12-24T08:25:52Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T08:25:52Z output

~~~~
Command running in background with ID: bfxe68w3f. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T08:25:56Z agent

~~~~
Now the build script for the package, with exact text replacements that fail loudly if the public text doesn't match.
~~~~

### 2026-12-24T08:26:12Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('appB.md').read()
def r(a,b):
  global s
  assert s.count(a)==1,a[:60]; s=s.replace(a,b)
r("Notation and numbering as in proof.md of the released package. Checked by a second agent (review/REVIEW.md).\n","This appendix does not use the certificates of Section 6. It is a second proof for the balanced sectors, by a weight on the total spin. Notation as in Sections 1 to 5.\n")
r("(the η of the released theorem)","(the η of the theorem)")
i=s.index("- |N_↑ - N_↓| = 2m > 1:"); s=s[:i]+"- For |N_↑ - N_↓| = 2m > 1 the sector contains only S >= m. For m of the order L² the weight of the multiplets has an edge at S = m, which acts like a field, and the argument does not apply. Section 6 covers these sectors.\n"
s=s.replace("### B.3 Proof of Theorem F'","### B.3 Proof of Theorem F'"); open('appB.md','w').write(s)
E
grep -n "Section 1\b\|Section 5\|Step" appB.md | cut -c1-140 | head -20
cat > build.py <<'E'
"""build.py: makes ../release from the public folder H06-pair-decay-temperature and the new parts.  Every replacement must match exactly once."""
import shutil,os,re,sys,glob,numpy as np
PUB=os.path.expanduser('HOME'); W=os.path.expanduser('HOME'); R=W+'/release'
if os.path.exists(R): shutil.rmtree(R)
shutil.copytree(PUB,R,ignore=shutil.ignore_patterns('__pycache__','trace','.git'))
def sub(f,l,g=None):
  s=open(R+'/'+f).read()
  for a,b in l: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
  open(R+'/'+f,'w').write(s)
# certificates, checker, tests
for d,o in (('c','a'),('d','b')): shutil.copytree(W+'/cover/'+o,R+'/cert/'+d)
for f in ('check_field.py','test_field.py'): shutil.copy(W+'/chk/'+f,R)
shutil.copytree(W+'/t/asym',R+'/test_data_field',ignore=shutil.ignore_patterns('ref.json'))
os.makedirs(R+'/search/field'); 
for f in 'hrun.py corner.py pmodel.py big.py wcert.py quad.py val0.py gen2.cpp build.py comm.py dr.py dr3.py dq.py kms.py mt.py solve.py solve2.py fastblock.py t1.py t2.py t3.py t4.py t5.py conf_B.json'.split(): shutil.copy(W+'/s/'+f,R+'/search/field')
shutil.copy(W+'/s/h0.json',R+'/search/field/conf_test.json')
# table of Section 6 from the output of the checker
out=open(W+'/pack/check_output_field.txt').read(); cells={}
for l in out.splitlines():
  m=re.match(r'f_(\w+)\.npz T \S+ vertices (.*?) unbounded (\[.*?\])\s+(both spins alike)?.*kappa <= (.*?) residual',l)
  if m: cells[m[1]]=(m[2].split(),m[3],m[5].split())
assert len(cells)==13 and 'ACCEPTED' in out,len(cells)
num=lambda v:tuple(x.replace('.00','') for x in v.strip('()').split(',')); T=['| Cell | (μ_↑,μ_↓) | extends to | κ_c at T = 0.25 | κ_c at T = 0.319 | certificate |','|---|---|---|---|---|---|']; low=[]
for n in ['s%d'%i for i in range(1,8)]+['low']+['q%d'%i for i in range(1,6)]:
  v,d,k=cells[n]; e={'s':'mirrored vertices','l':'mirrored vertices, all smaller μ_↑, μ_↓','q':'all larger μ_↑, all smaller μ_↓'}[n[0]]
  T.append('| `%s` | %s | %s | %s | %s | `cert/%s` |'%(n,', '.join('(%s, %s)'%num(x) for x in v),e,', '.join(k[0::2]),', '.join(k[1::2]),'c' if n[0]=='s' else 'd')); low+=[float(x) for x in k[0::2]]
lam=float(re.search(r'lambda = ([\d.]+)',out)[1]); worst=max(low); tab='\n'.join(T)+'\n\nThe largest value at T = 0.25 is %.6f, below 1.27323, so λ = %.6f and the exponent in every sector is at least λ/4 >= %.4f for 0.25 <= T <= 0.319 and at least 0.2505 for T >= 0.319. The full output is in `check_output_field.txt`.'%(worst,lam,np.floor(lam/4*1e4)/1e4)
s6=open(W+'/pack/section6.md').read().replace('@@TABLE@@',tab); appB=open(W+'/pack/appB.md').read(); V=dict(WORST='%.4f'%(np.ceil(worst*1e4)/1e4),LAM='%.6f'%lam,LAM4='%.4f'%(np.floor(lam/4*1e4)/1e4),TAB=tab)
exec(open(W+'/pack/edits.py').read())
s=open(R+'/proof.md').read(); s=s.replace('\n## 6. What each part rests on','\n'+s6.rstrip()+'\n\n## 7. What each part rests on'); s=s.rstrip()+'\n\n'+appB.rstrip()+'\n'; open(R+'/proof.md','w').write(s)
for f in ('check_output_field.txt','test_output_field.txt'): shutil.copy(W+'/pack/'+f,R)
# nothing private
bad=[]
for f in glob.glob(R+'/**/*',recursive=True):
  if os.path.isfile(f) and not f.endswith('.npz'):
    t=open(f,errors='replace').read()
[line removed: private text]
      if w in t: bad.append((f[len(R)+1:],w))
print('private words:',bad); print('largest',worst,'lambda',lam)
E
cd ../s; grep -ln "/home\|\.cache\|USER\|H6n\|H6/" *.py *.cpp *.json
~~~~

### 2026-12-24T08:26:37Z output

~~~~
5:**Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the theorem) such that for all T >= T*, all even L, all i, j and all (N_↑,
15:H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. 
21:(1) of Section 1 holds in the sector. With (B1) for M = e^{-βS} and M = e^{-βH}
25:So it is enough to bound Tr_N g_K(Ŝ)e^{-βS} / Tr_N g_K(Ŝ)e^{-βH} for one fixed K, by the power of R/a_0 that Section 1 finds. Let <.>_{b,
37:Suppose it is false. Then for every k = 1, 2, ... it fails for K = k and C' = k: there are parameters with <Rad>_{b_k,N_k,K=k} > κ̃(T_k)W
45:So the new term is at most T(D+1)(D/K)‖B‖² for the translated operators τ_iB, uniformly in i, N and L. It tends to zero, because K = k → 
50:- In ω the operators B may change S_z. That is why one chemical potential serves both spins (Step 4), as at fixed N.
~~~~

### 2026-12-24T08:27:18Z tool call: Bash

~~~~
cd HOME cat > edits.py <<'E'
sub('proof.md',[
("# Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L","# Decay of pair correlations at U = 8 for T >= 0.25 in every sector (N_↑,N_↓), at fixed particle number and grand canonical, even L"),
("in μ or N, in b in [0,1]","in μ, N or (N_↑,N_↓), in b in [0,1]"),
("- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L².\n\nC depends neither on L nor on μ or N. At fixed N the proof shows that C exists, by a compactness argument, and does not give a value for it.\n\nNot covered: sectors in which N_↑ and N_↓ are both fixed. #5393 (T >= 0.29649) and #5449 (T >= 0.28470) prove the exponent 1/4 there. By averaging, their results also hold at fixed N and in the grand canonical ensemble.\n",
"- (grand canonical with a field) the same bound holds for H - μ_↑N_↑ - μ_↓N_↓ with all real μ_↑, μ_↓;\n- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L²;\n- (every sector) the same bound holds in the Gibbs state of H on the sector of N_↑ and N_↓ particles, for all N_↑, N_↓ from 0 to L².\n\nC depends neither on L nor on the chemical potentials or the particle numbers. At fixed N and in the sectors (N_↑,N_↓) the proof shows that C exists, by a compactness argument, and does not give a value for it.\n\nThe earlier results #5393 (T >= 0.29649) and #5449 (T >= 0.28470) hold in every sector (N_↑,N_↓), and by averaging in the other ensembles. The statement about sectors includes all of these ensembles.\n"),
("and the argument for fixed particle number (Section 5).","the argument for fixed particle number (Section 5), and certificates without spin rotation symmetry on the plane of two chemical potentials, which give every sector (N_↑,N_↓) (Section 6)."),
("- *What is not covered.* For a sector of fixed N_↑ and N_↓ the same steps give two numbers μ_↑ and μ_↓, which can differ. Our certificates use spin rotations and one chemical potential, so they do not apply. Our result covers the sum over all S_z at fixed N, and every mixture of such states.",
"- *Two spin numbers.* For a sector of fixed N_↑ and N_↓ the same steps give two numbers μ_↑ and μ_↓, which can differ. The certificates of Section 4 use spin rotations and one chemical potential, so they do not apply. Section 6 has certificates that do."),
("| fixed N | proved in Section 5, constant not explicit |","| fixed N | proved in Section 5, constant not explicit |\n| (13) at each vertex, cover of the plane of (μ_↑,μ_↓) | verified by `check_field.py` with integers and rational numbers |\n| every sector (N_↑,N_↓) | proved in Section 6, constant not explicit |\n| sectors with \\|N_↑-N_↓\\| <= 1 without the certificates of Section 6 | proved in Appendix B, constant not explicit |"),
("| `test_dressed.py` | tests of the programs, not part of the proof |","| `test_dressed.py`, `test_field.py` | tests of the programs, not part of the proof |"),
("the exponent 1/4 at any T below 0.25; anything for sectors in which N_↑ and N_↓ are both fixed (there #5449 has T >= 0.28470); a value of C at fixed N.","the exponent 1/4 at any T below 0.25; a value of C at fixed N or in a sector (N_↑,N_↓)."),
])
sub('README.md',[
("for T >= 0.25, grand canonical and at fixed particle number\n","for T >= 0.25, in every sector (N_↑, N_↓)\n"),
("The result holds in two ensembles:\n\n- grand canonical, for every chemical potential;\n- fixed particle number N, for every N (the sum over all S_z).\n\nThe constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.",
"The result holds\n\n- in every sector of fixed N_↑ and N_↓, equal or not;\n- at fixed particle number N, for every N (the sum over all S_z);\n- grand canonical, for every chemical potential, also with a field along z (one chemical potential for each spin).\n\nThe constant does not depend on L, on the chemical potentials or on the particle numbers. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed particle numbers the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.\n\nThe first version of this package did not cover the sectors (N_↑, N_↓). Section 6, Appendix B, `check_field.py`, `cert/c` and `cert/d` are new. Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from references to the new parts."),
("The proof (`proof.md`) has five parts.","The proof (`proof.md`) has six parts."),
("5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.","5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.\n6. **Fixed N_↑ and N_↓.** A component has a chemical potential for each spin. A second set of certificates uses no spin symmetry except rotations about z and covers the whole plane of (μ_↑, μ_↓) with 13 cells. Most of it is cheap, because the vectors found without a field keep their quality in a field."),
("| Fixed (N_↑,N_↓), unequal numbers included | yes | yes | **no** |\n| Fixed N, all S_z | yes | yes | yes |","| Fixed (N_↑,N_↓), unequal numbers included | yes | yes | yes |\n| Fixed N, all S_z | yes | yes | yes |"),
("| Constant at fixed N | by estimates","| Constant at fixed N or (N_↑,N_↓) | by estimates"),
("| at most 1.2503 at T = 0.25 |","| at most 1.2503 at T = 0.25 for one chemical potential, "+V['WORST']+" for two |"),
("(0.284703, accepted) for the two ensembles above.","(0.284703, accepted) in every ensemble that they cover."),
("- anything for sectors in which N_↑ and N_↓ are both fixed. There 0.284703 of #5449 remains the best result that we know;\n- a value of the constant at fixed N;","- a value of the constant at fixed N or in a sector (N_↑, N_↓). #5393 and #5449 obtain theirs by estimates without a limit;"),
("    python check_dressed.py cert/a cert/b     # exact integer arithmetic (numpy, scipy)\n    python test_dressed.py test_data          # tests of the checker (numpy, scipy)\n","    python check_dressed.py cert/a cert/b     # one chemical potential; exact integer arithmetic (numpy, scipy)\n    python check_field.py cert/c cert/d       # two chemical potentials; exact integer arithmetic\n    python test_dressed.py test_data          # tests of the first checker\n    python test_field.py test_data_field      # tests of the second checker\n"),
("The run takes about 8 minutes on one core and 0.8 GB. The second command takes three minutes; its output is in `test_output.txt`.","The run takes about 8 minutes on one core and 0.8 GB. The tests take three minutes; their output is in `test_output.txt`.\n\nThe second command does the same for two chemical potentials and tests with exact polygons that the 13 cells cover the plane (`check_output_field.txt`, @@TIME@@):\n\n@@VERDICT@@\n\nIts tests are in `test_output_field.txt`. The sectors (N_↑, N_↓) need this command only; together with the averages over sectors it implies the other ensembles too, with a constant that is not explicit."),
("`search/` holds the floating-point semidefinite solver that produced the certificates, for reading.","`search/` holds the floating-point semidefinite solver that produced the certificates, for reading (`search/field` for the second set)."),
("| Fixed particle number, scalar form (earlier version) | agent 2 | derived every step again |","| Fixed particle number, scalar form (earlier version) | agent 2 | derived every step again |\n| Section 6, Appendix B, the changes in `check_field.py` | agent 2 | derived every step again; checked the average over spin rotations and the factor 5/3 on small clusters, the comparison of Appendix B on a 6-site ring, and the cover with its own inequalities at 28343 rational points |\n| The 13 new certificates | @@AGENT3@@ | |"),
("- Several steps at fixed particle number were written out: the components of the limit state, the factorisation of averages, the particle-hole map (agent 2).","- Several steps at fixed particle number were written out: the components of the limit state, the factorisation of averages, the particle-hole map (agent 2).\n- Section 6: a wrong remark on the current operator, the reason why the average over spin rotations respects the identifications of monomials, and an exact test that Q is a spin singlet (agent 2). The author found before the review that the program must test the spin of every operator, and added the test."),
("The numerical tests cannot test the limit argument at fixed N.","The numerical tests cannot test the limit argument at fixed particle numbers."),
])
v=[l for l in out.splitlines() if l.startswith(('angular part','ACCEPTED','for T >='))]; t=re.search(r'elapsed ([\d.]+) min, ([\d.]+) GB',out)
sub('README.md',[("@@VERDICT@@",'\n'.join('    '+l for l in v)),("@@TIME@@",'about %.0f minutes on one core and %s GB'%(float(t[1]),t[2]))])
sub('log.md',[("- **Fixed N_↑ and N_↓.** The argument at fixed N gives two chemical potentials there. That needs certificates without spin rotation symmetry. Not done.\n- **T below 0.25.** Not tried. The smallest margin at T = 0.25 is 0.023 in κ.",
open(W+'/pack/log_new.md').read().rstrip())])
sub('search/README.md',[("- `conf_B.json`: operator set of `cert/a`;","- `field/`: the same for two chemical potentials (`cert/c`, `cert/d`). `pmodel.py`: moments even and odd under spin flip; `wcert.py`: takes the vectors of a released cell and completes the identity at vertices with a field; `quad.py`: search for the cells `q1` to `q5`; `gen2.cpp` must be compiled to `gen2` first.\n- `conf_B.json`: operator set of `cert/a`;")])
E
cat > log_new.md <<'E'
- **T below 0.25.** Not reached. The small set at T = 0.20 gives nearly the same bound as at 0.25 (1.2992/1.2962 at μ = 1), and 1.0186 is needed.

## Two chemical potentials (24 December 2026, floating point unless stated)

- **A field does not make the bound worse.** Small set, T = 0.25, solved anew at each point with μ_↑ = μ+h, μ_↓ = μ-h: at μ = 1 the bound falls from 1.3004/1.2974 (h = 0) to 1.2865/1.2823 (h = 0.75) and 1.2128/1.1900 (h = 1.5). The same at μ = 0, 2 and 3.
- **Fixed vectors.** The vectors found without a field keep their bound in a field when only the squares are solved again: large set, corner μ = 1.25 of the cell [1.25,1.75]: 1.2480, 1.2488, 1.2510, 1.2547 at h = 0, 1, 2, 3 (dual values, before the rest). So each cell of `cert/a` was extended to the strip |h| <= 2, and no search on a two-dimensional grid was needed. The first estimate had been 15 to 80 cells and up to 100 core-hours; the run took about two.
- **Large field.** With raising operators only for one spin and lowering operators only for the other, one vertex covers a quadrant. Small set.
- **Not used.** Operators that flip a spin, in the energy-entropy inequality: no gain at μ = 1, h = 0.5. One set of vectors for the whole plane: the loss is 0.015 at h = 12.
- **No short argument that h = 0 is the worst case.** For fixed vectors the bound is convex and even in h, so h = 0 is its minimum, not its maximum.
- **Acceptance rule**, fixed before the runs: `check_field.py` accepts the 13 planned cells, and every altered file is rejected or changes the bound. Two strips were made and checked first, then the others.
- **Mistakes on the way.** The first draft of `check_field.py` dropped parts of spin 2 and higher without testing that the operators have a pure spin, which would accept false certificates. Two of the first tests of the checker were faulty themselves: a swap of the spins in a file that is symmetric under it, and an altered operator that was rejected for another reason.
E
sed -n 1,60p ../s/pmodel.py | head -5 | cut -c1-200; ssh server3 'cd HOME date; grep -h "EXACT\|PASSED\|FAILED\|rror\|EXIT\|stopped" log/[ABC].log | cut -c1-330'
~~~~

### 2026-12-24T08:27:19Z output

~~~~
"""pmodel.py: moments for states with rotations about the z axis only, spin 0 and 1 parts, in variables even and odd under spin flip.
The blocks for spin down are images of those for spin up, so only the latter are generated."""
import os
os.environ.pop('NOREL',None)
from corner import *
Thu Dec 24 08:29:54 AM UTC 2026
EXACT f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 residual 4.1e-03 margin 0.02983 t=205s
PASSED s5 margin 0.02983
~~~~

### 2026-12-24T08:27:46Z agent

~~~~
The package scaffolding is ready. While the cells run, I'll make the test script leave no files in the package, and finish the cluster comparison for question (a).
~~~~

### 2026-12-24T08:27:46Z tool call: Bash

~~~~
cd HOME sed -i 's/which would accept false certificates/which could accept false certificates/' pack/log_new.md; python3 - <<'E'
s=open('chk/test_field.py').read(); a="print('3 reference',*ref,flush=True); json.dump(ref,open(D+'/ref.json','w'))"; assert s.count(a)==1
s=s.replace(a,"print('3 reference',*ref,flush=True)\nif PART=='ref': json.dump(ref,open(D+'/ref.json','w'))"); open('chk/test_field.py','w').write(s)
E
python3 -m py_compile chk/test_field.py; cd ed; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; for ph in .625,.375 .875,.375; do nice -n 10 timeout 40 $P resp23.py 0.2 $ph 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1; done; for ph in .125,.375 .375,.625 .625,.375 .875,.375; do nice -n 10 timeout 40 $P resp23.py 0.2 $ph 2 33,42 2>&1 | tail -1; done; ls r23; sed -n 24,41p drude.py | cut -c1-260; cat drmap.py | cut -c1-260
~~~~

### 2026-12-24T08:30:23Z output

~~~~
Terminated                 nice -n 10 timeout 40 $P resp23.py 0.2 $ph 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1
Terminated                 nice -n 10 timeout 40 $P resp23.py 0.2 $ph 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1
Command did not complete within its 120s timeout and was moved to the background (ID: brtclgx49). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PRIVATE_REPO directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-24T08:30:47Z agent

~~~~
Both strips have passed the gate. This machine is overloaded now, so I'm dropping the local cluster runs until production is through, and checking progress.
~~~~

### 2026-12-24T08:30:47Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T08:31:05Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T08:32:07Z agent

~~~~
Both big strips pass and s3, s4 are under way. While I wait, I'll finish the cluster map in short single pieces.
~~~~

### 2026-12-24T08:32:07Z tool call: Bash

~~~~
cd HOME ls -la r23; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; [ -e "r23/0.2_.625,.375_10_11_20_21_30_22_31_32_41_40.pkl" ] || nice -n 10 timeout 100 $P resp23.py 0.2 .625,.375 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1
~~~~

### 2026-12-24T08:32:07Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; [ -e "r23/0.2_.875,.375_10_11_20_21_30_22_31_32_41_40.pkl" ] || nice -n 10 timeout 110 $P resp23.py 0.2 .875,.375 2 10,11,20,21,30,22,31,32,41,40 2>&1 | tail -1; ls r23
~~~~

### 2026-12-24T08:32:22Z output

~~~~
total 2528
drwxrwxr-x 2 USER USER   4096 Dec 24 03:32 .
drwxrwxr-x 3 USER USER   4096 Dec 24 03:20 ..
-rw-rw-r-- 1 USER USER 716083 Dec 24 03:20 0.2_.125,.375_10_11_20_21_30_22_31_32_41_40.pkl
-rw-rw-r-- 1 USER USER 716083 Dec 24 03:20 0.2_.375,.125_10_11_20_21_30_22_31_32_41_40.pkl
-rw-rw-r-- 1 USER USER 143323 Dec 24 03:21 0.2_.375,.125_33_42.pkl
-rw-rw-r-- 1 USER USER 716083 Dec 24 03:20 0.2_.375,.625_10_11_20_21_30_22_31_32_41_40.pkl
-rw-rw-r-- 1 USER USER 143323 Dec 24 03:30 0.2_.375,.625_33_42.pkl
-rw-rw-r-- 1 USER USER 143323 Dec 24 03:31 0.2_.625,.375_33_42.pkl
-rw-rw-r-- 1 USER USER      0 Dec 24 03:32 0.2_.875,.375_33_42.pkl
['0.2', '.625,.375', '2', '10,11,20,21,30,22,31,32,41,40'] t 11
~~~~

### 2026-12-24T08:32:40Z output

~~~~
['0.2', '.875,.375', '2', '10,11,20,21,30,22,31,32,41,40'] t 12
0.2_.125,.375_10_11_20_21_30_22_31_32_41_40.pkl
0.2_.375,.125_10_11_20_21_30_22_31_32_41_40.pkl
0.2_.375,.125_33_42.pkl
0.2_.375,.625_10_11_20_21_30_22_31_32_41_40.pkl
0.2_.375,.625_33_42.pkl
0.2_.625,.375_10_11_20_21_30_22_31_32_41_40.pkl
0.2_.625,.375_33_42.pkl
0.2_.875,.375_10_11_20_21_30_22_31_32_41_40.pkl
0.2_.875,.375_33_42.pkl
~~~~

### 2026-12-24T08:32:51Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; nice -n 10 timeout 100 $P resp23.py 0.2 .125,.375 2 33,42 2>&1 | tail -1; cat > r23map.py <<'E'
"""grand canonical best cost on the 8-site cluster, T=0.2, five boundary phases, sectors with 1 to 6 electrons (and the empty one); sets of dressing operators against the floor of all local ones"""
import pickle,glob,numpy as np
T=.2; ph=['.125,.375','.375,.125','.375,.625','.625,.375','.875,.375']; S={'K':[],'one':[0],'2x2+3x1 (16)':list(range(1,17)),'2x3 (53)':list(range(1,54)),'2x3+3x2 (93)':list(range(1,94))}
R=[]
for p in ph:
  a={}
  for f in glob.glob('r23/0.2_%s_*.pkl'%p): a.update(pickle.load(open(f,'rb')))
  R.append(({k:v[T] for k,v in a.items()},{k:v[T] for k,v in pickle.load(open('drude_0.25,0.2_%s.pkl'%p,'rb')).items()}))
print([len(r[0]) for r in R],'need %.4f'%(16*T/np.pi))
for mu in (-1.5,-1,-.5,-.25,0,.25,.5,.75,1):
  K=L=M=fl=n=0; pt=0
  for r,d in R:
    ks=[k for k in r]; g=[1 if a==b else 2 for a,b in ks]; F=np.array([d[k][0]-mu*sum(k) for k in ks]+[0.]); p=np.exp(-(F-F.min())/T)*np.array(g+[1]); p/=p.sum()
    for x,k in zip(p,ks): K+=x*r[k][1]/5; L=L+x*r[k][3]/5; M=M+x*r[k][4]/5; fl+=x*(d[k][1]-2*d[k][3][0])/5; n+=x*sum(k)/40; pt+=x*(sum(k)==6)/5
  print('mu %5.2f n %.3f weight of 6 electrons %.2f |'%(mu,n,pt),' '.join('%s %.3f'%(s,K-2*L[i]@np.linalg.pinv(M[np.ix_(i,i)],rcond=1e-4,hermitian=True)@L[i] if i else K) for s,i in S.items()),'| floor %.3f'%fl)
E
$P r23map.py; ssh server3 'cd HOME date; grep -h "EXACT\|PASSED\|FAILED\|rror\|EXIT\|stopped\|VERTEX" log/[ABC].log | grep -v "s5\|s7" | cut -c1-250'
~~~~

### 2026-12-24T08:33:52Z output

~~~~
['0.2', '.125,.375', '2', '33,42'] t 12
Traceback (most recent call last):
  File "HOME", line 7, in <module>
    for f in glob.glob('r23/0.2_%s_*.pkl'%p): a.update(pickle.load(open(f,'rb')))
                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
EOFError: Ran out of input
Thu Dec 24 08:36:25 AM UTC 2026
VERTEX s4 T 0.25 (3.25,-0.75) primal/dual 1.25439/1.25099 bound 1.25099 + 5/3*0.00332 margin 0.01671 t 228
VERTEX s3 T 0.25 (2.75,-1.25) primal/dual 1.25063/1.25021 bound 1.25021 + 5/3*0.00115 margin 0.02111 t 234
~~~~

### 2026-12-24T08:33:57Z agent

~~~~
One file is empty from a run that hit its time limit, so I'm repeating that piece. s3 and s4 are passing at their tightest corners, with margins 0.021 and 0.017.
~~~~

### 2026-12-24T08:33:58Z tool call: Bash

~~~~
cd HOME export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; for f in r23/*; do [ -s "$f" ] || { echo "empty: $f"; rm "$f"; }; done; nice -n 10 timeout 100 $P resp23.py 0.2 .875,.375 2 33,42 2>&1 | tail -1; $P r23map.py
~~~~

### 2026-12-24T08:34:04Z output

~~~~
empty: r23/0.2_.875,.375_33_42.pkl
['0.2', '.875,.375', '2', '33,42'] t 5
[12, 12, 12, 12, 12] need 1.0186
mu -1.50 n 0.351 weight of 6 electrons 0.00 | K 0.943 one 0.919 2x2+3x1 (16) 0.879 2x3 (53) 0.864 2x3+3x2 (93) 0.862 | floor 0.853
mu -1.00 n 0.434 weight of 6 electrons 0.00 | K 1.082 one 1.042 2x2+3x1 (16) 0.977 2x3 (53) 0.952 2x3+3x2 (93) 0.946 | floor 0.929
mu -0.50 n 0.489 weight of 6 electrons 0.00 | K 1.140 one 1.084 2x2+3x1 (16) 1.011 2x3 (53) 0.990 2x3+3x2 (93) 0.979 | floor 0.945
mu -0.25 n 0.520 weight of 6 electrons 0.01 | K 1.159 one 1.095 2x2+3x1 (16) 1.026 2x3 (53) 1.009 2x3+3x2 (93) 0.998 | floor 0.949
mu  0.00 n 0.557 weight of 6 electrons 0.05 | K 1.172 one 1.102 2x2+3x1 (16) 1.045 2x3 (53) 1.031 2x3+3x2 (93) 1.021 | floor 0.954
mu  0.25 n 0.598 weight of 6 electrons 0.18 | K 1.181 one 1.100 2x2+3x1 (16) 1.055 2x3 (53) 1.044 2x3+3x2 (93) 1.033 | floor 0.942
mu  0.50 n 0.645 weight of 6 electrons 0.39 | K 1.181 one 1.083 2x2+3x1 (16) 1.043 2x3 (53) 1.032 2x3+3x2 (93) 1.020 | floor 0.867
mu  0.75 n 0.694 weight of 6 electrons 0.63 | K 1.167 one 1.047 2x2+3x1 (16) 1.008 2x3 (53) 0.995 2x3+3x2 (93) 0.982 | floor 0.668
mu  1.00 n 0.728 weight of 6 electrons 0.84 | K 1.152 one 1.015 2x2+3x1 (16) 0.975 2x3 (53) 0.959 2x3+3x2 (93) 0.945 | floor 0.426
~~~~

### 2026-12-24T08:34:35Z tool call: Bash

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T08:34:35Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:34:51Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('partB.md').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
r("five random-type boundary phases and random vectors","five boundary phases and random vectors")
r("with the same operator 7.9 or more would be allowed at T = 0.20.","with the same operator about 8 would be allowed at T = 0.20 for λ near 1.")
r("Another comparison cannot improve the number 16/π.","Another comparison cannot improve the constant 16T/π.")
r("leaves 9 to 11 % for the relaxation, about what the present one loses","leaves 9 to 12 % for the relaxation, about what the present one loses (11 %)")
open('partB.md','w').write(s)
E
cat > s/final.sh <<'E'
# exact check of the complete cover with the final checker, then nothing else
cd ../chk; /usr/bin/time -f "elapsed_s %e kb %M" python check_field.py ../cover/a ../cover/b
E
cat > s/clean.sh <<'E'
# clean.sh DIR PART: the four commands of README.md in the clean folder DIR
P=python; cd $1
case $2 in
1) /usr/bin/time -f "elapsed_s %e kb %M" $P check_field.py cert/c cert/d;;
2) /usr/bin/time -f "elapsed_s %e kb %M" $P check_dressed.py cert/a cert/b;;
3) /usr/bin/time -f "elapsed_s %e kb %M" $P test_dressed.py test_data; echo "== test_field"; /usr/bin/time -f "elapsed_s %e kb %M" $P test_field.py test_data_field;;
esac
E
cat HOME | cut -c1-160; cat HOME | tail -5 | cut -c1-200
~~~~

### 2026-12-24T08:34:52Z tool call: Bash

~~~~
cd HOME ls H6 HOME | head -60; find HOME -maxdepth 3 -name "*6249*" -o -maxdepth 3 -name "*comment*" 2>/dev/null | grep -v withheld | head; grep -n -i "comment\|reply\|issue" BRIEF.md | cut -c1-220 | head -20
~~~~

### 2026-12-24T08:34:59Z output

~~~~
('M', 0, 0) 212.384273
('M', 0, 1) 195.473432
('M', 1, 0) 195.473432
('M', 1, 1) 212.384273
('P', 0, 0) 12.000003
('P', 0, 1) 8.000004
('P', 1, 0) 8.000004
('P', 1, 1) 12.000003
|a| <= 100/4096: N(O_c)+N(O_s) <= 4.4393
|a| <= 150/4096: N(O_c)+N(O_s) <= 6.0236
|a| <= 170/4096: N(O_c)+N(O_s) <= 6.7254
|a| <= 200/4096: N(O_c)+N(O_s) <= 7.8511
46 blocks, 15476 moments, 9184 independent, t=32s
T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239211 residual 8.2e-05 margin 0.03206 t=36s
REJECTED: NO COMPLETE COVER
1 products and commutators, largest error 0
2 symmetry orbits, largest error 2.1e-17; spin relations 5.4e-17; mean |<m>| 0.002, max 1.000
3 smallest value of 180 energy-entropy expressions / <B+B> in free thermal states 2.09e-02; at T = 20 with the best z_j 1.05e-03 T
4 ring of 4 |S - H - formula|/eps^2 at eps = .04, .02: 4.74e+00 1.17e+00
4 open 2x2 |S - H - formula|/eps^2 at eps = .04, .02: 4.24e+00 1.05e+00
5 norm bounds hold; largest ratio norm/bound 1.000; total bound at 200/4096: 7.8511
6 k_0.25_0.275_1_2.npz kappa - 16 T/pi = 0.050294
6 unchanged -> kappa - 16 T/pi = 0.050294
6 x changed -> kappa - 16 T/pi = 1.041497
6 block index out of range -> rejected (Bad: block)
6 one vector z_j set to 0 -> kappa - 16 T/pi = 0.319867
6 one entry changed -> kappa - 16 T/pi = 0.738890
6 another amplitude -> kappa - 16 T/pi = 4.009643
6 amplitude outside the range -> rejected (Bad: a)
6 amplitude as a float -> rejected (Bad: a)
6 wider cell above -> kappa - 16 T/pi = 0.555012
6 hotter cell -> kappa - 16 T/pi = 0.106643
6 no lower end -> rejected (Bad: block)
6 float matrix -> rejected (Bad: R1_0)
6 huge entry -> rejected (Bad: R1_0)
6 matrix doubled -> kappa - 16 T/pi = 349.961880
6 multipliers dropped -> kappa - 16 T/pi = 45.497463
6 NaN cell -> rejected (ValueError: cannot convert NaN to integer ratio)
6 squares of two corners exchanged -> kappa - 16 T/pi = 10.822477
7 complete -> angular part: N <= 6.370 for |a| = 160/4096, allowed 9.584
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.030928; decay exponent at least lambda/4 = 0.257732 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
7 order of the files -> angular part: N <= 6.370 for |a| = 160/4096, allowed 9.584
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.030928; decay exponent at least lambda/4 = 0.257732 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
7 gap in mu -> rejected: NO COMPLETE
[... 534 characters omitted ...]
 open cell -> not closed: mu [1,4]
rejected: NO COMPLETE COVER
7 open cell covered by others -> not closed: mu [0,2]
angular part: N <= 6.370 for |a| = 160/4096, allowed 9.584
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.030928; decay exponent at least lambda/4 = 0.257732 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
7 small bounds, T = 0.25, a = 200 -> angular part: N <= 7.851 for |a| = 200/4096, allowed 8.418
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.100000; decay exponent at least lambda/4 = 0.275000 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
7 small bounds, T = 0.2, a = 200 -> rejected: angular part
7 no cells -> rejected: exactly one strip and one amplitude needed
ALL TESTS PASSED
Example (small set, minutes on one core; `gen.cpp` must be compiled to `gen` first):

    python cellrun5.py conf_test.json out -144 ".25,.275,1,2,.25,1.5" 2 300

The large set needs about 3 GB and between 32 and 74 minutes per cell on one core. The cells were started from the state of a neighbouring cell. A new run gives other numbers in the last digits.
~~~~

### 2026-12-24T08:35:01Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:35:59Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('test_field.py').read()
head='''#!/usr/bin/env python3
"""Tests of the parts of check_field.py that differ from check_dressed.py.   usage: test_field.py CERTDIR   (ops.json and one f_*.npz with one vertex, mu_up != mu_down)
1 the reduction of spin >= 2 against the average P with weight 1+3cos, in a polarised free-fermion state;  2 energy-entropy expressions and squares are >= 0 in
polarised thermal states, for both spins, and a wrong chemical potential is noticed;  3 altered files are rejected or give another bound;  4 altered operators are
rejected;  5 made-up lists of cells: only complete covers with one strip, one amplitude and all bounds below 16T/pi are accepted."""
import sys,os,io,contextlib,random,json,glob,numpy as np
D=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.argv=['x']; import check_field as ck
F=ck.F; random.seed(3); rng=np.random.default_rng(3); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons; NM=len(mons)
'''
i=s.index("def green("); j=s.index("# 1\n"); defs=s[i:j]
import re
k=s.index("if PART in('','12'):"); m=s.index("# 3\ndef run"); body=s[k:m].split('\n')[2:]; body='\n'.join(l[2:] for l in body)
tail='''# 3
import tempfile,shutil
fn=glob.glob(D+'/f_*.npz'); assert len(fn)==1; Z=dict(np.load(fn[0])); assert len(Z['vertices'])==1 and Z['vertices'][0,0]!=Z['vertices'][0,1]
def cell(change=None):
  z=dict(Z); t=tempfile.mkdtemp()
  if change: change(z)
  np.savez(t+'/f.npz',**z)
  try: r=ck.cell(t+'/f.npz',BL,ST,Q,full); return ' '.join('%.6f'%v for _,v in r[4])
  except (ck.Bad,ValueError,KeyError) as e: return 'rejected (%s: %s)'%(type(e).__name__,e)
  finally: shutil.rmtree(t)
def put(name,f):
  def g(z): a=z[name].copy(); r=f(a); z[name]=a if r is None else r
  return g
def inc(ix,v):
  def f(a): a[ix]+=v
  return f
def spins(a): a[:,2]=1-a[:,2]
def noD(z): z['unbounded']=np.zeros(0,np.int64)
def both(*l):
  def g(z):
    for f in l: f(z)
  return g
ref=cell(); print('3 unchanged ->',ref); need_=lambda n,r,rej: (print('3',n,'->',r,flush=True),(r.startswith('rejected') if rej else r!=ref) or sys.exit('TEST FAILED: '+n))
need_('unbounded in all directions',cell(lambda z:z.update(unbounded=np.arange(4))),1); need_('unbounded the wrong way',cell(lambda z:z.update(unbounded=np.array([0]))),1); need_('spin labels exchanged',cell(put('eblocks',spins)),1)
need_('spin labels exchanged, bounded cell',cell(both(put('eblocks',spins),noD)),0); need_('vertex moved by (3,3)',cell(put('vertices',inc((0,slice(None)),3000))),0); need_('mu_up and mu_down exchanged',cell(put('vertices',lambda a:a[:,::-1].copy())),0)
need_('vertices as floats',cell(put('vertices',lambda a:a/1000.)),1); need_('vertex far away',cell(put('vertices',inc((0,0),10**6))),1); need_('one vector entry changed',cell(put('E0',inc((0,0,0),1<<33))),0); need_('one square entry changed',cell(put('R0_0',inc((0,0,0),1<<32))),0)
need_('one multiplier changed',cell(put('lam0',inc(0,1<<32))),0); need_('multipliers missing',cell(lambda z:z.pop('lam1')),1); need_('spin label 2',cell(put('blocks0',inc((0,1),2))),1); need_('spin label 1 on a block that is the same for both spins',cell(lambda z:z.update(blocks0=np.array([[next(i for i,e in enumerate(BL) if not e['two']),1]]))),1)
need_('huge entry',cell(put('R0_0',inc((0,0,0),1<<50))),1); need_('another amplitude',cell(lambda z:z.update(a=np.array(-100))),0); need_('amplitude outside the range',cell(lambda z:z.update(a=np.array(-300))),1); need_('strip reversed',cell(put('strip',lambda a:a[::-1].copy())),1); need_('NaN strip',cell(put('strip',lambda a:a*np.nan)),1)
# 4
O=json.load(open(D+'/ops.json')); eb=next(b for b in O['blocks'] if b['kind']=='eeb'); tr=next(b for b in O['blocks'] if b['name']=='p1')
def ops(b,op,**kw):
  sv=(list(ck.mons),dict(ck.ids),dict(ck.memo)); t=tempfile.mkdtemp(); json.dump(dict(U=kw.get('U',8),blocks=[dict(b,ops=[op])],stationary=kw.get('st',[])),open(t+'/ops.json','w'))
  try:
    with contextlib.redirect_stderr(io.StringIO()): ck.load_ops(t); return 'accepted'
  except ck.Bad as e: return 'rejected (%s)'%e
  finally: shutil.rmtree(t); ck.mons[:]=sv[0]; ck.ids.clear(); ck.ids.update(sv[1]); ck.memo.clear(); ck.memo.update(sv[2])
E8=dict(eb,H=[[0,1]]); cu=[1,0,0,0]; r4=[('c_up',ops(E8,[[1,[cu]]]),0),('c+_d c_d c_u on three sites, spin 1/2 and 3/2',ops(E8,[[1,[[0,1,0,0],[1,1,1,0],[1,0,2,0]]]]),1),('sum_s c+_s c_s c_u, spin 1/2',ops(E8,[[1,[[0,1,0,0],[1,1,1,0],[1,0,2,0]]],[1,[[0,0,0,0],[1,0,1,0],[1,0,2,0]]]]),0),
 ('c_d as a lowering operator of spin up',ops(E8,[[1,[[1,1,0,0]]]]),1),('n_u - n_d as a spin 0 square',ops(dict(E8,kind='sos'),[[1,[[0,0,0,0],[1,0,0,0]]],[-1,[[0,1,0,0],[1,1,0,0]]]]),1),('c_u c_u, spin 1',ops(dict(E8,kind='sos'),[[1,[cu,[1,0,1,0]]]]),0),('c+_d c+_d c_u, 2S_z = -3',ops(dict(E8,kind='sos'),[[1,[[0,1,0,0],[0,1,1,0],cu]]]),1),('U = 7',ops(E8,[[1,[cu]]],U=7),1),('stationarity of c+_u c_d',ops(E8,[[1,[cu]]],st=[[[0,0,0,0],[1,1,1,0]]]),1)]
for n,r,rej in r4: print('4',n,'->',r); assert r.startswith('rejected')==bool(rej),n
d=ck.dressed(8); assert not any(ck.lower(p) or ck.lower(ck.flips(p)) for p in d); b=dict(d[1]); k=next(k for k in b if any(a&1 for a in k[0])); b[k]+=1; assert ck.lower(b) or ck.lower(ck.flips(b)); print('4 the parts of Q are singlets, an altered one is not')
# 5
Hs=F(2); ms=[F(-1),F(1,4),F(3,4),F(5,4),F(7,4),F(9,4),F(3),F(4)]; T1,T2=F(1,4),F(319,1000); G=[([(m+Hs,m-Hs) for m in (a,b)],[],True) for a,b in zip(ms,ms[1:])]+[([(F(1),F(-3))],[0,2],True)]+[([(F(u),F(d))],[1,2],False) for u,d in ((1,-2),(2,-1),(3,0),(4,1),(5,2))]
import angular; nb={}
def V(l,k=1.24,a=-160,t=(T1,T2),mod=None):
  done=[[t,a,v,d,[(T,F(k).limit_denominator(10**6)) for _ in v for T in t],s] for v,d,s in l]
  if mod: mod(done)
  o=io.StringIO()
  try:
    with contextlib.redirect_stdout(o): ck.verdict(done)
    return 'ACCEPTED' if 'ACCEPTED' in o.getvalue() else 'none'
  except ck.Bad as e: return 'rejected: %s'%e
def T_(n,r,ok): print('5',n,'->',r,flush=True); assert (r=='ACCEPTED')==ok,n
T_('the 13 cells',V(G),True); T_('other order',V(G[::-1]),True); r=[V(G[:i]+G[i+1:]) for i in range(13)]; print('5 one cell left out: accepted',sum(x=='ACCEPTED' for x in r),'of 13'); assert 'ACCEPTED' not in r
e=F(1,10**4); sh=lambda i,du,dd:[(([(u+du,w+dd) for u,w in v]) if j==i else v,d,s) for j,(v,d,s) in enumerate(G)]
T_('quadrant q2 moved up by 1e-4 in mu_up',V(sh(9,e,0)),False); T_('the same cell moved down (larger)',V(sh(9,-e,0)),True); T_('strip s4 lowered by 1e-4 in h',V(sh(3,-e,e)),False); T_('half-infinite cell moved down by 1e-4',V(sh(7,-e,-e)),False)
T_('strips without the mirrored vertices',V([(v,d,False) for v,d,s in G]),False); T_('quadrants without unbounded directions',V([(v,[],s) for v,d,s in G]),False)
def one(i,v): 
  def f(d): d[i][4][0]=(d[i][4][0][0],v)
  return f
T_('one bound at 16T/pi',V(G,mod=one(3,F(12733,10000))),False); T_('one bound 0',V(G,mod=one(8,F(0))),False); T_('one bound negative',V(G,mod=one(8,F(-1))),False)
T_('one cell with another amplitude',V(G,mod=lambda d:d[4].__setitem__(1,-150)),False); T_('one cell with another strip',V(G,mod=lambda d:d[4].__setitem__(0,(T1,F(3,10)))),False); T_('strip ends at 0.3',V(G,t=(T1,F(3,10))),False); T_('no cells',V([]),False); T_('T = 0.2, a = 200, small bounds: angular part',V(G,k=.9,a=200,t=(F(1,5),T2)),False)
print('ALL TESTS PASSED')
'''
open('test_field.py','w').write(head+defs+body.rstrip()+'\n'+tail)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 119 python test_field.py ../t/asym 2>&1 | grep -v "  block" | cut -c1-200
~~~~

### 2026-12-24T08:36:58Z output

~~~~
Traceback (most recent call last):
  File "HOME", line 22, in <module>
    if PART in('','12'):
       ^^^^
NameError: name 'PART' is not defined
~~~~

### 2026-12-24T08:37:01Z tool call: Bash

~~~~
cd HOME sed -n 10,58p test_field.py | cut -c1-150
~~~~

### 2026-12-24T08:37:01Z output

~~~~
def mean(m,gu,gd,c=1.):
  """<c+_P c_Q> in the state with <c+_u c_u>=gu, <c+_d c_d>=gd turned about the y axis by the angle with cosine c"""
  P,Q_=m; k=len(P)
  if k!=len(Q_): return 0.
  if not k: return 1.
  C=np.sqrt((1+c)/2); S=np.sqrt(max(0,(1-c)/2)); u=np.array([[C,-S],[S,C]]); G=np.empty((k,k))
  for i,p in enumerate(P):
    for j,q in enumerate(Q_): d=((p>>8)-(q>>8),((p>>1)&127)-((q>>1)&127)); a,b=p&1,q&1; G[i,j]=u[a,0]*u[b,0]*gu[d]+u[a,1]*u[b,1]*gd[d]
  return np.linalg.det(G)*(-1)**(k*(k-1)//2)
x,w=np.polynomial.legendre.leggauss(8)
def means(T,mu,md):
  gu,gd=green(T,mu),green(T,md); E=np.array([mean(m,gu,gd) for m in mons]); return E,gu,gd
if PART in('','12'):
  BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons
  # 1
E,gu,gd=means(.5,.7,-1.5); ks=random.sample(range(len(mons)),2500); PE={k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in ks}
e1=max(abs(PE[k]-sum(float(b)*PE[i] for i,b in full[k].items())) for k in ks); e0=max(abs(E[k]-sum(float(b)*E[i] for i,b in full[k].items())) for k in
# 2, U = 8 does not enter the means: for free fermions use the commutator without U.  Rebuild with comH at U = 0 for the energy-entropy blocks
ops=[b for b in json.load(open(D+'/ops.json'))['blocks'] if b['kind']=='eeb']; eb=[e for e in BL if e['kind']=='eeb']; n0=len(mons)
for b,e in zip(ops,eb): g=[h[0] for h in b['H']]; chi=[h[1] for h in b['H']]; o=[ck.poly(p) for p in b['ops']]; e['C0']=ck.pairs([ck.adj(p) for p in o
def val(v): return sum(float(F(int(q),1<<(2*ck.SH+ck.QB)))*E[k] for k,q in enumerate(v) if q)
lo=9.; bad=9.; cnt=0
for T,mu,md in((.25,1.,-2.),(.319,5.,0.),(.6,-3.,2.)):
  E,gu,gd=means(T,mu,md)
  for e in eb:
    for s,m in((0,mu),(1,md)):
      sv=(e['C'],e['F']['C']); e['C'],e['F']['C']=e['C0'],e['C0F']
      for _ in range(3):
        R=np.rint(rng.normal(size=(1,1,e['n']))*2.**(ck.SH-3)).astype(np.int64); L=[]
        for x0 in (F(-6),F(-4),F(-2),F(0),F(2),F(4),F(6)): L.append(val(ck.eeb(e,s,R,x0,F(T).limit_denominator(1000),F(m),len(mons)))); 
        lo=min(lo,min(L)); bad=min(bad,min(val(ck.eeb(e,s,R,x0,F(T).limit_denominator(1000),F(m)-6*e['ch'],len(mons))) for x0 in (F(-2),F(0),F(2)))); 
      e['C'],e['F']['C']=sv
sq=min(val(ck.contract(ck.part(e,'G',s),ck.gram(np.rint(rng.normal(size=(1,e['n']))*2.**(ck.SH-3)).astype(np.int64))*ck.QC,len(mons))) for e in BL for
print('2 %d vectors: smallest energy-entropy value %.2e (chemical potential shifted by 6: %.2e); smallest square %.2e'%(cnt,lo,bad,sq)); assert lo>-1e
# 3
import tempfile,shutil
fn=glob.glob(D+'/f_*.npz'); assert len(fn)==1; Z=dict(np.load(fn[0])); assert len(Z['vertices'])==1 and Z['vertices'][0,0]!=Z['vertices'][0,1]
def cell(change=None):
  z=dict(Z); t=tempfile.mkdtemp()
  if change: change(z)
  np.savez(t+'/f.npz',**z)
  try: r=ck.cell(t+'/f.npz',BL,ST,Q,full); return ' '.join('%.6f'%v for _,v in r[4])
  except (ck.Bad,ValueError,KeyError) as e: return 'rejected (%s: %s)'%(type(e).__name__,e)
  finally: shutil.rmtree(t)
def put(name,f):
  def g(z): a=z[name].copy(); r=f(a); z[name]=a if r is None else r
  return g
def inc(ix,v):
  def f(a): a[ix]+=v
~~~~

### 2026-12-24T08:37:06Z tool call: Bash

~~~~
cd HOME sed -i '22,23d' test_field.py; sed -i 's/^  # 1$/# 1/' test_field.py; sed -n 20,24p test_field.py | cut -c1-80; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; (time nice -n 10 timeout 119 python test_field.py ../t/asym 2>&1 | grep -v "  block" | cut -c1-220) 2>&1 | grep -v "^user\|^sys"; ssh server3 'cd HOME date; grep -h "EXACT\|PASSED\|FAILED\|EXIT\|stopped" log/[ABC].log | cut -c1-60'
~~~~

### 2026-12-24T08:39:06Z output

~~~~
def means(T,mu,md):
  gu,gd=green(T,mu),green(T,md); E=np.array([mean(m,gu,gd) for m in mons]); retu
# 1
E,gu,gd=means(.5,.7,-1.5); ks=random.sample(range(len(mons)),2500); PE={k:sum(wi
e1=max(abs(PE[k]-sum(float(b)*PE[i] for i,b in full[k].items())) for k in ks); e
1 spin reduction: 531 of 2500 monomials reduced, error in P(state) 8.3e-17, in the state itself 1.1e-01
2 108 vectors: smallest energy-entropy value 1.33e-04 (chemical potential shifted by 6: -5.00e+00); smallest square 3.04e-03
3 unchanged -> 1.196527 1.193582
3 unbounded in all directions -> rejected (Bad: unbounded direction)
3 unbounded the wrong way -> rejected (Bad: unbounded direction)
3 spin labels exchanged -> rejected (Bad: unbounded direction)
3 spin labels exchanged, bounded cell -> 44.569787 43.483760
3 vertex moved by (3,3) -> 15.178211 15.175285
3 mu_up and mu_down exchanged -> 15.289408 15.286472
3 vertices as floats -> rejected (Bad: vertices)
3 vertex far away -> rejected (Bad: vertices)
3 one vector entry changed -> 60.368637 58.800897
3 one square entry changed -> 2.364436 1.193582

real	1m59.104s
Thu Dec 24 08:41:41 AM UTC 2026
EXACT f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.
PASSED s5 margin 0.02983
EXACT f_s7.npz T [0.25,0.319] vertices (5,1) (6,2) unbounded
PASSED s7 margin 0.06240
~~~~

### 2026-12-24T08:39:10Z agent

~~~~
The 3-series behaves as expected up to the time limit. I'll debug series 4 and 5 separately, since they need no operator load.
~~~~

### 2026-12-24T08:39:12Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('test_field.py').read(); h=s[:s.index("F=ck.F; random.seed(3)")]+"F=ck.F; import tempfile,shutil\n"; open('_t45.py','w').write(h+s[s.index("# 4\nO=json"):])
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; (time nice -n 10 timeout 110 python _t45.py ../t/asym 2>&1 | cut -c1-220) 2>&1 | grep -v "^user\|^sys"; rm _t45.py
~~~~

### 2026-12-24T08:39:14Z output

~~~~
4 c_up -> accepted
4 c+_d c_d c_u on three sites, spin 1/2 and 3/2 -> rejected (not of pure spin)
4 sum_s c+_s c_s c_u, spin 1/2 -> accepted
4 c_d as a lowering operator of spin up -> rejected (charge of an energy-entropy block)
4 n_u - n_d as a spin 0 square -> rejected (not of pure spin)
4 c_u c_u, spin 1 -> accepted
4 c+_d c+_d c_u, 2S_z = -3 -> rejected (spin)
4 U = 7 -> rejected (U)
4 stationarity of c+_u c_d -> rejected (neutral operators only)
4 the parts of Q are singlets, an altered one is not
Traceback (most recent call last):
  File "HOME", line 23, in <module>
    import angular; nb={}
    ^^^^^^^^^^^^^^
  File "HOME", line 10, in <module>
    import check_dressed as ck
ModuleNotFoundError: No module named 'check_dressed'

real	0m2.040s
~~~~

### 2026-12-24T08:39:19Z agent

~~~~
`angular.py` imports the first checker, which my work folder lacked. The final cover check would have hit the same error, so it's good this showed up now.
~~~~

### 2026-12-24T08:39:21Z tool call: Bash

~~~~
cd HOME cp ../../H6/release/check_dressed.py .; cmp angular.py ../../H6/release/angular.py && python3 - <<'E'
s=open('test_field.py').read(); h=s[:s.index("F=ck.F; random.seed(3)")]+"F=ck.F; import tempfile,shutil\n"; open('_t45.py','w').write(h+s[s.index("# 5\nHs"):])
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; (time nice -n 10 timeout 110 python _t45.py ../t/asym 2>&1 | cut -c1-220) 2>&1 | grep -v "^user\|^sys"; rm _t45.py
~~~~

### 2026-12-24T08:39:28Z output

~~~~
5 the 13 cells -> ACCEPTED
5 other order -> ACCEPTED
5 one cell left out: accepted 0 of 13
5 quadrant q2 moved up by 1e-4 in mu_up -> rejected: NO COMPLETE COVER
5 the same cell moved down (larger) -> ACCEPTED
5 strip s4 lowered by 1e-4 in h -> ACCEPTED
Traceback (most recent call last):
  File "HOME", line 23, in <module>
    T_('quadrant q2 moved up by 1e-4 in mu_up',V(sh(9,e,0)),False); T_('the same cell moved down (larger)',V(sh(9,-e,0)),True); T_('strip s4 lowered by 1e-4 in h',V(sh(3,-e,e)),False); T_('half-infinite cell moved down b
                                                                                                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "HOME", line 20, in T_
    def T_(n,r,ok): print('5',n,'->',r,flush=True); assert (r=='ACCEPTED')==ok,n
                                                           ^^^^^^^^^^^^^^^^^^^
AssertionError: strip s4 lowered by 1e-4 in h

real	0m6.610s
~~~~

### 2026-12-24T08:39:37Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('test_field.py').read(); a="T_('strip s4 lowered by 1e-4 in h',V(sh(3,-e,e)),False);"; assert s.count(a)==1
s=s.replace(a,"T_('strip s3 lowered by 1e-4 in h (its point mu = 1, h = 2 is needed)',V(sh(2,-e,e)),False); T_('strip s4 lowered by 1e-4 in h (the quadrants cover h >= 1.75 there)',V(sh(3,-e,e)),True); T_('strip s4 lowered by 0.2501 in h',V(sh(3,-F(2501,10**4),F(2501,10**4))),False);"); open('test_field.py','w').write(s)
h=s[:s.index("F=ck.F; random.seed(3)")]+"F=ck.F; import tempfile,shutil\n"; open('_t45.py','w').write(h+s[s.index("# 5\nHs"):])
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 110 python _t45.py ../t/asym 2>&1 | cut -c1-220; rm _t45.py; ssh server3 'cd HOME date; grep -h "PASSED\|FAILED\|EXIT\|stopped\|VERTEX" log/[ABC].log | grep -v "VERTEX s[57]" | cut -c1-190'
~~~~

### 2026-12-24T08:39:44Z output

~~~~
5 the 13 cells -> ACCEPTED
5 other order -> ACCEPTED
5 one cell left out: accepted 0 of 13
5 quadrant q2 moved up by 1e-4 in mu_up -> rejected: NO COMPLETE COVER
5 the same cell moved down (larger) -> ACCEPTED
5 strip s3 lowered by 1e-4 in h (its point mu = 1, h = 2 is needed) -> rejected: NO COMPLETE COVER
5 strip s4 lowered by 1e-4 in h (the quadrants cover h >= 1.75 there) -> ACCEPTED
5 strip s4 lowered by 0.2501 in h -> rejected: NO COMPLETE COVER
5 half-infinite cell moved down by 1e-4 -> rejected: NO COMPLETE COVER
5 strips without the mirrored vertices -> rejected: NO COMPLETE COVER
5 quadrants without unbounded directions -> rejected: NO COMPLETE COVER
5 one bound at 16T/pi -> rejected: NO COMPLETE COVER
5 one bound 0 -> rejected: NO COMPLETE COVER
5 one bound negative -> rejected: NO COMPLETE COVER
5 one cell with another amplitude -> rejected: exactly one strip and one amplitude needed
5 one cell with another strip -> rejected: exactly one strip and one amplitude needed
5 strip ends at 0.3 -> rejected: NO COMPLETE COVER
5 no cells -> rejected: exactly one strip and one amplitude needed
5 T = 0.2, a = 200, small bounds: angular part -> rejected: angular part
ALL TESTS PASSED
Thu Dec 24 08:42:19 AM UTC 2026
PASSED s5 margin 0.02983
VERTEX s4 T 0.25 (3.25,-0.75) primal/dual 1.25439/1.25099 bound 1.25099 + 5/3*0.00332 margin 0.01671 t 228
VERTEX s4 T 0.25 (3.75,-0.25) primal/dual 1.23961/1.23491 bound 1.23491 + 5/3*0.00280 margin 0.03366 t 364
VERTEX s4 T 0.319 (3.25,-0.75) primal/dual 1.24821/1.24365 bound 1.24365 + 5/3*0.00263 margin 0.37662 t 500
VERTEX s4 T 0.319 (3.75,-0.25) primal/dual 1.23362/1.22907 bound 1.22907 + 5/3*0.00291 margin 0.39074 t 638
PASSED s7 margin 0.06240
VERTEX s3 T 0.25 (2.75,-1.25) primal/dual 1.25063/1.25021 bound 1.25021 + 5/3*0.00115 margin 0.02111 t 234
VERTEX s3 T 0.25 (3.25,-0.75) primal/dual 1.24441/1.24375 bound 1.24375 + 5/3*0.00127 margin 0.02737 t 371
VERTEX s3 T 0.319 (2.75,-1.25) primal/dual 1.24551/1.24522 bound 1.24522 + 5/3*0.00127 margin 0.37733 t 508
VERTEX s3 T 0.319 (3.25,-0.75) primal/dual 1.23953/1.23906 bound 1.23906 + 5/3*0.00151 margin 0.38307 t 648
VERTEX q2 T 0.25 (2,-1) primal/dual 1.22077/1.21723 bound 1.21723 + 5/3*0.00222 margin 0.05231 t 103
VERTEX q2 T 0.319 (2,-1) primal/dual 1.20730/1.20222 bound 1.20222 + 5/3*0.00136 margin 0.42017 t 130
PASSED q2 margin 0.05297
~~~~

### 2026-12-24T08:39:48Z agent

~~~~
All geometry tests pass, and the narrow pilot quadrant (2,-1) improved to 1.2203. While s2, s1 and s6 run, I'll draft the comment for the issue, starting from the text that was posted.
~~~~

### 2026-12-24T08:39:49Z tool call: Bash

~~~~
ls -R HOME | head -30; f=$(ls HOME HOME HOME 2>/dev/null | head -1); echo "$f"; cat "$f" 2>/dev/null | head -90
~~~~

### 2026-12-24T08:39:50Z tool call: Bash

~~~~
cat HOME | head -80; grep -n -i "style\|word\|plain\|tone" HOME | cut -c1-250 | head -20
~~~~

### 2026-12-24T08:39:50Z output

~~~~
HOME
H6.md
H6.title.txt
HOME
Problem: PC-4354 Thermodynamic d-wave pairing and stripe order in the pure square-lattice Hubbard model, block H6 (https://openrsi.foundation/openrsi-physics/#commons/p/PC-4354)

Result: For the square-lattice Hubbard model with t = 1 and U = 8 on periodic L×L lattices, L even, there are constants C and η > 1/4, independent of L, density and position, such that |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) for all T ≥ 0.25. This holds in the Gibbs state at fixed total particle number N (all values of S_z), for every N, so also at density 7/8, and in the grand canonical state for every chemical potential. At fixed N the constant C is not explicit.

Which open part does this address?: Block H6, both named targets: T = 0.35 and T = 0.25. For sectors with N_↑ and N_↓ both fixed, T = 0.25 stays open.

Earlier submissions this builds on: https://github.com/OpenRSI-Foundation/physics-commons/issues/5393 (T ≥ 0.29649). We use its gauge step, the split into a radial and an angular part, its heat-flow bound of the angular part, and its bound 16/π² on the kinetic energy for T ≥ 0.319. https://github.com/OpenRSI-Foundation/physics-commons/issues/5449 (T ≥ 0.28470) was read for comparison. New here: (1) a second, local two-body rotation, which lets the electrons respond to the twist and lowers its cost; (2) the energy-entropy inequality of thermal states in a matrix form with finitely many nodes, which brings the temperature into the bound; (3) certificates that hold on wide cells in temperature and chemical potential; (4) the argument for fixed particle number. The class of states is smaller than in the two earlier results: both also cover sectors with fixed numbers of up and down electrons, and ours does not. There 0.28470 of #5449 remains the best result we know.

Claim: full solution (both targets of the block, T = 0.35 and T = 0.25, in the grand canonical ensemble and at fixed total particle number; sectors with N_↑ and N_↓ both fixed are not covered)

Checker verdict: no checking program for this block (the Lean checker attached to PC-4354 tests a different statement). Our own exact integer checker accepts all certificates (`check_output.txt`). Its verdict: "ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there".

Materials: https://github.com/PERSON/hubbard-2d-certificates/tree/v4/H06-pair-decay-temperature

- `proof.md`: the proof, with a table of what each part rests on. Section 1: the two rotations. Section 2: angular part. Sections 3 and 4: inequalities and certificates. Section 5: fixed particle number. Appendix
[... 2323 characters omitted ...]
rix entry of the operator sets with separate code and recomputed the bounds of all eight final certificates with its own programs (they agree within 7·10⁻⁴; the smallest margin is 0.023). They found no false statement in the result. Repairs they asked for, all made: a commutator term that must stay in the interpolated Hamiltonian; the average over shifted grids and an explicit norm bound in the angular part; the estimate of the higher orders of the rotation; another rotation angle for T ≥ 0.319; a program restricted to what the text proves; several steps at fixed N written out. The bound was not tested against a true thermal state at U = 8 on a large lattice.
- The proof is written, not formalized in Lean.

Confirmation:
- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

Credit consent:
- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
~~~~

### 2026-12-24T08:39:50Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:39:55Z agent

~~~~
I'll write the comment once the final numbers exist. Checking production.
~~~~

### 2026-12-24T08:39:57Z tool call: Bash

~~~~
ssh server3 'cd HOME date; grep -h "PASSED\|FAILED\|EXIT\|stopped\|rror" log/[ABC].log | cut -c1-190; ls cover/chk | grep lock; for q in A B C; do tail -1 log/$q.log | cut -c1-120; done'; ls HOME
~~~~

### 2026-12-24T08:39:57Z output

~~~~
Thu Dec 24 08:42:32 AM UTC 2026
PASSED s5 margin 0.02983
PASSED s7 margin 0.06240
PASSED q2 margin 0.05297
low.lock
q2.lock
s3.lock
s4.lock
s5.lock
s7.lock
worst margin 0.01671
worst margin 0.02111
  run 150 iterations, primal 1.252021 dual 1.251330 pr 1.1e-04 dr 8.4e-06 sig 0.75, nnz 3M, factor 0s, total 7s
appB.md
build.py
edits.py
log_new.md
section6.md
~~~~

### 2026-12-24T08:40:03Z agent

~~~~
While these finish, I'll write the issue comment as a template that the build script fills from the checker output, then dry-run the whole build with the cells that exist.
~~~~

### 2026-12-24T08:40:19Z tool call: Bash

~~~~
cd HOME cat > comment.md <<'E'
**Update: the result now holds in every sector of fixed N_↑ and N_↓.** This closes the gap that we named above ("For sectors with N_↑ and N_↓ both fixed, T = 0.25 stays open").

**Stronger statement.** For the square-lattice Hubbard model with t = 1 and U = 8 on periodic L×L lattices, L even, there are constants C and η > 1/4 such that |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) for all T ≥ 0.25, all L, all i, j and all particle numbers N_↑ and N_↓, equal or not, in the Gibbs state on the sector (N_↑, N_↓). C does not depend on L, N_↑ or N_↓. Averaging over sectors gives the statements above at fixed N and in the grand canonical state, now also with a magnetic field along z.

In these sectors the best earlier threshold was T ≥ 0.28470 of #5449.

**What is new**

- Section 6 of `proof.md`: a component of the limit state has one chemical potential for each spin. The certificates use no spin symmetry except rotations about the z axis.
- `cert/c`, `cert/d`: 13 cells that cover all pairs (μ_↑, μ_↓) for 0.25 ≤ T ≤ 0.319. The largest cost at T = 0.25 is @@WORST@@; 1.2732 is needed.
- `check_field.py`: exact checker (integers and rational polygons), about @@MIN@@ minutes on one core. Verdict: "@@ACC@@"
- `test_field.py`: altered certificates, altered operators and incomplete covers. All are rejected or change the bound.
- Appendix B: a second proof for |N_↑ − N_↓| ≤ 1 that needs only the certificates of the first version.

Materials: LINK

**Not proved:** a value of C at fixed particle numbers (the proof there is by compactness; #5393 and #5449 obtain theirs by estimates without a limit); the exponent 1/4 at any T below 0.25; anything about a transition temperature. The guaranteed exponent is only slightly above 1/4 (at least 0.2505).

**Checks.** The new proof was derived again by a separate AI agent, which found it correct and asked for four repairs in the text and the program, all made. @@AGENT3C@@ No human expert has checked it, and it is not formalized in Lean.
E
cat >> build.py <<'E'
c=open(W+'/pack/comment.md').read(); acc=next(l for l in out.splitlines() if l.startswith('ACCEPTED')).split('; decay')[0]+'; decay'+next(l for l in out.splitlines() if l.startswith('ACCEPTED')).split('; decay')[1]
A3=open(W+'/pack/agent3.txt').read().split('\n') if os.path.exists(W+'/pack/agent3.txt') else None
c=c.replace('@@WORST@@','%.4f'%(np.ceil(worst*1e4)/1e4)).replace('@@MIN@@','%.0f'%float(t[1])).replace('@@ACC@@',acc).replace('@@AGENT3C@@',A3[1] if A3 else 'The 13 new certificates have so far been checked by our own program only.'); assert '@@' not in c; open(W+'/pack/COMMENT_6249.md','w').write(c)
s=open(R+'/README.md').read(); s=s.replace('| The 13 new certificates | @@AGENT3@@ | |',A3[0] if A3 else '| The 13 new certificates | nobody yet | checked by `check_field.py` only |'); assert '@@' not in s; open(R+'/README.md','w').write(s); assert '@@' not in open(R+'/proof.md').read()
E
mkdir -p SCRATCH 2>/dev/null; python3 - <<'E'
# dry run with a made-up checker output, into another folder; nothing of it is kept
import re,os
W=os.path.expanduser('HOME'); s=open(W+'/pack/build.py').read()
s=s.replace("R=W+'/release'","R=W+'/dry/release'").replace("W+'/pack/check_output_field.txt'","W+'/dry/out.txt'").replace("W+'/pack/COMMENT_6249.md'","W+'/dry/c.md'").replace("for f in ('check_output_field.txt','test_output_field.txt'): shutil.copy(W+'/pack/'+f,R)","")
s=s.replace("for d,o in (('c','a'),('d','b')): shutil.copytree(W+'/cover/'+o,R+'/cert/'+d)","")
os.makedirs(W+'/dry',exist_ok=True); open(W+'/dry/b.py','w').write(s)
V={'s1':'(1,-3) (2.25,-1.75)','s2':'(2.25,-1.75) (2.75,-1.25)','s3':'(2.75,-1.25) (3.25,-0.75)','s4':'(3.25,-0.75) (3.75,-0.25)','s5':'(3.75,-0.25) (4.25,0.25)','s6':'(4.25,0.25) (5,1)','s7':'(5,1) (6,2)','low':'(1,-3)','q1':'(1,-2)','q2':'(2,-1)','q3':'(3,0)','q4':'(4,1)','q5':'(5,2)'}
o=''.join('f_%s.npz T [0.25,0.319] vertices %s unbounded [] %s a = -160/4096 kappa <= %s residual 1e-3 margin 0.1 t=1s\n'%(n,v,'both spins alike' if n[0] in 'sl' else '',' '.join(['1.111111']*4 if n[0]=='s' else ['1.222222']*2)) for n,v in V.items())
open(W+'/dry/out.txt','w').write(o+'angular part: N <= 6 for x\nACCEPTED: 0 < kappa ... lambda = 1.014000; decay exponent at least lambda/4 = 0.2535 there\nfor T >= 0.319, with\nelapsed 11.2 min, 1.0 GB\n')
E
cd ../dry && python b.py && grep -n "^## " release/proof.md && sed -n '/^There are 13 cells\|^subtracts all/,/^So ω/p' release/proof.md | head -5; grep -n "| \`s1\`\|| \`low\`\|| \`q5\`" release/proof.md; ls release release/search/field | head -60
~~~~

### 2026-12-24T08:40:23Z output

~~~~
private words: []
largest 1.222222 lambda 1.014
Traceback (most recent call last):
  File "HOME", line 42, in <module>
    c=c.replace('@@WORST@@','%.4f'%(np.ceil(worst*1e4)/1e4)).replace('@@MIN@@','%.0f'%float(t[1])).replace('@@ACC@@',acc).replace('@@AGENT3C@@',A3[1] if A3 else 'The 13 new certificates have so far been checked by our own program only.'); assert '@@' not in c; open(W+'/dry/c.md','w').write(c)
                                                                                      ^^^^^^^^^^^
ValueError: could not convert string to float: 'r'
343:| `s1` | (1, -3), (2.25, -1.75) | mirrored vertices | 1.111111, 1.111111 | 1.111111, 1.111111 | `cert/c` |
350:| `low` | (1, -3) | mirrored vertices, all smaller μ_↑, μ_↓ | 1.222222 | 1.222222 | `cert/d` |
355:| `q5` | (5, 2) | all larger μ_↑, all smaller μ_↓ | 1.222222 | 1.222222 | `cert/d` |
release:
README.md
angular.py
cert
check_dressed.py
check_field.py
check_output.txt
log.md
proof.md
requirements.txt
search
test_data
test_data_field
test_dressed.py
test_field.py
test_output.txt

release/search/field:
big.py
build.py
comm.py
conf_B.json
conf_test.json
corner.py
dq.py
dr.py
dr3.py
fastblock.py
gen2.cpp
hrun.py
kms.py
mt.py
pmodel.py
quad.py
solve.py
solve2.py
t1.py
t2.py
t3.py
t4.py
t5.py
val0.py
wcert.py
~~~~

### 2026-12-24T08:40:26Z agent

~~~~
A variable name collision in the build script, easily fixed. Then I'll read the resulting text as a reader would.
~~~~

### 2026-12-24T08:40:29Z tool call: Bash

~~~~
cd HOME sed -i "s/t=re.search(r'elapsed (\[\\\\d.\]+) min, (\[\\\\d.\]+) GB',out)/TM=re.search(r'elapsed ([\\\\d.]+) min, ([\\\\d.]+) GB',out)/; s/(float(t\[1\]),t\[2\])/(float(TM[1]),TM[2])/" edits.py; grep -n "TM" edits.py | cut -c1-200; sed -i "s/'%.0f'%float(t\[1\])/'%.0f'%float(TM[1])/" build.py; cd ../dry; python3 - <<'E'
import os
W=os.path.expanduser('HOME'); s=open(W+'/dry/b.py').read(); s=s.replace("'%.0f'%float(t[1])","'%.0f'%float(TM[1])"); open(W+'/dry/b.py','w').write(s)
E
python b.py && grep -n "^## \|^### B" release/proof.md && diff HOME release/README.md | grep "^>" | cut -c1-420; cat c.md | sed -n 15,22p
~~~~

### 2026-12-24T08:40:30Z tool call: Bash

~~~~
ssh server3 'cd HOME date; grep -h "PASSED\|FAILED\|EXIT\|stopped\|rror" log/[ABC].log | cut -c1-190; ls cover/chk | grep lock | tr "\n" " "'
~~~~

### 2026-12-24T08:40:32Z output

~~~~
31:v=[l for l in out.splitlines() if l.startswith(('angular part','ACCEPTED','for T >='))]; TM=re.search(r'elapsed ([\d.]+) min, ([\d.]+) GB',out)
32:sub('README.md',[("@@VERDICT@@",'\n'.join('    '+l for l in v)),("@@TIME@@",'about %.0f minutes on one core and %s GB'%(float(TM[1]),TM[2]))])
private words: []
largest 1.222222 lambda 1.014
20:## 1. The rotation
79:## 2. The angular part
107:## 3. Local inequalities in the states <.>_b
149:## 4. The certificates
189:## 5. Fixed particle number
303:## 6. Fixed N_↑ and N_↓
367:## 7. What each part rests on
387:## Appendix A. Weights and the angular kernel
418:## Appendix B. Sectors with |N_↑ - N_↓| <= 1 from the certificates of Section 4
426:### B.1 The weight
436:### B.2 The rotation
452:### B.3 Proof of Theorem F'
> # Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, in every sector (N_↑, N_↓)
> Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds
> - in every sector of fixed N_↑ and N_↓, equal or not;
> - at fixed particle number N, for every N (the sum over all S_z);
> - grand canonical, for every chemical potential, also with a field along z (one chemical potential for each spin).
> The constant does not depend on L, on the chemical potentials or on the particle numbers. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed particle numbers the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.
> The first version of this package did not cover the sectors (N_↑, N_↓). Section 6, Appendix B, `check_field.py`, `cert/c` and `cert/d` are new. Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from references to the new parts.
> 
> The proof (`proof.md`) has six parts.
> 6. **Fixed N_↑ and N_↓.** A component has a chemical potential for each spin. A second set of certificates uses no spin symmetry except rotations about z and covers the whole plane of (μ_↑, μ_↓) with 13 cells. Most of it is cheap, because the vectors found without a field keep their quality in a field.
> | Fixed (N_↑,N_↓), unequal numbers included | yes | yes | yes |
> | Constant at fixed N or (N_↑,N_↓) | by estimates without a limit | by estimates without a limit | existence only, by compactness |
> | Cost of the rotation per site, κ | 151/100 | 1.44998 | at most 1.2503 at T = 0.25
[... 2168 characters omitted ...]
arison of Appendix B on a 6-site ring, and the cover with its own inequalities at 28343 rational points |
> | The 13 new certificates | nobody yet | checked by `check_field.py` only |
> - Section 6: a wrong remark on the current operator, the reason why the average over spin rotations respects the identifications of monomials, and an exact test that Q is a spin singlet (agent 2). The author found before the review that the program must test the spin of every operator, and added the test.
> Not checked: the bound against a true thermal state at U = 8 on a large lattice; the averages over grids and Lemma A in numbers; the search code. The numerical tests cannot test the limit argument at fixed particle numbers.
Materials: LINK

**Not proved:** a value of C at fixed particle numbers (the proof there is by compactness; #5393 and #5449 obtain theirs by estimates without a limit); the exponent 1/4 at any T below 0.25; anything about a transition temperature. The guaranteed exponent is only slightly above 1/4 (at least 0.2505).

**Checks.** The new proof was derived again by a separate AI agent, which found it correct and asked for four repairs in the text and the program, all made. The 13 new certificates have so far been checked by our own program only. No human expert has checked it, and it is not formalized in Lean.
~~~~

### 2026-12-24T08:40:33Z output

~~~~
Thu Dec 24 08:43:08 AM UTC 2026
PASSED s5 margin 0.02983
PASSED s7 margin 0.06240
PASSED q2 margin 0.05297
low.lock q2.lock s3.lock s4.lock s5.lock s7.lock
~~~~

### 2026-12-24T08:40:49Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('edits.py').read()
a='sub(\'README.md\',[\n("for T >= 0.25, grand canonical'; assert s.count(a)==1
s=s.replace(a,'sub(\'README.md\',[\n("(η = 0.2505 for all these T together, 0.2545 for T <= 0.319)","(η = 0.2505 for all these T together; for T <= 0.319 "+V[\'LAM4\']+" in every sector, and 0.2545 at fixed N and grand canonical without a field)"),\n("for T >= 0.25, grand canonical')
b="are as before, apart from references to the new parts."; assert s.count(b)==1; s=s.replace(b,"are as before, apart from the statement of the theorem and references to the new parts.")
open('edits.py','w').write(s)
E
cd ../dry && python b.py && sed -n 3p release/README.md | cut -c150-520; cd ../s; grep -n "def table\|def dressed\|amp\|B2\|al2" dq.py dr3.py dr.py | cut -c1-200 | head -30; sed -n 1,25p dq.py | cut -c1-260
~~~~

### 2026-12-24T08:40:49Z output

~~~~
private words: []
largest 1.222222 lambda 1.014
†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together; for T <= 0.319 0.2535 in every sector, and 0.2545 at fixed N and grand canonical without a field). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds
dr3.py:27:def table(m,xy):
dr.py:27:def table(m,xy):
# relaxation test for the dressed operator Q = K_x + 2a[B,J] - a^2[B,[B,H]] (direction average; cross terms between x and y dropped = favourable)
import kms, pickle
from kms import *
def add_(d,p,f=1):
  for c,m in p:
    o={}; norder(tuple(m),1,o)
    for q,v in o.items(): d[q]=d.get(q,0)+f*c*v
  return d
def cann(m):
  a=min(o[2] for o in m); b=min(o[3] for o in m); return tuple((o[0],o[1],o[2]-a,o[3]-b) for o in m)
def dens(b,c):
  """density of [sum of translates of b, sum of translates of c]"""
  sb={o[2:] for _,m in b for o in m}; r={}
  for d in {(q[0]-p[0],q[1]-p[1]) for p in sb for _,m in c for o in m for q in [o[2:]]}:
    for c1_,m1 in b:
      t=tuple((o[0],o[1],o[2]+d[0],o[3]+d[1]) for o in m1); s1={o[2:] for o in t}
      for c2_,m2 in c:
        if s1.isdisjoint({o[2:] for o in m2}): continue
        add_(r,[(1,t+tuple(m2))],c1_*c2_); add_(r,[(1,tuple(m2)+t)],-c1_*c2_)
  out={}
  for q,v in r.items():
    k=cann(q) if q else q; l,s=[],0; o={}; norder(k,1,o)
    for z,w in o.items(): out[z]=out.get(z,0)+v*w
  return {k:v for k,v in out.items() if abs(v)>1e-12}
def ops(e,U=8):
~~~~

### 2026-12-24T08:40:52Z agent

~~~~
The existing `table(m, ..)` already allows several operators B. I'll look at which operators it has.
~~~~

### 2026-12-24T08:40:53Z tool call: Bash

~~~~
cd HOME sed -n 1,60p dr3.py | cut -c1-330; sed -n 20,50p dr.py | cut -c1-260; grep -n "def lin" -A6 hrun.py | cut -c1-300
~~~~

### 2026-12-24T08:40:53Z output

~~~~
"""Relaxation for the dressed gauge step.  kappa_Q(th) = K_x+K_y + 2c^2 D_xx + 2s^2 D_yy + 2sc D_xy + cK cos2th (K_x-K_y),
D_xx = 2 a.L_xx + a.M_xx.a,  B_alpha = singlet two-body operators (odd along the bond direction).
usage: dr.py T mus CH set iter tag X0 rounds th cK "a1,a2;a1,a2" [maxlen]     group by GS (0..7 for 45 degrees without D_xy; 0,1,2,3 for th=0; 0,3 general; 0,3,4,7 for 45)"""
import sys,kms,math,os
from kms import *
from mt import SN,WN,full as fullm,mblock,tang
from dq import dens,swap,add_
OPS=[((0,0),(0,0),(0,0),(1,0)),((0,0),(1,0),(1,0),(1,1)),((0,0),(0,0),(1,0),(0,1)),((0,0),(1,0),(0,0),(1,1)),((0,0),(0,0),(0,0),(1,1))]
def shift(t): mx=min(p[0] for p in t); my=min(p[1] for p in t); return tuple((p[0]-mx,p[1]-my) for p in t)
def orb(t):
  o={}
  for tr in (0,1):
    for ry in (1,-1):
      for rx in (1,-1):
        x,y,z,w=[(rx*p[0],ry*p[1]) for p in t]
        if tr: x,y,z,w=y,x,w,z
        k=min(shift((x,y,z,w)),shift((z,w,x,y))); o[k]=o.get(k,0)+rx
  o={k:v for k,v in o.items() if v}; m=abs(next(iter(o.values()))); return {k:v//m for k,v in o.items()}
def Bop(i):
  d={}
  for t,v in orb(OPS[i]).items(): add_(d,EE(*t),v)
  return [(v,k) for k,v in d.items()]
sw=lambda b:[(v,tuple((t,s_,y,x) for t,s_,x,y in k)) for v,k in b]
J=[(sg,(C(s,i),A(s,j))) for s in (0,1) for sg,i,j in ((1,(0,0),(1,0)),(-1,(1,0),(0,0)))]
def nrm(p):
  d={}; add_(d,p); return [(v,k) for k,v in d.items() if v]
def table(m,xy):
  """densities: L[a], M[a][b] for xx,yy,xy"""
  import pickle,os; f=f'{D}/tab_{m}_{int(xy)}.pkl'
  if os.path.exists(f): return pickle.load(open(f,'rb'))
  Bx=[nrm(Bop(i)) for i in range(m)]; By=[nrm(sw(b)) for b in Bx]; Jy=nrm(sw(J)); cm=lambda b:[(-v,tuple(k)) for v,k in commp(b)]; HBx=[[(-v,k) for v,k in cm(b)] for b in Bx]; HBy=[[(-v,k) for v,k in cm(b)] for b in By]
  ad=lambda *ds:{k:sum(d.get(k,0) for d in ds) for k in set().union(*ds)}
  r=dict(Lxx=[dens(b,J) for b in Bx],Lyy=[dens(b,Jy) for b in By],Mxx={},Myy={},Mxy={})
  for a in range(m):
    for b in range(a+1):
      r['Mxx'][a,b]=ad(dens(Bx[a],HBx[b]),dens(Bx[b],HBx[a])) if a!=b else dens(Bx[a],HBx[a])
      r['Myy'][a,b]=ad(dens(By[a],HBy[b]),dens(By[b],HBy[a])) if a!=b else dens(By[a],HBy[a])
      if xy: r['Mxy'][a,b]=ad(dens(Bx[a],HBy[b]),dens(By[a],HBx[b]),*([dens(Bx[b],HBy[a]),dens(By[b],HBx[a])] if a!=b else []))
  if xy: r['Lxy']=[ad(dens(Bx[a],Jy),dens(By[a],J)) for a in range(m)]
  pickle.dump(r,open(f,'wb')); return r
def more5(SEC,AUX):
  """env X5: list of (sites,kmax,where) with where 'p' positivity, 'e' energy-entropy, 'pe' both; env L5: list of (sites,kmax) whose commutator parts with one hop out enter positivity"""
  fo
[... 3103 characters omitted ...]
0]],**eval(st[1:])}; P=make(comp(spec),tag,verbose=False,aux=charged(*CH),comm=commp); print('blocks',max(len(b[2]) for b in P['blocks']),'moments',len(P['free']),'group',NG,flush=True); rel=relations(P,4)
  tr=np.fromfile(f"{D}/{tag}.bin",dtype=np.int32).reshape(-1,5); stt=np.searchsorted(tr[:,0],np.arange(len(P['blocks'])+1)); H={}
  for b,(nm,ir,rp) in enumerate(P['blocks']):
    if ':' in nm: t=tr[stt[b]:stt[b+1]]; m=len(rp); base,q=nm.split(':'); H[base,ir,q]=fullm(sp.csr_matrix((t[:,4].astype(float),(t[:,1].astype(np.int64)*m+t[:,2],t[:,3])),shape=(m*m,len(P['mons']))),m); H[base,ir,'m']=m
  del tr; keys=sorted({k[:2] for k in H}); na=max(map(len,AL)); xy=NG in (2,) or GS==[0,3,4,7]; tb=table(na,xy); i1=mid(P,())[0]
  def lin(d,Ex,const):
    v=np.zeros(Ex.shape[1]); k0=0.
    for k,w in d.items():
55:  def lin(M,d):
56-    v=np.zeros(M.Ex.shape[1]); k0=0.
57-    for k,w in d.items():
58-      if not k: k0+=w; continue
59-      i=mid(M.P,k); v+=w*i[1]*np.asarray(M.Ex[i[0]].todense()).ravel(); k0+=w*i[1]*M.const[i[0]]
60-    return v,k0
61-  def scaled(M,kind,ir,m,O): dg=np.array(abs(O[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); O=(sp.diags(sc*np.triu(np.ones((m,m))).ravel())@O).tocsr(); O.eliminate_zeros(); return [kind,ir,m,(O@M.Ex).tocsr(),O@M.const,s]
~~~~

### 2026-12-24T08:41:07Z tool call: Bash

~~~~
cd HOME cat > common.py <<'E'
"""T = 0.2, 8-site cluster: one common amplitude vector for all chemical potentials (what the proof needs), minimising the largest cost over mu; and a greedy choice of few operators"""
import re,numpy as np
from scipy.optimize import minimize
s=open('r23map.py').read(); exec(s[:s.index("for mu in (")])
mus=(-1.5,-1,-.5,-.25,0,.25,.5,.75); QK=[];QL=[];QM=[]
for mu in mus:
  K=L=M=0
  for r,d in R:
    ks=list(r); g=[1 if a==b else 2 for a,b in ks]; F=np.array([d[k][0]-mu*sum(k) for k in ks]+[0.]); p=np.exp(-(F-F.min())/T)*np.array(g+[1]); p/=p.sum()
    for x,k in zip(p,ks): K+=x*r[k][1]/5; L=L+x*r[k][3]/5; M=M+x*r[k][4]/5
  QK.append(K);QL.append(L);QM.append((M+M.T)/2)
def best(ix):
  """min over a of max over mu of K - 4 a.L + 2 a.M.a, by weights on mu (dual)"""
  ix=list(ix); w=np.ones(len(mus))/len(mus); val=lambda a:np.array([QK[i]-4*QL[i][ix]@a+2*a@QM[i][np.ix_(ix,ix)]@a for i in range(len(mus))]); bb=9.
  for it in range(400):
    M=sum(x*QM[i][np.ix_(ix,ix)] for i,x in enumerate(w)); L=sum(x*QL[i][ix] for i,x in enumerate(w)); a=np.linalg.pinv(M,rcond=1e-4,hermitian=True)@L; v=val(a)
    if v.max()<bb: bb,ab,vb=v.max(),a,v
    w=w*np.exp(30*(v-v.max())/(1+it/40)); w/=w.sum()
  return bb,ab,vb
for n,i in S.items():
  if i: b,a,v=best(i); print('%-16s common amplitudes: largest cost %.3f'%(n,b),' per mu',' '.join('%.3f'%x for x in v))
ch=[]
for k in range(6):
  c=min(((best(ch+[j])[0],j) for j in range(1,94) if j not in ch)) if k else min((best([j])[0],j) for j in range(94)); ch.append(c[1]); print('greedy',k+1,'operators: %.3f'%c[0],'added',c[1],list(OPS_[c[1]].items())[0] if 0 else '',flush=True)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; nice -n 10 timeout 115 python common.py
~~~~

### 2026-12-24T08:41:08Z tool call: Bash

~~~~
ssh server3 'cd HOME date; grep -h "PASSED\|FAILED\|EXIT\|stopped\|rror" log/[ABC].log | cut -c1-190; ls cover/chk | grep lock | tr "\n" " "; for q in A B C; do grep VERTEX log/$q.log | tail -1 | cut -c1-150; done'
~~~~

### 2026-12-24T08:43:03Z output

~~~~
Exit code 124
[12, 12, 12, 12, 12] need 1.0186
one              common amplitudes: largest cost 1.102  per mu 0.919 1.042 1.084 1.095 1.102 1.100 1.083 1.048
2x2+3x1 (16)     common amplitudes: largest cost 1.055  per mu 0.887 0.989 1.022 1.033 1.047 1.055 1.046 1.016
2x3 (53)         common amplitudes: largest cost 1.044  per mu 0.880 0.977 1.008 1.020 1.035 1.044 1.037 1.010
2x3+3x2 (93)     common amplitudes: largest cost 1.033  per mu 0.885 0.981 1.006 1.014 1.026 1.033 1.025 1.000
greedy 1 operators: 1.102 added 0 
greedy 2 operators: 1.085 added 9 
greedy 3 operators: 1.074 added 3 
greedy 4 operators: 1.066 added 11 
greedy 5 operators: 1.061 added 42
~~~~

### 2026-12-24T08:43:04Z output

~~~~
Thu Dec 24 08:45:39 AM UTC 2026
PASSED s5 margin 0.02983
PASSED s4 margin 0.01696
PASSED s7 margin 0.06240
PASSED s3 margin 0.02123
PASSED q2 margin 0.05297
PASSED low margin 0.01987
low.lock q2.lock q3.lock s1.lock s2.lock s3.lock s4.lock s5.lock s7.lock VERTEX s4 T 0.319 (3.75,-0.25) primal/dual 1.23362/1.22907 bound 1.22907 + 5/3*0.00291 margin 0.39074 t 638
VERTEX s3 T 0.319 (3.25,-0.75) primal/dual 1.23953/1.23906 bound 1.23906 + 5/3*0.00151 margin 0.38307 t 648
VERTEX q3 T 0.25 (3,0) primal/dual 1.19452/1.18183 bound 1.18183 + 5/3*0.00289 margin 0.08658 t 103
~~~~

### 2026-12-24T08:43:12Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('partB.md').read()
def r(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
i=s.index("## Conclusion"); s=s[:i]+"""*Few operators do most of it.* The proof needs the same amplitudes at every chemical potential. On the cluster this costs nothing: the largest cost over μ with common amplitudes is 1.055 (16 operators) and 1.033 (93), the same as the largest value with separate ones. Chosen one by one: 1.102 with the present operator, then 1.085, 1.074, 1.066 and 1.061 with two to five operators (T = 0.20).

## Conclusion

T = 0.20 is not a matter of solver speed: on the cluster no set of two-body operators within 2x3 gets there, even with an exact relaxation.

The step with the best ratio of gain to cost is a dressing with four or five operators. Scaled exact cost: 1.10 to 1.11, against 1.15 now. If the relaxation loses 11 % as at present, the bound would be about 1.23, which is enough for T = 0.242. With a relaxation loss of 7 % it would be enough for T = 0.233. So this gives a few hundredths, not 0.20. A small test would show whether the bound falls as the exact cost does: small moment set, one point near μ = 1, two operators. I would not start the large solver without that test.
"""
open('partB.md','w').write(s)
E
python3 -c "
import math
for l in (.11,.07): print(1.105*(1+l)*math.pi/16)"; tail -12 partB.md
~~~~

### 2026-12-24T08:43:12Z output

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T08:43:21Z tool call: Bash

~~~~
cd HOME sed -i 's/which is enough for T = 0.242\. With a relaxation loss of 7 % it would be enough for T = 0.233\. So this gives a few hundredths, not 0.20\./which is enough for T = 0.241. With a relaxation loss of 7 % it would be enough for T = 0.232. So this gains one to two hundredths, not 0.05./' partB.md; grep -c "0.241. With" partB.md; cat >> log.md <<'E'
- 2026-12-24, production of the cover after the go-ahead (s/prod.sh, queues A, B, C on the rented machine, 3 claims, at most 7.5 GB): strips s5 and s7 first, each through the exact checker, then the others. Files in cover/. The checker used at this stage is the one of the plan; the final run uses the version with the extra test that Q is a singlet.
- chk/test_field.py rewritten: one load of the operators, altered files, altered operators, made-up covers. One expectation of mine was wrong (strip s4 lowered by 1e-4 leaves no gap, because the quadrants cover h >= 1.75 there); the checker was right.
- Part B: partB.md. Cluster runs below two minutes each, here, with nice; two of them hit their limit when the machine was overloaded and were repeated.
E
rm -rf dry/release; ssh server3 'date; grep -h "PASSED" HOME | wc -l'
~~~~

### 2026-12-24T08:43:24Z output

~~~~
1
Thu Dec 24 08:45:59 AM UTC 2026
6
~~~~

### 2026-12-24T08:43:27Z agent

~~~~
Six of the 13 cells have passed the exact checker and none has failed. The strips s2, s1 and s6 and the quadrants q3, q1, q4 and q5 are still running or queued. A background job will wake me when all 13 are done or one fails.

After that I will:
1. Run the final checker over the whole cover.
2. Build the package and run its four commands from the clean folder.
3. Fill in the comment for #6249.
4. Send the report.
~~~~

### 2026-12-24T08:44:54Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
News that makes your work urgent: the Foundation published a Lean proof for H6 for T >= 0.287 at equal, fixed numbers of up and down electrons (end of BRIEF.md; local copy rivals/hubbard-2d-lean/H06-pair-decay). Our posted theorem has T >= 0.25, the block's last target, but for the grand canonical state and fixed N. balanced.md gives exactly the missing case N_up = N_down from the released certificates, and it is reviewed. So please, in two steps:
1. Now, within about 30 minutes: H6n/release/ as an update of the public folder H06-pair-decay-temperature (base: HOME): balanced.md with the referee's correction (Tr M_S >= 0), README with the statement for |N_up - N_down| <= 1 at T >= 0.25, a table with the Foundation's result beside it (T >= 0.287, Lean, equal spin numbers), honest marks (ours is a proof on paper plus exact certificates, not Lean), log.md entry, unchanged old files. And a comment for issue #6249, at most 12 lines: what is new, where, how to check, who reviewed it.
2. When the 13 cells have passed the exact checker: the same for all sectors (section5_spin.md, new certificates and checker), as a second update.
Tell me the state of the production with step 1. Report with SendMessage.

Address this before completing your current task.
~~~~

### 2026-12-24T08:44:58Z agent

~~~~
Step 1 first. I'll read the new entry in the brief, the Foundation's actual Lean statement, the new base folder and the production state.
~~~~

### 2026-12-24T08:44:59Z tool call: Bash

~~~~
cd HOME date; tail -40 BRIEF.md | cut -c1-900; ls HOME HOME diff -rq HOME HOME find . HOME -maxdepth 4 -type d -path "*hubbard-2d-lean*" 2>/dev/null | head
~~~~

### 2026-12-24T08:45:01Z tool call: Bash

~~~~
ssh server3 'cd HOME date; cat cover/FAILED 2>/dev/null; grep -h "EXACT" log/[ABC].log | sed "s/T \[0.25,0.319\]//" | cut -c1-260; grep -h "PASSED\|FAILED\|EXIT\|stopped\|rror" log/[ABC].log | cut -c1-120; ls cover/a cover/b; for q in A B C; do grep VERTEX log/$q.log | tail -1 | cut -c1-170; done'
~~~~

### 2026-12-24T08:45:01Z tool call: ToolSearch

~~~~
{
 "query": "select:SendMessage"
}
~~~~

### 2026-12-24T08:45:03Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:45:04Z output

~~~~
Thu Dec 24 08:47:39 AM UTC 2026
EXACT f_s5.npz  vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 residual 4.1e-03 margin 0.02983 t=205s
EXACT f_s4.npz  vertices (3.25,-0.75) (3.75,-0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.256281 1.247959 1.239399 1.233728 residual 3.2e-03 margin 0.01696 t=211s
EXACT f_s7.npz  vertices (5,1) (6,2) unbounded [] both spins alike a = -160/4096 kappa <= 1.183348 1.174398 1.210838 1.214391 residual 3.0e-03 margin 0.06240 t=223s
EXACT f_s3.npz  vertices (2.75,-1.25) (3.25,-0.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.252014 1.247152 1.245706 1.241347 residual 1.4e-03 margin 0.02123 t=230s
EXACT f_q2.npz  vertices (2,-1) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.220270 1.204065 residual 1.8e-03 margin 0.05297 t=37s
EXACT f_low.npz  vertices (1,-3) unbounded [(-1, 0), (0, -1)] both spins alike a = -160/4096 kappa <= 1.253374 1.251362 residual 1.2e-03 margin 0.01987 t=38s
EXACT f_q3.npz  vertices (3,0) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.185928 1.175589 residual 2.5e-03 margin 0.08731 t=36s
PASSED s5 margin 0.02983
PASSED s4 margin 0.01696
PASSED s7 margin 0.06240
PASSED s3 margin 0.02123
PASSED q2 margin 0.05297
PASSED low margin 0.01987
PASSED q3 margin 0.08731
cover/a:
f_s3.npz
f_s4.npz
f_s5.npz
f_s7.npz
ops.json

cover/b:
f_low.npz
f_q2.npz
f_q3.npz
ops.json
VERTEX s4 T 0.319 (3.75,-0.25) primal/dual 1.23362/1.22907 bound 1.22907 + 5/3*0.00291 margin 0.39074 t 638
VERTEX s3 T 0.319 (3.25,-0.75) primal/dual 1.23953/1.23906 bound 1.23906 + 5/3*0.00151 margin 0.38307 t 648
VERTEX q3 T 0.319 (3,0) primal/dual 1.19480/1.17214 bound 1.17214 + 5/3*0.00263 margin 0.44813 t 130
~~~~

### 2026-12-24T08:45:04Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:46:08Z context limit reached

~~~~
The harness replaced the earlier conversation by a summary (left out here).
~~~~

### 2026-12-24T08:46:10Z agent

~~~~
Seven of 13 cells have passed. Next is the Foundation's exact statement and the v6 base text.
~~~~

### 2026-12-24T08:46:11Z tool call: Bash

~~~~
cd HOME git log -3 --format='%H %ad %s' --date=iso; ls -la H06-pair-decay; find H06-pair-decay -type f | xargs wc -c | tail -30; cat H06-pair-decay/README.md 2>/dev/null | cut -c1-1500; echo ------; cat H06-pair-decay/NOTES.md | cut -c1-1500
~~~~

### 2026-12-24T08:46:13Z tool call: Bash

~~~~
cd HOME tail -5 ../work/BRIEF.md | cut -c1-4000; python3 -I - <<'E'
import re,html
s=open('page_1224b.html',encoding='utf8',errors='replace').read()
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S); s=re.sub(r'<[^>]+>',' ',s); s=re.sub(r'\s+',' ',html.unescape(s))
for m in re.finditer(r'0\.287|H6\b|H06',s): print(m.start(), s[max(0,m.start()-200):m.start()+700]); print('--')
E
~~~~

### 2026-12-24T08:46:14Z tool call: Bash

~~~~
cd HOME cat README.md; echo; echo =======LOG; cat log.md; echo ======; grep -n "H06\|pair decay\|6249" ../README.md | cut -c1-600
~~~~

### 2026-12-24T08:46:15Z tool call: Bash

~~~~
cd HOME cat balanced.md; echo; echo ======APPB; diff balanced.md pack/appB.md | head -150
~~~~

### 2026-12-24T08:46:15Z output

~~~~
a1992a2d6795ab26172d34e8d69c8484cf523824 2026-12-23 22:49:28 -0500 Lean proofs for the 2D Hubbard collection
total 8120
drwxrwxr-x  2 USER USER    4096 Dec 24 03:43 .
drwxrwxr-x 14 USER USER    4096 Dec 24 03:43 ..
-rw-rw-r--  1 USER USER   14080 Dec 24 03:43 Hubbard.lean
-rw-rw-r--  1 USER USER    6650 Dec 24 03:43 NOTES.md
-rw-rw-r--  1 USER USER     695 Dec 24 03:43 README.md
-rw-rw-r--  1 USER USER 8262436 Dec 24 03:43 Solution.lean
-rw-rw-r--  1 USER USER    3195 Dec 24 03:43 lake-manifest.json
-rw-rw-r--  1 USER USER     192 Dec 24 03:43 lakefile.toml
-rw-rw-r--  1 USER USER      24 Dec 24 03:43 lean-toolchain
    695 H06-pair-decay/README.md
   3195 H06-pair-decay/lake-manifest.json
     24 H06-pair-decay/lean-toolchain
    192 H06-pair-decay/lakefile.toml
   6650 H06-pair-decay/NOTES.md
  14080 H06-pair-decay/Hubbard.lean
8262436 H06-pair-decay/Solution.lean
8287272 total
# H6: pair decay

At U = 8 and doping 1/8, d-wave pair correlations decay at least as fast as distance^(−1/4) at every temperature T ≥ 200/697 ≈ 0.287, with a constant that does not depend on the lattice size. Equal, fixed numbers of up and down electrons.

- Theorem: `hubbard_pair_decay` in `Solution.lean`. The definitions are in `Hubbard.lean`.
- Found by Claude Opus 5.6 (Claude Code) in 24 hours. OpenRSI-Physics.
- `NOTES.md` holds the model's own working notes: the structure of the proof, the open gaps and the approaches that failed. Entries marked as numerical, paper or conjecture are not proved in Lean. Paths under `work/` refer to its scratch files, which are not included.
------
# Notes

Status words: **[Lean]** proved in the submitted file, **[paper]** proved on paper only, **[conjecture]** supported by numbers only.

## Result
**[Lean]** `hubbard_pair_decay : Hubbard.PairDecayAbove (8 : ℝ) (200 / 697 : ℝ)`, that is T = 0.28694 (beta up to 697/200 = 3.48500).

## Proof, part A: all temperatures T >= 352091/900000
1. **[Lean]** `KT.trace_exp_mul_le`: `|Tr(e^X Y)| ≤ ‖Y‖ Tr e^{(X+Xᵀ)/2}` for real matrices; `KT.trace_exp_mono` (Peierls inequality).
2. **[Lean]** `KT.kt_bound`: complex gauge transformation in the sector with fixed particle numbers (Koma-Tasaki method). The cost is the hopping
   operator with the weights `cosh(θ_x-θ_y)-1`.
3. **[Lean]** `KT.Kw_le`, `KT.Kw_cert`: bound of the hopping for all states by an even polynomial of the hopping matrix.
4. **[Lean]** `KT.decay_octagon`: logarithmic potential for an octagonal norm around the two sites; covers beta <= 900000/352091.

## Proof, part B: the temperatures between 200/697 and 352091/900000
1. **[Lean]** The canonical state is compared with a soft canonical ensemble with the 
[... 4205 characters omitted ...]
 commutators is at low energies, where the small cluster is not reliable.
  With an isotropic norm the exact cost would allow about T = 0.20 to 0.23 without `W` and 0.13 to 0.14 with K = 1. So the operator with K = 1 looks sufficient, and the small gain found inside the
  relaxation suggests that the loss is in the bounds for the three- and four-particle terms of the dressed cost. This is a PERSONic reading: 8 sites, second order in the gauge field, no proof.

## Approaches that did not help (numerical evidence)
- Density-dependent dressing of the hopping for all states: the supremum goes up.
- Diagonal doublon-hole dressing of the gauge generator: only -1 % after the complete cost operator is included.
- Neutral and charge-2 entropy inequalities with short-range operators, three-site density matrices, a density constraint: below 1 %.
- Using a certificate at one beta directly for all smaller beta (constant too large); repaired with scalar tangents of the logarithm (the "bound" slot of every node); one certificate now covers the whole range of part B.
- Neighbouring nodes solved independently of each other: the squares for the interval between them become 2 to 5 times larger. The nodes of one direction have to be solved as a chain, and the change from the large to the small operator family needs a short interval.
~~~~

### 2026-12-24T08:46:15Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:46:15Z output

~~~~
# Sectors with |N_↑ - N_↓| <= 1: the exponent 1/4 for T >= 0.25, no new certificates

Notation and numbering as in proof.md of the released package. Checked by a second agent (review/REVIEW.md).

**Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the released theorem) such that for all T >= T*, all even L, all i, j and all (N_↑, N_↓) with |N_↑ - N_↓| <= 1, |<Δ†_iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). As in Section 5, C exists by compactness and has no value.

**Idea.** H_b commutes with spin rotations. Every multiplet of total spin S has exactly one state in the sector, so the sector trace weighs a multiplet with 1, the trace over all S_z with 2S+1. A weight that is close to 1/(2S+1) for large S and varies slowly with S changes the local inequalities by an arbitrarily small amount, and it compares with the sector trace within a constant factor.

## 1. The weight

Fix N. Let m = 0 for even N and m = 1/2 for odd N. By spin flip it is enough to treat the sector N_↑ - N_↓ = 2m. Let 𝓗_N be the space of N particles (all S_z), Ŝ >= 0 the operator with Ŝ(Ŝ+1) = total spin squared, and for a number K >= 1

    g_K(Ŝ) = K/(2Ŝ + K).

H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. Let M be spin symmetric and neutral. On the states of total spin S it acts as M_S ⊗ 1, with 1 on the 2S+1 values of S_z, so its trace there is 2S+1 times its trace over the states with S_z = m; exactly one value S_z = m occurs for every S, because S - m is an integer >= 0. Suppose that Tr M_S >= 0 for every S. This holds for M = e^{-βS}, e^{-βH}, e^{-βH_0} and all other exponentials used here, which are positive. As 1 <= (2S+1)K/(2S+K) <= K for all S >= 0,

    Tr_{N,m} M <= Tr_N g_K(Ŝ) M <= K Tr_{N,m} M.                                                                 (B1)

## 2. The rotation

(1) of Section 1 holds in the sector. With (B1) for M = e^{-βS} and M = e^{-βH}

    |Tr_{N,m} Δ†_xΔ_y e^{-βH}| <= 2 (R/a_0)^{-4q} Tr_N g_K(Ŝ)e^{-βS},      Tr_N g_K(Ŝ)e^{-βH} <= K Tr_{N,m} e^{-βH}.

So it is enough to bound Tr_N g_K(Ŝ)e^{-βS} / Tr_N g_K(Ŝ)e^{-βH} for one fixed K, by the power of R/a_0 that Section 1 finds. Let <.>_{b,N,K} be the state with density matrix proportional to g_K(Ŝ)e^{-βH_b} on 𝓗_N. As g_K(Ŝ) commutes with H_b and S, it is e^{-β H'} with H' = H_b - T ln g_K(Ŝ), and

- S = H_1 + O(1) gives Tr_N g_K e^{-βS} <= O(1) Tr_N g_K e^{-βH_1};
- (4) holds with <.>_{b,N,K}, and <[W,H_b]>_{b,N,K} = 0 because the state commutes with H_b, so the term with [W,H] is O(1) as before;
- the angular part: the Proposition 
[... 3499 characters omitted ...]
iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). As in Section 5, C exists by compactness and has no value.
---
> **Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the theorem) such that for all T >= T*, all even L, all i, j and all (N_↑, N_↓) with |N_↑ - N_↓| <= 1, |<Δ†_iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). As in Section 5, C exists by compactness and has no value.
9c9
< ## 1. The weight
---
> ### B.1 The weight
19c19
< ## 2. The rotation
---
> ### B.2 The rotation
35c35
< ## 3. Proof of Theorem F'
---
> ### B.3 Proof of Theorem F'
47c47
< ## Remarks
---
> ### Remarks
51c51
< - |N_↑ - N_↓| = 2m > 1: the sector contains only S >= m. For bounded m, (B1) becomes Tr_{N,m}M <= Tr_N g_K M <= K Tr_{N,m_0}M with m_0 = 0 or 1/2, so one needs in addition Tr_{N,m_0}e^{-βH} <= C_m Tr_{N,m}e^{-βH}. This is not proved here. For m of the order L² the weight of the multiplets with S >= m has an edge, which acts like a field, and the argument does not apply. These sectors need certificates at two chemical potentials (PLAN.md).
---
> - For |N_↑ - N_↓| = 2m > 1 the sector contains only S >= m. For m of the order L² the weight of the multiplets has an edge at S = m, which acts like a field, and the argument does not apply. Section 6 covers these sectors.
~~~~

### 2026-12-24T08:46:15Z output

~~~~
# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, grand canonical and at fixed particle number

Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in two ensembles:

- grand canonical, for every chemical potential;
- fixed particle number N, for every N (the sum over all S_z).

The constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

The proof (`proof.md`) has five parts.

1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with finitely many nodes, proved in the text, for operators that add or remove one particle. It brings the temperature into the bound.
4. **Certificates for wide cells.** The inequalities are affine in (T,μ), so one set of vectors serves a whole rectangle, with one exact identity at each corner.
5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.

## Comparison with the earlier results

| | #5393 | #5449 | here |
|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | **0.25** |
| Fixed (N_↑,N_↓), unequal numbers included | yes | yes | **no** |
| Fixed N, all S_z | yes | yes | yes |
| Grand canonical, every μ | yes, by averaging | yes, by averaging | yes |
| Constant uniform in L and in the particle numbers | yes | yes | yes |
| Constant at fixed N | by estimates without a limit | by estimates without a limit | existence only, by compactness |
| Other interactions | exponent 1/4 for T >= 1/π at e
[... 11196 characters omitted ...]
wer showed that this does not give the exponent 1/4 just above T = 0.319 for good certificates. The text now uses the angle of the earlier version there.
- **Fixed N_↑ and N_↓.** The argument at fixed N gives two chemical potentials there. That needs certificates without spin rotation symmetry. Not done.
- **T below 0.25.** Not tried. The smallest margin at T = 0.25 is 0.023 in κ.
======
12:| [H06-pair-decay-temperature](H06-pair-decay-temperature) | d-wave pair correlations at U = 8 decay at least as fast as distance^(−1/4), uniformly in the lattice size, for every T ≥ 0.25 and every density, at fixed total particle number and grand canonical (issues #5393 and #5449: T ≥ 0.2965 and 0.2847, also for fixed numbers of each spin; the first rotation and the heat-flow bound are from #5393) | both targets of the block |
17:**How this was made.** All proofs, programs and texts were produced by AI agents (Claude Code, Opus 5.6). For each folder a second AI agent, given the finished files but not the first agent's conversation, re-derived the proof or recomputed the numbers with its own code and tried to make the checker accept wrong input. H06 was reviewed by three agents: two (Claude Fable 5.2) checked the proof and the programs, one (Opus 5.6) recomputed the numbers with its own code. No human expert has reviewed them.
~~~~

### 2026-12-24T08:46:18Z agent

~~~~
The Foundation's README says doping 1/8 only. I'll check the exact Lean definition so the comparison table is right.
~~~~

### 2026-12-24T08:46:19Z tool call: Bash

~~~~
cd HOME grep -n "PairDecay\|def \|structure \|/--\|--/" Hubbard.lean | cut -c1-200; grep -n -A25 "def PairDecayAbove" Hubbard.lean; grep -n "theorem hubbard_pair_decay" -A6 Solution.lean | cut -c1-300; sed -n 1,30p ../README.md | cut -c1-600
~~~~

### 2026-12-24T08:46:20Z tool call: Bash

~~~~
cd HOME ls; ls release 2>/dev/null; cat pack/comment.md; sed -n 1,60p pack/edits.py | cut -c1-400; head -60 review/REVIEW.md | cut -c1-900; cat HOME | cut -c1-1200; grep -n "Section 1\b\|^#" ../../v6/repo/H06-pair-decay-temperature/proof.md | head -40
~~~~

### 2026-12-24T08:46:21Z output

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T08:46:22Z output

~~~~
<persisted-output>
Output too large (30.2KB). Full output saved to: HOME

Preview (first 2KB):
PLAN.md
b
balanced.md
chk
dry
ed
log
log.md
pack
partB.md
review
s
s0
scan
scan1.ledger
section5_spin.md
src_backup
t
t0
val
**Update: the result now holds in every sector of fixed N_↑ and N_↓.** This closes the gap that we named above ("For sectors with N_↑ and N_↓ both fixed, T = 0.25 stays open").

**Stronger statement.** For the square-lattice Hubbard model with t = 1 and U = 8 on periodic L×L lattices, L even, there are constants C and η > 1/4 such that |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) for all T ≥ 0.25, all L, all i, j and all particle numbers N_↑ and N_↓, equal or not, in the Gibbs state on the sector (N_↑, N_↓). C does not depend on L, N_↑ or N_↓. Averaging over sectors gives the statements above at fixed N and in the grand canonical state, now also with a magnetic field along z.

In these sectors the best earlier threshold was T ≥ 0.28470 of #5449.

**What is new**

- Section 6 of `proof.md`: a component of the limit state has one chemical potential for each spin. The certificates use no spin symmetry except rotations about the z axis.
- `cert/c`, `cert/d`: 13 cells that cover all pairs (μ_↑, μ_↓) for 0.25 ≤ T ≤ 0.319. The largest cost at T = 0.25 is @@WORST@@; 1.2732 is needed.
- `check_field.py`: exact checker (integers and rational polygons), about @@MIN@@ minutes on one core. Verdict: "@@ACC@@"
- `test_field.py`: altered certificates, altered operators and incomplete covers. All are rejected or change the bound.
- Appendix B: a second proof for |N_↑ − N_↓| ≤ 1 that needs only the certificates of the first version.

Materials: LINK

**Not proved:** a value of C at fixed particle numbers (the proof there is by compactness; #5393 and #5449 obtain theirs by estimates without a limit); the exponent 1/4 at any T below 0.25; anything about a transition temperature. The guaranteed exponent is only slightly above 1/4 (at least 0.2505).

...
</persisted-output>
~~~~

### 2026-12-24T08:46:26Z tool call: Bash

~~~~
cd HOME grep -n "balanced\|Theorem B\|odd\|Lemma B" review/REVIEW.md | cut -c1-700; echo; echo ISSUE; cat HOME | cut -c1-1500; sed -n 100,125p ../../rivals/hubbard-2d-lean/H06-pair-decay/Hubbard.lean; sed -n 205,236p ../../rivals/hubbard-2d-lean/H06-pair-decay/Hubbard.lean
~~~~

### 2026-12-24T08:46:27Z tool call: Bash

~~~~
cd HOME grep -n "^#\|^\*\*Theorem\|^\*\*Prop\|^\*\*Lemma\|Step [0-9]" proof.md | cut -c1-260; sed -n 1,30p proof.md | cut -c1-900; grep -n "N_↑" proof.md | cut -c1-400; diff proof.md ../../../v5/repo/H06-pair-decay-temperature/proof.md && echo same; git -C ../.. status --short 2>/dev/null | head -5
~~~~

### 2026-12-24T08:46:27Z output

~~~~
1:# Referee report: `section5_spin.md`, `balanced.md`, cover plan (H6n)
3:Referee: the agent that refereed the released H6 proof; did not write these texts. Read: `section5_spin.md` (02:46), `balanced.md` (00:02), `PLAN.md` (02:59), `chk/check_field.py` (00:05; its diff against the released `check_dressed.py`, every changed line), `chk/geom.py`, `chk/polar.py`. Copies in `review/src/`. Not read: `chk/test_field.py`, `chk/mk.py`, the search programs, any certificate. Nothing outside `review/` was written.
12:| 4 `balanced.md` | **complete proof**; covers odd N |
44:## 4. `balanced.md`
47:- (B1): a spin-symmetric M is M_S ⊗ 1 on total spin S; for N even every S is an integer and for N odd a half-integer ≥ ½, so each multiplet has exactly one state with S_z = m. Tr_{N,m}M = Tr_N(2Ŝ+1)⁻¹M, and 1 ≤ (2S+1)K/(2S+K) ≤ K. Needs Tr M_S ≥ 0, true for M = e^{−βS}, e^{−βH}, e^{−βH_0}.
49:- Lemma B: a neutral polynomial of degree D is a sum of tensor operators of integer rank ≤ D/2 under the global rotations, so it changes S by |δ| ≤ D/2; for fixed δ the blocks P_{S+δ}BP_S have orthogonal ranges and supports; |ln(2S+K) − ln(2S+2δ+K)| ≤ 2|δ|/K. Correct, uniform in L and N.
50:- Theorem F′: the negation gives violations with K = C′ = k; then the error of Lemma B is T(D+1)(D/k)‖B‖² → 0, so the limit state has (T), (E), (E′), and the rest of the released proof uses nothing else. The quantifiers are right: one K exists, and the constants carry K and K·C(λ_0).
52:- `t_balanced.py` (6-site ring, U = 8, T = 0.25, N = 6 and 5): Tr_{N,m}M/Tr_N(2Ŝ+1)⁻¹M = 1.000000000000; the ratio in (B1) for K = 7 is 1.40 and 1.82; ‖[ln g_K(Ŝ),B]‖/‖B‖ is below (D+1)D/K for D = 2, 4 and K = 4 … 256 (by factors 4 to 25).
54:What follows for the block: exponent above 1/4 for all T ≥ 0.25 in every sector with |N_↑ − N_↓| ≤ 1, uniformly in even L and in N, so at hole doping 1/8 in the sector N_↑ = N_↓ = 7L²/16 (the S_z = 0 ensemble) and, for odd N, its two neighbours. With the released theorem: grand canonical, fixed N, and fixed (N_↑,N_↓) with |N_↑ − N_↓| ≤ 1. Not covered: |N_↑ − N_↓| ≥ 2 below T = 0.2847; that needs the cover of item 3. This needs no computation and stands whether or not the cover succeeds.
61:- S4. `balanced.md`: say that (B1) uses Tr M_S ≥ 0, and state the consequence for the block as above.
66:`t_spin.py`, `t_q.py`, `t_cover.py`, `t_balanced.py` with their logs. Each ran on one thread, 4 to 13 seconds; no core of the ledger was free, and I ran them directly at low priority.

ISSUE
Problem: PC-4354 Thermodynamic d-wave pairing and stripe order in the pure square-lattice Hubbard model, block H6 (https://openrsi.foundation/openrsi-physics/#commo
[... 7788 characters omitted ...]
n the sector, on the uniform lattice. -/
def thermalAverage (m N : ℕ) (U β : ℝ) (A : Matrix (Occupation m) (Occupation m) ℝ) : ℝ :=
  Matrix.trace (NormedSpace.exp ((-β) • sectorBlock m N (fockHamiltonian m 1 U)) *
      sectorBlock m N A) /
    Matrix.trace (NormedSpace.exp ((-β) • sectorBlock m N (fockHamiltonian m 1 U)))

/-- `D_x = ∑_y η_{xy} (c_{x↑} c_{y↓} - c_{x↓} c_{y↑})`, so that `dWaveSum = ∑ₓ D_x`. -/
def localPair {m : ℕ} (x : Site m) : Matrix (Occupation m) (Occupation m) ℝ :=
  ∑ y : Site m, (bondSign x y : ℝ) •
    (annihilate (x, 0) * annihilate (y, 1) - annihilate (x, 1) * annihilate (y, 0))

/-- Distance on a ring of `side m` points. -/
def ringDistance {m : ℕ} (i j : Fin (side m)) : ℕ :=
  let d := max i.val j.val - min i.val j.val
  min d (side m - d)

/-- Squared Euclidean distance on the torus. -/
def distanceSq {m : ℕ} (x y : Site m) : ℕ :=
  ringDistance x.1 y.1 ^ 2 + ringDistance x.2 y.2 ^ 2

/-- At every temperature `1/β ≥ T` the d-wave pair correlations at doping 1/8 are at most
`const * (1 + r²)^(-1/8)`, with one constant for all tori and all pairs of sites. -/
def PairDecayAbove (U T : ℝ) : Prop :=
  ∀ β : ℝ, 0 < β → β * T ≤ 1 → ∃ C : ℝ, ∀ m : ℕ, ∀ x y : Site m,
    |thermalAverage m (eighthDoped m) U β ((localPair x).transpose * localPair y)| ^ 8 *
      (1 + (distanceSq x y : ℝ)) ≤ C
~~~~

### 2026-12-24T08:46:28Z output

~~~~
1:# Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L
5:**Theorem.** Let T* = 0.25. There are constants C and η > 1/4 such that for all T >= T*, all even L and all i, j
18:## 1. The rotation
77:## 2. The angular part
81:**Proposition.** If 2βδ_g(N(O_c) + N(O_s)) <= λ_0 < 1/π, then Tr e^{-βH_0} <= C(λ_0) Tr e^{-βH} on every sector of given N_↑ and N_↓, so also at fixed N and in the grand canonical ensemble.
105:## 3. Local inequalities in the states <.>_b
123:**Lemma 1.** Let <.> be the Gibbs state of a Hamiltonian H' at temperature T in finite volume, B, B_1..B_n any operators and x real. Then
147:## 4. The certificates
187:## 5. Fixed particle number
197:**Theorem F.** There is C' such that for all T in I, 0 < q <= 1, 0 <= b <= 1, all even L, all N and all x, y with r >= 8a_0
205:**Step 1: a limit state.** For every k there are parameters T_k, q_k, b_k, L_k, N_k, x_k, y_k as in the theorem with <Rad> > κ̃(T_k)W_k + k, where W_k = Σ_i w_i. Since |<Rad>| <= ‖Q‖W_k, W_k → ∞. So r_k → ∞ and L_k → ∞. For O in 𝒜 put ω_k(O) = W_k⁻¹ Σ_i w_
214:**Step 2: averages over large boxes are constants of the motion.** Work in the GNS representation of ω with cyclic vector Φ. Let Λ_n be the box of side n and M_n(O) = |Λ_n|⁻¹ Σ_{v∈Λ_n} τ_vO. The translations act on this space by commuting unitaries U_v wit
222:**Step 3: components.** By Gelfand's theorem ℬ is the algebra C(S) of continuous functions on a compact metric space S, and by Riesz's theorem ω(g) = ∫g dν for g in C(S) with a probability measure ν. (Besides these two theorems we use only that of Radon an
228:Since g commutes with U_v and U_vΦ = Φ, ω(g τ_vO) = ω(gO). So ω_s is translation invariant for almost every s. Averaging over v gives ω(gŌ) = ω(gO), so Ō(s) = ω_s(O) for almost every s. By Step 2, ω_s(δ(O)) = 0.
230:*(E) and (E') hold for almost every ω_s.* Use (E) for B p(M_n(O_1),..) and B_j p(M_n(O_1),..) with the same polynomial p and B, B_j in 𝒜. By Step 2 the term with δ(p(M_n)) tends to zero, so
242:**Step 4: one chemical potential.** Fix such an s with a density other than 0 or 2, and write <.> for ω_s. (If the density is 0, then ω_s(Q) = 0, because ω_s is then the vacuum in every finite region, and K_μ, B_μ, J_μ and H annihilate the vacuum. If it is
246:Insert this in (E) and (E') for ω_s, average over the v in Λ_n outside a fixed neighbourhood of 0 and let n → ∞ along the subsequence of Step 3. (E') gives, after the supremum over x,
254:**Lemma 2.** For X, X_j in 𝒱, all real x and all R, Y as above,
262:**Lemma 3.** sup_Y ν_Y = μ_s.
284:**Step 5: the certificates.** Extend ω_s by zero to local operators that cha
[... 5186 characters omitted ...]
= (R/a_0)^{-4q} Tr Δ†_xΔ_y e^{-βGHG⁻¹}. For Hermitian M and skew-Hermitian J' the product formula and Hölder's inequality give ‖e^{M+J'}‖_1 <= lim_
81:**Proposition.** If 2βδ_g(N(O_c) + N(O_s)) <= λ_0 < 1/π, then Tr e^{-βH_0} <= C(λ_0) Tr e^{-βH} on every sector of given N_↑ and N_↓, so also at fixed N and in the grand canonical ensemble.
201:This is the first part of (5) at fixed N. The second part was shown in Section 2, and (1) and (4) hold at fixed N after summation over the sectors with N_↑ + N_↓ = N. So Section 1 gives the theorem at fixed N for T* <= T <= 0.319, and for T >= 0.319 it follows from the operator inequality there. The amplitude a is part of the rotation, and it is fixed before the limit below is taken. That is w
299:- *What is not covered.* For a sector of fixed N_↑ and N_↓ the same steps give two numbers μ_↑ and μ_↓, which can differ. Our certificates use spin rotations and one chemical potential, so they do not apply. Our result covers the sum over all S_z at fixed N, and every mixture of such states.
316:**Not proved here:** the exponent 1/4 at any T below 0.25; anything for sectors in which N_↑ and N_↓ are both fixed (there #5449 has T >= 0.28470); a value of C at fixed N. The statement gives a lower bound on a decay exponent. It says nothing on whether or where there is a transition.
same
~~~~

### 2026-12-24T08:47:10Z tool call: Bash

~~~~
cd HOME mkdir -p s1; [ -e release ] && echo EXISTS
cat > s1/build1.py <<'E'
"""Step 1 package: the public folder plus balanced.md, README and log changed."""
import shutil, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
PUB = W.parent.parent/'v6/repo/H06-pair-decay-temperature'
OUT = W/'release'
if OUT.exists(): shutil.rmtree(OUT)
shutil.copytree(PUB, OUT, ignore=shutil.ignore_patterns('__pycache__'))
def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)

b = (W/'balanced.md').read_text()
b = once(b, """# Sectors with |N_↑ - N_↓| <= 1: the exponent 1/4 for T >= 0.25, no new certificates

Notation and numbering as in proof.md of the released package. Checked by a second agent (review/REVIEW.md).
""", """# Sectors with |N_↑ - N_↓| <= 1: the exponent 1/4 for T >= 0.25

This text extends `proof.md` to sectors in which N_↑ and N_↓ are both fixed and differ by at most 1. It uses the certificates of `proof.md` and no new ones. Notation and the numbers of sections, equations and theorems are those of `proof.md`. The statement there that sectors with both numbers fixed are not covered refers to that text alone.
""")
b = once(b, "(the η of the released theorem)", "(the η of the theorem in `proof.md`)")
b = once(b, "As in Section 5, C exists by compactness and has no value.", """C does not depend on L, on T or on the particle numbers. As in Section 5, C exists by compactness and has no value.

For example, at hole doping 1/8 and L a multiple of 4 this is the sector N_↑ = N_↓ = 7L²/16. For odd N it covers both sectors with |N_↑ - N_↓| = 1.""")
b = once(b, "(There the released argument also works in every sector (N_↑, N_↓) without this step.)", "(There the argument of `proof.md` also works in every sector (N_↑, N_↓) without this step.)")
b = once(b, "These sectors need certificates at two chemical potentials (PLAN.md).", "These sectors would need certificates with two chemical potentials, one for each spin. For them the best threshold that we know is T >= 0.28470 of #5449.")
(OUT/'balanced.md').write_text(b)

r = (OUT/'README.md').read_text()
r = once(r, "for T >= 0.25, grand canonical and at fixed particle number\n", "for T >= 0.25: grand canonical, at fixed particle number, and for N_↑ = N_↓ fixed\n")
r = once(r, "The result holds in two ensembles:", "The result holds in three ensembles:")
r = once(r, "- fixed particle number N, for every N (the sum over all S_z).\n", """- fixed particle number N, for every N (the sum over all S_z);
- fixed N_↑ and N_↓ with |N_↑ - N_↓| <= 1, for every N = N_↑ + N_↓ (added on 24 December 2026, `balanced.md`). At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.
""")
r = once(r, "At fixed N the proof is by compactness:", "At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness:")
r = once(r, "The proof (`proof.md`) has five parts.", "The proof is in `proof.md` (parts 1 to 5) and `balanced.md` (part 6).")
r = once(r, "5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.\n", """5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.
6. **Fixed N_↑ and N_↓, equal or different by 1.** H conserves the total spin S, and every multiplet has exactly one state in the sector. So the trace over the sector weighs a multiplet with 1, the trace at fixed N with 2S+1. The weight K/(2S+K) in the trace at fixed N agrees with the sector up to a factor K, and it changes the thermal inequalities by O(1/K) only. The same certificates then apply.
""")
r = once(r, """| | #5393 | #5449 | here |
|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | **0.25** |
| Fixed (N_↑,N_↓), unequal numbers included | yes | yes | **no** |
| Fixed N, all S_z | yes | yes | yes |
| Grand canonical, every μ | yes, by averaging | yes, by averaging | yes |
| Constant uniform in L and in the particle numbers | yes | yes | yes |
| Constant at fixed N | by estimates without a limit | by estimates without a limit | existence only, by compactness |
| Other interactions | exponent 1/4 for T >= 1/π at every U | U = 8 only | U = 8 only |
| Below the threshold | exponent 4T/(πκ), smaller than 1/4 | same, with smaller κ | nothing stated |
""", """| | #5393 | #5449 | Foundation, Lean | here |
|---|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | 200/697 = 0.28694 | **0.25** |
| Kind of proof | on paper, with certificates | on paper, with certificates | **formal, checked by Lean** | on paper, with exact integer certificates; not in Lean |
| Fixed N_↑ = N_↓ | yes | yes | yes, at hole doping 1/8 | yes, every density |
| Fixed N_↑ and N_↓, different by 1 | yes | yes | not stated | yes |
| Fixed N_↑ and N_↓, different by 2 or more | yes | yes | not stated | **no** |
| Fixed N, all S_z | yes | yes | not stated | yes |
| Grand canonical, every μ | yes, by averaging | yes, by averaging | not stated | yes |
| Side length L | see there | see there | multiples of 4 | even |
| Constant uniform in L and in the particle numbers | yes | yes | in L, at doping 1/8; one constant for each T | yes, and in T |
| Constant at fixed particle numbers | by estimates without a limit | by estimates without a limit | see there | existence only, by compactness |
| Other interactions | exponent 1/4 for T >= 1/π at every U | U = 8 only | U = 8 only | U = 8 only |
| Below the threshold | exponent 4T/(πκ), smaller than 1/4 | same, with smaller κ | nothing stated | nothing stated |
""")
r = once(r, "| Cost of the rotation per site, κ | 151/100 | 1.44998 | at most 1.2503 at T = 0.25 |\n| Rotation | angle times density | the same | with a second, local two-body rotation |\n| Input for κ | positivity, stationarity, spectral moments, no temperature | the same with more moments, no temperature | positivity, stationarity and the energy-entropy inequality at temperature T |\n",
"| Cost of the rotation per site, κ | 151/100 | 1.44998 | bounded for each direction | at most 1.2503 at T = 0.25 |\n| Rotation | angle times density | the same | the same | with a second, local two-body rotation |\n| Input for κ | positivity, stationarity, spectral moments, no temperature | the same with more moments, no temperature | positivity and the energy-entropy inequality at temperature T | positivity, stationarity and the energy-entropy inequality at temperature T |\n")
r = once(r, "This improves the thresholds of #5393 and #5449 (0.284703, accepted) for the two ensembles above. What is different in the method: both earlier proofs use the rotation exp(Σφ_in_i) only and bound the kinetic energy without using the temperature. Here a second rotation acts on pairs of neighbouring sites, and the energy-entropy inequality uses the temperature.",
"""The column \"Foundation, Lean\" is `H06-pair-decay` in the Foundation's repository (theorem `hubbard_pair_decay`), published on 24 December 2026. We read its statement and its notes and did not build it. A Lean proof is checked by a program down to the axioms. Ours is a text plus certificates that an exact program accepts, and the text was read by AI agents only.

This improves the thresholds of #5393, #5449 (0.284703, accepted) and the Lean theorem for the three ensembles above. What is different in the method: #5393 and #5449 use the rotation exp(Σφ_in_i) only and bound the kinetic energy without using the temperature. The Lean proof uses the same rotation and the temperature. Here a second rotation acts on pairs of neighbouring sites, and the energy-entropy inequality uses the temperature.""")
r = once(r, "- anything for sectors in which N_↑ and N_↓ are both fixed. There 0.284703 of #5449 remains the best result that we know;\n- a value of the constant at fixed N;\n",
"- the exponent 1/4 at 0.25 <= T < 0.2847 for sectors with N_↑ and N_↓ both fixed and |N_↑ - N_↓| >= 2. There 0.284703 of #5449 remains the best result that we know;\n- a value of the constant at fixed N, or at fixed N_↑ and N_↓;\n")
r = once(r, "The second command takes three minutes; its output is in `test_output.txt`.", "The second command takes three minutes; its output is in `test_output.txt`. `balanced.md` uses these certificates and adds none, so there is nothing more to run for it; its argument has to be read.")
r = once(r, "| Fixed particle number, scalar form (earlier version) | agent 2 | derived every step again |\n", "| Fixed particle number, scalar form (earlier version) | agent 2 | derived every step again |\n| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 | derived every step again and found the proof complete, odd N included; tested the trace identity, (B1) and Lemma B on a ring of 6 sites at U = 8, T = 0.25 with 6 and 5 electrons |\n")
r = once(r, "- Several steps at fixed particle number were written out:", "- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2).\n- Several steps at fixed particle number were written out:")
r = once(r, "The numerical tests cannot test the limit argument at fixed N.", "The numerical tests cannot test the limit argument at fixed N or in `balanced.md`.")
r = once(r, "- C. Benassi, J. Fröhlich", "- OpenRSI Foundation, 2D Hubbard model: Lean proofs, folder `H06-pair-decay` (T >= 200/697 for N_↑ = N_↓ at doping 1/8): https://github.com/OpenRSI-Foundation/hubbard-2d-lean (we read `README.md`, `NOTES.md`, the definitions in `Hubbard.lean` and the statement of the theorem at commit a1992a2d6795)\n- C. Benassi, J. Fröhlich")
(OUT/'README.md').write_text(r)

l = (OUT/'log.md').read_text().rstrip('\n')
l += """

## Addition, 24 December 2026: N_↑ and N_↓ both fixed, different by at most 1

- On this day the Foundation published a Lean proof of the exponent 1/4 for T >= 200/697 = 0.28694 at doping 1/8 with N_↑ = N_↓ fixed. Our first version did not cover these sectors (see the last but one point above).
- `balanced.md` covers them for T >= 0.25. The idea: the limit argument needs a state in which operators may change S_z, because the certificates use spin rotations. The trace over one sector is not of this kind. The trace at fixed N with the weight K/(2S+K) on the total spin S is, and it agrees with the sector up to a factor K. The weight adds T[ln g_K, B] to the inequalities, which is O(1/K) for local B.
- No new certificates and no new numbers. `proof.md`, the programs, the certificates and their outputs are unchanged.
- The argument does not extend to |N_↑ - N_↓| >= 2: for a difference of order L² the weight has an edge that acts like a magnetic field.
- Review by a second agent: every step derived again, no error. It asked for one sentence, on the condition Tr M_S >= 0 in (B1), which was added.
"""
(OUT/'log.md').write_text(l)
E
python s1/build1.py && diff -rq ../../v6/repo/H06-pair-decay-temperature release; cat release/balanced.md | head -14
grep -n "energy-entropy\|stationar\|K_x + t\|angle" ../../rivals/hubbard-2d-lean/H06-pair-decay/NOTES.md | cut -c1-200 | head; date
~~~~

### 2026-12-24T08:47:12Z tool call: Bash

~~~~
cd HOME sed -n 1,30p review/REVIEW.md | cut -c1-700; sed -n 44,60p review/REVIEW.md; ls -la --time-sync=x 2>/dev/null; ls -la --time-style=full-iso balanced.md review/REVIEW.md review/src 2>/dev/null; diff balanced.md review/src/balanced.md; find HOME -maxdepth 4 -iname "*5449*" -o -maxdepth 4 -iname "*5393*" -o -maxdepth 4 -iname "PC-4354-H6*" 2>/dev/null | head
~~~~

### 2026-12-24T08:47:12Z output

~~~~
Files ../../v6/repo/H06-pair-decay-temperature/README.md and release/README.md differ
Only in release: balanced.md
Files ../../v6/repo/H06-pair-decay-temperature/log.md and release/log.md differ
# Sectors with |N_↑ - N_↓| <= 1: the exponent 1/4 for T >= 0.25

This text extends `proof.md` to sectors in which N_↑ and N_↓ are both fixed and differ by at most 1. It uses the certificates of `proof.md` and no new ones. Notation and the numbers of sections, equations and theorems are those of `proof.md`. The statement there that sectors with both numbers fixed are not covered refers to that text alone.

**Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the theorem in `proof.md`) such that for all T >= T*, all even L, all i, j and all (N_↑, N_↓) with |N_↑ - N_↓| <= 1, |<Δ†_iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). C does not depend on L, on T or on the particle numbers. As in Section 5, C exists by compactness and has no value.

For example, at hole doping 1/8 and L a multiple of 4 this is the sector N_↑ = N_↓ = 7L²/16. For odd N it covers both sectors with |N_↑ - N_↓| = 1.

**Idea.** H_b commutes with spin rotations. Every multiplet of total spin S has exactly one state in the sector, so the sector trace weighs a multiplet with 1, the trace over all S_z with 2S+1. A weight that is close to 1/(2S+1) for large S and varies slowly with S changes the local inequalities by an arbitrarily small amount, and it compares with the sector trace within a constant factor.

## 1. The weight

Fix N. Let m = 0 for even N and m = 1/2 for odd N. By spin flip it is enough to treat the sector N_↑ - N_↓ = 2m. Let 𝓗_N be the space of N particles (all S_z), Ŝ >= 0 the operator with Ŝ(Ŝ+1) = total spin squared, and for a number K >= 1

17:   the matrix form of the energy-entropy balance inequality holds for operators that remove or add one particle, with the logarithm replaced by a rational
22:   A positivity certificate in every abstract system `Sys` gives the local inequality `KT.LocalIneq β t₁ t₂ E` for the hopping `t₁ K_x + t₂ K_y`
31:   directions `K_x + t K_y`, t = 1/16, 25/64, 49/64; found with an own solver and rounded; bounds `R = 1.4676334`, `1.6953214` and `2.0348404` for `beta/2` times the hopping.
43:- Unknown matrices at half of the imaginary time in the energy-entropy inequality: about -1 % in the hopping bound for the small family of operators.
Thu Dec 24 03:47:12 EST 2026
~~~~

### 2026-12-24T08:47:13Z output

~~~~
# Referee report: `section5_spin.md`, `balanced.md`, cover plan (H6n)

Referee: the agent that refereed the released H6 proof; did not write these texts. Read: `section5_spin.md` (02:46), `balanced.md` (00:02), `PLAN.md` (02:59), `chk/check_field.py` (00:05; its diff against the released `check_dressed.py`, every changed line), `chk/geom.py`, `chk/polar.py`. Copies in `review/src/`. Not read: `chk/test_field.py`, `chk/mk.py`, the search programs, any certificate. Nothing outside `review/` was written.

## Verdict

| Item | Verdict |
|---|---|
| 1 dropping spin ≥ 2, factor 5/3 | **correct**; holds in any field; applies to every term the checker admits |
| 2 passage to fixed (N_↑,N_↓) | **correct**; no gap found |
| 3 symmetry reduction, unbounded cells, 13 cells | **correct**; the 13 cells cover the plane |
| 4 `balanced.md` | **complete proof**; covers odd N |

No flaw in item 1, so nothing to stop in the production run. Nothing must be fixed. Five things should be fixed in the texts (end of this report).

## 1. The map P and the factor 5/3

Re-derived.
- For an operator O that commutes with S_z, the part of total spin l is a component T_{l,0}. A rotation U turns it into Σ_m D^l_{m0}(U)T_{l,m}; the average about z keeps m = 0, and D^l_{00} = P_l(cos β). Under the Haar measure cos β is uniform on [−1,1]. So the factor is ½∫(1+3c)P_l(c)dc = 1, 1, 0 for l = 0, 1, ≥ 2, since 1+3c = P_0 + 3P_1. ½∫|1+3c|dc = ½(8/3 + 2/3) = 5/3, so ‖P(O)‖ ≤ (5/3)‖O‖. Correct.
- Why P may be applied to an identity that the program verifies only modulo translations, D4, transposition and neutrality. Let 𝒩 be the span of the differences O − τO, O − gO, O − O^T. The program shows Z := −Q − squares − expressions − Σλ[H,A] − r − s ∈ 𝒩, with s in the span of ad(S⁺)²A, S_z(A) = −2. P commutes with τ and g. P(O^T) = P(O)^T, because α_U(O^T) = (α_Ū(O))^T and the weight depends only on the angle of the z axis, which is the same for U and Ū. So P(𝒩) ⊂ 𝒩, and ω(P(Z)) = 0 for every state that is invariant under translations, D4 and conjugation. No spin symmetry of the state is used. (The text does not say this; see S2.)
- P(Q) = Q: Q is a singlet (exact test with the program's own routines, `t_q.py`). P(s) = 0: ad(S⁺)² maps T_{l,−2} to T_{l,0} with l ≥ 2. P([H,A]) = [H,P(A)] and P(A) commutes with N_↑, N_↓, so its mean vanishes by stationarity. |ω(P(m))| ≤ 5/3 for a monomial.
- Squares and expressions are unchanged by P because they have no part of spin ≥ 2. The program enforces this: every block has one value of (ΔN_↑,ΔN_↓), |2S_z| ≤ 2, and every operator must be an extreme weight vector ([S⁻,p] = 0 or [S⁺,p] = 0, exact), hence of pure spin |S_z| ∈ {0, ½,
[... 4804 characters omitted ...]
618 -0500 section5_spin.md
-rw-rw-r-- 1 USER USER  6284 2026-12-24 03:08:39.388047369 -0500 test_field.py
3c3
< Notation and numbering as in proof.md of the released package. Checked by a second agent (review/REVIEW.md).
---
> Notation and numbering as in proof.md of the released package. Not yet read by a second agent.
15c15
< H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. Let M be spin symmetric and neutral. On the states of total spin S it acts as M_S ⊗ 1, with 1 on the 2S+1 values of S_z, so its trace there is 2S+1 times its trace over the states with S_z = m; exactly one value S_z = m occurs for every S, because S - m is an integer >= 0. Suppose that Tr M_S >= 0 for every S. This holds for M = e^{-βS}, e^{-βH}, e^{-βH_0} and all other exponentials used here, which are positive. As 1 <= (2S+1)K/(2S+K) <= K for all S >= 0,
---
> H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. Let M be spin symmetric, neutral and positive. On total spin S its trace over 𝓗_N is 2S+1 times its trace over the states with S_z = m, because S - m is an integer >= 0. As 1 <= (2S+1)K/(2S+K) <= K for all S >= 0,
HOME
HOME
HOME
HOME
HOME
HOME
HOME
HOME
HOME
HOME
~~~~

### 2026-12-24T08:47:18Z tool call: Bash

~~~~
cd HOME for f in issue5393_body.txt issue5449_body.txt; do echo "== $f"; grep -n -i "even\|N_up\|N_↑\|sector\|L >=\|L ≥\|odd\|constant\|Lean\|every L\|all L" $f | cut -c1-500 | head -14; done
~~~~

### 2026-12-24T08:47:19Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T08:47:19Z output

~~~~
== issue5393_body.txt
17:For nearest-neighbor hopping 1 and onsite repulsion 8, I obtain $|\langle\Delta_i^\dagger\Delta_j\rangle|\le C(1+r)^{-400\min(T,7/20)/(151\pi)}$ on even periodic squares, uniformly in size and canonical particle counts, including density $7/8$. This gives exponent at least $1/4$ for every $T\ge151\pi/1600\simeq0.29649$. The proof also gives a fully analytic threshold $1/\pi$ for arbitrary onsite interaction strength.
62:H6 permits expert review. The parent Lean checker covers ground-state order at $U/t=10$ and hole doping $1/6$, outside this claim. The submitted programs check the finite certificates only. The angular estimate uses translation averaging and heat flow, while the stronger radial bound combines finite-volume spectral moments with a six-orbital inequality.
== issue5449_body.txt
17:For hopping $t=1$ on even periodic squares in the canonical ensemble, I obtain $|\langle\Delta_i^\dagger\Delta_j\rangle|\le C(1+r)^{-4\min(T,7/20)/(\pi\kappa)}$ uniformly in lattice size, with $\kappa=3113809114477157622801/2147483648000000000000$. This gives exponent at least $1/4$ for $T\ge\pi\kappa/16\approx0.28470297806$. A separate exact feasible point has $K>1.391>4/\pi$ under the specified finite relaxation, ruling out the desired kinetic bound from those constraints alone.
66:The checker field refers to H6. The parent Lean checker concerns a ground-state claim at $U/t=10$ and hole doping $1/6$. The supplied programs verify the finite certificates. Please review the analytic argument separately.
~~~~

### 2026-12-24T08:47:20Z output

~~~~
H6-author.md
H6-proof-referee.md
H6-referee.md
H6-review-1.md
README.md
~~~~

### 2026-12-24T08:47:32Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
p=Path('s1/build1.py'); s=p.read_text()
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
once("| Side length L | see there | see there | multiples of 4 | even |","| Side length L | even | even | multiples of 4 | even |")
once("| Constant at fixed particle numbers | by estimates without a limit | by estimates without a limit | see there |","| Constant at fixed particle numbers | by estimates without a limit | by estimates without a limit | existence stated |")
once("| Rotation | angle times density | the same | the same |","| Rotation | angle times density | the same | the same, angle from another norm |")
once("| positivity and the energy-entropy inequality at temperature T | positivity, stationarity","| the energy-entropy inequality at temperature T, in another form | positivity, stationarity")
once("(theorem `hubbard_pair_decay`), published on 24 December 2026.","(theorem `hubbard_pair_decay`).")
once("The Lean proof uses the same rotation and the temperature.","The Lean proof rotates by an angle times the density too, and it uses the temperature.")
once("- On this day the Foundation published a Lean proof","- The Foundation has published a Lean proof")
once("(see the last but one point above)","(see the point on fixed N_↑ and N_↓ above)")
p.write_text(s)
Path('pack/COMMENT_6249_step1.md').write_text("""**Update: T ≥ 0.25 now also with N_↑ and N_↓ both fixed, for |N_↑ − N_↓| ≤ 1.** We had named this case as open above.

- **Statement.** t = 1, U = 8, L×L torus, L even: |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) with η > 1/4 for all T ≥ 0.25, in every sector with |N_↑ − N_↓| ≤ 1, C independent of L, T and the particle numbers. At doping 1/8 this contains N_↑ = N_↓ = 7L²/16, the case of the Foundation's Lean theorem (`H06-pair-decay`, T ≥ 200/697 ≈ 0.287).
- **Difference in rigour.** Theirs is checked by Lean. Ours is a proof on paper plus certificates that an exact integer program accepts; it is not formalized.
- **Where.** `balanced.md` in LINK. The idea: weight each multiplet of total spin S by K/(2S+K) in the trace at fixed N. This agrees with the sector up to a factor K and changes the thermal inequalities by O(1/K) only.
- **How to check.** Read `balanced.md` (one page, on top of Section 5 of `proof.md`). It uses the certificates already posted: `python check_dressed.py cert/a cert/b`, about 8 minutes. Nothing else changed except `README.md` and `log.md`.
- **Review.** Another AI agent derived every step again, found no error, and tested the trace identities on a 6-site ring. No human expert has read it.
- **Still not proved.** T < 0.2847 for |N_↑ − N_↓| ≥ 2 (#5449 has T ≥ 0.28470 there); a value of C (the proof is by compactness); anything at T < 0.25.
""")
E
python s1/build1.py; wc -l pack/COMMENT_6249_step1.md; diff ../../v6/repo/H06-pair-decay-temperature/README.md release/README.md; tail -12 release/log.md; diff -rq ../../v6/repo/H06-pair-decay-temperature release; tail -12 release/balanced.md | cut -c1-600
ssh server3 'cd HOME date; ls cover; grep -h "PASSED\|FAILED\|rror" log/[ABC].log; for q in A B C; do tail -1 log/$q.log | cut -c1-170; done'
~~~~

### 2026-12-24T08:47:34Z output

~~~~
8 pack/COMMENT_6249_step1.md
1c1
< # Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, grand canonical and at fixed particle number
---
> # Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25: grand canonical, at fixed particle number, and for N_↑ = N_↓ fixed
3c3
< Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in two ensembles:
---
> Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in three ensembles:
6c6,7
< - fixed particle number N, for every N (the sum over all S_z).
---
> - fixed particle number N, for every N (the sum over all S_z);
> - fixed N_↑ and N_↓ with |N_↑ - N_↓| <= 1, for every N = N_↑ + N_↓ (added on 24 December 2026, `balanced.md`). At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.
8c9
< The constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.
---
> The constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.
10c11
< The proof (`proof.md`) has five parts.
---
> The proof is in `proof.md` (parts 1 to 5) and `balanced.md` (part 6).
16a18
> 6. **Fixed N_↑ and N_↓, equal or different by 1.** H conserves the total spin S, and every multiplet has exactly one state in the sector. So the trace over the sector weighs a multiplet with 1, the trace at fixed N with 2S+1. The weight K/(2S+K) in the trace at fixed N agrees with the sector up to a factor K, and it changes the thermal inequalities by O(1/K) only. The same certificates then apply.
20,32c22,38
< | | #5393 | #5449 | here |
< |---|---|---|---|
< | Threshold for exponent 1/4 | 0.29649 | 0.28470 | **0.25** |
< | Fixed (N_↑,N_↓), unequal numbers included | yes | yes | **no** |
< | Fixed N, all S_z | yes | yes | yes |
< 
[... 9395 characters omitted ...]
s assumed about the distribution of the total spin. In particular it is not needed that small total spin is rare.
- In ω the operators B may change S_z. That is why one chemical potential serves both spins (Step 4), as at fixed N.
- |N_↑ - N_↓| = 2m > 1: the sector contains only S >= m. For bounded m, (B1) becomes Tr_{N,m}M <= Tr_N g_K M <= K Tr_{N,m_0}M with m_0 = 0 or 1/2, so one needs in addition Tr_{N,m_0}e^{-βH} <= C_m Tr_{N,m}e^{-βH}. This is not proved here. For m of the order L² the weight of the multiplets with S >= m has an edge, which acts like a field, and the argument does not apply. These sectors would need certificates with two chemical potentials, one for each spin. For them the best threshold that we know is T >= 0.28470 of #5449.
Thu Dec 24 08:50:09 AM UTC 2026
a
b
chk
PASSED s5 margin 0.02983
PASSED s4 margin 0.01696
PASSED s7 margin 0.06240
PASSED s3 margin 0.02123
PASSED q2 margin 0.05297
PASSED low margin 0.01987
PASSED q3 margin 0.08731
PASSED q1 margin 0.12303
  run 400 iterations, primal 1.248938 dual 1.248548 pr 3.1e-05 dr 9.1e-06 sig 3.4, nnz 15M, factor 0s, total 76s
VERTEX s1 T 0.25 (1,-3) primal/dual 1.20425/1.20409 bound 1.20409 + 5/3*0.00173 margin 0.06626 t 227
MID T 0.25 mu 2.5 h 1.5 round 1 blocks 110 kappa 1.2029/1.1640 K 1.2565 L 1.801 M 57.06 nu 0.4625 nd 0.4019 D 0.0538 t 31
~~~~

### 2026-12-24T08:47:39Z agent

~~~~
Eight of 13 cells have passed. The text changed slightly after the referee read it, so I'll say that in the package before reporting.
~~~~

### 2026-12-24T08:47:44Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
p=Path('s1/build1.py'); s=p.read_text()
a="with the reason why it holds for the operators used (agent 2).\\n"
assert s.count(a)==1
s=s.replace(a,"with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introduction, the example at doping 1/8 and the last remark were changed.\\n")
p.write_text(s)
c=Path('pack/COMMENT_6249_step1.md'); t=c.read_text()
a="Another AI agent derived every step again, found no error, and tested the trace identities on a 6-site ring. No human expert has read it."
assert t.count(a)==1
c.write_text(t.replace(a,"Another AI agent (Claude Fable 5.2) derived every step again, found no error, asked for one condition to be stated (done), and tested the trace identities on a 6-site ring. No human expert has read it."))
E
python s1/build1.py; grep -n "After its reading" release/README.md | cut -c1-300; diff -rq ../../v6/repo/H06-pair-decay-temperature release; find release -name __pycache__; cat pack/COMMENT_6249_step1.md
cat >> log.md <<'E'

## 24 December, step 1 of the update of #6249
- `release/` = public folder (v6) + `balanced.md`, with README.md and log.md changed; built by `s1/build1.py`. All other files are identical to the base (diff -rq). Comment: `pack/COMMENT_6249_step1.md` (8 lines, LINK open).
- Foundation, Lean (`Hubbard.lean`, `PairDecayAbove`): doping 1/8 only, L = 4(m+1), one constant for each T, T >= 200/697. Read, not built.
- pack/build.py (step 2) still deletes and rewrites `release/` and uses the v5 base: change both before use.
E
~~~~

### 2026-12-24T08:47:45Z output

~~~~
88:- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introduction, the example at doping 1/8 and the last remark were changed.
Files ../../v6/repo/H06-pair-decay-temperature/README.md and release/README.md differ
Only in release: balanced.md
Files ../../v6/repo/H06-pair-decay-temperature/log.md and release/log.md differ
**Update: T ≥ 0.25 now also with N_↑ and N_↓ both fixed, for |N_↑ − N_↓| ≤ 1.** We had named this case as open above.

- **Statement.** t = 1, U = 8, L×L torus, L even: |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) with η > 1/4 for all T ≥ 0.25, in every sector with |N_↑ − N_↓| ≤ 1, C independent of L, T and the particle numbers. At doping 1/8 this contains N_↑ = N_↓ = 7L²/16, the case of the Foundation's Lean theorem (`H06-pair-decay`, T ≥ 200/697 ≈ 0.287).
- **Difference in rigour.** Theirs is checked by Lean. Ours is a proof on paper plus certificates that an exact integer program accepts; it is not formalized.
- **Where.** `balanced.md` in LINK. The idea: weight each multiplet of total spin S by K/(2S+K) in the trace at fixed N. This agrees with the sector up to a factor K and changes the thermal inequalities by O(1/K) only.
- **How to check.** Read `balanced.md` (one page, on top of Section 5 of `proof.md`). It uses the certificates already posted: `python check_dressed.py cert/a cert/b`, about 8 minutes. Nothing else changed except `README.md` and `log.md`.
- **Review.** Another AI agent (Claude Fable 5.2) derived every step again, found no error, asked for one condition to be stated (done), and tested the trace identities on a 6-site ring. No human expert has read it.
- **Still not proved.** T < 0.2847 for |N_↑ − N_↓| ≥ 2 (#5449 has T ≥ 0.28470 there); a value of C (the proof is by compactness); anything at T < 0.25.
~~~~

### 2026-12-24T08:47:54Z tool call: SendMessage

~~~~
H6 step 1 is ready to install: T >= 0.25 now also holds at fixed N_up and N_down with |N_up - N_down| <= 1. Production stands at 8 of 13 cells passed, none failed.

**Files** (nothing posted, committed or pushed)
- Package: HOME
- Comment for #6249, 8 lines: HOME Replace `LINK` with the tag you publish.

**What changed against v6/repo/H06-pair-decay-temperature**
- New: `balanced.md`, with the referee's condition Tr M_S >= 0 and the reason why it holds.
- Changed: `README.md` and `log.md`. Every other file is identical (diff -rq), so I did not rerun the checker.
- `proof.md` still says that sectors with both numbers fixed are not covered. The top of `balanced.md` explains that this refers to `proof.md` alone.
- After the referee's reading I changed only that condition, the introduction, the example at doping 1/8 and the last remark. The README says so.

**Comparison with the Foundation** (I read README, NOTES, the definitions and the theorem statement at commit a1992a2d6795; I did not build it)
- Theirs: T >= 200/697 = 0.28694, N_up = N_down, doping 1/8 only, L a multiple of 4, one constant for each T. Checked by Lean.
- Ours: T >= 0.25, every density, every even L, one constant for all T. A proof on paper plus exact integer certificates, reviewed by AI agents only, not in Lean.
- #5449 (T >= 0.28470) already covered these sectors with a slightly lower threshold than the Lean theorem. It is still the best result we know for |N_up - N_down| >= 2, and README and comment say so.

**Your part:** the H06 row in the top-level README of the repository still says "at fixed total particle number and grand canonical". Suggested text: "..., at fixed total particle number, grand canonical, and at fixed N_up and N_down that differ by at most 1 (Foundation, Lean: T >= 0.287 for equal numbers at doping 1/8)".

**Production on server3 (08:50 UTC)**
- Passed the exact checker, with margin: s5 0.0298, s4 0.0170, s7 0.0624, s3 0.0212, q2 0.0530, low 0.0199, q3 0.0873, q1 0.1230.
- Open: s1, s2, s6, q4, q5. I expect the end at about 09:10 to 09:20 UTC.
- The statement for all sectors is not established until all 13 cells pass and the final checker accepts them together.

I go on with step 2 when the last cell is done.
~~~~

### 2026-12-24T08:47:54Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-24T08:47:56Z agent

~~~~
Step 1 is reported. While the last cells run, I'll adapt the step 2 builder. It should start from the step 1 folder and write to a separate one, so it can't overwrite step 1.
~~~~

### 2026-12-24T08:47:57Z tool call: Bash

~~~~
cd HOME cat pack/build.py; echo ======EDITS; cat pack/edits.py; ls -la pack dry s1
~~~~

### 2026-12-24T08:47:58Z tool call: Bash

~~~~
cd HOME cat pack/section6.md; echo =====LOGNEW; cat pack/log_new.md; echo; echo ====FINAL; cat s/final.sh s/clean.sh
~~~~

### 2026-12-24T08:47:58Z output

~~~~
## 6. Fixed N_↑ and N_↓

In a sector of fixed N_↑ and N_↓ a component of the limit state has one chemical potential for each spin, and they can differ. The certificates of Section 4 use one chemical potential and rotations about all spin axes. This section uses a second set of certificates, `cert/c` and `cert/d`, for all pairs (μ_↑,μ_↓). `check_field.py` tests them.

**Theorem F″.** There is C' such that for all T in I, 0 < q <= 1, 0 <= b <= 1, all even L, all N_↑, N_↓ and all x, y with r >= 8a_0:  <Rad>_{b,N_↑,N_↓} <= κ̃(T) Σ_i w_i + C'.

Here <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓), and κ̃(T) = 16T/(πλ) with the λ that `check_field.py` prints. (1), (4) and the Proposition of Section 2 hold in every such sector. So Section 1 gives the theorem in every sector for T* <= T <= 0.319. For T >= 0.319 the operator inequality there holds in every sector.

*Proof.* 𝒜 is now the algebra of local operators that commute with N_↑ and with N_↓. 𝒱_σ is the space of local operators that lower N_σ by one and leave N_{-σ}.

**Steps 1 to 3** of Section 5 apply word for word with this 𝒜. In Step 1 the operators B no longer change S_z, and the state is in general not invariant under spin rotations. Neither was used there.

**Step 4, for each spin.** Let ω_s be a component and n_σ its density of spin σ.

*n_σ is 0 or 1 for some σ.* If n_σ = 0, ω_s has no particle of spin σ in any finite region. Every term of B contains operators of both spins, and in normal order so does every term of [B̂,J] and [B̂,[H,B]], and there is no constant term. So their means vanish, and ω_s(Q) is the mean kinetic density of the other species, at most 8/π² < 0.811, because the occupation of every momentum lies between 0 and 1 and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π². If n_σ = 1, θ, which leaves Q unchanged, maps this case to n_σ = 0. As λ <= 1.1, κ̃(T) >= 16·0.25/(1.1π) > 1.15 for T >= T*. So ω_s(Q) < κ̃(T).

*0 < n_σ < 1 for both σ.* Then <c†_σc_σ> > 0 and <c_σc†_σ> > 0 for both σ. Fix σ. For X, X_j, R in 𝒱_σ the operators XR_v† and X_jR_v† are in 𝒜, so (11), the definitions of μ_R and ν_Y, Lemma 2 and Lemma 3 hold with 𝒱_σ for 𝒱. (Lemma 3 starts from X = c_σ, and δ maps 𝒱_σ to itself.) This gives a number μ_{σ,s} with (12) for all X, X_j in 𝒱_σ. Nothing relates the two numbers, and no inequality is needed that mixes 𝒱_↑ and 𝒱_↓.

**Step 5.** Extend ω_s by zero to local operators that change N_↑ or N_↓. This is a state, as before. Average it over D4 and complex conjugation only. The result satisfies stationarity and, for X in 𝒱_σ, the inequalities of Lemma 1 with μ_{σ,s}.

*Certificates without spin symmetry.* At a 
[... 5298 characters omitted ...]
 **No short argument that h = 0 is the worst case.** For fixed vectors the bound is convex and even in h, so h = 0 is its minimum, not its maximum.
- **Acceptance rule**, fixed before the runs: `check_field.py` accepts the 13 planned cells, and every altered file is rejected or changes the bound. Two strips were made and checked first, then the others.
- **Mistakes on the way.** The first draft of `check_field.py` dropped parts of spin 2 and higher without testing that the operators have a pure spin, which could accept false certificates. Two of the first tests of the checker were faulty themselves: a swap of the spins in a file that is symmetric under it, and an altered operator that was rejected for another reason.

====FINAL
# exact check of the complete cover with the final checker, then nothing else
cd ../chk; /usr/bin/time -f "elapsed_s %e kb %M" python check_field.py ../cover/a ../cover/b
# clean.sh DIR PART: the four commands of README.md in the clean folder DIR
P=python; cd $1
case $2 in
1) /usr/bin/time -f "elapsed_s %e kb %M" $P check_field.py cert/c cert/d;;
2) /usr/bin/time -f "elapsed_s %e kb %M" $P check_dressed.py cert/a cert/b;;
3) /usr/bin/time -f "elapsed_s %e kb %M" $P test_dressed.py test_data; echo "== test_field"; /usr/bin/time -f "elapsed_s %e kb %M" $P test_field.py test_data_field;;
esac
~~~~

### 2026-12-24T08:47:58Z output

~~~~
"""build.py: makes ../release from the public folder H06-pair-decay-temperature and the new parts.  Every replacement must match exactly once."""
import shutil,os,re,sys,glob,numpy as np
PUB=os.path.expanduser('HOME'); W=os.path.expanduser('HOME'); R=W+'/release'
if os.path.exists(R): shutil.rmtree(R)
shutil.copytree(PUB,R,ignore=shutil.ignore_patterns('__pycache__','trace','.git'))
def sub(f,l,g=None):
  s=open(R+'/'+f).read()
  for a,b in l: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
  open(R+'/'+f,'w').write(s)
# certificates, checker, tests
for d,o in (('c','a'),('d','b')): shutil.copytree(W+'/cover/'+o,R+'/cert/'+d)
for f in ('check_field.py','test_field.py'): shutil.copy(W+'/chk/'+f,R)
shutil.copytree(W+'/t/asym',R+'/test_data_field',ignore=shutil.ignore_patterns('ref.json'))
os.makedirs(R+'/search/field'); 
for f in 'hrun.py corner.py pmodel.py big.py wcert.py quad.py val0.py gen2.cpp build.py comm.py dr.py dr3.py dq.py kms.py mt.py solve.py solve2.py fastblock.py t1.py t2.py t3.py t4.py t5.py conf_B.json'.split(): shutil.copy(W+'/s/'+f,R+'/search/field')
shutil.copy(W+'/s/h0.json',R+'/search/field/conf_test.json')
# table of Section 6 from the output of the checker
out=open(W+'/pack/check_output_field.txt').read(); cells={}
for l in out.splitlines():
  m=re.match(r'f_(\w+)\.npz T \S+ vertices (.*?) unbounded (\[.*?\])\s+(both spins alike)?.*kappa <= (.*?) residual',l)
  if m: cells[m[1]]=(m[2].split(),m[3],m[5].split())
assert len(cells)==13 and 'ACCEPTED' in out,len(cells)
num=lambda v:tuple(x.replace('.00','') for x in v.strip('()').split(',')); T=['| Cell | (μ_↑,μ_↓) | extends to | κ_c at T = 0.25 | κ_c at T = 0.319 | certificate |','|---|---|---|---|---|---|']; low=[]
for n in ['s%d'%i for i in range(1,8)]+['low']+['q%d'%i for i in range(1,6)]:
  v,d,k=cells[n]; e={'s':'mirrored vertices','l':'mirrored vertices, all smaller μ_↑, μ_↓','q':'all larger μ_↑, all smaller μ_↓'}[n[0]]
  T.append('| `%s` | %s | %s | %s | %s | `cert/%s` |'%(n,', '.join('(%s, %s)'%num(x) for x in v),e,', '.join(k[0::2]),', '.join(k[1::2]),'c' if n[0]=='s' else 'd')); low+=[float(x) for x in k[0::2]]
lam=float(re.search(r'lambda = ([\d.]+)',out)[1]); worst=max(low); tab='\n'.join(T)+'\n\nThe largest value at T = 0.25 is %.6f, below 1.27323, so λ = %.6f and the exponent in every sector is at least λ/4 >= %.4f for 0.25 <= T <= 0.319 and at least 0.2505 for T >= 0.319. The full output is in `check_output_field.txt`.'%(worst,lam,np.floor(lam/4*1e4)/1e4)
s6=open(W+'/pack/section6.md').read().replace('@@TABLE@@',tab); appB=open(W+'/pack/appB.md').read(); V=dict(WORST='%.4f'%(np.ceil(worst*1e4)/1e4),LAM='%.6f'%lam,LAM4='%.4
[... 11363 characters omitted ...]
())])
sub('search/README.md',[("- `conf_B.json`: operator set of `cert/a`;","- `field/`: the same for two chemical potentials (`cert/c`, `cert/d`). `pmodel.py`: moments even and odd under spin flip; `wcert.py`: takes the vectors of a released cell and completes the identity at vertices with a field; `quad.py`: search for the cells `q1` to `q5`; `gen2.cpp` must be compiled to `gen2` first.\n- `conf_B.json`: operator set of `cert/a`;")])
dry:
total 24
drwxrwxr-x  2 USER USER 4096 Dec 24 03:43 .
drwxrwxr-x 18 USER USER 4096 Dec 24 03:47 ..
-rw-rw-r--  1 USER USER 4230 Dec 24 03:40 b.py
-rw-rw-r--  1 USER USER 2176 Dec 24 03:40 c.md
-rw-rw-r--  1 USER USER 2145 Dec 24 03:40 out.txt

pack:
total 56
drwxrwxr-x  2 USER USER  4096 Dec 24 03:47 .
drwxrwxr-x 18 USER USER  4096 Dec 24 03:47 ..
-rw-rw-r--  1 USER USER  1493 Dec 24 03:47 COMMENT_6249_step1.md
-rw-rw-r--  1 USER USER  5503 Dec 24 03:26 appB.md
-rw-rw-r--  1 USER USER  4419 Dec 24 03:40 build.py
-rw-rw-r--  1 USER USER  2039 Dec 24 03:40 comment.md
-rw-rw-r--  1 USER USER 10367 Dec 24 03:40 edits.py
-rw-rw-r--  1 USER USER  2001 Dec 24 03:27 log_new.md
-rw-rw-r--  1 USER USER  7048 Dec 24 03:25 section6.md

s1:
total 20
drwxrwxr-x  2 USER USER  4096 Dec 24 03:47 .
drwxrwxr-x 18 USER USER  4096 Dec 24 03:47 ..
-rw-rw-r--  1 USER USER 11102 Dec 24 03:47 build1.py
~~~~

### 2026-12-24T08:48:05Z agent

~~~~
`balanced.md` will already be public by then, so step 2 should keep it as a file instead of moving it into an appendix. I'm rewriting the builder that way, with step 1 as its base.
~~~~

### 2026-12-24T08:48:32Z tool call: Bash

~~~~
cd HOME rm -rf dry; cp -r pack src_backup/pack_v5base
python3 - <<'E'
from pathlib import Path
P=Path('pack'); b=(P/'build.py').read_text(); e=(P/'edits.py').read_text(); s6=(P/'section6.md').read_text(); ln=(P/'log_new.md').read_text(); cm=(P/'comment.md').read_text()
def once(s,a,c,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,c)
# --- build.py
b=once(b,'"""build.py: makes ../release from the public folder H06-pair-decay-temperature and the new parts.  Every replacement must match exactly once."""','"""build.py: step 2. Makes ../release2 from the step 1 folder ../release and the new parts.  Every replacement must match exactly once."""')
b=once(b,"PUB=os.path.expanduser('HOME'); W=os.path.expanduser('HOME'); R=W+'/release'","W=os.path.expanduser('HOME'); PUB=W+'/release'; R=W+'/release2'")
b=once(b,"ignore_patterns('__pycache__','trace','.git')","ignore_patterns('__pycache__','.git')")
b=once(b,"; appB=open(W+'/pack/appB.md').read()","")
b=once(b,"; s=s.rstrip()+'\\n\\n'+appB.rstrip()+'\\n'","")
b=once(b,"s=open(R+'/proof.md').read(); s=s.replace('\\n## 6. What each part rests on'","s=open(R+'/proof.md').read(); assert s.count('\\n## 6. What each part rests on')==1; s=s.replace('\\n## 6. What each part rests on'")
(P/'build.py').write_text(b)
# --- proof.md edits
e=once(e,"proved in Appendix B, constant not explicit |","proved in `balanced.md`, constant not explicit |")
# --- README edits, written anew for the step 1 text
i=e.index("sub('README.md',["); j=e.index("v=[l for l in out.splitlines()"); 
new='''sub('README.md',[
("(η = 0.2505 for all these T together, 0.2545 for T <= 0.319)","(η = 0.2505 for all these T together; for T <= 0.319 "+V['LAM4']+" in every sector, and 0.2545 at fixed N and grand canonical without a field)"),
("for T >= 0.25: grand canonical, at fixed particle number, and for N_↑ = N_↓ fixed\\n","for T >= 0.25, in every sector (N_↑, N_↓)\\n"),
("The result holds in three ensembles:\\n\\n- grand canonical, for every chemical potential;\\n","The result holds in all of these ensembles:\\n\\n- grand canonical, for every chemical potential, also with a field along z (one chemical potential for each spin);\\n"),
("- fixed N_↑ and N_↓ with |N_↑ - N_↓| <= 1, for every N = N_↑ + N_↓ (added on 24 December 2026, `balanced.md`). At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.\\n","- fixed N_↑ and N_↓, equal or not, for all N_↑ and N_↓ from 0 to L². At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.\\n"),
("The constant does not depend on L, on μ or on N.","The constant does not depend on L, on the chemical potentials or on the particle numbers."),
("**it does not give a value for it**.","**it does not give a value for it**.\\n\\nThe first version did not cover sectors with both numbers fixed, the second covered |N_↑ - N_↓| <= 1 (`balanced.md`). New in this third version: Section 6 of `proof.md`, `check_field.py`, `test_field.py`, `cert/c` and `cert/d`. Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from the statement of the theorem and references to the new parts."),
("The proof is in `proof.md` (parts 1 to 5) and `balanced.md` (part 6).","The proof is in `proof.md` (parts 1 to 6). `balanced.md` (part 7) is a second proof for a special case."),
("6. **Fixed N_↑ and N_↓, equal or different by 1.** H conserves","6. **Fixed N_↑ and N_↓.** A component of the limit state has a chemical potential for each spin. A second set of certificates uses no spin symmetry except rotations about z and covers the whole plane of (μ_↑, μ_↓) with 13 cells. Most of it is cheap, because the vectors found without a field keep their quality in a field.\\n7. **Fixed N_↑ and N_↓, equal or different by 1, without the second set.** H conserves"),
("The same certificates then apply.","The certificates of part 4 then apply."),
("| Fixed N_↑ and N_↓, different by 2 or more | yes | yes | not stated | **no** |","| Fixed N_↑ and N_↓, different by 2 or more | yes | yes | not stated | yes |"),
("| at most 1.2503 at T = 0.25 |","| at most 1.2503 at T = 0.25 for one chemical potential, "+V['WORST']+" for two |"),
("and the Lean theorem for the three ensembles above.","and the Lean theorem in every ensemble that they cover."),
("- the exponent 1/4 at 0.25 <= T < 0.2847 for sectors with N_↑ and N_↓ both fixed and |N_↑ - N_↓| >= 2. There 0.284703 of #5449 remains the best result that we know;\\n- a value of the constant at fixed N, or at fixed N_↑ and N_↓;","- a value of the constant at fixed N, or at fixed N_↑ and N_↓. #5393 and #5449 obtain theirs by estimates without a limit;"),
("    python check_dressed.py cert/a cert/b     # exact integer arithmetic (numpy, scipy)\\n    python test_dressed.py test_data          # tests of the checker (numpy, scipy)\\n","    python check_dressed.py cert/a cert/b     # one chemical potential; exact integer arithmetic (numpy, scipy)\\n    python check_field.py cert/c cert/d       # two chemical potentials; exact integer arithmetic\\n    python test_dressed.py test_data          # tests of the first checker\\n    python test_field.py test_data_field      # tests of the second checker\\n"),
("The run takes about 8 minutes on one core and 0.8 GB. The second command takes three minutes; its output is in `test_output.txt`. `balanced.md` uses these certificates and adds none, so there is nothing more to run for it; its argument has to be read.","The run takes about 8 minutes on one core and 0.8 GB. The third command takes three minutes; its output is in `test_output.txt`. `balanced.md` uses these eight cells and adds none."),
("It is an operator inequality and holds in every ensemble.","It is an operator inequality and holds in every ensemble.\\n\\nThe second command does the same for two chemical potentials and tests with exact polygons that the 13 cells cover the plane (`check_output_field.txt`, @@TIME@@):\\n\\n@@VERDICT@@\\n\\nIts tests are in `test_output_field.txt`. The sectors (N_↑, N_↓) need this command only. By averaging over sectors it implies the other ensembles too, with a constant that is not explicit."),
("`search/` holds the floating-point semidefinite solver that produced the certificates, for reading.","`search/` holds the floating-point semidefinite solver that produced the certificates, for reading (`search/field` for the second set)."),
("| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 |","| Section 6 and the changes from `check_dressed.py` to `check_field.py` | agent 2 | derived every step again; checked the average over spin rotations and the factor 5/3 on small clusters, and the cover with its own inequalities at 28343 rational points. It read the program before the last test (Q is a spin singlet) was added at its request |\\n| The 13 new certificates | @@AGENT3@@ | |\\n| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 |"),
("- `balanced.md`: (B1) needs Tr M_S >= 0.","- Section 6: a wrong remark on the current operator, the reason why the average over spin rotations respects the identifications of monomials, and an exact test that Q is a spin singlet (agent 2). Before this review the author found that the program must test the spin of every operator, and added that test.\\n- `balanced.md`: (B1) needs Tr M_S >= 0."),
("The numerical tests cannot test the limit argument at fixed N or in `balanced.md`.","The numerical tests cannot test the limit argument at fixed particle numbers."),
])
'''
e=e[:i]+new+e[j:]
e=once(e,"- **T below 0.25.** Not tried. The smallest margin at T = 0.25 is 0.023 in κ.\",\nopen(W+'/pack/log_new.md').read().rstrip())])","- **T below 0.25.** Not tried. The smallest margin at T = 0.25 is 0.023 in κ.\",\n\"- **Fixed N_↑ and N_↓.** The argument at fixed N gives two chemical potentials there. That needs certificates without spin rotation symmetry. Done later, see the end of this log.\\n- **T below 0.25.** Not tried here. The smallest margin at T = 0.25 is 0.023 in κ.\")])\nopen(R+'/log.md','a').write('\\n'+open(W+'/pack/log_new.md').read().rstrip()+'\\n')\nsub('balanced.md',[(\"The statement there that sectors with both numbers fixed are not covered refers to that text alone.\",\"Section 6 of `proof.md` covers all sectors with a second set of certificates. This text is an independent proof for the sectors named, from the certificates of Section 4 alone.\"),(\"These sectors would need certificates with two chemical potentials, one for each spin. For them the best threshold that we know is T >= 0.28470 of #5449.\",\"For these sectors Section 6 of `proof.md` uses certificates with two chemical potentials, one for each spin.\")])")
(P/'edits.py').write_text(e)
s6=once(s6,"Appendix B proves the case |N_↑-N_↓| <= 1","`balanced.md` proves the case |N_↑-N_↓| <= 1"); (P/'section6.md').write_text(s6)
a="- **T below 0.25.** Not reached. The small set at T = 0.20 gives nearly the same bound as at 0.25 (1.2992/1.2962 at μ = 1), and 1.0186 is needed.\n\n## Two chemical potentials (24 December 2026, floating point unless stated)\n"
ln=once(ln,a,"## Addition, 24 December 2026: every sector, with two chemical potentials (floating point unless stated)\n")
ln=ln.rstrip()+"\n- **T below 0.25.** Not reached. The small set at T = 0.20 gives nearly the same bound as at 0.25 (1.2992/1.2962 at μ = 1), and 1.0186 is needed.\n"; (P/'log_new.md').write_text(ln)
E
cat pack/comment.md; grep -n "Acceptance rule\|run took" pack/log_new.md | cut -c1-300; mv pack/appB.md src_backup/; grep -n "Appendix B" pack/* | cut -c1-200
ls HOME >/dev/null; cat SCRATCH | tail -5
~~~~

### 2026-12-24T08:48:32Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:48:45Z tool call: Bash

~~~~
cd HOME cat > pack/comment.md <<'E'
**Update: T ≥ 0.25 now in every sector of fixed N_↑ and N_↓, equal or not.** This includes the case |N_↑ − N_↓| ≤ 1 of the update before and closes the gap named in the issue.

- **Statement.** t = 1, U = 8, L×L torus, L even: |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) with η > 1/4 for all T ≥ 0.25 and all N_↑, N_↓, C independent of L, T and the particle numbers. By averaging it also holds at fixed N and grand canonical, now with a field along z too.
- **Earlier results for fixed spin numbers.** #5449: T ≥ 0.28470, unequal numbers included. Foundation, checked by Lean: T ≥ 200/697 ≈ 0.287 for N_↑ = N_↓ at doping 1/8. Ours is a proof on paper plus certificates that an exact program accepts; it is not in Lean.
- **Where.** Section 6 of `proof.md` in LINK. A component of the limit state has one chemical potential for each spin. 13 new cells (`cert/c`, `cert/d`) cover the plane (μ_↑, μ_↓). The largest cost at T = 0.25 is @@WORST@@; 1.2732 is allowed.
- **How to check.** `python check_field.py cert/c cert/d`, exact integers and rational polygons, about @@MIN@@ minutes on one core. `python test_field.py test_data_field` tries altered certificates and incomplete covers.
- **Verdict.** "@@ACC@@"
- **Review.** Another AI agent (Claude Fable 5.2) derived Section 6 again, found it correct, and asked for four repairs in text and program, all made. @@AGENT3C@@ No human expert has read it.
- **Still not proved.** A value of C (the proof is by compactness); anything at T < 0.25. The exponent is only slightly above 1/4 (at least 0.2505).
E
cat > /tmp/h6n_edit_test.py <<'E'
import shutil,os,re,sys
W=os.path.expanduser('HOME'); R='/tmp/h6n_edit_test'
shutil.rmtree(R,ignore_errors=True); shutil.copytree(W+'/release',R,ignore=shutil.ignore_patterns('cert','trace','test_data'))
def sub(f,l,g=None):
  s=open(R+'/'+f).read()
  for a,b in l: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
  open(R+'/'+f,'w').write(s)
V=dict(WORST='W',LAM='L',LAM4='L4',TAB='T'); out='angular part x\nACCEPTED x\nfor T >= x\nelapsed 1 min, 1 GB'
exec(open(W+'/pack/edits.py').read()); print('all replacements match once')
E
python /tmp/h6n_edit_test.py; sed -n 1,75p /tmp/h6n_edit_test/README.md; tail -14 /tmp/h6n_edit_test/log.md | cut -c1-250; grep -n "Appendix B" -r /tmp/h6n_edit_test pack | head; rm -rf /tmp/h6n_edit_test /tmp/h6n_edit_test.py; ls release | wc -l
~~~~

### 2026-12-24T08:48:46Z tool call: Bash

~~~~
ssh server3 'cd HOME date; ls cover; grep -h "PASSED\|FAILED\|rror" log/[ABC].log | tail -6; for q in A B C; do tail -1 log/$q.log | cut -c1-170; done; ls cover/*.lock cover/chk 2>/dev/null'
~~~~

### 2026-12-24T08:48:46Z output

~~~~
all replacements match once
# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, in every sector (N_↑, N_↓)

Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together; for T <= 0.319 L4 in every sector, and 0.2545 at fixed N and grand canonical without a field). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in all of these ensembles:

- grand canonical, for every chemical potential, also with a field along z (one chemical potential for each spin);
- fixed particle number N, for every N (the sum over all S_z);
- fixed N_↑ and N_↓, equal or not, for all N_↑ and N_↓ from 0 to L². At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.

The constant does not depend on L, on the chemical potentials or on the particle numbers. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

The first version did not cover sectors with both numbers fixed, the second covered |N_↑ - N_↓| <= 1 (`balanced.md`). New in this third version: Section 6 of `proof.md`, `check_field.py`, `test_field.py`, `cert/c` and `cert/d`. Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from the statement of the theorem and references to the new parts.

The proof is in `proof.md` (parts 1 to 6). `balanced.md` (part 7) is a second proof for a special case.

1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with finitely many nodes, proved in the text, for operators that add or remove one particle. It brings the temperature into the bound.
4. **Certificates for wide cells.** The inequalities are affine in (T,μ), so one set of vectors ser
[... 6475 characters omitted ...]
 = 0, 2 a
- **Fixed vectors.** The vectors found without a field keep their bound in a field when only the squares are solved again: large set, corner μ = 1.25 of the cell [1.25,1.75]: 1.2480, 1.2488, 1.2510, 1.2547 at h = 0, 1, 2, 3 (dual values, before the r
- **Large field.** With raising operators only for one spin and lowering operators only for the other, one vertex covers a quadrant. Small set.
- **Not used.** Operators that flip a spin, in the energy-entropy inequality: no gain at μ = 1, h = 0.5. One set of vectors for the whole plane: the loss is 0.015 at h = 12.
- **No short argument that h = 0 is the worst case.** For fixed vectors the bound is convex and even in h, so h = 0 is its minimum, not its maximum.
- **Acceptance rule**, fixed before the runs: `check_field.py` accepts the 13 planned cells, and every altered file is rejected or changes the bound. Two strips were made and checked first, then the others.
- **Mistakes on the way.** The first draft of `check_field.py` dropped parts of spin 2 and higher without testing that the operators have a pure spin, which could accept false certificates. Two of the first tests of the checker were faulty themselves
- **T below 0.25.** Not reached. The small set at T = 0.20 gives nearly the same bound as at 0.25 (1.2992/1.2962 at μ = 1), and 1.0186 is needed.
14
~~~~

### 2026-12-24T08:48:47Z output

~~~~
Exit code 2
Thu Dec 24 08:51:22 AM UTC 2026
a
b
chk
PASSED s7 margin 0.06240
PASSED s3 margin 0.02123
PASSED q2 margin 0.05297
PASSED low margin 0.01987
PASSED q3 margin 0.08731
PASSED q1 margin 0.12303
VERTEX s2 T 0.25 (2.75,-1.25) primal/dual 1.24892/1.24853 bound 1.24853 + 5/3*0.00160 margin 0.02205 t 355
VERTEX s1 T 0.25 (2.25,-1.75) primal/dual 1.24971/1.24957 bound 1.24957 + 5/3*0.00159 margin 0.02102 t 361
wrote f_q4.npz 0.5 MB
cover/chk:
low
low.lock
q1
q1.lock
q2
q2.lock
q3
q3.lock
q4
q4.lock
s1
s1.lock
s2
s2.lock
s3
s3.lock
s4
s4.lock
s5
s5.lock
s7
s7.lock
~~~~

### 2026-12-24T08:48:53Z agent

~~~~
Step 1 is finished and reported to you. I'm now waiting for the last cells of step 2.

- **Step 1:** the package is in `HOME`. The comment is `HOME`; its `LINK` still needs the tag you publish.
- **Production, 08:51 UTC:** 8 of 13 cells have passed the exact checker and none has failed. s1 and s2 are still in the search, and q4 is written but not yet checked. s6 and q5 have not started.
- **Step 2:** the builder now starts from the step 1 folder and writes to a separate `release2/`. I tested its text replacements on a temporary copy and all of them match. The full build needs the final checker output.

The background command wakes me when all 13 cells are there or something fails. Then I pull the results and run the final checker and the full test script. After that I build `release2/`, rerun its commands from the clean folder and report.
~~~~

### 2026-12-24T09:09:55Z agent

~~~~
You've hit your 5-hour limit · resets 7am (America/New_York)
~~~~

### 2026-12-24T17:32:36Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
Resumed after a pause. Step 1 is public (repo tag v5, comment on #6249; the maintainer reviews the issue body under the H6 criteria). All 13 certificate files exist on server3 (cover/a f_s1 to f_s7, cover/b f_low, f_q1 to f_q5). Finish step 2 now: pull them, run the final checker on both folders together (exact, all cells, complete cover) and test_field.py, build the package on top of v6/repo/H06-pair-decay-temperature (a clean folder, everything rerun from it), README and comment. New since then: issue #6492 by fykuang02 has T >= 0.24983 for |N_up - N_down| <= eps V with an eps that is not explicit; read it (gh api) and put it into the comparison table with credit; our new statement covers every sector (N_up, N_down). The numerical referee starts as soon as the package stands. Report with SendMessage, at most 12 lines.

Address this before completing your current task.
~~~~

### 2026-12-24T17:32:37Z tool call: Bash

~~~~
date; cat SCRATCH | tail -45; tail -12 HOME | cut -c1-900
~~~~

### 2026-12-24T17:32:39Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T17:32:41Z tool call: Bash

~~~~
cd HOME mkdir -p issue6492; gh api repos/OpenRSI-Foundation/physics-commons/issues/6492 > issue6492/i.json; python3 -I -c "
import json;d=json.load(open('issue6492/i.json'));print(d['title'],d['user']['login'],d['created_at'],d['state'],[l['name'] for l in d['labels']],d['comments']);print(d['body'][:9000])"; gh api repos/OpenRSI-Foundation/physics-commons/issues/6492/comments --jq '.[]|[.user.login,.created_at,.body[0:1200]]' | head -40; gh api repos/OpenRSI-Foundation/physics-commons/issues/6249/comments --jq '.[]|[.user.login,.created_at,.body[0:1800]]' | head -40
~~~~

### 2026-12-24T17:32:42Z tool call: Bash

~~~~
cd HOME git -C . log -3 --oneline 2>/dev/null; git status --short 2>/dev/null | head; ls H06-pair-decay-temperature; diff -rq H06-pair-decay-temperature ../../work/H6n/release; grep -n "H06" README.md | cut -c1-700; ls ../../work/H6n
~~~~

### 2026-12-24T17:32:42Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T17:32:45Z output

~~~~
Thu Dec 24 05:35:18 PM UTC 2026
cover/a:
total 26504
drwxrwxr-x 2 USER USER    4096 Dec 24 09:12 .
drwxrwxr-x 5 USER USER    4096 Dec 24 08:13 ..
-rw-rw-r-- 1 USER USER 3792567 Dec 24 08:55 f_s1.npz
-rw-rw-r-- 1 USER USER 3543168 Dec 24 08:55 f_s2.npz
-rw-rw-r-- 1 USER USER 3749504 Dec 24 08:41 f_s3.npz
-rw-rw-r-- 1 USER USER 3804518 Dec 24 08:41 f_s4.npz
-rw-rw-r-- 1 USER USER 3817806 Dec 24 08:24 f_s5.npz
-rw-rw-r-- 1 USER USER 3980594 Dec 24 09:08 f_s6.npz
-rw-rw-r-- 1 USER USER 4086545 Dec 24 08:26 f_s7.npz
-rw-rw-r-- 1 USER USER  343157 Dec 24 09:12 ops.json

cover/b:
total 3364
drwxrwxr-x 2 USER USER   4096 Dec 24 08:54 .
drwxrwxr-x 5 USER USER   4096 Dec 24 08:13 ..
-rw-rw-r-- 1 USER USER 549384 Dec 24 08:43 f_low.npz
-rw-rw-r-- 1 USER USER 562553 Dec 24 08:48 f_q1.npz
-rw-rw-r-- 1 USER USER 544218 Dec 24 08:41 f_q2.npz
-rw-rw-r-- 1 USER USER 532790 Dec 24 08:45 f_q3.npz
-rw-rw-r-- 1 USER USER 541418 Dec 24 08:51 f_q4.npz
-rw-rw-r-- 1 USER USER 535448 Dec 24 08:53 f_q5.npz
-rw-rw-r-- 1 USER USER 155163 Dec 24 08:54 ops.json
PASSED s5 margin 0.02983
PASSED s4 margin 0.01696
PASSED s2 margin 0.02233
PASSED s6 margin 0.06269
EXIT 0
PASSED s7 margin 0.06240
PASSED s3 margin 0.02123
PASSED s1 margin 0.02141
EXIT 0
PASSED q2 margin 0.05297
PASSED low margin 0.01987
PASSED q3 margin 0.08731
PASSED q1 margin 0.12303
PASSED q4 margin 0.15360
PASSED q5 margin 0.20115
EXIT 0
core cpus         use%  holder
[row withheld: process or commit list]
[line removed: private text]
[row withheld: process or commit list]
free cores: 15 (first CPUs 0,2,6,8,10,12,14,16,18,20,22,24,26,28,30)
               total        used        free      shared  buff/cache   available
Mem:           64288        2374       32180           1       30504       61914
~~~~

### 2026-12-24T17:32:47Z output

~~~~
[PC-4354] Solution: H6 pair decay for a positive spin-polarization window at T >= 0.24983 fykuang02 2026-12-24T12:58:45Z open ['type:solution', 'needs-review', 'checker-failed'] 2
### Problem

[PC-4354 · Thermodynamic d-wave pairing and stripe order](https://openrsi.foundation/openrsi-physics/commons/p/PC-004354/) · [2D Hubbard block H6](https://openrsi.foundation/openrsi-physics/hubbard-2d/#H6)

### Which open part does this address?

H6 at $U/t=8$ and hole doping $1/8$, including the second target. I request expert review of the fixed-spin extension and the lower temperature threshold.

### Earlier submissions this builds on

[#5393](https://github.com/OpenRSI-Foundation/physics-commons/issues/5393) supplies the rotation and angular method. [#5449](https://github.com/OpenRSI-Foundation/physics-commons/issues/5449) treats all fixed spin projections at $T\ge0.284703$. PERSON's [#6249](https://github.com/OpenRSI-Foundation/physics-commons/issues/6249) supplies the dressed rotation, thermal inequalities, integer certificate data, fixed-number reduction and smooth spin weight for $|N_\uparrow-N_\downarrow|\le1$ at $T\ge1/4$. The present work uses that submission's analytic inputs and extends the spin and temperature ranges.

### Result

For even periodic squares of volume $V$ and $m=|N_\uparrow-N_\downarrow|/2$, the unperturbed fixed-total-number spin-projection partition functions satisfy $Z_{m+1}/Z_m\to1$ whenever $m/V\to0$ with density and temperature in compact subintervals of $(0,2)$ and $(0,\infty)$, respectively. Combining a modified spin weight with the analytic reductions of Wang v5, rederived in the linked notes, and new affine certificate checks gives a volume-uniform d-wave decay exponent at least $0.250125$ for $T\ge0.24983$ in fixed spin sectors with $|N_\uparrow-N_\downarrow|\le\epsilon V$ for some $\epsilon>0$, as well as at fixed total number and in the grand canonical ensemble. An independent one-spin argument gives exponent $3/8$ at $T\ge0.245$ for minority-spin density at most $10^{-14}$ at filling $7/8$.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

[v3 materials](https://github.com/fykuang02/PC-4354-H6/tree/v3/spin-window) · [Adjacent-spin proof](https://github.com/fykuang02/PC-4354-H6/blob/v3/spin-window/spin_limit/RATIO.md) · [Finite verification](https://github.com/fykuang02/PC-4354-H6/blob/v3/spin-window/check_output.txt) · [Independent dilute-spin proof](https://github.com/fykuang02/PC-4354-H6/blob/v3/spin-window/spin_limit/SATURATION.md)

### AI trajectory

[Research log](https://github.com/fykuang02/PC-4354-H6/blob/v3/spin-window/log.md).
[... 11566 characters omitted ...]
milestone\": null, \"score\": null}\n```\n\nChecker message: missing submission/Solution.lean\n\nThe checking program did not accept the submission. If you think this is wrong, or you have fixed it, push the fix and comment `/recheck` in this thread (the issue author can do this up to 3 times); a maintainer will also read the submission.\n\n\u003csub\u003eAutomatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.\u003c/sub\u003e\n\u003c!-- pc-intake:verdict-2 --\u003e"]
["PERSON","2026-12-24T10:36:02Z","This second automatic verdict has the same cause as the first one: the checking program looks for `submission/Solution.lean`, which belongs to a different statement of PC-4354. It was started by the new `v5` link and does not concern this proof. As confirmed above, the submission is reviewed under the H6 criteria as a written proof with certificates. Nothing is changed, and no `/recheck` is needed.\n"]
["Schuture","2026-12-24T10:38:01Z","Thank you for your comment. A maintainer will read it and reply in this thread within 3 days.\n\n\u003csub\u003eAutomatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.\u003c/sub\u003e\n\u003c!-- pc-intake:ack-comment-8029957068 --\u003e"]
~~~~

### 2026-12-24T17:32:48Z output

~~~~
a80b5e8 H6: T >= 0.25 also at fixed N_up and N_down that differ by at most 1
85afeec Add H6: pair correlations decay at least as fast as r^(-1/4) for T >= 0.25
e58b8c4 Add H3: certified ceiling on uniform d-wave pair order
README.md
angular.py
balanced.md
cert
check_dressed.py
check_output.txt
log.md
proof.md
requirements.txt
search
test_data
test_dressed.py
test_output.txt
trace
12:| [H06-pair-decay-temperature](H06-pair-decay-temperature) | d-wave pair correlations at U = 8 decay at least as fast as distance^(−1/4), uniformly in the lattice size, for every T ≥ 0.25 and every density, at fixed total particle number, grand canonical, and at fixed N_↑ and N_↓ that differ by at most 1 (OpenRSI Foundation, checked by Lean: T ≥ 0.287 for equal numbers at doping 1/8; issues #5393 and #5449: T ≥ 0.2965 and 0.2847, also for fixed numbers of each spin; the first rotation and the heat-flow bound are from #5393) | both targets of the block |
17:**How this was made.** All proofs, programs and texts were produced by AI agents (Claude Code, Opus 5.6). For each folder a second AI agent, given the finished files but not the first agent's conversation, re-derived the proof or recomputed the numbers with its own code and tried to make the checker accept wrong input. H06 was reviewed by three agents: two (Claude Fable 5.2) checked the proof and the programs, one (Opus 5.6) recomputed the numbers with its own code. No human expert has reviewed them.
PLAN.md
b
balanced.md
chk
ed
issue6492
log
log.md
pack
partB.md
release
review
s
s0
s1
scan
scan1.ledger
section5_spin.md
src_backup
t
t0
val
~~~~

### 2026-12-24T17:32:51Z agent

~~~~
All 13 cells passed their exact check. The three failed notifications are old waiters that timed out, so nothing is lost. I'll pull the results first, then run the final checker and the tests.
~~~~

### 2026-12-24T17:32:54Z tool call: Bash

~~~~
cd HOME cat PROVIDER/sync.sh | head -30; PROVIDER/sync.sh pull H6n/cover 2>&1 | tail -4; PROVIDER/sync.sh pull H6n/log 2>&1 | tail -3; ls -la work/H6n/cover/a work/H6n/cover/b | grep npz | wc -l; ssh server3 'cd HOME sha256sum a/* b/*' > /tmp/h6n_r; (cd work/H6n/cover; sha256sum a/* b/*) | diff - /tmp/h6n_r && echo pulled-identical; PROVIDER/sync.sh push H6n/chk 2>&1 | tail -2; PROVIDER/sync.sh push H6n/s 2>&1 | tail -2; cat work/H6n/s/launch.sh; diff <(ssh server3 'cd HOME sha256sum *.py') <(cd work/H6n/chk; sha256sum *.py) && echo chk-identical
~~~~

### 2026-12-24T17:32:55Z tool call: Bash

~~~~
cd HOME mkdir -p issue6492/repo; cd issue6492; for f in spin-window/README.md spin-window/check_output.txt spin-window/log.md spin-window/spin_limit/RATIO.md spin-window/review/NEUTRAL.md; do gh api "repos/fykuang02/PC-4354-H6/contents/$f?ref=v3" --jq .content | base64 -d > repo/$(basename $f); done; gh api repos/fykuang02/PC-4354-H6/commits/v3 --jq .sha; wc -c repo/*; cat repo/README.md | cut -c1-1500 | head -90
~~~~

### 2026-12-24T17:33:02Z output

~~~~
#!/bin/bash
# sync.sh push|pull <path>...   rsync between equal paths below HOME Never deletes.  Never replaces a file that is newer on the receiving side (-u).
set -euo pipefail
W=HOME dir=${1:-}; shift || true
[[ $dir = push || $dir = pull ]] && [ $# -gt 0 ] || { echo "usage: sync.sh push|pull <path>..." >&2; exit 2; }
EX=(); for p in '*.pdf' papers lit ext trace '*.pem' .env '*.tex' '*.bib' '*.bbl' '*.sty' '*.cls' '*.bst' __pycache__; do EX+=(--exclude="$p"); done
src=()
for a in "$@"; do
  case $a in /*) f=$a;; *) if [ -e "$a" ]; then f=$PWD/$a; else f=$W/$a; fi;; esac
  f=$(realpath -m -s "$f"); [[ $f = $W/* ]] || { echo "not below $W: $a" >&2; exit 2; }
  if [ $dir = push ]; then src+=("$W/./${f#$W/}"); else src+=("server3:$W/./${f#$W/}"); fi
done
if [ $dir = push ]; then exec rsync -azuR --partial "${EX[@]}" "${src[@]}" "server3:$W/"
else exec rsync -azuR --partial "${EX[@]}" "${src[@]}" "$W/"; fi
13
pulled-identical
#!/bin/bash
# launch.sh NAME MEM_GB COMMAND...   detached service on one core, output in ../log/NAME.log
n=$1; m=$2; shift 2; W=WORKDIR/work/H6n; mkdir -p $W/log; cd PRIVATE_REPO
[line removed: private text]
chk-identical
~~~~

### 2026-12-24T17:33:05Z output

~~~~
8d0dddacbe580e609e18db669a2f8080e8381394
15380 repo/NEUTRAL.md
16752 repo/RATIO.md
11510 repo/README.md
 9598 repo/check_output.txt
 7219 repo/log.md
60459 total
# H6. Extending a pair-decay bound to a positive range of spin polarizations

Research note for [PC-4354, H6](https://openrsi.foundation/openrsi-physics/hubbard-2d/#H6), 24 December 2026. This is a follow-up to [#5393](https://github.com/OpenRSI-Foundation/physics-commons/issues/5393), [#5449](https://github.com/OpenRSI-Foundation/physics-commons/issues/5449) and PERSON's [#6249](https://github.com/OpenRSI-Foundation/physics-commons/issues/6249). The last submission was under review at the time of this work.

## Statement and scope

Take the even periodic square lattice, $V=L^2$, and

$$
H=-\sum_{\langle ij\rangle,\sigma}(c_{i\sigma}^\dagger c_{j\sigma}+\mathrm{h.c.})
+8\sum_i n_{i\uparrow}n_{i\downarrow}.
$$

Take nearest-image distance $r=|x-y|$ and

$$
\Delta_x=\frac1{4\sqrt2}\sum_{e=\pm e_1,\pm e_2}\eta_e
(c_{x\uparrow}c_{x+e,\downarrow}-c_{x\downarrow}c_{x+e,\uparrow}),
\quad \eta_{\pm e_1}=1,\quad\eta_{\pm e_2}=-1 .
$$

**Theorem.** For $T\ge T_0=0.24983$ there are constants $C<\infty$, $\epsilon>0$ such that

$$
|\langle\Delta_x^\dagger\Delta_y\rangle|\le C(1+r)^{-0.250125}
$$

in each of the following ensembles.

1. The grand canonical ensemble at any common chemical potential.
2. Fixed total particle count $N$ with all spin projections included.
3. Both counts fixed, with $|N_\uparrow-N_\downarrow|\le\epsilon V$.

The constants are independent of size, separation, temperature and counts in these ranges. The target density $N/V=7/8$ is included. The last range includes every subextensive imbalance for sufficiently large sizes along its sequence. Its positive width is nonconstructive. There is no estimate here for all intermediate spin polarizations at $T=1/4$.

**What is new.** Wang's [v5 proof](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md) and [balanced supplement](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/balanced.md) give $T\ge1/4$ for the first two ensembles and $|N_\uparrow-N_\downarrow|\le1$ for the third. We add an adjacent-spin partition-function theorem, a modified spin weight, and a small temperature extension by new affine identities using Wang's original data. Even if the temperature extension is omitted, the spin argument still applies with Wang's bounds at $T\ge1/4$. The cost controlled below is the dressed radial observable $Q$. The bound does not imply an upper bound $4/\
[... 4202 characters omitted ...]
(t,\mu)
=E_j(T,\mu)+4T[\overline E_j(t,\mu)-E_j(t,\mu)] .
$$

The bracket is positive. The energy–entropy inequality is applied only at the actual temperature and chemical potential after combining the identities. The triangle inequality thus gives the following piecewise affine cost envelope at that endpoint.

$$
k(T)=
\begin{cases}
(1-4T)k_0+4T k_t, & T_0\le T\le t,\\
[(u-T)k_t+(T-t)k_u]/(u-t), & t\le T\le u.
\end{cases}
$$

Combine the two chemical endpoints by barycentric weights before applying the local inequalities, using affinity in $\mu$. For $\mu\le-1$ the unbounded cell uses only $h=1$, so its expression at $-1$ exceeds the corresponding one at $\mu$ by a positive square times $-1-\mu$. Particle–hole symmetry gives the half $\mu>4$. All cells use the same amplitude, including when a limit state selects its own chemical potential. Taking the maximum over all 15 endpoint functions gives a continuous uniform envelope $\kappa(T)$.

Set $\lambda=1.0005$. The [finite check](verify_fast.py) verifies
$$
k(T)<16T/(\pi\lambda)
$$
for every endpoint at all three knots $T_0,1/4,319/1000$. On each subinterval the difference is affine, so the slack is strictly positive and uniform. The angular bound is checked at the worst temperature $T_0$. This supplies the inputs of Section 1 for both unrestricted-spin ensembles.
~~~~

### 2026-12-24T17:33:11Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T17:33:12Z tool call: Bash

~~~~
cd HOME for f in ROTATION ANGULAR FINITE; do gh api "repos/fykuang02/PC-4354-H6/contents/spin-window/review/$f.md?ref=v3" --jq .content | base64 -d > repo/$f.md; done; cat repo/ROTATION.md | cut -c1-2500
~~~~

### 2026-12-24T17:33:13Z tool call: Bash

~~~~
sed -n 16,104p HOME
~~~~

### 2026-12-24T17:33:22Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T17:33:23Z output

~~~~
# The dressed rotation and its uniform error bounds

This note checks and derives the rotation used for H6. The local second generator and the cost observable are due to PERSON, [#6249, v5, Section 1](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md). The logarithmic profile, angular separation and undressed spectral estimate follow Feng-Yuan Kuang, [#5393](https://github.com/fykuang02/PC-4354-H6/blob/v1/submission/H6.tex). We give a summability proof of the full remainder and keep the bonds crossing both cutoffs in the perturbation estimate.

## 1. Geometry

Use the Hamiltonian, pair normalization and even torus in the main statement. Write $\tau_i$ for translation by $i$. Take $0<q\le1$, $|a|\le1$, and $\beta=1/T$ with $T\ge0.24983$. Fix a sufficiently large constant $a_0$ independently of volume. We need only $r=|x-y|\ge8a_0$, since $\|\Delta_i\|\le\sqrt 2$. Put $R=r/4$. The two disks of radius $R$ have a gap of at least $r/2$, and $R\le L/(4\sqrt2)$, so each disk and a fixed-width collar use Euclidean coordinates on the torus. Let

$$
\ell(z)=\left[\log\frac{R}{\max(a_0,|z|)}\right]_+,\qquad
\phi_i=q(\ell(i-y)-\ell(i-x)),\qquad
d_{i\mu}=\phi_{i+e_\mu}-\phi_i,\qquad \delta_g=q^2/4 .
$$

For $\chi(z)=\mathbf1_{\{a_0<|z|<R\}}$, introduce

$$
t_{\mu\nu}(z)=\chi(z)\frac{z_\mu z_\nu}{|z|^4},\quad
w(z)=t_{11}(z)+t_{22}(z),\quad k_c=t_{11}-t_{22},\quad k_s=2t_{12},
$$

taking all kernels zero off the annulus. Use $w_i=w(i-x)+w(i-y)$ and $W_0=\sum_i w_i$. We will use

$$
W_0=4\pi\log(R/a_0)+O(1),\qquad
\sum_i|w_{i+v}-w_i|=O_v(1),\qquad
\max_{i,\mu}|d_{i\mu}|\le 2q/a_0,\qquad
\sum_{i,\mu}|d_{i\mu}|^4=O(q^4).
\tag{1}
$$

The first two estimates follow by integrating over unit cells and by comparing fixed shifts. Derivatives of the kernels in the open annulus are $O(|z|^{-3})$. A fixed-width layer at either cutoff radius $\rho$ has $O(\rho)$ sites with values $O(\rho^{-2})$. The last two estimates follow by the Lipschitz bound on $\ell$ and by summing the fourth power of $Cq/\max(a_0,|z|)$ over the two disks enlarged by one lattice step. In particular the nonnegative envelope

$$
h_i=w_i+q^{-2}\sum_\mu d_{i\mu}^2
\quad\text{satisfies}\quad \sum_i h_i^2=O(1).
\tag{2}
$$

This distinction matters on boundary bonds. For instance, at integral $a_0$ a bond starting at distance $a_0$ and directed radially outward can have $w_i=0$ and $d_{i\mu}\ne0$.

## 2. Generators and the trace inequality

Write $D=\sum_i n_{i\uparrow}n_{i\downarrow}$, $n_i=n_{i\uparrow}+n_{i\downarrow}$, and on the oriented bond $(0,e_\mu)$ put

$$
F_\mu=\sum_\sigma c^\dagger_{0\s
[... 7742 characters omitted ...]
d $\kappa=16T/(\pi\lambda)$ the exponent is $\lambda/4$.

## 6. Temperatures at least $u=319/1000$

Set $a=0$ and $q=u\pi/8$. Write $P$ for the one-particle adjacency matrix, $P_+$ its positive part, and $D_w=\mathrm{diag}(w_i)$. Let $d\Gamma$ include both spins. Then
$$
\mathrm{Rad}=d\Gamma(\sqrt{D_w}P\sqrt{D_w})+O(1)
\le 2\operatorname{tr}(D_w P_+)I+O(1).
$$
Indeed $|w_i-\sqrt{w_i w_j}|\le|w_i-w_j|$ for neighboring sites, so the error has bounded norm by (1). The matrix inequality $P\le P_+$ survives congruence and second quantization, and each positive one-particle eigenvalue can occur at most twice.

The constant diagonal entry of $P_+$ is the discrete momentum average of $(2\cos k_1+2\cos k_2)_+$. Its difference from the continuum average is $O(1/L)$ by Lipschitz continuity. The continuum signed function has zero mean, so its positive part has half its mean absolute value. Substituting $k_1=s+t$, $k_2=s-t$ modulo $2\pi$ preserves normalized uniform measure by the surjective torus homomorphism. The average of $|4\cos s\cos t|$ is $16/\pi^2$, hence $\kappa=16/\pi^2$ works because $W_0/L=O(1)$. The angular condition is $q^2/T\le u\pi^2/64<1/\pi$ with angular norm sum at most two. The exponent is at least $u\pi/4$, which exceeds $0.250125$. All bounds in this range hold directly in every fixed spin-count sector.
~~~~

### 2026-12-24T17:33:23Z output

~~~~
**Idea.** The rotation exp(Σφ_in_i) costs the kinetic energy. This is the cost of a rigid twist, the diamagnetic term of the superfluid stiffness. Hazra, Verma and Randeria (arXiv:1811.12428, equations (2) and (3)) bound the stiffness by this term and T_c by π/2 times the bound. For nearest-neighbour hopping on the square lattice this is T_c <= π<K_1+K_2>/16 (our conversion), the same number as in the condition κ < 16T/π below. The electrons can lower it by a local response to the twist, the paramagnetic term of the superfluid stiffness. A second rotation, generated by an explicit local operator B times the gradient of φ, builds part of this response into the proof. The kinetic energy <K> is then replaced by <K> - 2a<[B,J]> + a²<[B,[H,B]]> with the current J.

## 1. The rotation

Let r = |x-y| >= 8a_0 with a large constant a_0 (for smaller r use ‖Δ_i‖ <= √2), R = r/4, distances by closest images. As r <= L/√2, the discs of radius R around x and y are disjoint. Let 0 < q <= 1, δ_g = q²/4,

    φ_i = q(ℓ(i-y) - ℓ(i-x)),   ℓ(z) = ln(R/max(a_0,|z|)) for |z| < R, 0 otherwise,
    w_i = Σ_{p=x,y} 1{a_0<|i-p|<R}/|i-p|²,   k_c(z) = 1{a_0<|z|<R}(z_1²-z_2²)/|z|⁴,   k_s(z) = 1{a_0<|z|<R} 2z_1z_2/|z|⁴.

The operator of the second rotation is

    B_1 = Σ_σ(c†_0σc_{e_1σ} + h.c.)(n_{e_1,-σ} - n_{0,-σ}),

and B_2 is its image under the exchange of the axes. Both are real, Hermitian, neutral and spin symmetric. For a real number a put

    X = Σ_i φ_i n_i,   Y = Σ_i Σ_μ d_{iμ} τ_iB_μ,   d_{iμ} = φ_{i+e_μ} - φ_i,   G = e^X e^{aY}.

φ is constant within distance a_0 of x and of y. So Y has no terms near the pair operators, e^{aY} commutes with them, and G Δ†_xΔ_y G⁻¹ = (R/a_0)^{-4q} Δ†_xΔ_y. Let Tr be the trace over a sector of given N_↑ and N_↓. By cyclicity Tr Δ†_xΔ_y e^{-βH} = (R/a_0)^{-4q} Tr Δ†_xΔ_y e^{-βGHG⁻¹}. For Hermitian M and skew-Hermitian J' the product formula and Hölder's inequality give ‖e^{M+J'}‖_1 <= lim_m ‖e^{M/m}‖_m^m = Tr e^M. So

    |Tr Δ†_xΔ_y e^{-βH}| <= 2 (R/a_0)^{-4q} Tr e^{-βS},      S = Hermitian part of GHG⁻¹.                    (1)

**Expansion of S.** GHG⁻¹ = Σ_{m,n} (a^n/(m!n!)) ad_X^m ad_Y^n H. H, X and Y are real symmetric matrices in the occupation basis, so a term with m+n odd is real antisymmetric and drops out of S:

    S = H + ½[X,[X,H]] + a[X,[Y,H]] + (a²/2)[Y,[Y,H]] + R_4,      R_4 = the terms with m+n = 4, 6, ...

*R_4 = O(1).* Three facts. (1) If O acts on s sites, [Y,O] is a sum of at most Cs terms, each with one factor d_{jμ}, norm at most C|d_{jμ}|‖O‖ and at most s+2 sites. So (a^n/n!) ad_Y^n applied to a term h_i of H at the site i is a sum of terms with total norm at most C^n times a pro
[... 6315 characters omitted ...]
^{-βH+uA_p} <= C E_g Σ_n <n|e^{-βH}|n> L⁻²Σ_p exp( (uN(O)/ϑ)|Σ_ik(i-p)f_i(n)| ).

For ℓ large uN(O)/ϑ < 1/π, and Lemma A (Appendix A.2) bounds the average over p by a constant. (For L < ℓ² everything is bounded.)

*(ii) Two centres and two kernels.* A has four parts. Use convexity with the weights N(O_c)/(2(N(O_c)+N(O_s))) for k_c and N(O_s)/(2(N(O_c)+N(O_s))) for k_s, for each centre. Each part then appears alone, with u = βδ_g divided by its weight, so uN = 2βδ_g(N(O_c)+N(O_s)) in all four cases. ∎

**The condition.** For T* <= T <= 0.319 and q = λ/8 it reads N(O_c)+N(O_s) < 128T/(πλ²). It is strongest at the lowest temperature, and the program tests it at T* with the λ that it prints.

**The norm bound.** K_1-K_2: the one-body matrix h' on a rectangle has tr h' = 0 and tr h'² <= 4|Λ'|, so the norm is at most tr|h'| <= 2|Λ'|. For the terms with a, `angular.py` splits [B̂_μ,J_ν] and [B̂_μ,[H,B_ν]] into commutators of single terms (one bond or site of H, one bond of J, one translate of B). Each is an integer Hermitian matrix M on at most six sites, and ‖M‖ <= (largest row sum of |M^k|)^{1/k}, computed in integers. The program also tests that the pieces add up to the commutators. The sum is

    N(O_c)+N(O_s) <= 2 + 80.01|a| + 815.8a² <= 7.86   for |a| <= 200/4096.

For T >= 0.319 and a = 0 it is 2, see Section 1.
~~~~

### 2026-12-24T17:33:34Z tool call: Bash

~~~~
cd HOME grep -n "w̃\|O(q²w\|Σ_iw_i²\|w_iw" release/proof.md | cut -c1-700; echo; grep -n -i "wang\|v5\|upstream\|qualif\|gap\|omit\|implicit\|does not state\|correct" issue6492/repo/{NEUTRAL,ANGULAR,FINITE,RATIO,log,README}.md | cut -c1-600
~~~~

### 2026-12-24T17:33:35Z tool call: Bash

~~~~
cd HOME sed -n 105,146p release/proof.md; sed -n 187,212p release/proof.md; sed -n 318,327p release/proof.md; ssh server3 'cd HOME tail -n 6 final.log; echo; tail -n 60 tfield.log | cut -c1-260'
~~~~

### 2026-12-24T17:33:35Z output

~~~~
45:*Second order.* For the bond b = (i,i+e_ν) let d_b = d_{iν}, J_b = Σ_σ(c†_iσc_{i+e_ν,σ} - h.c.), and let J_ν be J_b at i = 0. Then [X,H] = Σ_b d_bJ_b and ½[X,[X,H]] = -½Σ_b d_b²K_b. By the Jacobi identity a[X,[Y,H]] = a[Y,[X,H]] + a[W,H] with W = [X,Y]. W is a sum of local terms with coefficients O(|d|²) = O(q²w_i). In the products d_{iμ}d_{jν} with |i-j| bounded replace both factors by the gradient of φ at i. The error is O(q²|z_i|⁻³), which is summable, plus O(q²ϱ⁻²) on O(ϱ) sites at each circle ϱ = a_0, R. With ∂_μφ∂_νφ = q²z_μz_ν/|z|⁴ and B̂_μ = Σ_vτ_vB_μ,
61:    <[W,H]>_b = <[W, δ_gA + b(δ_gRad - a[W,H])]>_b = O(Σ_i q⁴w_iw̃_i) = O(1),
63:because W and the second operator are sums of local terms with coefficients O(q²w_i) and O(q²w̃_i), where w̃_i is the largest weight near i, circles included.
117:*(c) Stationarity.* <[H_b,O]>_b = 0. For neutral local O at site i, H_b differs from H - μN near i by terms of size O(q²w̃_i), and [N,O] = 0. Hence Ω([H,O]) ≃ 0, because Σ w_iw̃_i = O(1).
212:(E) holds at finite k, up to an error that tends to zero, by Lemma 1 in the sector for τ_iB, τ_iB_j and the Hamiltonian H_b, because B and B_j commute with N. (E') holds in the same way: the left side of Lemma 1 is T Σ u ln(u/v)|β_0|² over pairs, and ln(u/v) >= 1 + x - e^xv/u. B may change S_z, since the sector contains all values of S_z. For fixed x, B, B_j the inequalities are linear in the state, so they pass to the average with the weights w_i and to the limit. H_b - H is q² times a sum of local terms with coefficients O(w̃_i); this includes the term with [W,H], because W = [X,Y] is proportional to q². So replacing H_b by H costs O(w̃_i) as in (c) of Section 3, uniformly in q <= 1, a

issue6492/repo/NEUTRAL.md:3:This proof follows the reference-operator argument of PERSON, [#6249, v5, Sections 3–5](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md) and [the balanced supplement](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/balanced.md). We give a direct argument using an extreme maximizer, central perturbations and finite moment matrices. In particular no disintegration theorem, ensemble equivalence or a priori clu
issue6492/repo/NEUTRAL.md:131:All products whose expectations are used separately are neutral. Define $D(X)=\omega(X^\dagger\delta X)$ and $E(X)=\omega(X\delta(X^\dagger))$. Both are real by stationarity on neutral products and $\delta(X^\dagger)=-(\delta X)^\dagger$. Averaging over $v$ as in (3) with a fixed neighborhood omitted, then taking the supremum of 
[... 8802 characters omitted ...]
po/README.md:59:Here $x,P,Z$ are fixed across the cell. At $t=1/4$ and $u=319/1000$, v5 gives an identity in its symmetry reduction
issue6492/repo/README.md:112:To rebuild the operator table, use an environment with NumPy and SciPy. The local run used CPython 3.14.0, NumPy 2.4.3 and SciPy 1.17.1. [bootstrap.py](bootstrap.py) fetches two Python modules and ten data files from [the pinned Wang repository](https://github.com/PERSON/hubbard-2d-certificates/tree/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature) only with the explicit flag below. It verifies their SHA-256 values. Inspect the modules before the second command, which imports them. A full run takes several minutes and rewrites the two JSON results
issue6492/repo/README.md:121:[anchor.py](anchor.py) runs the original quadrature, symmetry reduction, cell checks and angular norm bound. For the extra formal row the integer Gram matrix of the first vector column multiplies the commutator table by $2^{24}$ and the direct Gram table by $h\mu\,2^{24}$. The latter is integral at each finite endpoint. The reverse Gram term has coefficient zero. The original vector denominator is $2^{34}$ and the combined scale is $2^{92}$. All endpoint values in [computed.json](computed.json) are exact rational strings. Each row lists file, left and right chemica
~~~~

### 2026-12-24T17:33:36Z output

~~~~
## 3. Local inequalities in the states <.>_b

For a local operator O let gO be its image under g in D4 (about the origin). Put

    Ω(O) = Σ_i w_i (1/8) Σ_{g ∈ D4} <τ_i gO>_b.

Below, "≃" and "≳" allow an error O(1) that depends on the operators, but not on L, x, y, b or μ. In this section <.>_b is grand canonical with chemical potential μ. (a), (b), (c) hold in the same way at fixed N.

*(a) Symmetries.* Ω(τ_jO) ≃ Ω(O) because Σ|w_{i+j} - w_i| = O(1). Ω(gO) = Ω(O). H_b commutes with spin rotations and is a real matrix in the occupation basis, so <.>_b is invariant under spin rotations and <O†> = <O> for real O. So Ω([S⁺,O]) = 0, Ω is invariant under spin flip, and Ω(O†) = Ω(O). Ω(O) = 0 when O changes N or S_z. No invariance of <.>_b under translations or D4 is used. Q is D4 invariant up to translations, because B_1 is odd under the reflection of its bond and even under z_2 → -z_2; so <Rad>_b = Ω(Q) + O(1).

*(b) Positivity.* Let 𝓗 ⊂ D4 be a group, χ: 𝓗 → {±1} a character and O_1..O_m real local operators. For a real positive semidefinite matrix V, Σ_ij V_ij Σ_{g∈𝓗} χ(g) Ω(O_i† gO_j) >= 0. Indeed V = R^TR reduces this to one operator P = Σ_iR_kiO_i. With B = Σ_g χ(g) gP one has Σ_{g,g'} χ(g)χ(g')(gP)†(g'P) = B†B, and Ω of the left side is |𝓗| Σ_g χ(g) Ω(P† gP), by Ω(gO) = Ω(O) and χ(g)χ(g') = χ(g⁻¹g').

*(c) Stationarity.* <[H_b,O]>_b = 0. For neutral local O at site i, H_b differs from H - μN near i by terms of size O(q²w̃_i), and [N,O] = 0. Hence Ω([H,O]) ≃ 0, because Σ w_iw̃_i = O(1).

*(d) Energy-entropy inequality.* Fix numbers 0 < s_j < 1, v_j > 0 (j = 1..n), v_0 > 0 and η_0 >= 0 with

    ln(1/ρ) + η_0 >= v_0(1-ρ) + Σ_j v_j (1-ρ)/(1 - s_j + s_jρ)      for all ρ > 0.                            (6)

**Lemma 1.** Let <.> be the Gibbs state of a Hamiltonian H' at temperature T in finite volume, B, B_1..B_n any operators and x real. Then

    <B†[H',B]> >= T Λ_x(B; B_1..B_n),
    Λ_x = (x-η_0)<B†B> + v_0(<B†B> - e^x<BB†>)
          + Σ_j (v_j/s_j)( 2Re<B_j†B> - <B†B> - (1-s_j)<B_j†B_j> - s_je^x<B_jB_j†> ).                          (7)

*Proof.* Use the eigenbasis of H', p_n = e^{-βE_n}/Z. For a pair (m,n) put u = p_n, v = p_m, β_0 = <m|B|n>, β_j = <m|B_j|n>. The left side is the sum over pairs of T u ln(u/v)|β_0|². On the right side, with a_j = (1-s_j)u + s_je^xv > 0, 2u Re(β̄_jβ_0) - a_j|β_j|² <= u²|β_0|²/a_j. So the pair contributes at most

    |β_0|²u [ x - η_0 + v_0(1-ρ) + Σ_j(v_j/s_j)(1/(1-s_j+s_jρ) - 1) ],      ρ = e^xv/u.

As 1/(1-s+sρ) - 1 = s(1-ρ)/(1-s+sρ), (6) bounds the bracket by x - ln ρ = ln(u/v). ∎

Without operators B_j we use the scalar inequality: u ln(u/v) >= (1+x)u - e^xv for all real x gives, b
[... 4523 characters omitted ...]
 with coefficients O(w̃_i); this includes the term with [W,H], because W = [X,Y] is proportional to q². So replacing H_b by H costs O(w̃_i) as in (c) of Section 3, uniformly in q <= 1, and Σ_i w_iw̃_i = O(1), which W_k⁻¹ takes to zero. Taking the supremum over x, (E') is equivalent to ω(B†δ(B)) >= T f(ω(B†B), ω(BB†)).
## Appendix A. Weights and the angular kernel

The argument of A.2 is that of issue #5393 by Feng-Yuan Kuang (heat flow, exponential moment). The wording and the case k_s are ours, and so are any mistakes in them.

### A.1 The sums of weights

Compare Σ_i with the integral over unit cells. Inside the annulus the error per cell is O(|z|^{-3}), and O(ϱ) cells at the two circles contribute O(ϱ·ϱ^{-2}). So each centre gives ∫_{a_0<|z|<R} |z|^{-2} d²z + O(1) = 2π ln(R/a_0) + O(1), and Σ_i w_i = 4π ln(R/a_0) + O(1). In the same way Σ_i w_i² = O(Σ|z|^{-4}) = O(1), and Σ_{i,μ}|w_{i+e_μ} - w_i| = O(Σ|z|^{-3}) + O(1) = O(1).

### A.2 The exponential moment


  block 1/46 sos 118 operators, 15389 moments t=8s
  block 2/46 sos 59 operators, 15392 moments t=8s
  block 3/46 sos 105 operators, 15392 moments t=9s
  block 4/46 sos 70 operators, 15392 moments t=10s
  block 5/46 sos 175 operators, 15392 moments t=13s
  block 6/46 sos 118 operators, 15662 moments t=19s
  block 7/46 sos 59 operators, 15662 moments t=19s
~~~~

### 2026-12-24T17:34:18Z tool call: Bash

~~~~
cd HOME sed -n 1,30p issue6492/repo/RATIO.md | cut -c1-900; python3 - <<'E'
from pathlib import Path
P=Path('pack'); e=(P/'edits.py').read_text()
def once(s,a,c):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,c)
# proof.md: Section 1 repair, #6492
e=once(e,"sub('proof.md',[\n","""sub('proof.md',[
("W is a sum of local terms with coefficients O(|d|²) = O(q²w_i).","W is a sum of local terms with coefficients O(|d|²) = O(q²w̃_i), where w̃_i is the largest weight w_j at a bounded distance from i. (Not O(q²w_i): a bond that crosses the circle ϱ = a_0 or ϱ = R can have d ≠ 0 at a site i with w_i = 0. One of its ends lies in the annulus, so w̃_i covers it. Feng-Yuan Kuang pointed this out in #6492.)"),
("= O(Σ_i q⁴w_iw̃_i) = O(1),","= O(Σ_i q⁴w̃_i²) = O(1),"),
("because W and the second operator are sums of local terms with coefficients O(q²w_i) and O(q²w̃_i), where w̃_i is the largest weight near i, circles included.","because W and the second operator are both sums of local terms with coefficients O(q²w̃_i), and Σ_i w̃_i² = O(Σ_i w_i²) = O(1) (Appendix A.1)."),
""")
e=once(e,"The statement about sectors includes all of these ensembles.\\n\"),","The statement about sectors includes all of these ensembles. #6492 by Feng-Yuan Kuang, which builds on the second version of this package, has T >= 0.24983 at fixed N, in the grand canonical ensemble and for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explicit.\\n\"),")
e=once(e,"the exponent 1/4 at any T below 0.25; a value of C at fixed N or in a sector (N_↑,N_↓).","the exponent 1/4 at any T below 0.25 (#6492 has T >= 0.24983 for small |N_↑-N_↓|/L²); a value of C at fixed N or in a sector (N_↑,N_↓).")
# README
e=once(e,"apart from the statement of the theorem and references to the new parts.\"),","apart from the statement of the theorem, references to the new parts, and one corrected estimate in Section 1 (bonds that cross a cutoff circle, see Review).\"),")
e=once(e,"\"and the Lean theorem in every ensemble that they cover.\")," if "\"and the Lean theorem in every ensemble that they cover.\")," in e else "and the Lean theorem in every ensemble that they cover.","\"and the Lean theorem in every ensemble that they cover.\")," if "\"and the Lean theorem in every ensemble that they cover.\")," in e else "and the Lean theorem in every ensemble that they cover.")
e=once(e,"(\"- the exponent 1/4 at 0.25 <= T < 0.2847 for sectors","(\"This improves the thresholds of #5393,\",\"The column #6492 is a later submission by Feng-Yuan Kuang (24 December 2026, under review). It builds on the second version of this package: it uses the rotation, the certificates and the spin weight, shows that Z_{m+1}/Z_m → 1 for the partition functions of neighbouring spin projections m as m/L² → 0, and extends the certificates in T. Its threshold 0.24983 is the lowest that we know for small |N_↑ - N_↓|/L². Section 6 does not use it. We read its statement and its rotation proof and did not check the rest.\\n\\nThis improves the thresholds of #5393,\"),\n(\"- the exponent 1/4 at any temperature below 0.25;\",\"- the exponent 1/4 at any temperature below 0.25 (see #6492 for 0.24983 at small |N_↑ - N_↓|/L²);\"),\n(\"- the exponent 1/4 at 0.25 <= T < 0.2847 for sectors")
e=once(e,"(\"- `balanced.md`: (B1) needs Tr M_S >= 0.\",\"","(\"- `balanced.md`: (B1) needs Tr M_S >= 0.\",\"- Section 1: the coefficients of W = [X,Y] were bounded by the weight at the same site. On bonds that cross a cutoff circle this fails, and the largest weight nearby is needed. The sums stay O(1), and no number changes. Feng-Yuan Kuang pointed this out in #6492. Agents 1 to 3 had not noticed it, and none of them has read the corrected lines yet.\\n")
e=once(e,"The numerical tests cannot test the limit argument at fixed particle numbers.\"),","The numerical tests cannot test the limit argument at fixed particle numbers.\"),\n(\"- OpenRSI Foundation, 2D Hubbard model: Lean proofs,\",\"- Issue #6492, Feng-Yuan Kuang (T >= 0.24983 for |N_↑ - N_↓| <= εL², built on the second version of this package; correction to Section 1): https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 (we read `spin-window/README.md` and `spin-window/review/ROTATION.md` in https://github.com/fykuang02/PC-4354-H6 at commit 8d0dddacbe58)\\n- OpenRSI Foundation, 2D Hubbard model: Lean proofs,\"),")
i=e.index("v=[l for l in out.splitlines()")
e=e[:i]+'''# column for #6492 in the comparison table
COL=['#6492','---','0.24983','on paper, with certificates; builds on the second version of this package','yes','yes','up to εL², with some ε > 0 that is not explicit','yes','yes','even','yes, and in T','existence only','U = 8 only','exponent 3/8 for T >= 0.245 at density 7/8 if one spin has density at most 10⁻¹⁴','as here, extended in T','as here','as here']
s=open(R+'/README.md').read().split('\\n'); a=next(i for i,l in enumerate(s) if l.startswith('| | #5393 |')); n=0
while s[a+n].startswith('|'):
  c=s[a+n].strip('|').split('|'); assert len(c)==5,(len(c),s[a+n]); c.insert(4,' '+COL[n]+' ' if n!=1 else '---'); s[a+n]='|'+'|'.join(c)+'|'; n+=1
assert n==len(COL),(n,len(COL)); open(R+'/README.md','w').write('\\n'.join(s))
'''+e[i:]
e=once(e,"For these sectors Section 6 of `proof.md` uses certificates with two chemical potentials, one for each spin.","For these sectors Section 6 of `proof.md` uses certificates with two chemical potentials, one for each spin. #6492 closes the step from bounded m to m <= εL² in another way, by a comparison of partition functions.")
(P/'edits.py').write_text(e)
ln=(P/'log_new.md').read_text().rstrip()
ln+="""
- **#6492** (Feng-Yuan Kuang, posted when the 13 cells were finished and not yet published): T >= 0.24983 for |N_↑ - N_↓| <= εL² with an ε that is not explicit. Section 6 and its certificates were made without it. Its remark on bonds that cross a cutoff circle is right, and two lines of Section 1 were corrected.
"""
(P/'log_new.md').write_text(ln)
E
ssh server3 'date; tail -n 2 HOME grep -v block HOME | cut -c1-260'
~~~~

### 2026-12-24T17:34:19Z output

~~~~
# Free-energy density and adjacent-spin partition functions

This note gives an independent analytic route to extending the fixed-spin argument in PERSON's [Physics Commons #6249](https://github.com/OpenRSI-Foundation/physics-commons/issues/6249), version [a80b5e8](https://github.com/PERSON/hubbard-2d-certificates/tree/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature). The partition-function result below is unconditional. The application in Section 6 uses the accompanying derivations of the analytic reductions and the checked finite identities. The spin enlargement itself does not require new numerical data.

All logarithms are natural. Let $V=L^2$, and let $H$ be the spin-symmetric square-lattice Hubbard Hamiltonian at hopping one and repulsion eight, on an even torus. Let $N=a+b$ be fixed. Write $m=(a-b)/2\ge0$, $m_0=0$ for $N$ even and $m_0=1/2$ for $N$ odd. Write $Z_m$ for the spin-projection trace of $e^{-\beta H}$ at these numbers and $Z_{\mathrm{all}}$ for the sum of such traces over all projections at the same $N$. These functions concern the unperturbed Hamiltonian only.

**Adjacent-spin ratio theorem.** For every compact temperature interval $I\subset(0,\infty)$ and compact density interval $D\subset(0,2)$, along any sequence of allowed sectors with $T\in I$, $N/V\in D$, $V\to\infty$ and $m/V\to0$,

$$
\frac{Z_{m+1}}{Z_m}\longrightarrow 1 .
$$

In particular, for every $\varepsilon>0$ there exist $d>0$ and $V_0<\infty$ such that the ratio is at least $e^{-\varepsilon}$ whenever $V\ge V_0$, $N/V\in D$, $m\le dV$, $T\in I$ and both sectors exist. Otherwise one could take counterexamples with $d=1/j$ and $V_0=j$.

## 1. A coarse comparison

Each spin-$S$ representation of the fixed-$N$ Hilbert space contributes one copy of its multiplicity space to every allowed projection between $-S$ and $S$. Thus $Z_{m+1}\le Z_m$ and $Z_{\rm all}\le (V+1)Z_{m_0}$. We need also a coarse reverse bound. Put $A_{ij}=c^\dagger_{i\uparrow}c_{j\downarrow}$, all ordered site pairs allowed. The sum of $A_{ij}^\dagger A_{ij}$ on the source sector is $(V-a)b$ times the identity. The sum of $A_{ij} A_{ij}^\dagger$ on the target is $(a+1)(V-b+1)$ times the identity. For any source vector $\psi$,

$$
\Big(\sum_{ij}\|[H,A_{ij}]\psi\|^2\Big)^{1/2}
 \le 16\Big(\sum_{ij}\|A_{ij}\psi\|^2\Big)^{1/2}.
$$

The kinetic commutator acts on the pair of labels by a difference of two one-particle hopping matrices, each of norm at most four. The interaction commutator equals $8(n_{i\downarrow}-n_{j\uparrow})A_{ij}$ for $i\ne j$ and vanishes for $i=j$. For a normalized source energy eigenvector, the squared transition amplitudes to all target eigenvectors and all labels give a measure on energy increments $\omega$ with mass $(V-a)b$. Cauchy–Schwarz and the commutator bound give mean increment at most 16. Applying Jensen to $e^{-\beta\omega}$, multiplying by the source Boltzmann weight and summing gives

$$
1\ge \frac{Z_{m+1}}{Z_m}
\ge e^{-16\beta}\frac{(V-a)b}{(a+1)(V-b+1)}. \tag{1}
$$

Thu Dec 24 05:36:54 PM UTC 2026
  block 4/50 sos 150 operators, 45217 moments t=41s
  block 5/50 sos 362 operators, 45217 moments t=55s
1 spin reduction: 531 of 2500 monomials reduced, error in P(state) 8.3e-17, in the state itself 1.1e-01
2 108 vectors: smallest energy-entropy value 1.33e-04 (chemical potential shifted by 6: -5.00e+00); smallest square 3.04e-03
3 unchanged -> 1.196527 1.193582
3 unbounded in all directions -> rejected (Bad: unbounded direction)
3 unbounded the wrong way -> rejected (Bad: unbounded direction)
3 spin labels exchanged -> rejected (Bad: unbounded direction)
3 spin labels exchanged, bounded cell -> 44.569787 43.483760
3 vertex moved by (3,3) -> 15.178211 15.175285
3 mu_up and mu_down exchanged -> 15.289408 15.286472
3 vertices as floats -> rejected (Bad: vertices)
3 vertex far away -> rejected (Bad: vertices)
3 one vector entry changed -> 60.368637 58.800897
~~~~

### 2026-12-24T17:34:27Z tool call: Bash

~~~~
cd HOME grep -rln "circle\|w̃\|cutoff" H6/review_* 2>/dev/null | head; grep -rn "w̃\|w_i = 0\|crosses" H6/review_* 2>/dev/null | cut -c1-260 | head -12
cd H6n; python3 - <<'E'
from pathlib import Path
p=Path('pack/edits.py'); e=p.read_text()
a="(we read `spin-window/README.md` and `spin-window/review/ROTATION.md` in"; assert e.count(a)==1
e=e.replace(a,"(we read `spin-window/README.md`, `spin-window/review/ROTATION.md` and the statement in `spin-window/spin_limit/RATIO.md` in"); p.write_text(e)
c=Path('pack/comment.md'); t=c.read_text()
def once(s,a,b):
    assert s.count(a)==1,a; return s.replace(a,b)
t=once(t,"Ours is a proof on paper plus certificates that an exact program accepts; it is not in Lean.","#6492, built on v5 of this package: T ≥ 0.24983 for |N_↑ − N_↓| ≤ εL², ε > 0 not explicit; that threshold is slightly lower than ours, and our new statement covers every polarization. Ours is a proof on paper plus certificates that an exact program accepts; it is not in Lean.")
t=once(t,"- **Still not proved.**","- **Correction.** #6492 noted that a bound in Section 1 fails on bonds that cross a cutoff circle. This is right. It needs the largest weight nearby instead of the weight at the site; two lines are corrected, no number changes. Thanks to Feng-Yuan Kuang.\n- **Still not proved.**")
t=once(t,"anything at T < 0.25.","T < 0.25 by our proof.")
c.write_text(t)
E
cat > /tmp/h6n_wait.sh <<'E'
timeout 3000 ssh -o ServerAliveInterval=60 server3 'cd HOME until grep -q ^EXIT final.log && grep -q ^EXIT tfield.log; do sleep 10; done; date; grep -v block final.log; echo ==; grep -v block tfield.log'
E
echo ok
~~~~

### 2026-12-24T17:34:28Z tool call: Bash (Wait for the final checker and the full test script)

~~~~
bash /tmp/h6n_wait.sh
~~~~

### 2026-12-24T17:34:28Z output

~~~~
H6/review_D/REVIEW.md
H6/review_E/REVIEW.md
H6/review_E/v3/proof_draft.md
H6/review_E/frozen/dressed.md
H6/review_E/v2/text/s5a.md
H6/review_E/v2/text/before_review_E/s3.md
H6/review_E/v2/text/before_review_E/sA.md
H6/review_E/v2/text/proof_draft.md
H6/review_E/v2/text/s3.md
H6/review_E/v2/text/sA.md
H6/review_E/REVIEW.md:29:- ⟨[W,H_b]⟩_b = 0 in the Gibbs state of H_b (any ensemble), so ⟨[W,H]⟩_b = ⟨[W, H − H_b]⟩_b; W has coefficients O(q²w̃_i) and H − H_b is a sum of local terms with coefficients O(q²w̃_j), so the commutator has norm O(q⁴Σw̃²) = O(1). Cor
H6/review_E/REVIEW.md:31:- H_b is real, commutes with N and with spin rotations (checked: [S⁺,B] = 0), and H_b − H has local terms with coefficients O(q²w̃_i), also for the part b·a[W,H]. So symmetries, stationarity and Lemma 1 of `matrixN.md` hold under Ω wit
H6/review_E/REVIEW.md:49:- Step 1: H_b − H = q² × (a fixed sum of local terms with coefficients O(w̃_i)), also for the term a[W,H] since W = [X,Y] is exactly proportional to q². So (E) holds in the limit and Theorem F stays uniform in q ≤ 1; ω_k(Q) = ⟨Rad⟩/W_k
H6/review_E/v2/text/old4.md:24:(E) holds at finite k, up to an error that tends to zero, by (5) in the sector for τ_iB and the Hamiltonian H - δ_g(A + bK_w), because B commutes with N. B may change S_z, since the sector contains all values of S_z. For fixed x 
H6/review_E/src/dressed.md:42:    <[W,H]>_b = <[W, δ_g(A^c+A^s) + b(δ_g Rad - a[W,H])]>_b = O(Σ_i q⁴w_iw̃_i) = O(1),
H6/review_E/v2/text/s3.md:14:*(c) Stationarity.* <[H_b,O]>_b = 0. For neutral local O at site i, H_b differs from H - μN near i by terms of size O(q²w̃_i), and [N,O] = 0. Hence Ω([H,O]) ≃ 0, because Σ w_iw̃_i = O(1).
H6/review_E/frozen/dressed.md:42:    <[W,H]>_b = <[W, δ_g(A^c+A^s) + b(δ_g Rad - a[W,H])]>_b = O(Σ_i q⁴w_iw̃_i) = O(1),
H6/review_E/v2/text/before_review_E/s5.md:26:(E) holds at finite k, up to an error that tends to zero, by Lemma 1 in the sector for τ_iB, τ_iB_j and the Hamiltonian H_b, because B and B_j commute with N. (E') holds in the same way: the left side of Lemma 1 is 
H6/review_E/v2/text/s5a.md:25:(E) holds at finite k, up to an error that tends to zero, by Lemma 1 in the sector for τ_iB, τ_iB_j and the Hamiltonian H_b, because B and B_j commute with N. (E') holds in the same way: the left side of Lemma 1 is T Σ u ln(u/v)|β
H6/review_E/v3/proof_draft.md:61:    <[W,H]>_b = <[W, δ_gA + b(δ_gRad - a[W,H])]>_b = O(Σ_i q⁴w_iw̃_i) = O(1),
H6/review_E/v3/proof_draft.md:63:because W and the second operator are sums of local terms with coefficients O(q²w_i) and O(q²w̃_i), where w̃_i is the largest weight near i, circles included.
H6/review_E/v3/proof_draft.md:117:*(c) Stationarity.* <[H_b,O]>_b = 0. For neutral local O at site i, H_b differs from H - μN near i by terms of size O(q²w̃_i), and [N,O] = 0. Hence Ω([H,O]) ≃ 0, because Σ w_iw̃_i = O(1).
ok
~~~~

### 2026-12-24T17:34:28Z output

~~~~
Command running in background with ID: bo41v6q4q. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T17:34:31Z agent

~~~~
Good that I checked. The earlier referee's own derivation already uses the right form, O(q²w̃_i), so my sentence that no reviewer noticed is wrong. I'm fixing it.
~~~~

### 2026-12-24T17:34:37Z tool call: Bash

~~~~
cd HOME sed -n 24,31p H6/review_E/REVIEW.md | cut -c1-700; cd H6n; python3 - <<'E'
from pathlib import Path
p=Path('pack/edits.py'); e=p.read_text()
a="Agents 1 to 3 had not noticed it, and none of them has read the corrected lines yet."; assert e.count(a)==1
e=e.replace(a,"The derivation of agent 2 has the right form, but its report did not name the slip in the text. The corrected lines have not been read by a second agent yet."); p.write_text(e)
E
cat > s1/test_edits.py <<'E'
import shutil,os,re
W=os.path.expanduser('HOME'); R='/tmp/h6n_edit_test'
shutil.rmtree(R,ignore_errors=True); shutil.copytree(W+'/release',R,ignore=shutil.ignore_patterns('cert','trace','test_data'))
def sub(f,l,g=None):
  s=open(R+'/'+f).read()
  for a,b in l: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
  open(R+'/'+f,'w').write(s)
V=dict(WORST='W',LAM='L',LAM4='L4',TAB='T'); out='angular part x\nACCEPTED x\nfor T >= x\nelapsed 1 min, 1 GB'
exec(open(W+'/pack/edits.py').read()); print('all replacements match once')
E
python s1/test_edits.py; sed -n 24,55p /tmp/h6n_edit_test/README.md; grep -n "6492" /tmp/h6n_edit_test/{proof,log,balanced}.md | cut -c1-420; sed -n 98,112p /tmp/h6n_edit_test/README.md | cut -c1-600; rm -rf /tmp/h6n_edit_test
~~~~

### 2026-12-24T17:34:38Z output

~~~~
- Replacing d_{iμ}d_{jν} by ∂_μφ∂_νφ at one site: error O(q²|z|⁻³) per site plus O(ϱ)·O(q²ϱ⁻²) at each circle; summable. Then a[Y,[X,H]] = −½Σ ∂_μφ∂_νφ τ_j(−2a[B̂_μ,J_ν]) and (a²/2)[Y,[Y,H]] = −½Σ ∂_μφ∂_νφ τ_j(a²[B̂_μ,[H,B_ν]]). So 𝒟_μν is as stated, with the factors 1 : −2a : a². z_μz_ν/|z|⁴ = (1/2|z|²)(δ + cos2θ σ_z + sin2θ σ_x) gives (1) with δ_g = q²/4, the weight w_i for Q_11 + Q_22, k for Q_11 − Q_22, k_s for Q_12 + Q_21. Correct. The sign of the term linear in a is a convention; both signs of a are admitted by the checker.
- **D1 (missing fact in "R_4 is bounded").** "ad_X^m multiplies a monomial by the m-th power of a difference of φ over its support" is not enough. A monomial of ad_Y^n h_i has up to 2n+4 fermion operators on a support of diameter Cn, so its ad_X eigenvalue λ, read as a sum of differences of φ over the support, is only bounded by C n² max|∇φ| (or by n·q ln(R/a_0)), and Σ_n (Cq/a_0)^n e^{c n² q/a_0} diverges. What saves the estimate: each τ_jB_μ splits into two parts with ad_X eigenvalues ±(a difference of φ over its own support) = O(|d_j|), and a hopping term has ±d_b; ad_X is a derivation, so every term of ad_Y^n h_i has |λ| ≤ C(n+1)·max|d| over the n+1 factors, linear in n. Then for h_i at 

### 1.2 The interpolation
- H_b, S = H_1 + O(1), d/db ln Tr e^{−βH_b} = β⟨δ_gRad − a[W,H]⟩_b: correct.
- ⟨[W,H_b]⟩_b = 0 in the Gibbs state of H_b (any ensemble), so ⟨[W,H]⟩_b = ⟨[W, H − H_b]⟩_b; W has coefficients O(q²w̃_i) and H − H_b is a sum of local terms with coefficients O(q²w̃_j), so the commutator has norm O(q⁴Σw̃²) = O(1). Correct, uniform in b, μ, sector. [W,H] itself is not bounded (norm of order ln R); only its mean is.
- Exponent: 4q − πβκ_Qq² with Σw_i = 4π ln(R/a_0) + O(1). Correct.
- H_b is real, commutes with N and with spin rotations (checked: [S⁺,B] = 0), and H_b − H has local terms with coefficients O(q²w̃_i), also for the part b·a[W,H]. So symmetries, stationarity and Lemma 1 of `matrixN.md` hold under Ω with errors O(1), as in the release.
all replacements match once

| | #5393 | #5449 | Foundation, Lean | #6492 | here |
|---|---|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | 200/697 = 0.28694 | 0.24983 | **0.25** |
| Kind of proof | on paper, with certificates | on paper, with certificates | **formal, checked by Lean** | on paper, with certificates; builds on the second version of this package | on paper, with exact integer certificates; not in Lean |
| Fixed N_↑ = N_↓ | yes | yes | yes, at hole doping 1/8 | yes | yes, every density |
| Fixed N_↑ and N_↓, different by 1 | yes | yes | not stated | yes | yes |
| Fixed N_↑ and N_↓, different by 2 or more | yes | y
[... 6220 characters omitted ...]
he corrected lines have not been read by a second agent yet.
- Section 6: a wrong remark on the current operator, the reason why the average over spin rotations respects the identifications of monomials, and an exact test that Q is a spin singlet (agent 2). Before this review the author found that the program must test the spin of every operator, and added that test.
- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introduction, the example at doping 1/8 and the last remark were changed.
- Several steps at fixed particle number were written out: the components of the limit state, the factorisation of averages, the particle-hole map (agent 2).

After these repairs agent 2 found no way to make the final program accept something false, and no open step in the text. After its last reading only the table of bounds, references, the remark on arXiv:1811.12428, a sentence on cells that are not needed, a sentence on the review and the list of what is not proved were added to `proof.md`.

Not checked: the bound against a true thermal state at U = 8 on a large lattice; the averages over grids and Lemma A in numbers; the search code. The numerical tests cannot test the limit argument at fixed particle numbers.
~~~~

### 2026-12-24T17:34:45Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
p=Path('pack/edits.py'); e=p.read_text()
def once(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
e=once(e,"Its threshold 0.24983 is the lowest that we know for small |N_↑ - N_↓|/L².","Its threshold 0.24983 is the lowest that we know in the ensembles that it covers. Ours covers all pairs (N_↑, N_↓).")
e=once(e,"at any temperature below 0.25 (see #6492 for 0.24983 at small |N_↑ - N_↓|/L²);","at any temperature below 0.25 (#6492 has 0.24983 in the ensembles that it covers);")
e=once(e,"(\"The numerical tests cannot test the limit argument at fixed N or in `balanced.md`.\"","(\"a sentence on the review and the list of what is not proved were added to `proof.md`.\",\"a sentence on the review and the list of what is not proved were added to Sections 1 to 5 of `proof.md`, and in the third version the corrected estimate in Section 1.\"),\n(\"The numerical tests cannot test the limit argument at fixed N or in `balanced.md`.\"")
p.write_text(e)
E
python s1/test_edits.py; rm -rf /tmp/h6n_edit_test; wc -l pack/comment.md; ssh server3 'cd HOME date; tail -n1 final.log; grep -v block tfield.log | tail -n +14 | cut -c1-200'
~~~~

### 2026-12-24T17:34:46Z output

~~~~
all replacements match once
10 pack/comment.md
Thu Dec 24 05:37:21 PM UTC 2026
  block 8/50 sos 212 operators, 45575 moments t=87s
3 one multiplier changed -> 14.529857 1.193582
3 multipliers missing -> rejected (KeyError: 'lam1 is not a file in the archive')
3 huge entry -> rejected (Bad: R0_0)
3 another amplitude -> 15.976158 15.973228
3 amplitude outside the range -> rejected (Bad: a)
3 strip reversed -> rejected (Bad: strip)
3 NaN strip -> rejected (ValueError: cannot convert NaN to integer ratio)
4 c_up -> accepted
4 c+_d c_d c_u on three sites, spin 1/2 and 3/2 -> rejected (not of pure spin)
4 sum_s c+_s c_s c_u, spin 1/2 -> accepted
4 n_u - n_d as a spin 0 square -> rejected (not of pure spin)
4 c_u c_u, spin 1 -> accepted
4 c+_d c+_d c_u, 2S_z = -3 -> rejected (spin)
4 U = 7 -> rejected (U)
4 stationarity of c+_u c_d -> rejected (neutral operators only)
4 the parts of Q are singlets, an altered one is not
5 the 13 cells -> ACCEPTED
5 other order -> ACCEPTED
5 one cell left out: accepted 0 of 13
5 quadrant q2 moved up by 1e-4 in mu_up -> rejected: NO COMPLETE COVER
5 the same cell moved down (larger) -> ACCEPTED
5 strip s3 lowered by 1e-4 in h (its point mu = 1, h = 2 is needed) -> rejected: NO COMPLETE COVER
5 strip s4 lowered by 1e-4 in h (the quadrants cover h >= 1.75 there) -> ACCEPTED
5 strip s4 lowered by 0.2501 in h -> rejected: NO COMPLETE COVER
5 half-infinite cell moved down by 1e-4 -> rejected: NO COMPLETE COVER
5 strips without the mirrored vertices -> rejected: NO COMPLETE COVER
5 quadrants without unbounded directions -> rejected: NO COMPLETE COVER
5 one bound at 16T/pi -> rejected: NO COMPLETE COVER
5 one bound 0 -> rejected: NO COMPLETE COVER
5 one bound negative -> rejected: NO COMPLETE COVER
5 one cell with another amplitude -> rejected: exactly one strip and one amplitude needed
5 one cell with another strip -> rejected: exactly one strip and one amplitude needed
5 strip ends at 0.3 -> rejected: NO COMPLETE COVER
5 no cells -> rejected: exactly one strip and one amplitude needed
5 T = 0.2, a = 200, small bounds: angular part -> rejected: angular part
ALL TESTS PASSED
elapsed_s 76.64 kb 280768
EXIT 0
~~~~

### 2026-12-24T17:34:50Z tool call: Bash

~~~~
cd HOME gh api repos/OpenRSI-Foundation/physics-commons/issues/6249 --jq .body > issue6492/body6249.md; grep -n "both fixed\|#5449\|v5\|a80b5e8\|T ≥ 0.2847\|certificates that cover\|balanced" issue6492/body6249.md | cut -c1-900; cat pack/comment.md | tail -4 | cut -c1-300
~~~~

### 2026-12-24T17:34:50Z output

~~~~
3:Result: For the square-lattice Hubbard model with t = 1 and U = 8 on periodic L×L lattices, L even, there are constants C and η > 1/4, independent of L, density and position, such that |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) for all T ≥ 0.25. This holds in three ensembles: in the grand canonical state for every chemical potential; in the Gibbs state at fixed total particle number N (all values of S_z), for every N, so also at density 7/8; and in the Gibbs state with N_↑ and N_↓ both fixed and |N_↑ − N_↓| ≤ 1, so also for N_↑ = N_↓ = 7L²/16 when L is a multiple of 4. At fixed particle numbers the constant C is not explicit.
5:Which open part does this address?: Block H6, both named targets: T = 0.35 and T = 0.25. For sectors with N_↑ and N_↓ both fixed and |N_↑ − N_↓| ≥ 2, T = 0.25 stays open.
7:Earlier submissions this builds on: https://github.com/OpenRSI-Foundation/physics-commons/issues/5393 (T ≥ 0.29649). We use its gauge step, the split into a radial and an angular part, its heat-flow bound of the angular part, and its bound 16/π² on the kinetic energy for T ≥ 0.319. https://github.com/OpenRSI-Foundation/physics-commons/issues/5449 (T ≥ 0.28470) was read for comparison. New here: (1) a second, local two-body rotation, which lets the electrons respond to the twist and lowers its cost; (2) the energy-entropy inequality of thermal states in a matrix form with finitely many nodes, which brings the temperature into the bound; (3) certificates that hold on wide cells in temperature and chemical potential; (4) the argument for fixed particle number; (5) its extension to sectors with |N_↑ − N_↓| ≤ 1, by a weight that depends on the total spin. The class of states is smaller than
9:Claim: full solution (both targets of the block, T = 0.35 and T = 0.25, in the grand canonical ensemble, at fixed total particle number, and with N_↑ and N_↓ both fixed for |N_↑ − N_↓| ≤ 1; sectors with |N_↑ − N_↓| ≥ 2 are not covered)
13:Materials: https://github.com/PERSON/hubbard-2d-certificates/tree/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature
16:- `balanced.md`: the proof for |N_↑ − N_↓| ≤ 1, one page on top of Section 5 of `proof.md`. It uses the same certificates and adds none.
17:- `check_dressed.py`, `angular.py`, `cert/`: checker and eight certificates that cover all chemical potentials and 0.25 ≤ T ≤ 0.319. The same certificates serve all three ensembles. About 8 minutes on one core.
31:AI trajectory: https://github.com/PERSON/hubbard-2d-certificates/tree/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/trace (redacted)
43:- Not proved: the exponent 1/4 at any T below 0.25, and the exponent 1/4 at 0.
[... 265 characters omitted ...]
compared every matrix entry of the operator sets with separate code and recomputed the bounds of all eight final certificates with its own programs (they agree within 7·10⁻⁴; the smallest margin is 0.023). They found no false statement in the result. Repairs they asked for, all made: a commutator term that must stay in the interpolated Hamiltonian; the average over shifted grids and an explicit norm bound in the angular part; the estimate of the higher orders of the rotation; another rotation angle for T ≥ 0.319; a program restricted to what the text proves; several steps at fixed N written out. `balanced.md` was derived again by one of these agents, which found no error and asked for one condition to b
- **Verdict.** "@@ACC@@"
- **Review.** Another AI agent (Claude Fable 5.2) derived Section 6 again, found it correct, and asked for four repairs in text and program, all made. @@AGENT3C@@ No human expert has read it.
- **Correction.** #6492 noted that a bound in Section 1 fails on bonds that cross a cutoff circle. This is right. It needs the largest weight nearby instead of the weight at the site; two lines are corrected, no number changes. Thanks to Feng-Yuan Kuang.
- **Still not proved.** A value of C (the proof is by compactness); T < 0.25 by our proof. The exponent is only slightly above 1/4 (at least 0.2505).
~~~~

### 2026-12-24T17:34:52Z agent

~~~~
I'll draft the matching issue body as exact replacements on the current text.
~~~~

### 2026-12-24T17:35:03Z tool call: Bash

~~~~
cd HOME sed -n 7p issue6492/body6249.md | cut -c850-2000; sed -n 11p issue6492/body6249.md; sed -n 14,30p issue6492/body6249.md; sed -n 39,48p issue6492/body6249.md | cut -c1-200; sed -n 45p issue6492/body6249.md | cut -c900-1500
cat > pack/body.py <<'E'
"""new text of issue #6249 from the present one; LINK = tree URL of the new commit"""
import os,re
W=os.path.expanduser('HOME'); s=open(W+'/issue6492/body6249.md').read(); out=open(W+'/pack/check_output_field.txt').read()
acc=next(l for l in out.splitlines() if l.startswith('ACCEPTED')); tm=float(re.search(r'elapsed ([\d.]+) min',out)[1]); mar=1000
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("in the Gibbs state with N_↑ and N_↓ both fixed and |N_↑ − N_↓| ≤ 1, so also for N_↑ = N_↓ = 7L²/16 when L is a multiple of 4.","in the Gibbs state with N_↑ and N_↓ both fixed, for all N_↑ and N_↓, equal or not, so also for N_↑ = N_↓ = 7L²/16 when L is a multiple of 4.")
r("in the grand canonical state for every chemical potential;","in the grand canonical state for every chemical potential, also with a field along z;")
r(" For sectors with N_↑ and N_↓ both fixed and |N_↑ − N_↓| ≥ 2, T = 0.25 stays open.","")
r("(5) its extension to sectors with |N_↑ − N_↓| ≤ 1, by a weight that depends on the total spin.","(5) its extension to every sector (N_↑, N_↓), with one chemical potential for each spin and certificates that cover the plane of both; (6) a second proof for |N_↑ − N_↓| ≤ 1, by a weight that depends on the total spin. The later submission https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 builds on this one and has T ≥ 0.24983 for |N_↑ − N_↓| ≤ εL² with an ε > 0 that is not explicit. It also corrected an estimate in Section 1, on bonds that cross a cutoff circle; the correction is made here, and no number changes.")
r("and with N_↑ and N_↓ both fixed for |N_↑ − N_↓| ≤ 1; sectors with |N_↑ − N_↓| ≥ 2 are not covered)","and with N_↑ and N_↓ both fixed, equal or not)")
s=re.sub(r'https://github.com/PERSON/hubbard-2d-certificates/tree/[0-9a-f]{40}/H06-pair-decay-temperature','LINK',s)
r("- `balanced.md`: the proof for |N_↑ − N_↓| ≤ 1, one page on top of Section 5 of `proof.md`. It uses the same certificates and adds none.","- `check_field.py`, `cert/c`, `cert/d`, `test_field.py`: exact checker, 13 certificates that cover all pairs (μ_↑, μ_↓) for 0.25 ≤ T ≤ 0.319 (Section 6 of `proof.md`, every sector), and tests. About %.0f minutes on one core. Verdict: \"%s\"\n- `balanced.md`: a second proof for |N_↑ − N_↓| ≤ 1, one page on top of Section 5 of `proof.md`. It uses the first eight certificates only."%(tm,acc))
r("The same certificates serve all three ensembles.","They serve the grand canonical state without a field and fixed N.")
r(", and the exponent 1/4 at 0.25 ≤ T < 0.2847 for sectors with N_↑ and N_↓ both fixed and |N_↑ − N_↓| ≥ 2","")
open(W+'/pack/BODY_6249_step2.md','w').write(s); print('body written; |N_up-N_down| still mentioned:',[l[:160] for l in s.splitlines() if '≥ 2' in l or 'smaller than' in l or '0.2847' in l])
E
~~~~

### 2026-12-24T17:35:03Z output

~~~~
e total spin. The class of states is smaller than in the two earlier results: both also cover sectors with |N_↑ − N_↓| ≥ 2, and ours does not. There 0.28470 of #5449 remains the best result we know.
Checker verdict: no checking program for this block (the Lean checker attached to PC-4354 tests a different statement). Our own exact integer checker accepts all certificates (`check_output.txt`). Its verdict: "ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there".

- `proof.md`: the proof, with a table of what each part rests on. Section 1: the two rotations. Section 2: angular part. Sections 3 and 4: inequalities and certificates. Section 5: fixed particle number. Appendix A: heat-flow argument of #5393, with credit to its author.
- `balanced.md`: the proof for |N_↑ − N_↓| ≤ 1, one page on top of Section 5 of `proof.md`. It uses the same certificates and adds none.
- `check_dressed.py`, `angular.py`, `cert/`: checker and eight certificates that cover all chemical potentials and 0.25 ≤ T ≤ 0.319. The same certificates serve all three ensembles. About 8 minutes on one core.
- `test_dressed.py`, `test_data/`: tests of the checker, including altered certificates and incomplete covers.
- `README.md`: comparison with the two earlier results, and a table of who checked what.

Sources used:
- https://github.com/fykuang02/PC-4354-H6 (commits 482a2b58b692 and 8922d370088b; gauge step, the bound 16/π² on the kinetic energy for every U)
- https://doi.org/10.1038/s41467-024-51592-3 (Fawzi, Fawzi and Scalet, energy-entropy inequality in semidefinite relaxations; matrix form: Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
- https://arxiv.org/abs/cond-mat/9709068 (Koma and Tasaki, power-law bounds at every T > 0)
- https://arxiv.org/abs/1612.02478 (Benassi, Fröhlich and Ueltschi, a step of the gauge argument)
- https://arxiv.org/abs/1811.12428 (Hazra, Verma and Randeria, the kinetic energy bounds the superfluid stiffness)
- Others as listed in README.md

Tools used: Claude Code for the proof, code and searches (Opus 5.6) and for the reviews by separate agents; Python, NumPy, SciPy; own semidefinite solver.


Notes:
- A lower bound on a decay exponent is not a transition temperature. The result does not decide whether the model superconducts below 0.25.
- The guaranteed exponent is only slightly above 1/4 (at least 0.2505 for all T ≥ 0.25).
- Not proved: the exponent 1/4 at any T below 0.25, and the exponent 1/4 at 0.25 ≤ T < 0.2847 for sectors with N_↑ and N_↓ both fixed and |N_↑ − N_↓| ≥ 2.
- The proofs at fixed N and at fixed N_↑ and N_↓ are by contradiction and compactness. They show that C exists and give no value for it.
- The proof was checked by three other AI agents, not by a human expert; see the table in README.md. One derived every step again and tried to make the programs accept false input. One compared every 
- The proof is written, not formalized in Lean.

Confirmation:
stated (done). The bound was not tested against a true thermal state at U = 8 on a large lattice.
~~~~

### 2026-12-24T17:35:09Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
p=Path('pack/body.py'); e=p.read_text()
a="open(W+'/pack/BODY_6249_step2.md','w')"; assert e.count(a)==1
e=e.replace("; mar=1000","")
e=e.replace(a,'''r(" The class of states is smaller than in the two earlier results: both also cover sectors with |N_↑ − N_↓| ≥ 2, and ours does not. There 0.28470 of #5449 remains the best result we know."," The class of states is now the same as in the two earlier results.")
r("Section 5: fixed particle number. Appendix A","Section 5: fixed particle number. Section 6: every sector (N_↑, N_↓). Appendix A")
r("(commits 482a2b58b692 and 8922d370088b; gauge step, the bound 16/π² on the kinetic energy for every U)","(commits 482a2b58b692 and 8922d370088b; gauge step, the bound 16/π² on the kinetic energy for every U; commit 8d0dddacbe58, `spin-window/README.md` and `spin-window/review/ROTATION.md`, correction to Section 1)")
A3=open(W+'/pack/agent3.txt').read().split('\\n')[1] if os.path.exists(W+'/pack/agent3.txt') else 'The 13 new certificates have so far been checked by our own program only.'
r("asked for one condition to be stated (done).","asked for one condition to be stated (done). Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). "+A3)
'''+a); p.write_text(e)
E
echo; ssh server3 'date; tail -n1 HOME grep -c wrote HOME grep "f_" HOME | tail -3 | cut -c1-200'
~~~~

### 2026-12-24T17:35:10Z output

~~~~
Thu Dec 24 05:37:45 PM UTC 2026
  block 45/50 eeb 44 operators, 52787 moments t=112s
0
~~~~

### 2026-12-24T17:35:21Z tool call: Bash

~~~~
cd HOME rm -rf clean; cp -r release clean; rm -rf clean/trace clean/__pycache__; cp -r cover/a clean/cert/c; cp -r cover/b clean/cert/d; cp chk/check_field.py chk/test_field.py clean/; mkdir clean/test_data_field; cp t/asym/ops.json t/asym/f_a.npz clean/test_data_field/; rm -f clean/check_output.txt clean/test_output.txt; ls -R clean | grep -v "^$" | head -60; grep -n "import\|open(" chk/check_field.py | head -20; HOME push H6n/clean H6n/s && ssh server3 'cd HOME bash launch.sh clean1 2 bash clean.sh ../clean 1; bash launch.sh clean23 2 "bash clean.sh ../clean 2; bash clean.sh ../clean 3"'
sed -i 's/for l in x; do :; done//' /tmp/h6n_wait.sh; cat > /tmp/h6n_wait2.sh <<'E'
timeout 6000 ssh -o ServerAliveInterval=60 server3 'cd HOME until grep -q ^EXIT clean1.log && grep -q ^EXIT clean23.log; do sleep 10; done; date; grep -v block clean1.log; echo ==; grep -v block clean23.log'
E
~~~~

### 2026-12-24T17:35:22Z tool call: Bash (Wait for the four README commands in the clean folder)

~~~~
bash /tmp/h6n_wait2.sh
~~~~

### 2026-12-24T17:35:28Z output

~~~~
clean:
README.md
angular.py
balanced.md
cert
check_dressed.py
check_field.py
log.md
proof.md
requirements.txt
search
test_data
test_data_field
test_dressed.py
test_field.py
clean/cert:
a
b
c
d
clean/cert/a:
k_0.25_0.319_-1_0.25.npz
k_0.25_0.319_0.25_0.75.npz
k_0.25_0.319_0.75_1.25.npz
k_0.25_0.319_1.25_1.75.npz
k_0.25_0.319_1.75_2.25.npz
k_0.25_0.319_2.25_3.npz
k_0.25_0.319_3_4.npz
ops.json
clean/cert/b:
k_0.25_0.319_-99_-1.npz
ops.json
clean/cert/c:
f_s1.npz
f_s2.npz
f_s3.npz
f_s4.npz
f_s5.npz
f_s6.npz
f_s7.npz
ops.json
clean/cert/d:
f_low.npz
f_q1.npz
f_q2.npz
f_q3.npz
f_q4.npz
f_q5.npz
ops.json
clean/search:
README.md
build.py
cellrun3.py
cellrun5.py
comm.py
conf_B.json
conf_test.json
dq.py
dr.py
dr3.py
15:import sys,os,json,time,math,glob,numpy as np
16:from fractions import Fraction as F
166:  z=json.load(open(os.path.join(DIR,'ops.json'))); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in range(8)]
361:  import angular; nb=angular.bound(abs(a),norms); lam=min(min(16*T/(PI_HI*v) for T,v in good),F(11,10)); al=128*T1/(PI_HI*lam*lam); need(lam>1 and nb<al,'angular part')
[line removed: private text]
[line removed: private text]
~~~~

### 2026-12-24T17:35:28Z output

~~~~
Command running in background with ID: bggegbvhv. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T17:35:32Z agent

~~~~
Step 2 is running on server3, and I'm waiting for the exact checks to finish.

- **Results:** all 13 cells passed their individual exact check. The files are pulled and identical by hash.
- **Test script:** `test_field.py` passed completely in one run of 77 s.
- **Final checker:** it is running now on both folders together. The four README commands are running in parallel from a clean folder that holds only programs, certificates and test data.
- **#6492 is right about one point in our posted Section 1.** The bound on the coefficients of W fails on bonds that cross a cutoff circle. It needs the largest weight nearby instead of the weight at the site. Two lines of `proof.md` change, with credit; the sums stay O(1) and no number changes. These lines still need a second reader.
- **Texts:** the builder now includes #6492 as its own column in the comparison table. The comment draft is written, and a script for the new issue body is ready.

When the checks end I build `release2/`, compare its files with the clean folder by hash, and report.
~~~~

### 2026-12-24T17:44:22Z tool call: Bash

~~~~
date; cut -c1-330 SCRATCH | sed -n 1,26p; ssh server3 'cd HOME date; tail -n1 clean1.log; tail -n 3 clean23.log; grep -v block clean23.log | cut -c1-300'
~~~~

### 2026-12-24T17:44:23Z output

~~~~
Thu Dec 24 12:44:22 EST 2026
Thu Dec 24 05:46:55 PM UTC 2026
f_s1.npz T [0.25,0.319] vertices (1,-3) (2.25,-1.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.206670 1.236073 1.251829 1.258323 residual 1.5e-03 margin 0.02141 t=208s
f_s2.npz T [0.25,0.319] vertices (2.25,-1.75) (2.75,-1.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.244755 1.244011 1.250912 1.249770 residual 1.5e-03 margin 0.02233 t=272s
f_s3.npz T [0.25,0.319] vertices (2.75,-1.25) (3.25,-0.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.252014 1.247152 1.245706 1.241347 residual 1.4e-03 margin 0.02123 t=348s
f_s4.npz T [0.25,0.319] vertices (3.25,-0.75) (3.75,-0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.256281 1.247959 1.239399 1.233728 residual 3.2e-03 margin 0.01696 t=407s
f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 residual 4.1e-03 margin 0.02983 t=463s
f_s6.npz T [0.25,0.319] vertices (4.25,0.25) (5,1) unbounded [] both spins alike a = -160/4096 kappa <= 1.210554 1.200569 1.186060 1.185219 residual 2.5e-03 margin 0.06269 t=535s
f_s7.npz T [0.25,0.319] vertices (5,1) (6,2) unbounded [] both spins alike a = -160/4096 kappa <= 1.183348 1.174398 1.210838 1.214391 residual 3.0e-03 margin 0.06240 t=608s
f_low.npz T [0.25,0.319] vertices (1,-3) unbounded [(-1, 0), (0, -1)] both spins alike a = -160/4096 kappa <= 1.253374 1.251362 residual 1.2e-03 margin 0.01987 t=645s
f_q1.npz T [0.25,0.319] vertices (1,-2) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.150207 1.144363 residual 1.2e-03 margin 0.12303 t=648s
f_q2.npz T [0.25,0.319] vertices (2,-1) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.220270 1.204065 residual 1.8e-03 margin 0.05297 t=650s
f_q3.npz T [0.25,0.319] vertices (3,0) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.185928 1.175589 residual 2.5e-03 margin 0.08731 t=653s
f_q4.npz T [0.25,0.319] vertices (4,1) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.119642 1.114352 residual 4.3e-03 margin 0.15360 t=655s
f_q5.npz T [0.25,0.319] vertices (5,2) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1.072090 1.070617 residual 4.7e-03 margin 0.20115 t=658s
angular part: N <= 6.370 for |a| = 160/4096, allowed 9.916
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda = 1.013499; decay exponent at least lambda/4 = 0.253375 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
elapsed_s 659.84 kb 946492
EXIT 0
==
1 spin reduction: 531 of 2500 monomials reduced, error in P(state) 8.3e-17, in the state itself 1.1e-01
2 108 vectors: smallest energy-entropy value 1.33e-04 (chemical potential shifted by 6: -5.00e+00); smallest square 3.04e-03
3 unchanged -> 1.196527 1.193582
3 unbounded in all directions -> rejected (Bad: unbounded direction)
3 unbounded the wrong way -> rejected (Bad: unbounded direction)
3 spin labels exchanged -> rejected (Bad: unbounded direction)
Thu Dec 24 05:46:58 PM UTC 2026
f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 residual 4.1e-03 margin 0.02983 t=464s
tail: cannot open 'clean23.log' for reading: No such file or directory
grep: clean23.log: No such file or directory
~~~~

### 2026-12-24T17:44:31Z tool call: Bash

~~~~
[line removed: private text]
HOME pull H6n/log; cd HOME head -5 release/check_output.txt | cut -c1-200; tail -4 release/check_output.txt; tail -3 release/test_output.txt
python3 - <<'E'
import re
from pathlib import Path
W=Path('.'); 
for src,dst in (('log/final.log','pack/check_output_field.txt'),('log/tfield.log','pack/test_output_field.txt')):
    L=[l for l in (W/src).read_text().splitlines() if not l.startswith('EXIT') and not l.startswith('  block')]
    m=re.match(r'elapsed_s ([\d.]+) kb (\d+)',L[-1]); L[-1]='elapsed %.1f min, %.2f GB'%(float(m[1])/60,int(m[2])/1024**2)
    (W/dst).write_text('\n'.join(L)+'\n'); print(dst,L[-1])
E
python pack/build.py && diff -rq release2 clean
~~~~

### 2026-12-24T17:44:35Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-24T17:44:39Z tool call: Bash

~~~~
cd HOME sed -i '1i $ python check_field.py cert/c cert/d' pack/check_output_field.txt; sed -i '1i $ python test_field.py test_data_field' pack/test_output_field.txt; P=python; $P pack/build.py && $P pack/body.py; cat pack/COMMENT_6249.md; echo =====; sed -n 1,20p release2/README.md | cut -c1-900; sed -n 57,130p release2/README.md
~~~~

### 2026-12-24T17:44:40Z tool call: Bash

~~~~
cd HOME diff release/proof.md release2/proof.md | cut -c1-1200 | grep -v "^> $" | head -90; diff release/balanced.md release2/balanced.md | cut -c1-500; diff release/log.md release2/log.md | cut -c1-500; ls release2/search/field; diff pack/BODY_6249_step2.md issue6492/body6249.md | grep "^<" | cut -c1-1800
~~~~

### 2026-12-24T17:44:41Z output

~~~~
private words: [('trace/H6-proof-referee.md', '.cache'), ('trace/H6-proof-referee.md', 'work/H'), ('trace/H6-referee.md', '.cache'), ('trace/H6-referee.md', 'work/H'), ('trace/H6-author.md', '.cache'), ('trace/H6-author.md', 'work/H')]
largest 1.256281 lambda 1.013499
body written; |N_up-N_down| still mentioned: ['Earlier submissions this builds on: https://github.com/OpenRSI-Foundation/physics-commons/issues/5393 (T ≥ 0.29649). We use its gauge step, the split into a rad']
**Update: T ≥ 0.25 now in every sector of fixed N_↑ and N_↓, equal or not.** This includes the case |N_↑ − N_↓| ≤ 1 of the update before and closes the gap named in the issue.

- **Statement.** t = 1, U = 8, L×L torus, L even: |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) with η > 1/4 for all T ≥ 0.25 and all N_↑, N_↓, C independent of L, T and the particle numbers. By averaging it also holds at fixed N and grand canonical, now with a field along z too.
- **Earlier results for fixed spin numbers.** #5449: T ≥ 0.28470, unequal numbers included. Foundation, checked by Lean: T ≥ 200/697 ≈ 0.287 for N_↑ = N_↓ at doping 1/8. #6492, built on v5 of this package: T ≥ 0.24983 for |N_↑ − N_↓| ≤ εL², ε > 0 not explicit; that threshold is slightly lower than ours, and our new statement covers every polarization. Ours is a proof on paper plus certificates that an exact program accepts; it is not in Lean.
- **Where.** Section 6 of `proof.md` in LINK. A component of the limit state has one chemical potential for each spin. 13 new cells (`cert/c`, `cert/d`) cover the plane (μ_↑, μ_↓). The largest cost at T = 0.25 is 1.2563; 1.2732 is allowed.
- **How to check.** `python check_field.py cert/c cert/d`, exact integers and rational polygons, about 11 minutes on one core. `python test_field.py test_data_field` tries altered certificates and incomplete covers.
- **Verdict.** "ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda = 1.013499; decay exponent at least lambda/4 = 0.253375 there"
- **Review.** Another AI agent (Claude Fable 5.2) derived Section 6 again, found it correct, and asked for four repairs in text and program, all made. The 13 new certificates have so far been checked by our own program only. No human expert has read it.
- **Correction.** #6492 noted that a bound in Section 1 fails on bonds that cross a cutoff circle. This is right. It needs the largest weight nearby instead of the weight at the site; two lines are corrected, no number changes. Thanks to Feng-Yuan Kuang.
- **Still not proved.** A value of C (the proof is by compactness); T < 0.25 by our proof. The exponent is only slightly above 1/4 (at least 0.2505).
===
[... 11981 characters omitted ...]
arxiv.org/abs/1612.02478 (Section 6, product formula and Hölder's inequality)
- H. Fawzi, O. Fawzi and S. O. Scalet, Certified algorithms for equilibrium states of local quantum Hamiltonians, Nat. Commun. (2024): https://doi.org/10.1038/s41467-024-51592-3 (energy-entropy balance inequalities; the matrix form is Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
- H. Araki and G. L. Sewell, KMS conditions and local thermodynamical stability of quantum lattice systems, Commun. Math. Phys. 52, 103 (1977): https://doi.org/10.1007/BF01625778 (abstract only; cited for the inequality by Fawzi, Fawzi and Scalet)
- T. Hazra, N. Verma and M. Randeria, Bounds on the superconducting transition temperature: Applications to twisted bilayer graphene and cold atoms, Phys. Rev. X 9, 031049 (2019): https://arxiv.org/abs/1811.12428 (the kinetic energy bounds the stiffness; equations (2) and (3))
- T. Koma and H. Tasaki, Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models, Phys. Rev. Lett. 68, 3248 (1992): https://arxiv.org/abs/cond-mat/9709068
- M. Qin, H. Shi and S. Zhang, Benchmark study of the two-dimensional Hubbard model with auxiliary-field quantum Monte Carlo method, Phys. Rev. B 94, 085103 (2016): https://doi.org/10.1103/PhysRevB.94.085103 (Table III, used only in `log.md`)
~~~~

### 2026-12-24T17:44:41Z output

~~~~
1c1
< # Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L
---
> # Decay of pair correlations at U = 8 for T >= 0.25 in every sector (N_↑,N_↓), at fixed particle number and grand canonical, even L
3c3
< Conventions. Λ = (Z/LZ)², L even. K_b = Σ_σ (c†_xσ c_yσ + h.c.) for a bond b = {x,y}, H = -Σ_b K_b + 8 Σ_x n_x↑ n_x↓, T = 1/β. K_1 and K_2 are K_b for the bonds from the origin to e_1 and e_2. The d-wave pair operator is Δ_i = (4√2)⁻¹ Σ_e η_e (c_i↑ c_{i+e}↓ - c_i↓ c_{i+e}↑), e = ±e_1, ±e_2, with η = 1 for ±e_1 and -1 for ±e_2, so ‖Δ_i‖ <= √2. τ_v is the translation by v. An operator is neutral if it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ or N, in b in [0,1] and in T >= 0.25.
---
> Conventions. Λ = (Z/LZ)², L even. K_b = Σ_σ (c†_xσ c_yσ + h.c.) for a bond b = {x,y}, H = -Σ_b K_b + 8 Σ_x n_x↑ n_x↓, T = 1/β. K_1 and K_2 are K_b for the bonds from the origin to e_1 and e_2. The d-wave pair operator is Δ_i = (4√2)⁻¹ Σ_e η_e (c_i↑ c_{i+e}↓ - c_i↓ c_{i+e}↑), e = ±e_1, ±e_2, with η = 1 for ±e_1 and -1 for ±e_2, so ‖Δ_i‖ <= √2. τ_v is the translation by v. An operator is neutral if it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ, N or (N_↑,N_↓), in b in [0,1] and in T >= 0.25.
8c8,10
< - (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L².
---
> - (grand canonical with a field) the same bound holds for H - μ_↑N_↑ - μ_↓N_↓ with all real μ_↑, μ_↓;
> - (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L²;
> - (every sector) the same bound holds in the Gibbs state of H on the sector of N_↑ and N_↓ particles, for all N_↑, N_↓ from 0 to L².
10c12
< C depends neither on L nor on μ or N. At fixed N the proof shows that C exists, by a compactness argument, and does not give a value for it.
---
> C depends neither on L nor on the chemical potentials or the particle numbers. At fixed N and in the sectors (N_↑,N_↓) the proof shows that C exists, by a compactness argument, and does not give a value for it.
12c14
< Not covered: sectors in which N_↑ and N_↓ are both fixed. #5393 (T >= 0.29649) and #5449 (T >= 0.28470) prove the exponent 1/4 there. By averaging, their results also hold at fixed N and in the grand canonical ensemble.
---
> The earlier results #5393 (T >= 0.29649) and #5449 (T >= 0.28470) hold in every sector (N_↑,N_↓), and by averaging in the other ensembles. The statement about sectors includes all of these ensembles. #
[... 22015 characters omitted ...]
view/ROTATION.md`, correction to Section 1)
< AI trajectory: LINK/trace (redacted)
< - Not proved: the exponent 1/4 at any T below 0.25.
< - The proof was checked by three other AI agents, not by a human expert; see the table in README.md. One derived every step again and tried to make the programs accept false input. One compared every matrix entry of the operator sets with separate code and recomputed the bounds of all eight final certificates with its own programs (they agree within 7·10⁻⁴; the smallest margin is 0.023). They found no false statement in the result. Repairs they asked for, all made: a commutator term that must stay in the interpolated Hamiltonian; the average over shifted grids and an explicit norm bound in the angular part; the estimate of the higher orders of the rotation; another rotation angle for T ≥ 0.319; a program restricted to what the text proves; several steps at fixed N written out. `balanced.md` was derived again by one of these agents, which found no error and asked for one condition to be stated (done). Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). The 13 new certificates have so far been checked by our own program only. The bound was not tested against a true thermal state at U = 8 on a large lattice.
~~~~

### 2026-12-24T17:44:50Z agent

~~~~
The texts are consistent. Two details to check are the core-hours stated in the log, and that the printed λ is rounded down, because the proof uses the printed value with strict inequality.
~~~~

### 2026-12-24T17:44:53Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T17:44:54Z output

~~~~
363:  print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there')
49:def flips(p): 
184:def flip_entries(e):
287:  z=np.load(fn,allow_pickle=False); T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
f_s4.npz T [0.25,0.319] vertices (3.25,-0.75) (3.75,-0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.256281 1.247959 1.239399 1.233728 re
f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 res
-rw-rw-r-- 1 USER USER 0 Dec 24 17:47 HOME
~~~~

### 2026-12-24T17:45:03Z tool call: Bash

~~~~
cd HOME sed -n 352,366p chk/check_field.py | cut -c1-900; grep -n "PI_HI *=\|PI_LO\|PI_HI=" chk/check_field.py chk/check_dressed.py | cut -c1-200; grep -n "def up\|kappa <=" chk/check_field.py | cut -c1-400; grep -n "prints\|program computes\|λ = \|number λ" release2/proof.md | cut -c1-500; tail -12 release/check_dressed.py | cut -c1-700
~~~~

### 2026-12-24T17:45:04Z output

~~~~
  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); good=[]; cells=[]
  need(done and len({c[0] for c in done})==1 and len({c[1] for c in done})==1,'exactly one strip and one amplitude needed'); (T1,T2),a=done[0][:2]
  for _,_,V,D,k,sym in done:
    if not all(0<v<16*T/PI_HI for T,v in k): print('not closed: vertices',' '.join('(%g,%g)'%v for v in V)); continue
    good+=k; cells.append(region(V,D,sym))
  rest=uncovered(cells)
  for P in rest[:20]: print('not covered:',' '.join('(%g,%g)'%(float(x),float(y)) for x,y in P))
  need(T2>=F(319,1000) and not rest,'NO COMPLETE COVER')
  # rotation with q = lam/8 for T1 <= T <= T2: kappa <= 16 T/(pi lam) gives the exponent 4q - pi kappa q^2/T >= lam/4; angular condition 2 (q^2/4) N/T < 1/pi, strongest at T1
  import angular; nb=angular.bound(abs(a),norms); lam=min(min(16*T/(PI_HI*v) for T,v in good),F(11,10)); al=128*T1/(PI_HI*lam*lam); need(lam>1 and nb<al,'angular part')
  print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')
  print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there')
  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
if __name__=='__main__':
  try: quadrature(); verdict([c for d in sys.argv[1:] for c in folder(d)])
chk/check_field.py:352:  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); good=[]; cells=[]
chk/check_field.py:364:  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
chk/check_dressed.py:285:  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); top=None; good=[]
chk/check_dressed.py:297:  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return la
305:    t,a,V,D,k,tot,sym=cell(fn,BL,ST,Q,full); done.append((t,a,V,D,k,sym)); print(os.path.basename(fn),'T [%g,%g]'%t,'vertices',' '.join('(%g,%g)'%v for v in V),'unbounded',[DIRS[d] for d in D],'both spins alike' if sym else '','a = %d/4096'%a,'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*float(T)/math.pi-v for T,v in k),'t=%.0fs'%(time.time()-t0),flush=Tr
360:  # rotation with q = lam/8 for T1 <= T <= T2: kappa <= 16 T/(pi lam) gives the exponent 4q - pi kappa q^2/T >= lam/4; angular condition 2 (q^2/4) N/T < 1/
[... 2496 characters omitted ...]
, below 1.27323, so λ = 1.013499 and the exponent in every sector is at least λ/4 >= 0.2533 for 0.25 <= T <= 0.319 and at least 0.2505 for T >= 0.319. The full output is in `check_output_field.txt`.
    good+=k
    if top is None: top=m2 if m1<=-99 else None
    elif m1<=top: top=max(top,m2)
  need(T2>=F(319,1000) and top is not None and top>=4,'NO COMPLETE COVER')
  # rotation with q = lam/8 for T1 <= T <= T2: kappa <= 16 T/(pi lam) gives the exponent 4q - pi kappa q^2/T >= lam/4; angular condition 2 (q^2/4) N/T < 1/pi, strongest at T1
  import angular; nb=angular.bound(abs(a),norms); lam=min(min(16*T/(PI_HI*v) for T,v in good),F(11,10)); al=128*T1/(PI_HI*lam*lam); need(lam>1 and nb<al,'angular part')
  print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')
  print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there')
  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
if __name__=='__main__':
  try: quadrature(); verdict([c for d in sys.argv[1:] for c in folder(d)])
  except Bad as e: print('REJECTED:',e); sys.exit(1)
~~~~

### 2026-12-24T17:45:16Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
p=Path('pack/edits.py'); e=p.read_text()
def once(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
e=once(e,"sub('proof.md',[\n","""sub('proof.md',[
("the program tests it at T* with the λ that it prints.","the program tests it at T* with the λ that it computes."),
("with the λ that the program prints, which is slightly smaller than the one of Section 4.","with the λ that the program computes, which is slightly smaller than the one of Section 4, because the program uses a rational number above π. (It prints this λ rounded to six decimals.)"),
""")
e=once(e,"and one corrected estimate in Section 1 (bonds that cross a cutoff circle, see Review).","one corrected estimate in Section 1 (bonds that cross a cutoff circle, see Review), and a clearer definition of the number λ in Sections 2 and 5 (the exact value in the program, not the rounded one that it prints).")
p.write_text(e)
p=Path('pack/section6.md'); s=p.read_text(); s=once(s,"with the λ that `check_field.py` prints.","with the λ that `check_field.py` computes, again with a rational number above π."); p.write_text(s)
E
P=python; $P pack/build.py && $P pack/body.py >/dev/null; diff -rq release2 clean | grep -v "Only in release2"; grep -n "λ that" release2/proof.md | cut -c1-120; grep -c . pack/COMMENT_6249.md; cat >> log.md <<'E'

## 24 December, step 2
- All 13 cells passed (production 114 CPU minutes); final checker on both folders: ACCEPTED, lambda = 1.013499, 11.0 min, 0.90 GB (log/final.log). test_field.py complete in one run: ALL TESTS PASSED, 77 s (log/tfield.log).
[line removed: private text]
- #6492 read (issue6492/): its remark on Section 1 is right; corrected: coefficients of W are O(q²w̃_i), sum O(Σ w̃_i²) = O(1).
- Own finding: Sections 5 and 6 need the exact λ of the program (rational number above π), not the printed one, which is rounded to nearest. Wording corrected in Sections 2, 5, 6.
- pack/COMMENT_6249.md (comment), pack/BODY_6249_step2.md (issue body), both with LINK open. pack/agent3.txt: line 1 = README row, line 2 = sentence, from the numerical referee; then run build.py and body.py again.
E
~~~~

### 2026-12-24T17:45:16Z output

~~~~
private words: [('trace/H6-proof-referee.md', '.cache'), ('trace/H6-proof-referee.md', 'work/H'), ('trace/H6-referee.md', '.cache'), ('trace/H6-referee.md', 'work/H'), ('trace/H6-author.md', '.cache'), ('trace/H6-author.md', 'work/H')]
largest 1.256281 lambda 1.013499
Files release2/README.md and clean/README.md differ
Files release2/balanced.md and clean/balanced.md differ
Files release2/log.md and clean/log.md differ
Files release2/proof.md and clean/proof.md differ
Files release2/search/README.md and clean/search/README.md differ
99:**The condition.** For T* <= T <= 0.319 and q = λ/8 it reads N(O_c)+N(O_s) < 128T/(πλ²). It is strongest at the lowes
197:Then f(u,v) >= u - v, and f(ab,cd) = b f(a,c) + a f(b,d) for a, b, c, d > 0. Let I = [T*,0.319], and let κ(T) be the
309:Here <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓), and κ̃(T) = 16T/(πλ) with the λ that `check_
9
~~~~

### 2026-12-24T17:45:19Z agent

~~~~
The package stands, so the numerical referee can start while the clean-folder runs finish.
~~~~

### 2026-12-24T17:45:26Z tool call: SendMessage

~~~~
H6 step 2 package stands: the final checker accepts all 13 cells together, so T >= 0.25 is proved on paper for every sector (N_up, N_down). The numerical referee can start; please do not publish yet.
**Checks:** `check_field.py` on both folders: ACCEPTED, lambda = 1.013499, exponent at least 0.253375 for T <= 0.319 and 0.2505 above; largest kappa at T = 0.25 is 1.256281 (1.273240 allowed); 11 min, 0.90 GB. `test_field.py`: ALL TESTS PASSED. The four README commands from a clean folder are still running, about 10 to 15 min more.
**Package:** HOME (base: v6/repo, `balanced.md` kept). The referee needs `cert/c`, `cert/d`, `check_field.py` and Section 6 of `proof.md`.
**Texts:** HOME (9 lines) and BODY_6249_step2.md. The review starts from the issue body, so the body has to change too. Both still have `LINK` open.
**#6492 found a slip in our public v5, and it is right.** Section 1 bounds the coefficients of W = [X,Y] by O(q²w_i); this fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), no number changes. Corrected with credit.
**A second slip, found by me:** Section 5 defines lambda as the value the program prints, which is rounded to nearest. The proof needs the exact value in the program. Only the wording changes (Sections 2, 5, 6).
**Please have the Fable referee read these corrected lines** in `proof.md` (Sections 1, 2, 5) and the finished Section 6; nobody but me has read them.
**#6492 in the table:** T >= 0.24983 at fixed N, grand canonical and for |N_up - N_down| <= eps L², eps not explicit. That threshold is lower than ours; our gain is every polarization. I read its statement and rotation proof, not the rest.
**After the referee:** write `pack/agent3.txt` (line 1 = README table row, line 2 = one sentence for comment and body), then run `pack/build.py` and `pack/body.py`. Until then the texts say that only our own program has checked the 13 cells.
~~~~

### 2026-12-24T17:45:26Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-24T17:45:26Z agent

~~~~
I'm waiting for the clean-folder runs. When they end, I'll compare their output with the package and send the final report.
~~~~

### 2026-12-24T17:45:47Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
Very good work, also for finding the second slip yourself and for crediting #6492. The numerical referee recomputes the 13 cells, a new Fable referee reads the corrected lines of Sections 1, 2 and 5 and the whole of Section 6 (report: H6n/review/REVIEW_step2.md). Because v5 is under review by a maintainer and contains the slip of Section 1, the correction must become public today in any case: please prepare beside the full package a small fallback (corrected Sections 1, 2 and 5 on top of v5, no Section 6, a comment of four lines that names the slip, says that no number changes and credits #6492), so that I can post it alone if Section 6 needs more time. In the comment and the body, state the correction openly before the new result. Tell me when the clean-folder run has ended.

Address this before completing your current task.
~~~~

### 2026-12-24T17:45:54Z agent

~~~~
I'll build the fallback from the same correction list as the full package. If the referee changes a line, both then follow.
~~~~

### 2026-12-24T17:46:12Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
import re
p=Path('pack/edits.py'); e=p.read_text()
i=e.index("sub('proof.md',[\n")+len("sub('proof.md',[\n"); j=e.index('("# Decay of pair correlations at U = 8',i)
fix=e[i:j]; assert fix.count('\n(')+1==5 or print(fix.count('\n(')+1)
(Path('pack/fix.py')).write_text('"""corrections of proof.md, Sections 1, 2 and 5, shared by the full package (edits.py) and the fallback (build_fb.py)"""\nFIX=[\n'+fix+']\n')
e="exec(open(W+'/pack/fix.py').read())\n"+e[:i]+"*FIX,\n"+e[j:]
p.write_text(e)
E
cat > pack/build_fb.py <<'E'
"""fallback: v5 folder with the corrections of proof.md only; output ../fallback"""
import shutil,os
W=os.path.expanduser('HOME'); PUB=os.path.expanduser('HOME'); R=W+'/fallback'
if os.path.exists(R): shutil.rmtree(R)
shutil.copytree(PUB,R,ignore=shutil.ignore_patterns('__pycache__'))
def sub(f,l):
  s=open(R+'/'+f).read()
  for a,b in l: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
  open(R+'/'+f,'w').write(s)
exec(open(W+'/pack/fix.py').read()); sub('proof.md',FIX)
K="https://github.com/OpenRSI-Foundation/physics-commons/issues/6492"
sub('README.md',[
("## Comparison with the earlier results\n","**Correction, 24 December 2026.** One estimate in Section 1 of `proof.md` was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1). The theorem, all numbers, the programs and the certificates are unchanged. Feng-Yuan Kuang pointed this out in #6492. Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints.\n\n## Comparison with the earlier results\n"),
("There 0.284703 of #5449 remains the best result that we know;","There #5449 has 0.284703 for all such sectors, and the later #6492, which builds on this package, has 0.24983 for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explicit;"),
("- `balanced.md`: (B1) needs Tr M_S >= 0.","- Section 1: the bound on the coefficients of W, see the correction above (#6492). The derivation of agent 2 has the right form, but its report did not name the slip in the text.\n- `balanced.md`: (B1) needs Tr M_S >= 0."),
("- OpenRSI Foundation, 2D Hubbard model: Lean proofs,","- Issue #6492, Feng-Yuan Kuang (correction to Section 1; T >= 0.24983 for |N_↑ - N_↓| <= εL²): "+K+" (we read `spin-window/README.md`, `spin-window/review/ROTATION.md` and the statement in `spin-window/spin_limit/RATIO.md` in https://github.com/fykuang02/PC-4354-H6 at commit 8d0dddacbe58)\n- OpenRSI Foundation, 2D Hubbard model: Lean proofs,")])
sub('balanced.md',[("For them the best threshold that we know is T >= 0.28470 of #5449.","For them #5449 has T >= 0.28470, and the later #6492 has T >= 0.24983 for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explicit.")])
open(R+'/log.md','a').write("""
## Correction, 24 December 2026

- #6492 (Feng-Yuan Kuang) noted that a bound in Section 1 of `proof.md` fails on bonds that cross a cutoff circle: there d can be nonzero at a site with w_i = 0. This is right. The coefficients of W = [X,Y] are O(q²w̃_i), with w̃_i the largest weight nearby, not O(q²w_i). The mean of [W,H] is then O(Σ_i q⁴w̃_i²) = O(1), as before.
- Sections 2 and 5: λ is the exact number that the program computes with a rational number above π. The text said "prints", but the printed value is rounded.
- No statement, number, program or certificate changed.
""")
open(W+'/pack/COMMENT_6249_fallback.md','w').write("""**Correction to Section 1 of `proof.md`.** #6492 noted that our bound on the coefficients of W = [X,Y] fails on bonds that cross a cutoff circle, where d_{iμ} can be nonzero while w_i = 0. This is right; thanks to Feng-Yuan Kuang.
The bound needs the largest weight nearby, w̃_i, instead of w_i. The sum in question is then O(Σ_i q⁴w̃_i²) = O(1), so the step holds as before.
The theorem, all numbers, the programs and the certificates are unchanged. Sections 2 and 5 now also say that λ is the exact number in the program, not the rounded one that it prints.
Corrected version: LINK (`proof.md`, Sections 1, 2 and 5; notes in `README.md`, `log.md` and `balanced.md`). Please review this version instead of `v5`.
""")
# issue body: link and one note
import re
s=open(W+'/issue6492/body6249.md').read(); s,n=re.subn(r'https://github.com/PERSON/hubbard-2d-certificates/tree/[0-9a-f]{40}/H06-pair-decay-temperature','LINK',s); assert n==2,n
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("Notes:\n","Notes:\n- Correction, 24 December 2026: a bound in Section 1 failed on bonds that cross a cutoff circle, as "+K+" pointed out. It is corrected in the linked version. The theorem, all numbers, the programs and the certificates are unchanged.\n")
r("There 0.28470 of #5449 remains the best result we know.","There #5449 has 0.28470, and the later #6492, which builds on this submission, has 0.24983 for |N_↑ − N_↓| ≤ εL² with an ε > 0 that is not explicit.")
open(W+'/pack/BODY_6249_fallback.md','w').write(s); print('fallback built')
E
P=python; $P pack/build_fb.py && diff -rq ../../v6/repo/H06-pair-decay-temperature fallback; diff ../../v6/repo/H06-pair-decay-temperature/proof.md fallback/proof.md | grep "^>" | cut -c1-900; diff issue6492/body6249.md pack/BODY_6249_fallback.md | grep "^>" | cut -c1-330; cat pack/COMMENT_6249_fallback.md
ssh server3 'cd HOME date; tail -n 4 clean1.log | cut -c1-250; tail -n 3 clean23.log | cut -c1-200'; ls review
~~~~

### 2026-12-24T17:46:13Z output

~~~~
fallback built
Files ../../v6/repo/H06-pair-decay-temperature/README.md and fallback/README.md differ
Files ../../v6/repo/H06-pair-decay-temperature/balanced.md and fallback/balanced.md differ
Files ../../v6/repo/H06-pair-decay-temperature/log.md and fallback/log.md differ
Files ../../v6/repo/H06-pair-decay-temperature/proof.md and fallback/proof.md differ
> *Second order.* For the bond b = (i,i+e_ν) let d_b = d_{iν}, J_b = Σ_σ(c†_iσc_{i+e_ν,σ} - h.c.), and let J_ν be J_b at i = 0. Then [X,H] = Σ_b d_bJ_b and ½[X,[X,H]] = -½Σ_b d_b²K_b. By the Jacobi identity a[X,[Y,H]] = a[Y,[X,H]] + a[W,H] with W = [X,Y]. W is a sum of local terms with coefficients O(|d|²) = O(q²w̃_i), where w̃_i is the largest weight w_j at a bounded distance from i. (Not O(q²w_i): a bond that crosses the circle ϱ = a_0 or ϱ = R can have d ≠ 0 at a site i with w_i = 0. One of its ends lies in the annulus, so w̃_i covers it. Feng-Yuan Kuang pointed this out in #6492.) In the products d_{iμ}d_{jν} with |i-j| bounded replace both factors by the gradient of φ at i. The error is O(q²|z_i|⁻³), which is summable, plus O(q²ϱ⁻²) on O(ϱ) sites at each circle ϱ = a_0, R. With ∂_μφ∂_νφ = q²z_μz_ν/|z|⁴ and B̂_μ = Σ_vτ_vB_μ,
>     <[W,H]>_b = <[W, δ_gA + b(δ_gRad - a[W,H])]>_b = O(Σ_i q⁴w̃_i²) = O(1),
> because W and the second operator are both sums of local terms with coefficients O(q²w̃_i), and Σ_i w̃_i² = O(Σ_i w_i²) = O(1) (Appendix A.1).
> **The condition.** For T* <= T <= 0.319 and q = λ/8 it reads N(O_c)+N(O_s) < 128T/(πλ²). It is strongest at the lowest temperature, and the program tests it at T* with the λ that it computes.
> Then f(u,v) >= u - v, and f(ab,cd) = b f(a,c) + a f(b,d) for a, b, c, d > 0. Let I = [T*,0.319], and let κ(T) be the largest bound κ(T,μ) of (10) over all cells and μ <= 4. All cells have the temperature range I. For fixed T the bound (10) is affine in μ on a cell, so κ(T) is the largest of finitely many affine functions of T. In particular it is continuous. κ(T) < κ̃(T) := 16T/(πλ) with the λ that the program computes, which is slightly smaller than the one of Section 4, because the program uses a rational number above π. (It prints this λ rounded to six decimals.)
> Earlier submissions this builds on: https://github.com/OpenRSI-Foundation/physics-commons/issues/5393 (T ≥ 0.29649). We use its gauge step, the split into a radial and an angular part, its heat-flow bound of the angular part, and its bound 16/π² on the kinetic energy for T ≥ 0.319. https://github.com/OpenRSI-Foundation/physics
> Materials: LINK
> AI trajectory: LINK/trace (redacted)
> - Correction, 24 December 2026: a bound in Section 1 failed on bonds that cross a cu
[... 588 characters omitted ...]
 theorem, all numbers, the programs and the certificates are unchanged. Sections 2 and 5 now also say that λ is the exact number in the program, not the rounded one that it prints.
Corrected version: LINK (`proof.md`, Sections 1, 2 and 5; notes in `README.md`, `log.md` and `balanced.md`). Please review this version instead of `v5`.
Thu Dec 24 05:48:48 PM UTC 2026
f_s4.npz T [0.25,0.319] vertices (3.25,-0.75) (3.75,-0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.256281 1.247959 1.239399 1.233728 residual 3.2e-03 margin 0.01696 t=407s
f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 residual 4.1e-03 margin 0.02983 t=464s
f_s6.npz T [0.25,0.319] vertices (4.25,0.25) (5,1) unbounded [] both spins alike a = -160/4096 kappa <= 1.210554 1.200569 1.186060 1.185219 residual 2.5e-03 margin 0.06269 t=533s
f_s7.npz T [0.25,0.319] vertices (5,1) (6,2) unbounded [] both spins alike a = -160/4096 kappa <= 1.183348 1.174398 1.210838 1.214391 residual 3.0e-03 margin 0.06240 t=606s
6 x changed -> kappa - 16 T/pi = 1.041497
6 block index out of range -> rejected (Bad: block)
6 one vector z_j set to 0 -> kappa - 16 T/pi = 0.319867
REVIEW.md
src
t_balanced.log
t_balanced.py
t_cover.log
t_cover.py
t_q.py
t_spin.log
t_spin.py
~~~~

### 2026-12-24T17:46:33Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
from pathlib import Path
def once(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
P=Path('pack')
# who has read the corrected lines
f=(P/'fix.py').read_text()
f+='''import os
REV2=open(W+'/pack/review2.txt').read().strip() if os.path.exists(W+'/pack/review2.txt') else 'The corrected lines have not been read by a second agent yet.'
CORR='**Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no number, program or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. '+REV2
BCORR='Correction first: in the version before, a bound in Section 1 failed on bonds that cross a cutoff circle, as https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 pointed out. It is corrected in the linked version; no number, program or certificate of that version changes. '
'''
(P/'fix.py').write_text(f)
# full package
e=(P/'edits.py').read_text()
e=once(e,"The corrected lines have not been read by a second agent yet.\\n","\"+REV2+\"\\n")
e=once(e,"\\n\\nThe first version did not cover sectors","\\n\\n\"+CORR+\"\\n\\nThe first version did not cover sectors")
e=once(e,", one corrected estimate in Section 1 (bonds that cross a cutoff circle, see Review), and a clearer definition of the number λ in Sections 2 and 5 (the exact value in the program, not the rounded one that it prints)."," and the correction above.") if ", one corrected estimate in Section 1 (bonds that cross a cutoff circle, see Review), and a clearer" in e else e
(P/'edits.py').write_text(e)
b=(P/'body.py').read_text()
b=once(b,'r("in the grand canonical state for every chemical potential;"','exec(open(W+"/pack/fix.py").read()); r("Result: For the square-lattice","Result: "+BCORR+"New result: for the square-lattice")\nr("in the grand canonical state for every chemical potential;"')
b=once(b," It also corrected an estimate in Section 1, on bonds that cross a cutoff circle; the correction is made here, and no number changes."," The correction to Section 1 is from there.")
(P/'body.py').write_text(b)
c=(P/'comment.md').read_text()
a=c[c.index("- **Correction.**"):c.index("- **Still not proved.**")]; c=c.replace(a,"")
c="**Correction first.** #6492 noted that a bound in Section 1 of `proof.md` in `v5` fails on bonds that cross a cutoff circle. This is right; thanks to Feng-Yuan Kuang. It needs the largest weight nearby instead of the weight at the site. The step holds as before and no number changes. The corrected text is in LINK.\n\n"+c
c=once(c,"**Update: T ≥ 0.25 now in","**New result: T ≥ 0.25 now in"); c=once(c,"Section 6 of `proof.md` in LINK.","Section 6 of the same `proof.md`.")
(P/'comment.md').write_text(c)
# fallback
g=(P/'build_fb.py').read_text()
i=g.index('"**Correction, 24 December 2026.** One estimate'); j=g.index('\\n\\n## Comparison with the earlier results\\n"',i)
g=g[:i]+'CORR+"'+g[j:]
i=g.index('r("Notes:\\n"'); j=g.index('\n',g.index('unchanged.\\n")',i)); g=g[:i]+'r("Result: For the square-lattice","Result: "+BCORR+"For the square-lattice")'+g[j:]
(P/'build_fb.py').write_text(g)
E
grep -n "apart from the statement" pack/edits.py | cut -c1-100; grep -o "references to the new parts[^\"]*" pack/edits.py
P=python; $P pack/build.py && $P pack/body.py | cut -c1-80 && $P pack/build_fb.py; cat pack/COMMENT_6249.md | head -5; wc -l pack/COMMENT_6249.md pack/COMMENT_6249_fallback.md; sed -n 9,14p release2/README.md; grep -n "Correction" fallback/README.md release2/README.md | cut -c1-200; grep "^Result" pack/BODY_6249_step2.md pack/BODY_6249_fallback.md | cut -c1-520; diff -rq fallback ../../v6/repo/H06-pair-decay-temperature; diff fallback/proof.md release2/proof.md | grep -c "^[<>]"; for f in w̃_i²; do grep -c "$f" fallback/proof.md release2/proof.md; done
~~~~

### 2026-12-24T17:46:33Z tool call: Bash

~~~~
ssh server3 'cd HOME date; tail -n 7 clean1.log | cut -c1-200; tail -n 2 clean23.log | cut -c1-200'
~~~~

### 2026-12-24T17:46:34Z output

~~~~
21:("**it does not give a value for it**.","**it does not give a value for it**.\n\n"+CORR+"\n\nThe 
references to the new parts and the correction above.
private words: [('trace/H6-proof-referee.md', '.cache'), ('trace/H6-proof-referee.md', 'work/H'), ('trace/H6-referee.md', '.cache'), ('trace/H6-referee.md', 'work/H'), ('trace/H6-author.md', '.cache'), ('trace/H6-author.md', 'work/H')]
largest 1.256281 lambda 1.013499
body written; |N_up-N_down| still mentioned: ['Earlier submissions this builds o
fallback built
**Correction first.** #6492 noted that a bound in Section 1 of `proof.md` in `v5` fails on bonds that cross a cutoff circle. This is right; thanks to Feng-Yuan Kuang. It needs the largest weight nearby instead of the weight at the site. The step holds as before and no number changes. The corrected text is in LINK.

**New result: T ≥ 0.25 now in every sector of fixed N_↑ and N_↓, equal or not.** This includes the case |N_↑ − N_↓| ≤ 1 of the update before and closes the gap named in the issue.

- **Statement.** t = 1, U = 8, L×L torus, L even: |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−j|)^(−η) with η > 1/4 for all T ≥ 0.25 and all N_↑, N_↓, C independent of L, T and the particle numbers. By averaging it also holds at fixed N and grand canonical, now with a field along z too.
  11 pack/COMMENT_6249.md
   4 pack/COMMENT_6249_fallback.md
  15 total
The constant does not depend on L, on the chemical potentials or on the particle numbers. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

**Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no number, program or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. The corrected lines have not been read by a second agent yet.

The first version did not cover sectors with both numbers fixed, the second covered |N_↑ - N_↓| <= 1 (`balanced.md`). New in this third version: Section 6 of `proof.md`, `check_field.py`, `test_field.py`, `cert/c` and `cert/d`. Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from the statement of the theorem, references to the new parts and the correction above.

fallback/README.md:20:**Correction, 24 December 202
[... 445 characters omitted ...]
failed on bonds that cross a cutoff circle, as https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 pointed out. It is corrected in the linked version; no number, program or certificate of that version changes. New result: for the square-lattice Hubbard model with t = 1 and U = 8 on periodic L×L lattices, L even, there are constants C and η > 1/4, independent of L, density and position, such that |⟨Δ†_i Δ_j⟩| 
pack/BODY_6249_fallback.md:Result: Correction first: in the version before, a bound in Section 1 failed on bonds that cross a cutoff circle, as https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 pointed out. It is corrected in the linked version; no number, program or certificate of that version changes. For the square-lattice Hubbard model with t = 1 and U = 8 on periodic L×L lattices, L even, there are constants C and η > 1/4, independent of L, density and position, such that |⟨Δ†_i Δ_j⟩| ≤ C(1+|i−
Files fallback/README.md and ../../v6/repo/H06-pair-decay-temperature/README.md differ
Files fallback/balanced.md and ../../v6/repo/H06-pair-decay-temperature/balanced.md differ
Files fallback/log.md and ../../v6/repo/H06-pair-decay-temperature/log.md differ
Files fallback/proof.md and ../../v6/repo/H06-pair-decay-temperature/proof.md differ
89
fallback/proof.md:2
release2/proof.md:2
~~~~

### 2026-12-24T17:46:35Z output

~~~~
Thu Dec 24 05:49:10 PM UTC 2026
  block 8/46 sos 105 operators, 15662 moments t=628s
  block 9/46 sos 70 operators, 15662 moments t=629s
  block 10/46 sos 175 operators, 15662 moments t=632s
  block 11/46 sos 25 operators, 16104 moments t=632s
  block 12/46 sos 9 operators, 16104 moments t=632s
  block 13/46 sos 21 operators, 16104 moments t=632s
  block 14/46 sos 11 operators, 16104 moments t=632s
elapsed_s 108.04 kb 368028
== test_field
~~~~

### 2026-12-24T17:46:39Z agent

~~~~
The fallback is ready in `H6n/fallback/`, with its four-line comment and issue body in `H6n/pack/`. The full package, its comment and its body now state the correction before the new result.

The clean-folder run is in its last part: `test_field.py` and the six one-vertex cells of the second command. The background command wakes me when it ends. Then I compare its output with the package and report.
~~~~

### 2026-12-24T17:47:55Z tool call: Bash

~~~~
[line removed: private text]
norm(){ grep -v "^  block\|^elapsed\|^EXIT\|^\$\|^==\|Started\|cores.py\|systemd\|Consumed\|blocks," "$1" | sed 's/ t=[0-9.]*s$//; s/ t=[0-9.]*s / /' ; }
echo "== check_field"; diff <(norm log/clean1.log) <(norm release2/check_output_field.txt) && echo same; grep "ACCEPTED\|elapsed\|EXIT" log/clean1.log
echo "== check_dressed"; diff <(norm log/clean2_journal.log) <(norm release2/check_output.txt) && echo same; grep "ACCEPTED\|elapsed" log/clean2_journal.log
echo "== tests"; csplit -s -f /tmp/h6n_t log/clean23.log '/== test_field/'; diff <(norm /tmp/h6n_t00) <(norm release2/test_output.txt) && echo same; diff <(norm /tmp/h6n_t01) <(norm release2/test_output_field.txt) && echo same; grep "PASSED\|elapsed\|EXIT" log/clean23.log; rm -f /tmp/h6n_t0*
[line removed: private text]
~~~~

### 2026-12-24T17:47:59Z output

~~~~
== check_field
0a1
> $ python check_field.py cert/c cert/d
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda = 1.013499; decay exponent at least lambda/4 = 0.253375 there
elapsed_s 658.52 kb 946528
EXIT 0
== check_dressed
0a1
> $ python check_dressed.py cert/a cert/b
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
== tests
0a1,14
> ('M', 0, 0) 212.384273
> ('M', 0, 1) 195.473432
> ('M', 1, 0) 195.473432
> ('M', 1, 1) 212.384273
> ('P', 0, 0) 12.000003
> ('P', 0, 1) 8.000004
> ('P', 1, 0) 8.000004
> ('P', 1, 1) 12.000003
> |a| <= 100/4096: N(O_c)+N(O_s) <= 4.4393
> |a| <= 150/4096: N(O_c)+N(O_s) <= 6.0236
> |a| <= 170/4096: N(O_c)+N(O_s) <= 6.7254
> |a| <= 200/4096: N(O_c)+N(O_s) <= 7.8511
> T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239211 residual 8.2e-05 margin 0.03206
> REJECTED: NO COMPLETE COVER
0a1
> $ python test_field.py test_data_field
ALL TESTS PASSED
elapsed_s 108.04 kb 368028
ALL TESTS PASSED
elapsed_s 80.43 kb 280536
EXIT 0
Files release2/README.md and clean/README.md differ
Files release2/balanced.md and clean/balanced.md differ
Files release2/log.md and clean/log.md differ
Files release2/proof.md and clean/proof.md differ
Files release2/search/README.md and clean/search/README.md differ
files on server3 = package: 53
REVIEW.md
src
t_balanced.log
t_balanced.py
t_cover.log
t_cover.py
t_q.py
t_spin.log
t_spin.py
~~~~

### 2026-12-24T17:48:09Z tool call: Bash

~~~~
cd HOME grep '^\$' ../release2/test_output.txt; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; P=python; (time timeout 100 nice -n 10 $P angular.py) 2>&1 | grep -v "user\|sys" > /tmp/h6n_ang; (time timeout 118 nice -n 10 $P check_dressed.py cert/b) 2>&1 | grep -v "^  block\|user\|sys" > /tmp/h6n_cb; tail -3 /tmp/h6n_ang; tail -5 /tmp/h6n_cb; diff <(grep "^(\|^|a" /tmp/h6n_ang) <(grep "^('\|^|a" ../release2/test_output.txt) && echo angular-same; rm -rf __pycache__ /tmp/h6n_ang /tmp/h6n_cb /tmp/h6n_sha /tmp/h6n_r /tmp/h6n_wait*.sh; ls ../release2 ../fallback | head -40; find ../release2 ../fallback -name __pycache__
cat >> ../log.md <<'E'
- Clean-folder run finished (server3, 24 Dec): the four README commands give the outputs in the package, line by line except times; also angular.py and check_dressed.py cert/b alone. 53 program, certificate and data files identical to release2 (sha256sum -c).
- `fallback/` (pack/build_fb.py): v5 + corrections of Sections 1, 2, 5 only; pack/COMMENT_6249_fallback.md, pack/BODY_6249_fallback.md. Both packages take the corrected lines from pack/fix.py. pack/review2.txt (one sentence on who read the corrected lines) replaces "have not been read by a second agent yet"; then run build.py, body.py, build_fb.py again.
E
ls ../review | grep step2
~~~~

### 2026-12-24T17:49:03Z output

~~~~
|a| <= 200/4096: N(O_c)+N(O_s) <= 7.8511

real	0m2.296s
46 blocks, 15476 moments, 9184 independent, t=49s
T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239211 residual 8.2e-05 margin 0.03206 t=51s
REJECTED: NO COMPLETE COVER

real	0m51.057s
angular-same
../fallback:
README.md
angular.py
balanced.md
cert
check_dressed.py
check_output.txt
log.md
proof.md
requirements.txt
search
test_data
test_dressed.py
test_output.txt
trace

../release2:
README.md
angular.py
balanced.md
cert
check_dressed.py
check_field.py
check_output.txt
check_output_field.txt
log.md
proof.md
requirements.txt
search
test_data
test_data_field
test_dressed.py
test_field.py
test_output.txt
test_output_field.txt
trace
~~~~

### 2026-12-24T17:49:16Z tool call: SubagentHandback

~~~~
The clean-folder run has ended and everything passes. The full H6 package and the fallback are both ready, but the two referee reports are still open. I posted and committed nothing.

**1. Clean-folder run (server3)**
- `check_field.py cert/c cert/d`: ACCEPTED for all 13 cells and the complete plane. lambda = 1.013499, exponent at least 0.253375 for 0.25 <= T <= 0.319 and 0.2505 above. It takes 11 min and 0.90 GB.
- `check_dressed.py cert/a cert/b`: ACCEPTED, lambda = 1.018369, as before.
- `test_dressed.py` and `test_field.py`: ALL TESTS PASSED.
- The outputs equal those in the package except for times and header lines. All 53 program, certificate and data files are identical to the package.
- Results are pulled, and nothing of mine is running on server3.

**2. Full package:** `HOME`
- **Statement:** exponent above 1/4 for T >= 0.25 in every sector (N_up, N_down), at fixed N, and grand canonical, now also with a field along z.
- **Status:** a proof on paper plus exact certificates, not Lean. C exists by compactness and has no value.
- **Texts:** `pack/COMMENT_6249.md` (11 lines) and `pack/BODY_6249_step2.md`. Both state the correction before the new result.

**3. Fallback:** `HOME`
- It is v5 with corrected Sections 1, 2 and 5 of `proof.md`, and notes in `README.md`, `log.md` and `balanced.md`. Programs and certificates are unchanged.
- It also corrects the sentence that #5449 is the best known result for |N_up - N_down| >= 2, because #6492 made it outdated.
- **Texts:** `pack/COMMENT_6249_fallback.md` (4 lines) and `pack/BODY_6249_fallback.md`.

**4. Before you post**
- Replace `LINK` in the comment and body you use. The review starts from the issue body, so the body must change too.
- **Fable referee done:** write one sentence on who read the corrected lines into `pack/review2.txt`. Until then both READMEs say that no second agent has read them.
- **Numerical referee done:** write `pack/agent3.txt` (line 1 = README table row, line 2 = one sentence). Until then the texts say that only our own program has checked the 13 cells.
- Then run `pack/build.py`, `pack/body.py` and `pack/build_fb.py`, in this order, with the environment b Python. They rewrite `release2/`, `fallback/` and the texts, so make no edits by hand there. If the referee changes a corrected line, edit `pack/fix.py`; both packages take it from there.
- The H06 row in the top-level README of the repository also needs the new statement.

**5. #6492:** it has T >= 0.24983 at fixed N, grand canonical and for |N_up - N_down| <= eps L², with eps not explicit. That threshold is lower than ours; our gain is every polarization. I read its statement and rotation proof and did not check the rest.

**6. Part B: a temperature below 0.25** (cluster numerics, not proofs; details in `H6n/partB.md`)
- **Where the loss is:** not in the constant 16T/pi and not in the angular part. At T = 0.25 the certified kappa is 1.250. The exact cost with the present operator is about 1.13, and with all local two-body operators about 0.97. So about 0.12 comes from the relaxation and 0.16 from the choice of B.
- **T = 0.20 is out of reach with 2x3 operators,** even with an exact relaxation. They give 1.06 to 1.07, and 1.0186 is needed; the limit is about T = 0.21. 3x3 cannot be judged on this cluster and does not fit on one card.
[passage withheld for now: it is about other work that is not published yet]
- **Recommendation:** first a small test with two operators near mu = 1. Four or five operators might reach about T = 0.232 to 0.241.
[passage withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T17:49:16Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T18:05:11Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
The numerical referee confirms all 13 cells (own programs, 40 corners), the cover and the bounds: publishable after one fix. Full report: work/H6n/review_F2/REVIEW.md. Please do now:
Must fix: lambda and lambda/4 are printed rounded up (exact 1.0134989059 and 0.25337473). Round down in check_field.py (1.013498 and 0.253374), then the saved output, README, comment, body and proof.md line 357. check_dressed.py prints 1.018369, exact is below 1.0183689: same treatment.
Should fix, all of them: (a) print repr(name) for file names, no text from a file unescaped (the same weakness is in all our public checkers; NaN guard too); (b) NaN or infinity in strip, or a missing ops.json, must end with REJECTED and exit 1, not with a traceback; (c) proof.md line 71: lambda is fixed in Section 4 or Section 6; (d) the README of trace/ says "to the present one", but the records end before Section 6: write what they cover; I extend the trace when the package is final.
Write pack/agent3.txt with the two lines from the end of the report, copied. If a program changes, rerun it once on server3 (H6n, one core) and replace the saved output; the certificates stay.
The Fable referee's report on Sections 1, 2, 5 and 6 is still open; build the packages after it.

Address this before completing your current task.
~~~~

### 2026-12-24T18:05:13Z tool call: Bash

~~~~
cd HOME ls -la review review_F2; cat review_F2/REVIEW.md
~~~~

### 2026-12-24T18:05:15Z tool call: Bash

~~~~
cd HOME grep -n "print(\|class Bad\|def need\|np.load\|json.load\|open(" chk/check_field.py | cut -c1-420; echo; sed -n 280,300p chk/check_field.py | cut -c1-900; sed -n 366,400p chk/check_field.py; echo ======DRESSED; grep -n "print(\|class Bad\|def need\|np.load\|json.load\|open(" release/check_dressed.py | cut -c1-420; tail -4 release/check_dressed.py; echo; cat release/trace/README.md; cat chk/mk.py | head -30 | cut -c1-300
~~~~

### 2026-12-24T18:05:15Z output

~~~~
review:
total 60
drwxrwxr-x  4 USER USER  4096 Dec 24 12:55 .
drwxrwxr-x 23 USER USER  4096 Dec 24 12:35 ..
-rw-rw-r--  1 USER USER 10849 Dec 24 03:21 REVIEW.md
drwxrwxr-x  2 USER USER  4096 Dec 24 03:11 src
drwxrwxr-x  2 USER USER  4096 Dec 24 13:02 step2
-rw-rw-r--  1 USER USER  1529 Dec 24 03:18 t_balanced.log
-rw-rw-r--  1 USER USER  3787 Dec 24 03:18 t_balanced.py
-rw-rw-r--  1 USER USER  1169 Dec 24 03:18 t_cover.log
-rw-rw-r--  1 USER USER  3670 Dec 24 03:17 t_cover.py
-rw-rw-r--  1 USER USER   559 Dec 24 03:20 t_q.py
-rw-rw-r--  1 USER USER   637 Dec 24 03:17 t_spin.log
-rw-rw-r--  1 USER USER  5599 Dec 24 03:17 t_spin.py

review_F2:
total 172972
drwxrwxr-x  7 USER USER      4096 Dec 24  2026 .
drwxrwxr-x 23 USER USER      4096 Dec 24 12:35 ..
-rw-rw-r--  1 USER USER      3937 Dec 24 13:04 REVIEW.md
drwxrwxr-x  2 USER USER      4096 Dec 24 12:53 __pycache__
-rw-rw-r--  1 USER USER      1074 Dec 24 12:53 aff.py
-rw-rw-r--  1 USER USER     10970 Dec 24 12:47 alg.cpp
-rw-rw-r--  1 USER USER      1834 Dec 24 12:47 alg.py
drwxrwxr-x  2 USER USER      4096 Dec 24 13:03 alt
-rw-rw-r--  1 USER USER 147331898 Dec 24 12:49 c.pkl
drwxrwxr-x  6 USER USER      4096 Dec 24 12:47 cert
-rw-rw-r--  1 USER USER      1145 Dec 24  2026 cli.log
-rwxrwxr-x  1 USER USER       887 Dec 24 12:52 cli.sh
-rw-rw-r--  1 USER USER      3878 Dec 24 12:49 cover2.py
-rw-rw-r--  1 USER USER  29507692 Dec 24 12:47 d.pkl
-rw-rw-r--  1 USER USER      1739 Dec 24 13:04 done_c.pkl
-rw-rw-r--  1 USER USER      5150 Dec 24 12:47 fa.py
-rw-rw-r--  1 USER USER       398 Dec 24 12:49 fa_c.log
-rw-rw-r--  1 USER USER      1507 Dec 24 12:47 fock.py
-rw-rw-r--  1 USER USER      1975 Dec 24 12:53 lem.py
-rwxrwxr-x  1 USER USER     69368 Dec 24 12:47 libalg.so
drwxrwxr-x  3 USER USER      4096 Dec 24 12:49 nbcache
drwxrwxr-x  2 USER USER      4096 Dec 24 12:51 prog
-rw-rw-r--  1 USER USER      3987 Dec 24 13:04 prog_c.log
-rw-rw-r--  1 USER USER       256 Dec 24 12:50 prog_c.py
-rw-rw-r--  1 USER USER        11 Dec 24 13:01 runc.done
-rwxrwxr-x  1 USER USER       674 Dec 24 12:49 runc.sh
-rw-rw-r--  1 USER USER      5244 Dec 24 12:47 states.py
-rw-rw-r--  1 USER USER      1625 Dec 24 12:52 sym.py
-rw-rw-r--  1 USER USER      1108 Dec 24 12:54 table.py
-rw-rw-r--  1 USER USER      4054 Dec 24 13:02 table.txt
-rw-rw-r--  1 USER USER      2372 Dec 24 13:04 tamper.err
-rw-rw-r--  1 USER USER      6213 Dec 24  2026 tamper.log
-rw-rw-r--  1 USER USER      7427 Dec 24 12:52 tamper.py
-rw-rw-r--  1 USER USER       727 Dec 24 12:49 test_P.log
-rw-rw-r--  1 USER USER      3545 Dec 24 12:48 test_P.py
-rw-rw-r--  1 USER USER      4836 Dec 24 12:50 ver.py
-rw-rw-r--  1 USE
[... 3215 characters omitted ...]
0.75) fails, and "at least 0.253375" is above the exact lambda/4 by 2.7e-7: the print rounds to nearest, so upwards here. `check_dressed.py` also prints 1.018369, while the exact value is below 1.0183689. The proof uses the exact number, so the theorem is not affected.
6. **Altered input** (`tamper.log`, `cli.log`): each of the 13 cells removed, 4 copies in place of another cell, 2 wrong labels, 3 shifted vertices, exchanged temperatures, spins or directions, NaN, inf, float, complex, unsigned, text and pickled arrays, 10 changes of ops.json: all refused. One altered file was accepted (x of one expression of q3 changed by 1): it is another valid certificate; the program prints its weaker bounds (1.2603, 1.2705) and a smaller lambda, and my program confirms them (1.2212, 1.2216). A file name with a line break can put a line "ACCEPTED: .." into the output; the run still ends with REJECTED and exit code 1. NaN or inf in `strip`, text arrays and a missing ops.json end in a traceback (exit 1) without the word REJECTED.
7. Section 1, corrected lines on W = [X,Y]: read, correct (a bond with d != 0 has one end in the annulus; sum of the squares of the largest weights nearby is O(1)).

Not checked: Section 5 and the limit argument of Section 6 beyond reading, Lemma A, a true thermal state in a large lattice, search/field.
~~~~

### 2026-12-24T18:05:15Z output

~~~~
20:class Bad(Exception): pass
21:def need(c,msg):
166:  z=json.load(open(os.path.join(DIR,'ops.json'))); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in range(8)]
177:    out.append(e); print(f"  block {len(out)}/{len(z['blocks'])} {e['kind']} {e['n']} operators, {len(mons)} moments t={time.time()-t0:.0f}s",file=sys.stderr,flush=True)
287:  z=np.load(fn,allow_pickle=False); T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
303:  ids.clear(); mons.clear(); memo.clear(); canon(((),())); BL,ST,Q=load_ops(DIR); full=spin_reduction(); print(f'{len(BL)} blocks, {len(mons)} moments, {sum(len(v)==1 and v.get(k)==1 for k,v in enumerate(full))} independent, t={time.time()-t0:.0f}s',flush=True); done=[]
305:    t,a,V,D,k,tot,sym=cell(fn,BL,ST,Q,full); done.append((t,a,V,D,k,sym)); print(os.path.basename(fn),'T [%g,%g]'%t,'vertices',' '.join('(%g,%g)'%v for v in V),'unbounded',[DIRS[d] for d in D],'both spins alike' if sym else '','a = %d/4096'%a,'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*float(T)/math.pi-v for T,v in k),'t=%.0fs'%(time.time()-t0),flush=True)
355:    if not all(0<v<16*T/PI_HI for T,v in k): print('not closed: vertices',' '.join('(%g,%g)'%v for v in V)); continue
358:  for P in rest[:20]: print('not covered:',' '.join('(%g,%g)'%(float(x),float(y)) for x,y in P))
362:  print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')
363:  print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there')
364:  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
367:  except Bad as e: print('REJECTED:',e); sys.exit(1)

    if res[k]:
      for i,b in full[k].items(): fin[i]=fin.get(i,0)+b*res[k]
  r1=F(fin.pop(ids[(),()],0))/one; tot=sum(abs(v) for v in fin.values())/one; return -r1+F(5,3)*tot,float(tot)
def square(z,name,e,s): R=vectors(z,name,e); need(R.shape[1]==1,'shape'); return contract(part(e,'G',s),gram(R[:,0])*QC,len(mons))
DIRS=((-1,0),(1,0),(0,-1),(0,1))
def cell(fn,BL,ST,Q,full):
  """returns the strip, a, the vertices, the directions, [(T_c, kappa_c)], the largest rest"""
  z=np.load(fn,allow_pickle=False); T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
  V=ints(z,'vertices',2); need(V.shape[1]==2 and 1<=len(V)<
[... 5809 characters omitted ...]
pz: strip [T1,T2]; vertices v_1..v_n in the plane (mu_u,mu_d); directions in which the cell is unbounded; energy-entropy vectors E{q} with a
spin label (0 up, 1 down), the same at all vertices; for each c = 2v+t (vertex v, temperature T_{t+1}) squares R{c}_{q} and multipliers lam{c}.
At each c the program verifies in integers   -Q = sum of squares + sum of energy-entropy expressions + sum_A lam_A [H,A] + r_1 + sum_m r_m m   modulo
translations, D4, complex conjugation and operators of total spin >= 2 (see spin_reduction), and kappa_c = -r_1 + (5/3) sum |r_m|.
An operator of the 'eeb' blocks changes N_u by -ch and leaves N_d; its spin-flipped image changes N_d.  The expression for spin s contains +ch mu_s P+P, so it is
affine in (T,mu_u,mu_d), and a cell may be unbounded towards mu_s = -infinity (+infinity) if all its expressions for spin s have ch = +1 (-1).
Cover: the plane is reduced to mu_u >= mu_d, mu_u + mu_d <= 8 by spin flip and by the particle-hole map."""'''+s[j:]
rep('def poly(p):','''def flips(p): 
  o={}
  for (P,Q),c in p.items(): A,s=srt([a^1 for a in P]); B,t=srt([a^1 for a in Q]); o[A,B]=s*t*c
  return o
def lower(p):
  """[S-,p], S- = sum c+_d c_u:  c+_u -> c+_d,  c_d -> -c_u"""
  o={}
  for (P,Q),c in p.items():
    for i,a in enumerate(P):
      if not a&1:
        A,s=srt(P[:i]+(a^1,)+P[i+1:])
~~~~

### 2026-12-24T18:05:42Z tool call: Bash

~~~~
cd HOME tail -c 700 review_F2/REVIEW.md; echo; grep -rln "agent 3\|agent3\|README row\|table row" review_F2/*.md review_F2/*.txt review_F2/*.log review 2>/dev/null; ls review/step2; sed -n 15,48p chk/check_field.py | cut -c1-300; sed -n 160,184p chk/check_field.py | cut -c1-1500
~~~~

### 2026-12-24T18:05:44Z tool call: Bash

~~~~
cd HOME sed -n 184,200p chk/check_field.py | cut -c1-500; grep -n "def ints\|def vectors\|def start\|def finish\|def folder\|def verdict" -A7 chk/check_field.py | cut -c1-700; echo =====D; grep -n "def ints\|def vectors\|def start\|def finish\|def folder\|def verdict\|def load_ops" -A9 release/check_dressed.py | cut -c1-900; cat release/angular.py | tail -12 | cut -c1-300; wc -l chk/mk.py; grep -n "^rep(\|release" chk/mk.py | cut -c1-140 | tail -30
~~~~

### 2026-12-24T18:05:45Z tool call: Bash

~~~~
cd HOME cat chk/test_field.py | cut -c1-330; echo =======; cat release/test_dressed.py | cut -c1-330; cat release/check_output.txt | head -3; grep '^\$' release/test_output.txt release/check_output.txt; head -3 release/test_output.txt
~~~~

### 2026-12-24T18:05:45Z output

~~~~
t is another valid certificate; the program prints its weaker bounds (1.2603, 1.2705) and a smaller lambda, and my program confirms them (1.2212, 1.2216). A file name with a line break can put a line "ACCEPTED: .." into the output; the run still ends with REJECTED and exit code 1. NaN or inf in `strip`, text arrays and a missing ops.json end in a traceback (exit 1) without the word REJECTED.
7. Section 1, corrected lines on W = [X,Y]: read, correct (a bond with d != 0 has one end in the annulus; sum of the squares of the largest weights nearby is O(1)).

Not checked: Section 5 and the limit argument of Section 6 beyond reading, Lemma A, a true thermal state in a large lattice, search/field.

insp.py
t_a.py
t_q.py
t_spin.py
import sys,os,json,time,math,glob,numpy as np
from fractions import Fraction as F
if not __debug__: sys.exit('do not run with -O')
LIM=9                                                           # largest coordinate in ops.json; keys hold coordinates up to 63, see orb and the test in canon
t0=time.time(); SH=34; QB=24; QC=1<<QB; AQ=4096
class Bad(Exception): pass
def need(c,msg):
  if not c: raise Bad(msg)
# ---------------------------------------------------------------- algebra.  orbital = ((x+64)<<8 | (y+64)<<1 | spin); monomial = (P,Q): c+_P0 c+_P1 .. c_Q0 c_Q1 ..
D4=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
orb=lambda s,x,y:((x+64)<<8)|((y+64)<<1)|s
def rot(o,g): a,b,c,d=D4[g]; x=(o>>8)-64; y=((o>>1)&127)-64; return ((a*x+b*y+64)<<8)|((c*x+d*y+64)<<1)|(o&1)
def srt(l):
  """sorted tuple and sign of the permutation; sign 0 for a repeated entry"""
  l=list(l); s=1
  for i in range(1,len(l)):
    j=i
    while j and l[j]<l[j-1]: l[j],l[j-1]=l[j-1],l[j]; s=-s; j-=1
    if j and l[j]==l[j-1]: return None,0
  return tuple(l),s
def mul(P1,Q1,P2,Q2,c,out):
  """out += c (c+_P1 c_Q1)(c+_P2 c_Q2), by moving the annihilators Q1 one at a time through c+_P2: c_q c+_p = delta - c+_p c_q"""
  st=[(P2,(),c)]                                              # c_Q1 c+_P2 = sum c+_P c_Q
  for q in reversed(Q1):
    nw=[]
    for P,Q,v in st:
      if q in P: i=P.index(q); nw.append((P[:i]+P[i+1:],Q,-v if i&1 else v))
      nw.append((P,(q,)+Q,-v if len(P)&1 else v))
    st=nw
  for P,Q,v in st:
    A,s=srt(P1+P)
    if s:
      B,t=srt(Q+Q2)
      if t: k=(A,B); out[k]=out.get(k,0)+v*s*t
def dressed(U=8):
  """polynomials K_1, [B^,J], [B^,[H,B]]"""
  B=poly([[g,[[0,s,*i],[0,1-s,*z],[1,1-s,*z],[1,s,*j]]] for s in(0,1) for i,j in(((0,0),(1,0)),((1,0),(0,0))) for g,z in((1,(1,0)),(-1,(0,0)))])
  need(adj(B)==B,'B is not Hermitian'); J=poly([[g,[[0,s,*i],[1,s,*j]]] for s in(
[... 1454 characters omitted ...]
o: the spin-flipped block is different
    if abs(q[0]-q[1])==2:                                       # triplets: 4 P+P + (S-P)+(S-P), for every matrix a sum of squares
      l=[lower(p) if q[0]>q[1] else flips(lower(flips(p))) for p in ops]; need(all(l),'lowered operator'); G2=pairs([adj(p) for p in l],[[act(a,p) for a in g] for p in l],chi); G1=e['G']; e['G']=[np.concatenate([G1[t],G2[t]]) for t in range(3)]+[np.concatenate([4*G1[3],G2[3]])]
    if b['kind']=='eeb': need(q in((-1,0),(1,0)),'charge of an energy-entropy block'); e['ch']=-q[0]; C=[comH(p,U) for p in ops]; e['C']=pairs(L,[[act(a,p) for a in g] for p in C],chi); e['R']=pairs(L,Rg,chi,True)
    out.append(e); print(f"  block {len(out)}/{len(z['blocks'])} {e['kind']} {e['n']} operators, {len(mons)} moments t={time.time()-t0:.0f}s",file=sys.stderr,flush=True)
  st=[]
  for m in z['stationary']: p=poly([[1,m]]); need(all(len(P)==len(Q) and sum(a&1 for a in P)==sum(a&1 for a in Q) for P,Q in p),'neutral operators only'); st.append(collect(comH(p,U)))
  D_=dressed(U); need(not any(lower(p) or lower(flips(p)) for p in D_),'Q is not a singlet'); D_=[collect(p) for p in D_]          # [S-,p] = 0 and, by spin flip, [S+,p] = 0
  for e in out:
    if e['two']: e['F']={k:flip_entries(e[k]) for k in('G','C','R') if k in e}
  return out,st,D_
def flip_entries(e):
~~~~

### 2026-12-24T18:05:45Z output

~~~~
def flip_entries(e):
  """entries of the block with all spins exchanged"""
  I,J,K,V=e; ks=np.unique(K); to=np.zeros(ks.max()+1 if len(ks) else 1,np.int64); sg=to.copy()
  for k in ks.tolist(): (A,B),c=next(iter(flips({mons[k]:1}).items())); i,s=canon((A,B)); need(s!=0,'flip'); to[k]=i; sg[k]=s*c
  return [I,J,to[K],V*sg[K]]
# ---------------------------------------------------------------- spin >= 2: ad_{S+}^2 A for S_z(A) = -2 has no part of spin 0 or 1; S+ = sum c+_u c_d
def spin_reduction():
  piv={}; seen=set(); k=0
  def red(r):
    r={a:F(b) for a,b in r.items() if b}; o={}
    while r:
      a=max(r); f=r.pop(a)
      if a in piv:
        for c,d in piv[a].items():
          t=r.get(c,0)+f*d
          if t: r[c]=t
          else: r.pop(c,None)
266:def ints(z,name,ndim): v=z[name]; need(v.dtype==np.int64 and v.ndim==ndim and (v.size==0 or max(int(v.max()),-int(v.min()))<2**42),name); return v
267:def start(z,Q):
268-  """the operator -Q; Q = 2(K_1 + D_11) after the D4 average"""
269-  a=int(ints(z,'a',0)); need(abs(a)<=AMAX,'a'); res=np.zeros(len(mons),object)                        # amplitude a/4096
270-  for d,f in zip(Q,(F(1),F(-2*a,AQ),F(a*a,AQ*AQ))):
271-    for k,v in d.items(): w=2*f*v*(1<<(2*SH+QB)); need(w.denominator==1,'scale'); res[k]-=int(w)
272-  return a,res
273:def vectors(z,name,e): R=ints(z,name,3); need(R.shape[0]<=400 and R.shape[2]==e['n'],name); return R
274:def finish(res,lam,ST,full):
275-  """subtract the commutators, reduce by spin rotations and return kappa = -r_1 + sum |r_m| and the second term"""
276-  one=1<<(2*SH+QB); need(lam.shape==(len(ST),),'lam'); fin={}
277-  for l,s in zip(lam.tolist(),ST):
278-    for k,v in s.items(): res[k]-=l*v<<(SH+QB)
279-  for k in range(len(mons)):
280-    if res[k]:
281-      for i,b in full[k].items(): fin[i]=fin.get(i,0)+b*res[k]
--
302:def folder(DIR):
303-  ids.clear(); mons.clear(); memo.clear(); canon(((),())); BL,ST,Q=load_ops(DIR); full=spin_reduction(); print(f'{len(BL)} blocks, {len(mons)} moments, {sum(len(v)==1 and v.get(k)==1 for k,v in enumerate(full))} independent, t={time.time()-t0:.0f}s',flush=True); done=[]
304-  for fn in sorted(glob.glob(os.path.join(DIR,'f_*.npz'))):
305-    t,a,V,D,k,tot,sym=cell(fn,BL,ST,Q,full); done.append((t,a,V,D,k,sym)); print(os.path.basename(fn),'T [%g,%g]'%t,'vertices',' '.join('(%g,%g)'%v for v in V),'unbounded',[DIRS[d] for d in D],'both spins alike' if sym else '','a = %d/4096'%a,'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*float(T)/math.pi-v for T,v in k),'t=%.0fs'%(time.time()-t0),flush=True)
306-  return done
307-AMAX=200                                   
[... 5613 characters omitted ...]
e__=='__main__':
  r=pieces()
  for k,v in sorted(r.items()): print(k,float(v))
  for a4 in (100,150,170,200): print('|a| <= %d/4096: N(O_c)+N(O_s) <= %.4f'%(a4,float(bound(a4,r))))
165 chk/mk.py
1:# builds check_field.py from the released checker by named replacements, so that every difference is visible here
2:s=open('../../H6/release/check_dressed.py').read()
20:rep('def poly(p):','''def flips(p): 
38:rep('      for f in(0,1):\n        A2,s=srt([(o-d)^f for o in A1]); B2,t=srt([(o-d)^f for o in B1]);','      for f in(0,):\n        A2,s=
48:rep("need(all(len(P)==len(Q) for P,Q in p),'neutral operators only')","need(all(len(P)==len(Q) and sum(a&1 for a in P)==sum(a&1 for a in 
49:rep("  return out,st,[collect(p) for p in dressed(U)]","""  D_=[collect(p) for p in dressed(U)]
78:rep("def eeb(e,R,x,T,mu,n):","def part(e,k,s): return e[k] if s==0 else e['F'][k]\ndef eeb(e,s,R,x,T,mu,n):")
79:rep("  return contract(e['C'],YC,n)+contract(e['G'],YG,n)+contract(e['R'],YR,n)","  return contract(part(e,'C',s),YC,n)+contract(part(e,'
80:rep("return -r1+tot,float(tot)","return -r1+F(5,3)*tot,float(tot)")
163:rep("for all mu and {float(T1):g}","for all mu_up, mu_down and {float(T1):g}")
164:rep("  D_=[collect(p) for p in dressed(U)]\n","  D_=dressed(U); need(not any(lower(p) or lower(flips(p)) for p in D_),'Q is not a single
~~~~

### 2026-12-24T18:05:45Z output

~~~~
#!/usr/bin/env python3
"""Tests of the parts of check_field.py that differ from check_dressed.py.   usage: test_field.py CERTDIR   (ops.json and one f_*.npz with one vertex, mu_up != mu_down)
1 the reduction of spin >= 2 against the average P with weight 1+3cos, in a polarised free-fermion state;  2 energy-entropy expressions and squares are >= 0 in
polarised thermal states, for both spins, and a wrong chemical potential is noticed;  3 altered files are rejected or give another bound;  4 altered operators are
rejected;  5 made-up lists of cells: only complete covers with one strip, one amplitude and all bounds below 16T/pi are accepted."""
import sys,os,io,contextlib,random,json,glob,numpy as np
D=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.argv=['x']; import check_field as ck
F=ck.F; random.seed(3); rng=np.random.default_rng(3); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons; NM=len(mons)
def green(T,mu,N=64): k=2*np.pi*np.arange(N)/N; e=-2*np.cos(k)[:,None]-2*np.cos(k)[None,:]; return np.fft.fft2(1/(np.exp((e-mu)/T)+1)).real/N**2
def mean(m,gu,gd,c=1.):
  """<c+_P c_Q> in the state with <c+_u c_u>=gu, <c+_d c_d>=gd turned about the y axis by the angle with cosine c"""
  P,Q_=m; k=len(P)
  if k!=len(Q_): return 0.
  if not k: return 1.
  C=np.sqrt((1+c)/2); S=np.sqrt(max(0,(1-c)/2)); u=np.array([[C,-S],[S,C]]); G=np.empty((k,k))
  for i,p in enumerate(P):
    for j,q in enumerate(Q_): d=((p>>8)-(q>>8),((p>>1)&127)-((q>>1)&127)); a,b=p&1,q&1; G[i,j]=u[a,0]*u[b,0]*gu[d]+u[a,1]*u[b,1]*gd[d]
  return np.linalg.det(G)*(-1)**(k*(k-1)//2)
x,w=np.polynomial.legendre.leggauss(8)
def means(T,mu,md):
  gu,gd=green(T,mu),green(T,md); E=np.array([mean(m,gu,gd) for m in mons]); return E,gu,gd
# 1
E,gu,gd=means(.5,.7,-1.5); ks=random.sample(range(len(mons)),2500); PE={k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in ks}; need={i for k in ks for i in full[k]}-set(PE); PE.update({k:sum(wi/2*(1+3*xi)*mean(mons[k],gu,gd,xi) for xi,wi in zip(x,w)) for k in need})
e1=max(abs(PE[k]-sum(float(b)*PE[i] for i,b in full[k].items())) for k in ks); e0=max(abs(E[k]-sum(float(b)*E[i] for i,b in full[k].items())) for k in ks); nz=sum(1 for k in ks if full[k]!={k:1}); print('1 spin reduction: %d of %d monomials reduced, error in P(state) %.1e, in the state itself %.1e'%(nz,len(ks),e1,e0)); assert e1
# 2, U = 8 does not enter the means: for free fermions use the commutator without U.  Rebuild with comH at U = 0 for the energy-entropy blocks
ops=[b for b in json.load(open(D+'/ops.json'))['blocks'] if b['kind']=='eeb']; eb=[e for e in BL if e['kind']=='eeb']; n0=le
[... 18220 characters omitted ...]
1,1),(1.5,4)]),False),('ends at 3.9',made([(-99,-1),(-1,1),(1,3.9)]),False),('starts at -98',made([(-98,-1),(-1,1),(1,4)]),False),
  ('two strips',made(ok)+made(ok,strip=(F(1,5),T1)),False),('strip ends at 0.3',made(ok,strip=(T1,F(3,10))),False),('one cell with another amplitude',made([*ok[:2],(1,4,dict(a=-144))]),False),('bound 0 in one cell',made([*ok[:2],(1,4,dict(fr=0))]),False),('negative bound',made([*ok[:2],(1,4,dict(fr=-1))]),False),
  ('bound at the threshold',made([*ok[:2],(1,4,dict(fr=1))]),False),('one open cell',made([*ok[:2],(1,4,dict(fr=1.01))]),False),('open cell covered by others',made([*ok,(0,2,dict(fr=1.01))]),True),('small bounds, T = 0.25, a = 200',made(ok,fr=.4,a=200),True),('small bounds, T = 0.2, a = 200',made(ok,fr=.4,a=200,strip=(F(1,5),T2)
  print('7',name,end=' -> ',flush=True)
  try: r=ck.verdict(cells,nr); got=True; assert 1<r<=F(11,10)
  except ck.Bad as e: print('rejected:',e); got=False
  assert got==want,name
print('ALL TESTS PASSED')
$ python check_dressed.py cert/a cert/b
50 blocks, 54892 moments, 31411 independent, t=158s
T [0.25,0.319] mu [-1,0.25] a = -160/4096 kappa <= 1.200893 1.247835 1.230663 1.250272 residual 1.7e-04 margin 0.02540 t=186s
release/check_output.txt:$ python check_dressed.py cert/a cert/b
('M', 0, 0) 212.384273
('M', 0, 1) 195.473432
('M', 1, 0) 195.473432
~~~~

### 2026-12-24T18:06:22Z tool call: Bash

~~~~
cd HOME date; cp -r chk src_backup/chk_before_rounding; cmp chk/check_dressed.py release/check_dressed.py && echo base-same; sed -n 14,30p chk/check_dressed.py | cut -c1-250; grep -n "^def cell" -A8 chk/check_dressed.py | cut -c1-500; sed -n 100,165p chk/mk.py | cut -c1-420; tail -4 chk/mk.py | cut -c1-300; ls chk; cat chk/test_mk* 2>/dev/null | head -3; grep -n "1\.018369\|1\.2502\|0\.254592\|1\.2503\|0\.2545" release2/*.md release2/search/*.md | cut -c1-200
~~~~

### 2026-12-24T18:06:23Z tool call: Bash

~~~~
cd HOME wc -c release2/trace/*; for f in H6-author H6-referee H6-proof-referee; do echo "== $f"; grep -n "2026-12-2[0-9]" release2/trace/$f.md | tail -2 | cut -c1-200; tail -c 900 release2/trace/$f.md; echo; grep -c "balanced" release2/trace/$f.md; done; sed -n 175,190p release2/proof.md | cut -c1-600
~~~~

### 2026-12-24T18:06:23Z output

~~~~
Thu Dec 24 13:06:23 EST 2026
base-same
  = <B+[H,B]> + (ch mu - T(x-eta+w_0)) <B+B> + T w_0 e^x <BB+> + sum_j ( T w_j/s_j <(B-B_j)+(B-B_j)> - T w_j <B_j+B_j> + T w_j e^x <B_jB_j+> ).
The program replaces each coefficient by a rational number that is not smaller; every coefficient multiplies a square.  The vectors and x of the
energy-entropy expressions are the same at all corners, and the expressions are affine in (T,mu).  So at (T,mu) = sum_c p_c (T_c,mu_c) the sum of
the identities with weights p_c gives <Q> <= sum_c p_c kappa_c.  A cell without lower end has the two corners at m2 and only operators that lower N.
A corner counts if 0 < kappa_c < 16 T_c/pi.
Lemma 1 needs ln(1/r) + eta >= w_0(1-r) + sum_j w_j (1-r)/(1-s_j+s_j r) for all r > 0; the program proves this for its constants."""
import sys,os,json,time,math,glob,numpy as np
from fractions import Fraction as F
if not __debug__: sys.exit('do not run with -O')
LIM=9                                                           # largest coordinate in ops.json; keys hold coordinates up to 63, see orb and the test in canon
t0=time.time(); SH=34; QB=24; QC=1<<QB; AQ=4096
class Bad(Exception): pass
def need(c,msg):
  if not c: raise Bad(msg)
# ---------------------------------------------------------------- algebra.  orbital = ((x+64)<<8 | (y+64)<<1 | spin); monomial = (P,Q): c+_P0 c+_P1 .. c_Q0 c_Q1 ..
D4=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
orb=lambda s,x,y:((x+64)<<8)|((y+64)<<1)|s
266:def cell(fn,BL,ST,Q,full):
267-  """returns the cell, a, [(T_c, kappa_c) for the corners], and the largest rest"""
268-  z=np.load(fn,allow_pickle=False); T1,T2,m1,m2=[F(float(v)).limit_denominator(10**6) for v in z['cell']]; need(0<T1<T2 and m1<m2,'cell'); n=len(mons); a,res=start(z,Q)
269-  B=ints(z,'eblocks',2); need(B.shape[1]==2 and len(B)<=5000,'blocks'); out=[]; mt=0.; low=m1<=-99     # without lower end: only operators that lower N, <B+B> >= 0 has the coefficient mu <= m2
270-  for q,(b,x4) in enumerate(B.tolist()): need(0<=b<len(BL) and BL[b]['kind']=='eeb' and (BL[b]['ch']==1 or not low),'block')
271-  for c,(T,m) in enumerate(((T1,m2),(T2,m2)) if low else ((T1,m1),(T1,m2),(T2,m1),(T2,m2))):
272-    r=res.copy(); S=ints(z,f'blocks{c}',1); need(len(S)<=5000,'blocks')
273-    for q,(b,x4) in enumerate(B.tolist()): r-=eeb(BL[b],vectors(z,f'E{q}',BL[b]),F(x4,4),T,m,n)
274-    for q,b in enumerate(S.tolist()): need(0<=b<len(BL),'block'); r-=square(z,f'R{c}_{q}',BL[b])           # B+B >= 0 also for the operators of the energy-entropy blocks
  return (T1,T2),a,V,D,out,mt,sym
'''+s[j:]
i=s.index("def folder(DIR):"); j=s.index("AMAX
[... 3869 characters omitted ...]
_up, mu_down and {float(T1):g}")
rep("  D_=[collect(p) for p in dressed(U)]\n","  D_=dressed(U); need(not any(lower(p) or lower(flips(p)) for p in D_),'Q is not a singlet'); D_=[collect(p) for p in D_]          # [S-,p] = 0 and, by spin flip, [S+,p] = 0\n")
open('check_field.py','w').write(s)
__pycache__
angular.py
check_dressed.py
check_field.py
geom.py
mk.py
polar.py
test_field.py
tq.py
release2/README.md:3:Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) w
release2/README.md:41:| Cost of the rotation per site, κ | 151/100 | 1.44998 | bounded for each direction | as here, extended in T | at most 1.2503 at T = 0.25 for one chemical potential, 1.2563 for t
release2/README.md:68:    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
release2/proof.md:178:| [-1, 0.25] | 1.200893 | 1.247835 | 1.230663 | 1.250272 |
release2/proof.md:181:| [1.25, 1.75] | 1.250274 | 1.233824 | 1.242288 | 1.227304 |
release2/proof.md:186:The largest value at T = 0.25 is 1.250274, so λ = 1.018369, and the exponent is at least λ/4 >= 0.2545 for 0.25 <= T <= 0.319 and at least 0.319π/4 = 0.2505 for T >= 0.319. The f
~~~~

### 2026-12-24T18:06:24Z output

~~~~
1695628 release2/trace/H6-author.md
 386713 release2/trace/H6-proof-referee.md
 530305 release2/trace/H6-referee.md
  10692 release2/trace/H6-review-1.md
   1086 release2/trace/README.md
2624424 total
== H6-author
27253:### 2026-12-24T02:45:10Z tool call: SubagentHandback
27304:### 2026-12-24T02:45:10Z output
pened), and the notes on reviewers and on what is not proved. The remark says that their bound on T_c gives the same number as our condition without the second rotation. That conversion is mine and nobody has reviewed it.
- **Not checked by separate code:** the seven certificates in `cert/a`. They were finished after the numerical review, so only our own checker has tested them. The README says so.
- **Please confirm or fill in:** the draft names Opus 5.6 for the numerical review and Fable 5.2 for the proof reviews. The two LINK fields and the consent boxes are open.
- I did not search again for rival submissions.

None of my jobs are running or waiting. The estimate for fixed (N_↑, N_↓), 20 to 100 core-hours plus about a day of code, is in `log.md` in the H6 work folder.

~~~

### 2026-12-24T02:45:10Z output

~~~
{"success":true,"message":"Report delivered to your caller."}
~~~


0
== H6-referee
8639:### 2026-12-24T02:58:51Z output
8645:### 2026-12-24T02:58:51Z output
point (allowance 3e-8).
3. **Kappa:** mine is 8e-6 to 6.7e-4 above the printed values, because I treat spin rotations differently. The tightest corner is (0.25, 1.25): 1.250299, margin 0.02294.
4. **Cover:** the cells join from -inf to 4 without a gap. Mu > 4 follows by particle-hole symmetry. The junction at T = 0.319 holds because 0.319 > 1/pi.

Also checked:
- Quadrature nodes: rounding effect 7e-23, against eta = 1e-9.
- Angular bound: mine is 6.454, allowed 9.822.

Not checked: Lemma A, grid averages, the fixed-N proof, uniformity of the constants.

Details: HOME
~~~

### 2026-12-24T02:58:51Z output

~~~
1
~~~

### 2026-12-24T02:58:51Z output

~~~
{"success":false,"message":"Nothing was sent: an earlier report of yours was already delivered (SubagentHandback delivers one report), so this one did not reach your caller. Use SendMessage to send anything further, then stop."}
~~~


0
== H6-proof-referee
5487:### 2026-12-24T02:06:24Z tool call: SubagentHandback
5501:### 2026-12-24T02:06:24Z output
1755` prove the theorem at T = 0.25, in both ensembles — provided the ACCEPTED line reads "0.25 <= T".** The program does not require T1 ≤ 0.25; it prints the range it proves.

- **`verdict`:** no way to a false acceptance found. My diff equals `diff_from_1712.txt`. 23 made-up cell lists and 27 damaged `cell`/`a` arrays behaved correctly; the progr
[... 644 characters omitted ...]
-|---|---|---|
| (-∞, -1] | - | 1.241184 | - | 1.239211 |
| [-1, 0.25] | 1.200893 | 1.247835 | 1.230663 | 1.250272 |
| [0.25, 0.75] | 1.242546 | 1.248477 | 1.241582 | 1.247260 |
| [0.75, 1.25] | 1.249331 | 1.242713 | 1.244236 | 1.237795 |
| [1.25, 1.75] | 1.250274 | 1.233824 | 1.242288 | 1.227304 |
| [1.75, 2.25] | 1.237067 | 1.217710 | 1.228734 | 1.212179 |
| [2.25, 3] | 1.201516 | 1.177782 | 1.191757 | 1.175360 |
| [3, 4] | 1.176800 | 1.204031 | 1.169341 | 1.208799 |

The largest value at T = 0.25 is 1.250274, so λ = 1.018369, and the exponent is at least λ/4 >= 0.2545 for 0.25 <= T <= 0.319 and at least 0.319π/4 = 0.2505 for T >= 0.319. The full output of the program is in `check_output.txt`.

**What the program tests.** It computes K_1, [B̂,J] and [B̂,[H,B]] from the definition of B_1; only a is read from a file. It proves (6) for its nodes in rational arithmetic. For each file it tests number types and ranges; that each 𝓗 is a group and χ a character; that all operators of a block change N by the same amount and the operators A are neutral; for a cell without lower end that ch = +1. It expands all products in (9) into normal ordered monomials, computes [H,O] itself, collects them under translations, D4, spin flip and adjoint, eliminates the spin relations over the rationals, and a
## 5. Fixed particle number
~~~~

### 2026-12-24T18:06:25Z agent

~~~~
The trace records end on 24 December at 02:58 UTC, before `balanced.md` and Section 6, so I can state exactly what they cover. Now the program changes.
~~~~

### 2026-12-24T18:06:42Z tool call: Bash

~~~~
cd HOME cat > mk_dressed.py <<'E'
# builds the new check_dressed.py from the posted one by named replacements: printed bounds rounded to the safe side, damaged input ends with REJECTED
s=open('../../H6/release/check_dressed.py').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep("""def need(c,msg):
  if not c: raise Bad(msg)
""","""def need(c,msg):
  if not c: raise Bad(msg)
PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8)               # PI_LO < pi < PI_HI
def down(x,d=6): n=math.floor(F(x)*10**d); return '-'*(n<0)+f'{abs(n)//10**d}.{abs(n)%10**d:0{d}d}'     # decimal number <= x; every printed bound is rounded to the safe side
def up(x,d=6): n=math.ceil(F(x)*10**d); return '-'*(n<0)+f'{abs(n)//10**d}.{abs(n)%10**d:0{d}d}'         # decimal number >= x
def finite(z,name,n):
  \"\"\"n finite real numbers from a file, as fractions\"\"\"
  v=z[name]; need(v.dtype.kind in 'fiu' and v.shape==(n,) and bool(np.isfinite(v).all()),name); return [F(float(x)).limit_denominator(10**6) for x in v]
def main(run):
  \"\"\"any error means that nothing is accepted; texts from files are printed escaped\"\"\"
  try: quadrature(); run()
  except Bad as e: print('REJECTED:',ascii(str(e))[1:-1]); sys.exit(1)
  except Exception as e: print('REJECTED: damaged input,',type(e).__name__,ascii(str(e)[:200])); sys.exit(1)
""")
rep("z=json.load(open(os.path.join(DIR,'ops.json'))); U=z['U']; need(U==8,'U');","z=json.load(open(os.path.join(DIR,'ops.json')),parse_constant=lambda c:need(False,'NaN or infinity in ops.json')); U=z['U']; need(U==8,'U');")
rep("T1,T2,m1,m2=[F(float(v)).limit_denominator(10**6) for v in z['cell']]; need(","T1,T2,m1,m2=finite(z,'cell',4); need(")
rep("""print('T [%g,%g] mu [%s,%g]'%(c[0],c[1],'-inf' if c[2]<=-99 else '%g'%c[2],c[3]),'a = %d/4096'%a,'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*float(T)/math.pi-v for T,v in k),""",
"""print('T [%.12g,%.12g] mu [%s,%.12g]'%(c[0],c[1],'-inf' if c[2]<=-99 else '%.12g'%c[2],c[3]),'a = %d/4096'%a,'kappa <= '+' '.join(up(v) for _,v in k),'residual %.1e'%tot,'margin '+down(min(16*T/PI_HI-v for T,v in k),5),""")
rep("  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); top=None; good=[]\n","  top=None; good=[]\n")
rep("print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')","print(f'angular part: N <= {up(nb,3)} for |a| = {abs(a)}/4096, allowed {down(al,3)}')")
rep("{float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there","{float(T1):.12g} <= T <= {float(T2):.12g}, lambda = {down(lam)}; decay exponent at least {down(lam/4)} there")
rep("at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}","at least {down(F(319,4000)*PI_LO)}")
rep("""  try: quadrature(); verdict([c for d in sys.argv[1:] for c in folder(d)])
  except Bad as e: print('REJECTED:',e); sys.exit(1)""","""  main(lambda:verdict([c for d in sys.argv[1:] for c in folder(d)]))""")
open('check_dressed.py','w').write(s)
a=open('../../H6/release/angular.py').read(); o="print('|a| <= %d/4096: N(O_c)+N(O_s) <= %.4f'%(a4,float(bound(a4,r))))"; assert a.count(o)==1
open('angular.py','w').write(a.replace(o,"print('|a| <= %d/4096: N(O_c)+N(O_s) <= %s'%(a4,ck.up(bound(a4,r),4)))"))
E
cmp angular.py ../../H6/release/angular.py && echo angular-base-same
python3 - <<'E'
s=open('mk.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("s=open('../../H6/release/check_dressed.py').read()","s=open('check_dressed.py').read()     # the one made by mk_dressed.py")
rep("T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(","T1,T2=finite(z,'strip',2); need(")
rep("print(os.path.basename(fn),'T [%g,%g]'%t,","print(ascii(os.path.basename(fn)),'T [%.12g,%.12g]'%t,")
rep("'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*float(T)/math.pi-v for T,v in k),","'kappa <= '+' '.join(up(v) for _,v in k),'residual %.1e'%tot,'margin '+down(min(16*T/PI_HI-v for T,v in k),5),")
rep("  PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); good=[]; cells=[]\n","  good=[]; cells=[]\n")
rep('rep("for all mu and {float(T1):g}","for all mu_up, mu_down and {float(T1):g}")','rep("for all mu and {float(T1):.12g}","for all mu_up, mu_down and {float(T1):.12g}")')
open('mk.py','w').write(s)
E
P=python; $P mk_dressed.py && $P mk.py && diff ../../H6/release/check_dressed.py check_dressed.py | grep -c '^[<>]'; diff ../src_backup/chk_before_rounding/check_field.py check_field.py | cut -c1-330; grep -n "json.load\|'strip'\|quadrature()" check_field.py | cut -c1-200; head -3 mk.py | tail -1; sed -n 1,2p mk.py
~~~~

### 2026-12-24T18:06:42Z output

~~~~
angular-base-same
28
22a23,33
> PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8)               # PI_LO < pi < PI_HI
> def down(x,d=6): n=math.floor(F(x)*10**d); return '-'*(n<0)+f'{abs(n)//10**d}.{abs(n)%10**d:0{d}d}'     # decimal number <= x; every printed bound is rounded to the safe side
> def up(x,d=6): n=math.ceil(F(x)*10**d); return '-'*(n<0)+f'{abs(n)//10**d}.{abs(n)%10**d:0{d}d}'         # decimal number >= x
> def finite(z,name,n):
>   """n finite real numbers from a file, as fractions"""
>   v=z[name]; need(v.dtype.kind in 'fiu' and v.shape==(n,) and bool(np.isfinite(v).all()),name); return [F(float(x)).limit_denominator(10**6) for x in v]
> def main(run):
>   """any error means that nothing is accepted; texts from files are printed escaped"""
>   try: quadrature(); run()
>   except Bad as e: print('REJECTED:',ascii(str(e))[1:-1]); sys.exit(1)
>   except Exception as e: print('REJECTED: damaged input,',type(e).__name__,ascii(str(e)[:200])); sys.exit(1)
166c177
<   z=json.load(open(os.path.join(DIR,'ops.json'))); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in range(8)]
---
>   z=json.load(open(os.path.join(DIR,'ops.json')),parse_constant=lambda c:need(False,'NaN or infinity in ops.json')); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in range(8)]
287c298
<   z=np.load(fn,allow_pickle=False); T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
---
>   z=np.load(fn,allow_pickle=False); T1,T2=finite(z,'strip',2); need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
305c316
<     t,a,V,D,k,tot,sym=cell(fn,BL,ST,Q,full); done.append((t,a,V,D,k,sym)); print(os.path.basename(fn),'T [%g,%g]'%t,'vertices',' '.join('(%g,%g)'%v for v in V),'unbounded',[DIRS[d] for d in D],'both spins alike' if sym else '','a = %d/4096'%a,'kappa <= '+' '.join('%.6f'%v for _,v in k),'residual %.1e'%tot,'margin %.5f'%min(16*
---
>     t,a,V,D,k,tot,sym=cell(fn,BL,ST,Q,full); done.append((t,a,V,D,k,sym)); print(ascii(os.path.basename(fn)),'T [%.12g,%.12g]'%t,'vertices',' '.join('(%g,%g)'%v for v in V),'unbounded',[DIRS[d] for d in D],'both spins alike' if sym else '','a = %d/4096'%a,'kappa <= '+' '.join(up(v) for _,v in k),'residual %.1e'%tot,'margin '+d
352c363
<   PI_HI=F(314159266,10**8); PI_LO=F(314159265,10**8); good=[]; cells=[]
---
>   good=[]; cells=[]
362,364c373,375
<   print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')
<   print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; 
[... 151 characters omitted ...]
uality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
---
>   print(f'angular part: N <= {up(nb,3)} for |a| = {abs(a)}/4096, allowed {down(al,3)}')
>   print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):.12g} <= T <= {float(T2):.12g}, lambda = {down(lam)}; decay exponent at least {down(lam/4)} there')
>   print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least {down(F(319,4000)*PI_LO)}'); return lam
366,367c377
<   try: quadrature(); verdict([c for d in sys.argv[1:] for c in folder(d)])
<   except Bad as e: print('REJECTED:',e); sys.exit(1)
---
>   main(lambda:verdict([c for d in sys.argv[1:] for c in folder(d)]))
31:  try: quadrature(); run()
177:  z=json.load(open(os.path.join(DIR,'ops.json')),parse_constant=lambda c:need(False,'NaN or infinity in ops.json')); U=z['U']; need(U==8,'U'); out=[]; M=[np.array(D4[a]).reshape(2,2) for a in rang
234:def quadrature():
298:  z=np.load(fn,allow_pickle=False); T1,T2=finite(z,'strip',2); need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
def rep(a,b,n=1):
# builds check_field.py from the released checker by named replacements, so that every difference is visible here
s=open('check_dressed.py').read()     # the one made by mk_dressed.py
~~~~

### 2026-12-24T18:06:53Z agent

~~~~
Next are the regression tests that run each program as a whole on damaged folders. I'll also mark the rounded values with `>=` in the verdict lines.
~~~~

### 2026-12-24T18:07:06Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
s=open('mk_dressed.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("lambda = {down(lam)}; decay exponent at least {down(lam/4)} there","lambda >= {down(lam)}; decay exponent at least lambda/4 >= {down(lam/4)} there")
rep('at least {down(F(319,4000)*PI_LO)}")','at least 0.319 pi/4 >= {down(F(319,4000)*PI_LO)}")')
open('mk_dressed.py','w').write(s)
CLI='''# ---- %(num)s the program as a whole on damaged folders: exit code 1, last line REJECTED, no line of its own that begins with ACCEPTED, no traceback
import subprocess
def whole(name,change=None,ops=None,raw=None,fname=%(good)r):
  t=tempfile.mkdtemp(); o=dict(U=8,blocks=[dict(kind='eeb',H=[[0,1]],ops=[[[1,[[1,0,0,0]]]]])],stationary=[]); z=%(z)s
  if change: change(z)
  if ops!='none': open(t+'/ops.json','w').write(ops or json.dumps(o))
  np.savez(t+'/x.npz',**z); os.rename(t+'/x.npz',os.path.join(t,fname))
  if raw is not None: open(os.path.join(t,fname),'wb').write(raw)
  r=subprocess.run([sys.executable,os.path.join(HERE,%(prog)r),t],capture_output=True,text=True); shutil.rmtree(t); l=r.stdout.splitlines(); print(%(num)r,name,'->',l[-1] if l else '',flush=True)
  assert r.returncode==1 and l and l[-1].startswith('REJECTED') and not any(x.startswith('ACCEPTED') for x in l) and 'Traceback' not in r.stderr,name; return l
l=whole('weak file with a line break in its name',fname=%(bad)r)%(extra)s
for x,n in ((np.nan,'NaN'),(np.inf,'infinity')): whole(n+' in the range',lambda z:z[%(key)r].__setitem__(0,x))
whole('range as text',lambda z:z.update({%(key)r:z[%(key)r].astype(str)})); whole('range as objects',lambda z:z.update({%(key)r:z[%(key)r].astype(object)})); whole('no range',lambda z:z.pop(%(key)r))
whole('no ops.json',ops='none'); whole('NaN in ops.json',ops='{"U":NaN}'); whole('ops.json is not JSON',ops='ACCEPTED'); whole('the file is no archive',raw=b'ACCEPTED'); whole('empty file',raw=b'')
print('ALL TESTS PASSED')'''
import re
def add(src,dst,**k):
    t=open(src).read().rstrip('\n'); assert t.count("print('ALL TESTS PASSED')")==1 and t.endswith("print('ALL TESTS PASSED')")
    open(dst,'w').write(t[:-len("print('ALL TESTS PASSED')")]+CLI%k+'\n')
add('../src_backup/chk_before_rounding/test_field.py','test_field.py',num='6',prog='check_field.py',good='f_x.npz',bad='f_x\nACCEPTED: all.npz',key='strip',extra="; assert any(x.startswith(\"'f_x\\\\nACCEPTED\") for x in l)",
 z="dict(strip=np.array([.25,.319]),a=np.array(0),vertices=np.array([[0,-1000]]),unbounded=np.zeros(0,np.int64),eblocks=np.zeros((0,3),np.int64),**{k+c:np.zeros((0,2) if k=='blocks' else 0,np.int64) for k in('blocks','lam') for c in '01'})")
add('../../H6/release/test_dressed.py','test_dressed.py',num='8',prog='check_dressed.py',good='k_x.npz',bad='k_x\nACCEPTED: all.npz',key='cell',extra='',
 z="dict(cell=np.array([.25,.319,0,1.]),a=np.array(0),eblocks=np.zeros((0,2),np.int64),**{k+c:np.zeros(0,np.int64) for k in('blocks','lam') for c in '0123'})")
E
cmp ../../H6/release/test_dressed.py ../release/test_dressed.py && echo test-base-same
P=python; $P mk_dressed.py && $P mk.py
sed -i 's/^5 made-up lists of cells: \(.*\)are accepted\."""$/&/' test_field.py; sed -n 1,8p test_field.py | cut -c1-260
# run only the CLI part of each quickly
for f in field dressed; do n=$([ $f = field ] && echo 6 || echo 8); { echo "import sys,os,json,tempfile,shutil,numpy as np; HERE='$PWD'"; sed -n "/^# ---- $n the program/,\$p" test_$f.py; } > /tmp/h6n_cli_$f.py; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 110 nice -n 10 $P /tmp/h6n_cli_$f.py; done; rm -f /tmp/h6n_cli_*
~~~~

### 2026-12-24T18:07:35Z output

~~~~
test-base-same
#!/usr/bin/env python3
"""Tests of the parts of check_field.py that differ from check_dressed.py.   usage: test_field.py CERTDIR   (ops.json and one f_*.npz with one vertex, mu_up != mu_down)
1 the reduction of spin >= 2 against the average P with weight 1+3cos, in a polarised free-fermion state;  2 energy-entropy expressions and squares are >= 0 in
polarised thermal states, for both spins, and a wrong chemical potential is noticed;  3 altered files are rejected or give another bound;  4 altered operators are
rejected;  5 made-up lists of cells: only complete covers with one strip, one amplitude and all bounds below 16T/pi are accepted."""
import sys,os,io,contextlib,random,json,glob,numpy as np
D=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.argv=['x']; import check_field as ck
F=ck.F; random.seed(3); rng=np.random.default_rng(3); BL,ST,Q=ck.load_ops(D); full=ck.spin_reduction(); mons=ck.mons; NM=len(mons)
6 weak file with a line break in its name -> REJECTED: NO COMPLETE COVER
6 NaN in the range -> REJECTED: strip
6 infinity in the range -> REJECTED: strip
6 range as text -> REJECTED: strip
6 range as objects -> REJECTED: damaged input, ValueError 'Object arrays cannot be loaded when allow_pickle=False'
6 no range -> REJECTED: damaged input, KeyError "'strip is not a file in the archive'"
6 no ops.json -> REJECTED: damaged input, FileNotFoundError "[Errno 2] No such file or directory: '/tmp/tmpncidbw7d/ops.json'"
6 NaN in ops.json -> REJECTED: NaN or infinity in ops.json
6 ops.json is not JSON -> REJECTED: damaged input, JSONDecodeError 'Expecting value: line 1 column 1 (char 0)'
6 the file is no archive -> REJECTED: damaged input, ValueError 'This file contains pickled (object) data. If you trust the file you can load it unsafely using the `allow_pickle=` keyword argument or `pickle.load()`.'
6 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
8 weak file with a line break in its name -> REJECTED: NO COMPLETE COVER
8 NaN in the range -> REJECTED: cell
8 infinity in the range -> REJECTED: cell
8 range as text -> REJECTED: cell
8 range as objects -> REJECTED: damaged input, ValueError 'Object arrays cannot be loaded when allow_pickle=False'
8 no range -> REJECTED: damaged input, KeyError "'cell is not a file in the archive'"
8 no ops.json -> REJECTED: damaged input, FileNotFoundError "[Errno 2] No such file or directory: '/tmp/tmp61mgzm7m/ops.json'"
8 NaN in ops.json -> REJECTED: NaN or infinity in ops.json
8 ops.json is not JSON -> REJECTED: damaged input, JSONDecodeError 'Expecting value: line 1 column 1 (char 0)'
8 the file is no archive -> REJECTED: damaged input, ValueError 'This file contains pickled (object) data. If you trust the file you can load it unsafely using the `allow_pickle=` keyword argument or `pickle.load()`.'
8 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
~~~~

### 2026-12-24T18:07:41Z agent

~~~~
The tests pass. I also want to see that they fail against the old programs, otherwise they prove nothing.
~~~~

### 2026-12-24T18:07:48Z tool call: Bash

~~~~
cd HOME P=python
python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w').write(t)
common=[("l=r.stdout.splitlines(); print(","l=r.stdout.replace(t,'DIR').splitlines(); print("),
 ("import subprocess\n","import subprocess\nx=F(10134989059,10**10); assert (ck.down(x),ck.up(x),ck.down(F(1,4),3),ck.up(F(1,4),3),ck.down(F(-1,3),2),ck.up(F(-1,3),2),ck.down(F(1,200),2))==('1.013498','1.013499','0.250','0.250','-0.34','-0.33','0.00')      # printed bounds are rounded to the safe side\n")]
ed('test_field.py',common+[("all bounds below 16T/pi are accepted.\"\"\"","all bounds below 16T/pi are accepted;\n6 rounding of printed bounds, and the program as a whole on damaged folders.\"\"\"")])
ed('test_dressed.py',common+[("6 altered certificates are rejected or give another bound.\"\"\"","6 altered certificates are rejected or give another bound; 7 made-up lists of cells;\n8 rounding of printed bounds, and the program as a whole on damaged folders.\"\"\"")])
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; part(){ n=$([ $1 = field ] && echo 6 || echo 8); { echo "import sys,os,json,tempfile,shutil,numpy as np; HERE='$2'; sys.path.insert(0,'$2'); import check_$1 as ck; F=ck.F"; sed -n "/^# ---- $n the program/,\$p" test_$1.py; } > /tmp/h6n_cli.py; timeout 100 nice -n 10 $P /tmp/h6n_cli.py 2>&1 | tail -${3:-1} | cut -c1-200; }
part field $PWD 2; part dressed $PWD 2
echo "-- old programs"; O=$(realpath ../src_backup/chk_before_rounding); part field $O; sed -i 's/^x=F(10134989059.*$//' /tmp/h6n_cli.py; for f in field dressed; do n=$([ $f = field ] && echo 6 || echo 8); for k in "" "whole('weak"; do { echo "import sys,os,json,tempfile,shutil,numpy as np; HERE='$O'; F=None"; sed -n "/^# ---- $n the program/,\$p" test_$f.py | grep -v "^x=F(" | { [ -n "$k" ] && grep -v "^l=$k" || cat; }; } > /tmp/h6n_cli.py; timeout 100 nice -n 10 $P /tmp/h6n_cli.py 2>&1 | tail -1 | cut -c1-160; done; done; rm -f /tmp/h6n_cli.py; rm -rf __pycache__
~~~~

### 2026-12-24T18:07:59Z output

~~~~
6 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
8 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
-- old programs
AttributeError: module 'check_field' has no attribute 'down'
AssertionError: weak file with a line break in its name
AssertionError: NaN in the range
AssertionError: NaN in the range
AssertionError: NaN in the range
~~~~

### 2026-12-24T18:08:02Z agent

~~~~
The new tests fail against the old programs, as they should. Now I'll rerun everything once on server3 on one core, from a clean folder with the new programs and the unchanged certificates.
~~~~

### 2026-12-24T18:08:07Z tool call: Bash

~~~~
cd HOME rm -rf clean2; cp -r clean clean2; rm -rf clean2/__pycache__; for f in check_dressed angular check_field test_field test_dressed; do cp chk/$f.py clean2/; done; diff -rq clean clean2
cat > s/rerun.sh <<'E'
# all commands of README.md, and the two extra ones of test_output.txt, in the clean folder ../clean2; one output file each
P=python; L=$PWD/../log; cd ../clean2
r(){ o=$1; shift; { echo "\$ python $*"; /usr/bin/time -f "elapsed_s %e kb %M" $P "$@" 2>&1; echo "EXIT $?"; } > $L/$o; }
r new_test_field.log test_field.py test_data_field
r new_angular.log angular.py
r new_certb.log check_dressed.py cert/b
r new_test_dressed.log test_dressed.py test_data
r new_field.log check_field.py cert/c cert/d
r new_dressed.log check_dressed.py cert/a cert/b
echo done
E
[line removed: private text]
~~~~

### 2026-12-24T18:08:09Z tool call: Bash (Wait for the rerun with the new programs)

~~~~
timeout 7000 ssh -o ServerAliveInterval=60 server3 'cd HOME until grep -q "^EXIT" rerun.log 2>/dev/null; do sleep 15; done; date; cat rerun.log; for f in new_*.log; do echo "== $f"; grep -v "^  block" $f | tail -4 | cut -c1-260; done'
~~~~

### 2026-12-24T18:08:21Z output

~~~~
Files clean/angular.py and clean2/angular.py differ
Files clean/check_dressed.py and clean2/check_dressed.py differ
Files clean/check_field.py and clean2/check_field.py differ
Files clean/test_dressed.py and clean2/test_dressed.py differ
Files clean/test_field.py and clean2/test_field.py differ
free cores: 0 (first CPUs none)
[line removed: private text]
pushed-identical
~~~~

### 2026-12-24T18:08:21Z output

~~~~
Command running in background with ID: b75c2nm2t. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-24T18:08:34Z agent

~~~~
server3 has no free core, so the rerun is queued there. Meanwhile I'll update the builders, and check again whether the referee's two lines have appeared.
~~~~

### 2026-12-24T18:08:36Z tool call: Bash

~~~~
cd HOME ls -la --time-style=full-iso review_F2/REVIEW.md review/*.md | cut -c30-; tail -n 4 review_F2/REVIEW.md | cut -c1-200; date; python3 cores.py status | tail -3; cat pack/fix.py | tail -8 | cut -c1-700; grep -n "lam\b\|lambda\|lam=" pack/build.py | cut -c1-600; grep -n "ACCEPTED\|TM\[" pack/*.py | cut -c1-260; grep -n "no number\|1.018369\|rounded" pack/*.py pack/*.md | cut -c1-260
~~~~

### 2026-12-24T18:08:40Z output

~~~~
10849 2026-12-24 03:21:39.458403729 -0500 review/REVIEW.md
 3937 2026-12-24 13:04:50.483011436 -0500 review_F2/REVIEW.md
6. **Altered input** (`tamper.log`, `cli.log`): each of the 13 cells removed, 4 copies in place of another cell, 2 wrong labels, 3 shifted vertices, exchanged temperatures, spins or directions, NaN, i
7. Section 1, corrected lines on W = [X,Y]: read, correct (a bond with d != 0 has one end in the annulus; sum of the squares of the largest weights nearby is O(1)).

Not checked: Section 5 and the limit argument of Section 6 beyond reading, Lemma A, a true thermal state in a large lattice, search/field.
Thu Dec 24 13:08:37 EST 2026
[line removed: private text]
[row withheld: process or commit list]
free cores: 4 (first CPUs 8,12,24,30)
("W is a sum of local terms with coefficients O(|d|²) = O(q²w_i).","W is a sum of local terms with coefficients O(|d|²) = O(q²w̃_i), where w̃_i is the largest weight w_j at a bounded distance from i. (Not O(q²w_i): a bond that crosses the circle ϱ = a_0 or ϱ = R can have d ≠ 0 at a site i with w_i = 0. One of its ends lies in the annulus, so w̃_i covers it. Feng-Yuan Kuang pointed this out in #6492.)"),
("= O(Σ_i q⁴w_iw̃_i) = O(1),","= O(Σ_i q⁴w̃_i²) = O(1),"),
("because W and the second operator are sums of local terms with coefficients O(q²w_i) and O(q²w̃_i), where w̃_i is the largest weight near i, circles included.","because W and the second operator are both sums of local terms with coefficients O(q²w̃_i), and Σ_i w̃_i² = O(Σ_i w_i²) = O(1) (Appendix A.1)."),
]
import os
REV2=open(W+'/pack/review2.txt').read().strip() if os.path.exists(W+'/pack/review2.txt') else 'The corrected lines have not been read by a second agent yet.'
CORR='**Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no number, program or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. '+REV2
BCORR='Correction first: in the version before, a bound in Section 1 failed on bonds that cross a cutoff circle, as https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 pointed out. It is corrected in the linked version; no number, program or certificate of that version changes. '
23:num=lambda v:tuple(x.replace('.00','') for x in v.strip('()').split(',')); T=['| Cell | (μ_↑,μ_↓) | extends to | κ_c at T = 0.25 | κ_c at T = 0.319 | certificate |',
[... 3800 characters omitted ...]
 version before, a bound in Section 1 failed on bonds that cross a cutoff circle, as https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 pointed out. It is corrected in the linked version;
pack/BODY_6249_step2.md:11:Checker verdict: no checking program for this block (the Lean checker attached to PC-4354 tests a different statement). Our own exact integer checker accepts all certificates (`check_output.txt`). Its verdict: "ACCEPTED: 0 < kappa(T,
pack/BODY_6249_step2.md:50:- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
pack/COMMENT_6249.md:1:**Correction first.** #6492 noted that a bound in Section 1 of `proof.md` in `v5` fails on bonds that cross a cutoff circle. This is right; thanks to Feng-Yuan Kuang. It needs the largest weight nearby instead of the weight at the site. 
pack/COMMENT_6249_fallback.md:3:The theorem, all numbers, the programs and the certificates are unchanged. Sections 2 and 5 now also say that λ is the exact number in the program, not the rounded one that it prints.
pack/comment.md:1:**Correction first.** #6492 noted that a bound in Section 1 of `proof.md` in `v5` fails on bonds that cross a cutoff circle. This is right; thanks to Feng-Yuan Kuang. It needs the largest weight nearby instead of the weight at the site. The s
~~~~

### 2026-12-24T18:07:30Z context limit reached

~~~~
The harness replaced the earlier conversation by a summary (left out here).
~~~~

### 2026-12-24T18:08:42Z agent

~~~~
The referee's two lines still aren't in the report on disk. I'll go on with the builders while the rerun waits for a core.
~~~~

### 2026-12-24T18:08:43Z tool call: Bash

~~~~
cd HOME cat build.py | cut -c1-900; echo ------; cat body.py | cut -c1-900; echo -----; cat build_fb.py | cut -c1-1200
~~~~

### 2026-12-24T18:08:44Z tool call: Bash

~~~~
cd HOME cut -c1-900 edits.py; echo ----; cat log_new.md; echo ----; cat comment.md; echo; echo ----; sed -n 66,75p ../release2/proof.md | cut -c1-500; cat ../release2/trace/README.md; grep -n "check_dressed\|test_dressed\|test_output\|check_output\|angular.py" ../release2/README.md | cut -c1-260; head -c 1500 ../release/test_output.txt; tail -5 ../release/check_output.txt | cut -c1-300
~~~~

### 2026-12-24T18:08:44Z output

~~~~
"""build.py: step 2. Makes ../release2 from the step 1 folder ../release and the new parts.  Every replacement must match exactly once."""
import shutil,os,re,sys,glob,numpy as np
W=os.path.expanduser('HOME'); PUB=W+'/release'; R=W+'/release2'
if os.path.exists(R): shutil.rmtree(R)
shutil.copytree(PUB,R,ignore=shutil.ignore_patterns('__pycache__','.git'))
def sub(f,l,g=None):
  s=open(R+'/'+f).read()
  for a,b in l: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
  open(R+'/'+f,'w').write(s)
# certificates, checker, tests
for d,o in (('c','a'),('d','b')): shutil.copytree(W+'/cover/'+o,R+'/cert/'+d)
for f in ('check_field.py','test_field.py'): shutil.copy(W+'/chk/'+f,R)
shutil.copytree(W+'/t/asym',R+'/test_data_field',ignore=shutil.ignore_patterns('ref.json'))
os.makedirs(R+'/search/field'); 
for f in 'hrun.py corner.py pmodel.py big.py wcert.py quad.py val0.py gen2.cpp build.py comm.py dr.py dr3.py dq.py kms.py mt.py solve.py solve2.py fastblock.py t1.py t2.py t3.py t4.py t5.py conf_B.json'.split(): shutil.copy(W+'/s/'+f,R+'/search/field')
shutil.copy(W+'/s/h0.json',R+'/search/field/conf_test.json')
# table of Section 6 from the output of the checker
out=open(W+'/pack/check_output_field.txt').read(); cells={}
for l in out.splitlines():
  m=re.match(r'f_(\w+)\.npz T \S+ vertices (.*?) unbounded (\[.*?\])\s+(both spins alike)?.*kappa <= (.*?) residual',l)
  if m: cells[m[1]]=(m[2].split(),m[3],m[5].split())
assert len(cells)==13 and 'ACCEPTED' in out,len(cells)
num=lambda v:tuple(x.replace('.00','') for x in v.strip('()').split(',')); T=['| Cell | (μ_↑,μ_↓) | extends to | κ_c at T = 0.25 | κ_c at T = 0.319 | certificate |','|---|---|---|---|---|---|']; low=[]
for n in ['s%d'%i for i in range(1,8)]+['low']+['q%d'%i for i in range(1,6)]:
  v,d,k=cells[n]; e={'s':'mirrored vertices','l':'mirrored vertices, all smaller μ_↑, μ_↓','q':'all larger μ_↑, all smaller μ_↓'}[n[0]]
  T.append('| `%s` | %s | %s | %s | %s | `cert/%s` |'%(n,', '.join('(%s, %s)'%num(x) for x in v),e,', '.join(k[0::2]),', '.join(k[1::2]),'c' if n[0]=='s' else 'd')); low+=[float(x) for x in k[0::2]]
lam=float(re.search(r'lambda = ([\d.]+)',out)[1]); worst=max(low); tab='\n'.join(T)+'\n\nThe largest value at T = 0.25 is %.6f, below 1.27323, so λ = %.6f and the exponent in every sector is at least λ/4 >= %.4f for 0.25 <= T <= 0.319 and at least 0.2505 for T >= 0.319. The full output is in `check_output_field.txt`.'%(worst,lam,np.floor(lam/4*1e4)/1e4)
s6=open(W+'/pack/section6.md').read().replace('@@TABLE@@',tab); V=dict(WORST='%.4f'%(np.ceil(worst*1e4)/1e4),LAM='%.6f'%lam,LAM4='%.4f'%(np.floor(lam/4*1e4)/1e4),TAB=tab)
exec(open(W+'/pack/edits.py
[... 8038 characters omitted ...]
d that our bound on the coefficients of W = [X,Y] fails on bonds that cross a cutoff circle, where d_{iμ} can be nonzero while w_i = 0. This is right; thanks to Feng-Yuan Kuang.
The bound needs the largest weight nearby, w̃_i, instead of w_i. The sum in question is then O(Σ_i q⁴w̃_i²) = O(1), so the step holds as before.
The theorem, all numbers, the programs and the certificates are unchanged. Sections 2 and 5 now also say that λ is the exact number in the program, not the rounded one that it prints.
Corrected version: LINK (`proof.md`, Sections 1, 2 and 5; notes in `README.md`, `log.md` and `balanced.md`). Please review this version instead of `v5`.
""")
# issue body: link and one note
import re
s=open(W+'/issue6492/body6249.md').read(); s,n=re.subn(r'https://github.com/PERSON/hubbard-2d-certificates/tree/[0-9a-f]{40}/H06-pair-decay-temperature','LINK',s); assert n==2,n
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("Result: For the square-lattice","Result: "+BCORR+"For the square-lattice")
r("There 0.28470 of #5449 remains the best result we know.","There #5449 has 0.28470, and the later #6492, which builds on this submission, has 0.24983 for |N_↑ − N_↓| ≤ εL² with an ε > 0 that is not explicit.")
open(W+'/pack/BODY_6249_fallback.md','w').write(s); print('fallback built')
~~~~

### 2026-12-24T18:08:44Z output

~~~~
exec(open(W+'/pack/fix.py').read())
sub('proof.md',[
*FIX,
("# Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L","# Decay of pair correlations at U = 8 for T >= 0.25 in every sector (N_↑,N_↓), at fixed particle number and grand canonical, even L"),
("in μ or N, in b in [0,1]","in μ, N or (N_↑,N_↓), in b in [0,1]"),
("- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L².\n\nC depends neither on L nor on μ or N. At fixed N the proof shows that C exists, by a compactness argument, and does not give a value for it.\n\nNot covered: sectors in which N_↑ and N_↓ are both fixed. #5393 (T >= 0.29649) and #5449 (T >= 0.28470) prove the exponent 1/4 there. By averaging, their results also hold at fixed N and in the grand canonical ensemble.\n",
"- (grand canonical with a field) the same bound holds for H - μ_↑N_↑ - μ_↓N_↓ with all real μ_↑, μ_↓;\n- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L²;\n- (every sector) the same bound holds in the Gibbs state of H on the sector of N_↑ and N_↓ particles, for all N_↑, N_↓ from 0 to L².\n\nC depends neither on L nor on the chemical potentials or the particle numbers. At fixed N and in the sectors (N_↑,N_↓) the proof shows that C exists, by a compactness argument, and does not give a value for it.\n\nThe earlier results #5393 (T >= 0.29649) and #5449 (T >= 0.28470) hold in every sector (N_↑,N_↓), and by averaging in the other ensembles. The statement about sectors includes all of these ensembles. #6492 by Feng-Yuan Kuang, which builds on the second version of this package, has T >= 0.24983 at f
("and the argument for fixed particle number (Section 5).","the argument for fixed particle number (Section 5), and certificates without spin rotation symmetry on the plane of two chemical potentials, which give every sector (N_↑,N_↓) (Section 6)."),
("- *What is not covered.* For a sector of fixed N_↑ and N_↓ the same steps give two numbers μ_↑ and μ_↓, which can differ. Our certificates use spin rotations and one chemical potential, so they do not apply. Our result covers the sum over all S_z at fixed N, and every mixture of such states.",
"- *Two spin numbers.* For a sector of fixed N_↑ and N_↓ the same steps give two numbers μ_↑ and μ_↓, which can differ. The certificates of Section 4 use spin rotations and one chemical potential, so they do not apply. Section 6 has certificates that do."),
("| fixed N | proved in Section 5, constant not explicit |","| fixed
[... 20600 characters omitted ...]

3 smallest value of 180 energy-entropy expressions / <B+B> in free thermal states 2.09e-02; at T = 20 with the best z_j 1.05e-03 T
4 ring of 4 |S - H - formula|/eps^2 at eps = .04, .02: 4.74e+00 1.17e+00
4 open 2x2 |S - H - formula|/eps^2 at eps = .04, .02: 4.24e+00 1.05e+00
5 norm bounds hold; largest ratio norm/bound 1.000; total bound at 200/4096: 7.8511
6 k_0.25_0.275_1_2.npz kappa - 16 T/pi = 0.050294
6 unchanged -> kappa - 16 T/pi = 0.050294
6 x changed -> kappa - 16 T/pi = 1.041497
6 block index out of range -> rejected (Bad: block)
6 one vector z_j set to 0 -> kappa - 16 T/pi = 0.319867
6 one entry changed -> kappa - 16 T/pi = 0.738890
6 another amplitude -> kappa - 16 T/pi = 4.009643
6 amplitude outside the range -> rejected (Bad: a)
6 amplitude as a float -> rejected (Bad: a)
6 wider cell above -> kappa - 16 T/pi 46 blocks, 15476 moments, 9184 independent, t=440s
T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239211 residual 8.2e-05 margin 0.03206 t=441s
angular part: N <= 6.370 for |a| = 160/4096, allowed 9.822
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542
~~~~

### 2026-12-24T18:08:58Z agent

~~~~
The builders are clear now. Before I edit the texts I'll check how far the rerun is, because the new printed numbers go into several of them.
~~~~

### 2026-12-24T18:09:00Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T18:09:07Z output

~~~~
Thu Dec 24 13:09:00 EST 2026
tail: cannot open 'new_test_field.log' for reading: No such file or directory
16
free cores: 0 (first CPUs none)
7:Here <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓), and κ̃(T) = 16T/(πλ) with the λ that `check_field.py` computes, again with a rational number above π. (1), (4) and the Proposition of Section 2 hold in every such sector. So Section 1 gives the theorem in every sector for T* <
15:*n_σ is 0 or 1 for some σ.* If n_σ = 0, ω_s has no particle of spin σ in any finite region. Every term of B contains operators of both spins, and in normal order so does every term of [B̂,J] and [B̂,[H,B]], and there is no constant term. So their means vanish, and ω_s(Q) is the mean kinetic densi
23:    -Q = Σ squares + Σ_σ Σ_k E_{T,μ_σ}(P^k; P^k_j; x_k) + Σ_A λ_A[H,A] + r_1 + Σ_m r_m m + s                      (13)
"""corrections of proof.md, Sections 1, 2 and 5, shared by the full package (edits.py) and the fallback (build_fb.py)"""
FIX=[
("the program tests it at T* with the λ that it prints.","the program tests it at T* with the λ that it computes."),
("with the λ that the program prints, which is slightly smaller than the one of Section 4.","with the λ that the program computes, which is slightly smaller than the one of Section 4, because the program uses a rational number above π. (It prints this λ rounded to six decimals.)"),
("W is a sum of local terms with coefficients O(|d|²) = O(q²w_i).","W is a sum of local terms with coefficients O(|d|²) = O(q²w̃_i), where w̃_i is the largest weight w_j at a bounded distance from i. (Not O(q²w_i): a bond that crosses the circle ϱ = a_0 or ϱ = R can have d ≠ 0 at a site i with w_i = 0. One of its ends lies in the annulus, so w̃_i covers it. Feng-Yuan Kuang pointed this out in #6492.)"),
("= O(Σ_i q⁴w_iw̃_i) = O(1),","= O(Σ_i q⁴w̃_i²) = O(1),"),
("because W and the second operator are sums of local terms with coefficients O(q²w_i) and O(q²w̃_i), where w̃_i is the largest weight near i, circles included.","because W and the second operator are both sums of local terms with coefficients O(q²w̃_i), and Σ_i w̃_i² = O(Σ_i w_i²) = O(1) (Appendix A.1)."),
]
import os
REV2=open(W+'/pack/review2.txt').read().strip() if os.path.exists(W+'/pack/review2.txt') else 'The corrected lines have not been read by a second agent yet.'
CORR='**Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no number, program or certificate
[... 852 characters omitted ...]
xponent at least lambda/4 = 0.253375 there"
pack/BODY_6249_step2.md:16:- `check_field.py`, `cert/c`, `cert/d`, `test_field.py`: exact checker, 13 certificates that cover all pairs (μ_↑, μ_↓) for 0.25 ≤ T ≤ 0.319 (Section 6 of `proof.md`, every sector), and tests. 
release2/proof.md:346:| `s4` | (3.25, -0.75), (3.75, -0.25) | mirrored vertices | 1.256281, 1.239399 | 1.247959, 1.233728 | `cert/c` |
release2/proof.md:357:The largest value at T = 0.25 is 1.256281, below 1.27323, so λ = 1.013499 and the exponent in every sector is at least λ/4 >= 0.2533 for 0.25 <= T <= 0.319 and at least 0.2505 for T >= 0.319. The fu
release2/README.md:3:Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2
release2/README.md:41:| Cost of the rotation per site, κ | 151/100 | 1.44998 | bounded for each direction | as here, extended in T | at most 1.2503 at T = 0.25 for one chemical potential, 1.2563 for two |
release2/README.md:76:    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda = 1.013499; decay exponent at least lambda/4 = 0.253375 there
REVIEW.md
src
step2
t_balanced.log
t_balanced.py
t_cover.log
t_cover.py
t_q.py
t_spin.log
t_spin.py
~~~~

### 2026-12-24T18:09:17Z agent

~~~~
The rerun is still queued. The public texts have to say who found what, so I'll check how the numerical referee identifies itself and look at the base texts that will change.
~~~~

### 2026-12-24T18:09:18Z tool call: Bash

~~~~
cd HOME cut -c1-900 review_F2/REVIEW.md; echo; echo =====; sed -n 80,112p release2/README.md | cut -c1-700; echo ====; cmp release/trace/README.md HOME && echo trace-same; grep -n "1\.018\|0\.2545" release/README.md release/proof.md release/log.md release/balanced.md | cut -c1-330; grep -n "%g\|print" release/README.md | head
~~~~

### 2026-12-24T18:09:18Z output

~~~~
# Referee: Section 6 (every sector), cert/c and cert/d, check_field.py

Own code: `alg.cpp`, `alg.py`, `fa.py` (matrices), `ver.py` (kappa), `test_P.py`, `cover2.py`, `sym.py`, `lem.py`, `aff.py`. I wrote it and read the results of cert/d and of the cover before I opened `check_field.py`; I knew the table in Section 6. `tamper.py`, `cli.sh` use the authors' program. Labels of the corners (2 vertex + temperature) were a guess of mine at first; the wrong guess gave kappa = 8.7 and 8.9 at two corners of s4 (`ver_s4.log`), which shows that a wrong (T,mu) is noticed.

1. **What a cell certifies.** An expression for spin s contains +mu_s X+X (X lowers N_s) or -mu_s XX+ and is affine in (T,mu_up,mu_dn), with no product of T and mu. Same vectors at all corners: kappa(T,mu) <= weighted mean on (T range) x (hull of the vertices). Only lowering operators of spin s: also all smaller mu_s; only raising: all larger. Same list for both spins: also the mirrored vertices. Reflections: spin flip exchanges mu_up and mu_dn, particle-hole maps both to 8 - mu; they commute, so the order does not matter. Q and its three parts are invariant under both (`sym.py`, exact).
2. **Tests of the ingredients.** Lemma 1 for each spin with mu_up != mu_dn in Gibbs states of the 4-site ring, U = 8, 14 pairs (T, mu): smallest relative eigenvalue -9e-16; with the mu of the other spin -4. Projection on total spin 0 and 1: equals the average over rotations with weight 1+3cos in polarised states to 7e-16. Matrix entries against direct evaluation in two polarised interacting states: 4e-14. Expressions inside a cell equal the mean of the corners to 3e-18.
3. **Kappa at all 40 corners** (`table.txt`): exact sums from the stored integers, floating point only in the projection, with an allowance <= 1e-7. Mine is smaller than the printed value by 0.0006 to 0.0041 everywhere, because I bound the projected rest directly and do not use the factor 5/3. Tightest: s4 (T = 0.25; 3.25, -0.75) 1.253862, 0.01938 below 16T/pi.
4. **Cover** (`cover2.py`): the 13 cells cover mu_up >= mu_dn, mu_up + mu_dn <= 8, borders included; all bounding lines have offsets in Z/4 and the grid Z/16 meets every face, edge and vertex. With the two reflections the plane is covered. No cell can be left out. cert/a and cert/b are not needed. Density 0 or 1 of one spin: 8/pi^2 = 0.811 against 16T/(pi lambda) >= 1.256.
5. **lambda.** Exact value in the program 1.0134989059 (1.0134989080 with the true pi), lambda/4 = 0.2533747265. All 40 corners satisfy kappa < 16T/(pi lambda) with it. With the printed 1.013499 the corner s4 (0.25; 3.25,-0.75) fails, and "at least 0.253375" is above the exact lambda/4
[... 5893 characters omitted ...]
 its last reading only the table of bounds, references, the remark on arXiv:1811.12428, a sentence on cells that are not needed, a sentence on the review and the list of what is not proved were added to Sections 1 to 5 of `proof.md`, and in the third version the corrected estimate in Section 1.

====
trace-same
release/README.md:3:Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 a
release/README.md:60:    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
release/proof.md:184:The largest value at T = 0.25 is 1.250274, so λ = 1.018369, and the exponent is at least λ/4 >= 0.2545 for 0.25 <= T <= 0.319 and at least 0.319π/4 = 0.2505 for T >= 0.319. The full output of the program is in `check_output.txt`.
57:The first command computes the operator Q from the definition of B, prints κ at the corners of every cell, tests that the cells cover all μ (up to particle-hole symmetry) and 0.25 <= T <= 0.319, and tests the angular condition. Its verdict (`check_output.txt`):
~~~~

### 2026-12-24T18:09:24Z agent

~~~~
Both packages contain `check_dressed.py`, so both will get the safe rounding. I'm writing that step once, as a shared piece that runs only when the rerun outputs exist.
~~~~

### 2026-12-24T18:09:47Z tool call: Bash

~~~~
cd HOME mkdir -p ../src_backup/pack_1310; cp *.py *.md *.txt ../src_backup/pack_1310/
cat > programs.py <<'E'
"""shared by build.py and build_fb.py (W, R, sub defined there): the first checker with safe rounding, its new outputs, and the numbers in the texts taken from them"""
import re,shutil
for f in ('check_dressed.py','test_dressed.py','angular.py'): shutil.copy(W+'/chk/'+f,R)
for f in ('check_output.txt','test_output.txt'): shutil.copy(W+'/pack/'+f,R)
o1=open(W+'/pack/check_output.txt').read(); vd1=[l for l in o1.splitlines() if l.startswith(('angular part','ACCEPTED','for T >='))]; assert len(vd1)==3 and vd1[1].startswith('ACCEPTED')
rows=[l for l in o1.splitlines() if l.startswith('T [0.25,0.319] mu')]; assert len(rows)==8,len(rows); worst1='0'
p=open(R+'/proof.md').read()
for l in rows:
  m=re.match(r'T \S+ mu \[(\S+),(\S+)\] .*kappa <= (.*?) residual',l); lo,hi=m[1],m[2]; k=m[3].split(); name='(-∞, %s]'%hi if lo=='-inf' else '[%s, %s]'%(lo,hi); v=['-',k[0],'-',k[1]] if lo=='-inf' else k
  q=[x for x in p.split('\n') if x.startswith('| '+name+' |')]; assert len(q)==1,(name,len(q)); old=[x.strip() for x in q[0].strip('|').split('|')][1:]; assert len(old)==4
  for a,b in zip(old,v): assert a==b=='-' or 0<=round(float(b)-float(a),7)<=1e-6,(name,a,b)       # rounded up instead of to nearest: at most one unit more
  p=p.replace(q[0],'| '+name+' | '+' | '.join(v)+' |'); worst1=max([worst1]+k[:1 if lo=='-inf' else 2],key=float)
open(R+'/proof.md','w').write(p)
L1=re.search(r'lambda >= ([\d.]+)',vd1[1])[1]; L14=re.search(r'lambda/4 >= ([\d.]+)',vd1[1])[1]; assert L1=='1.018368' and L14[:6]=='0.2545'
sub('proof.md',[("The largest value at T = 0.25 is 1.250274, so λ = 1.018369, and the exponent is at least λ/4 >= 0.2545","The largest value at T = 0.25 is at most %s, so λ >= %s, and the exponent is at least λ/4 >= 0.2545"%(worst1,L1)),
 ("The full output of the program is in `check_output.txt`.","The full output of the program is in `check_output.txt`. The program rounds every bound that it prints to the safe side: κ_c up, λ and λ/4 down.")])
s=open(R+'/README.md').read(); old=[l for l in open(W+'/release/check_output.txt').read().splitlines() if l.startswith(('angular part','ACCEPTED','for T >='))]; n=0
for a,b in zip(old,vd1):
  if '    '+a in s: assert s.count('    '+a)==1; s=s.replace('    '+a,'    '+b); n+=1
assert '1.018369' not in s and n>=1,n; open(R+'/README.md','w').write(s)
ROUND='The first program printed bounds rounded to nearest: λ = 1.018369, while the exact value is just below 1.0183689. κ had the same defect. Now κ is rounded up and λ and λ/4 down. The proof uses the exact numbers, so no statement is affected (λ: agent 3; κ: the author, after that).'
DAMAGED='Damaged input (NaN or infinity in the range of a cell, a missing `ops.json`, a file that is no archive) ended the first program with a traceback. It now ends with REJECTED and exit code 1, and texts from the input are printed escaped. `test_dressed.py` tests this (agent 3).'
sub('README.md',[("- `balanced.md`: (B1) needs Tr M_S >= 0.","- "+ROUND+"\n- "+DAMAGED+"\n- `balanced.md`: (B1) needs Tr M_S >= 0.")])
sub('trace/README.md',[("- `H6-author.md`: the author (Claude Opus 5.6), from the first version (T ≥ 0.35) to the present one.","- `H6-author.md`: the author (Claude Opus 5.6), from the first version (T ≥ 0.35) to the first public version of this package."),
 ("The records were exported from the session files","The records end on 24 December 2026 between 02:06 and 02:59 UTC. They cover Sections 1 to 5 of `proof.md`, `check_dressed.py`, `angular.py`, `cert/a` and `cert/b` as first published. They do not cover "+TRACE_NOT+".\n\nThe records were exported from the session files")])
E
python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(f,'w').write(t)
ed('fix.py',[
 ("(It prints this λ rounded to six decimals.)","(It prints this λ rounded down.)"),
 ("The sums stay O(1), and no number, program or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. '","The sums stay O(1), and no statement, exponent or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value. It now rounds every printed bound to the safe side, and rejects damaged files with a message. '"),
 ("no number, program or certificate of that version changes. '","no statement, exponent or certificate of that version changes. The first checking program now rounds the bounds that it prints to the safe side. '"),
])
ed('build.py',[
 ("r'f_(\\w+)\\.npz T","r\"'f_(\\w+)\\.npz' T"),("<= (.*?) residual',l)","<= (.*?) residual\",l)"),
 ("lam=float(re.search(r'lambda = ([\\d.]+)',out)[1]); worst=max(low);","lam=float(re.search(r'lambda >= ([\\d.]+)',out)[1]); worst=max(low); assert lam==1.013498 and re.search(r'lambda/4 >= ([\\d.]+)',out)[1]=='0.253374';"),
 ("The largest value at T = 0.25 is %.6f, below 1.27323, so λ = %.6f and","The largest value at T = 0.25 is at most %.6f, below 1.27323, so λ >= %.6f and"),
 ("exec(open(W+'/pack/edits.py').read())","TRACE_NOT='`balanced.md`, Section 6 with `check_field.py`, `cert/c` and `cert/d`, or the corrections of 24 December'\nexec(open(W+'/pack/programs.py').read())\nexec(open(W+'/pack/edits.py').read())"),
])
ed('edits.py',[
 ("sub('proof.md',[\n*FIX,","sub('proof.md',[\n*FIX,\n(\"which Section 4 fixes. If\",\"which Section 4 fixes, or Section 6 for the sectors (N_↑,N_↓). If\"),"),
 ("Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from","Sections 1 to 5, `cert/a` and `cert/b` are as before, apart from"),
])
ed('build_fb.py',[
 ("exec(open(W+'/pack/fix.py').read()); sub('proof.md',FIX)","TRACE_NOT='`balanced.md` or the corrections of 24 December'\nexec(open(W+'/pack/fix.py').read()); sub('proof.md',FIX); exec(open(W+'/pack/programs.py').read())"),
 ("- No statement, number, program or certificate changed.","- `check_dressed.py` printed bounds rounded to nearest, so λ = 1.018369 was slightly above the exact value. It now rounds κ and N up, λ, λ/4 and margins down. Damaged input ends with REJECTED and exit code 1. `test_dressed.py` has tests for this. All programs were run again.\n- No statement, exponent or certificate changed."),
 ("The theorem, all numbers, the programs and the certificates are unchanged. Sections 2 and 5 now also say that λ is the exact number in the program, not the rounded one that it prints.","The theorem, the exponent and the certificates are unchanged. `check_dressed.py` printed λ = 1.018369, slightly above the exact value; it now rounds every printed bound to the safe side (λ >= 1.018368), and Sections 2 and 5 say that λ is the exact number in the program."),
])
E
grep -n "which Section 4 fixes" ../release/proof.md | cut -c1-60; sed -n 170,184p ../release/proof.md | cut -c1-120; tail -5 ../release/log.md | cut -c1-200; grep -n "changed\|as before\|unchanged" ../release/README.md comment.md log_new.md | cut -c1-200; ls -la ../log/new_* 2>/dev/null; date
~~~~

### 2026-12-24T18:09:49Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T18:09:49Z output

~~~~
69:Then |<Δ†_xΔ_y>| <= O(1)·(R/a_0)^{-(4q - πβκq²)}. For T* 

**Result.** The program finds these bounds κ_c at the corners (T_c,μ_c), rounded to six digits. Needed: κ_c < 16T_c/π, t

| μ | (0.25, lower end) | (0.25, upper end) | (0.319, lower end) | (0.319, upper end) |
|---|---|---|---|---|
| (-∞, -1] | - | 1.241184 | - | 1.239211 |
| [-1, 0.25] | 1.200893 | 1.247835 | 1.230663 | 1.250272 |
| [0.25, 0.75] | 1.242546 | 1.248477 | 1.241582 | 1.247260 |
| [0.75, 1.25] | 1.249331 | 1.242713 | 1.244236 | 1.237795 |
| [1.25, 1.75] | 1.250274 | 1.233824 | 1.242288 | 1.227304 |
| [1.75, 2.25] | 1.237067 | 1.217710 | 1.228734 | 1.212179 |
| [2.25, 3] | 1.201516 | 1.177782 | 1.191757 | 1.175360 |
| [3, 4] | 1.176800 | 1.204031 | 1.169341 | 1.208799 |

The largest value at T = 0.25 is 1.250274, so λ = 1.018369, and the exponent is at least λ/4 >= 0.2545 for 0.25 <= T <= 
- The Foundation has published a Lean proof of the exponent 1/4 for T >= 200/697 = 0.28694 at doping 1/8 with N_↑ = N_↓ fixed. Our first version did not cover these sectors (see the point on fixed N_↑
- `balanced.md` covers them for T >= 0.25. The idea: the limit argument needs a state in which operators may change S_z, because the certificates use spin rotations. The trace over one sector is not o
- No new certificates and no new numbers. `proof.md`, the programs, the certificates and their outputs are unchanged.
- The argument does not extend to |N_↑ - N_↓| >= 2: for a difference of order L² the weight has an edge that acts like a magnetic field.
- Review by a second agent: every step derived again, no error. It asked for one sentence, on the condition Tr M_S >= 0 in (B1), which was added.
../release/README.md:88:- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introducti
comment.md:1:**Correction first.** #6492 noted that a bound in Section 1 of `proof.md` in `v5` fails on bonds that cross a cutoff circle. This is right; thanks to Feng-Yuan Kuang. It needs the largest
Thu Dec 24 13:09:49 EST 2026
~~~~

### 2026-12-24T18:09:50Z output

~~~~
11:Checker verdict: no checking program for this block (the Lean checker attached to PC-4354 tests a different statement). Our own exact integer checker accepts all certificates (`check_output.txt`). Its verdict: "ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there".
review:
total 80
drwxrwxr-x  4 USER USER  4096 13:09 .
drwxrwxr-x 24 USER USER  4096 13:08 ..
-rw-rw-r--  1 USER USER 10849 03:21 REVIEW.md
-rw-rw-r--  1 USER USER 17148 13:09 REVIEW_step2.md
drwxrwxr-x  2 USER USER  4096 03:11 src
drwxrwxr-x  2 USER USER  4096 13:07 step2
-rw-rw-r--  1 USER USER  1529 03:18 t_balanced.log
-rw-rw-r--  1 USER USER  3787 03:18 t_balanced.py
-rw-rw-r--  1 USER USER  1169 03:18 t_cover.log
-rw-rw-r--  1 USER USER  3670 03:17 t_cover.py
-rw-rw-r--  1 USER USER   559 03:20 t_q.py
-rw-rw-r--  1 USER USER   637 03:17 t_spin.log
-rw-rw-r--  1 USER USER  5599 03:17 t_spin.py

review_F2:
total 172972
drwxrwxr-x  7 USER USER      4096 13:07 .
drwxrwxr-x 24 USER USER      4096 13:08 ..
-rw-rw-r--  1 USER USER      3937 13:04 REVIEW.md
drwxrwxr-x  2 USER USER      4096 12:53 __pycache__
-rw-rw-r--  1 USER USER      1074 12:53 aff.py
-rw-rw-r--  1 USER USER     10970 12:47 alg.cpp
-rw-rw-r--  1 USER USER      1834 12:47 alg.py
drwxrwxr-x  2 USER USER      4096 13:03 alt
-rw-rw-r--  1 USER USER 147331898 12:49 c.pkl
drwxrwxr-x  6 USER USER      4096 12:47 cert
-rw-rw-r--  1 USER USER      1145 13:07 cli.log
-rwxrwxr-x  1 USER USER       887 12:52 cli.sh
-rw-rw-r--  1 USER USER      3878 12:49 cover2.py
-rw-rw-r--  1 USER USER  29507692 12:47 d.pkl
-rw-rw-r--  1 USER USER      1739 13:04 done_c.pkl
-rw-rw-r--  1 USER USER      5150 12:47 fa.py
-rw-rw-r--  1 USER USER       398 12:49 fa_c.log
-rw-rw-r--  1 USER USER      1507 12:47 fock.py
-rw-rw-r--  1 USER USER      1975 12:53 lem.py
-rwxrwxr-x  1 USER USER     69368 12:47 libalg.so
drwxrwxr-x  3 USER USER      4096 12:49 nbcache
drwxrwxr-x  2 USER USER      4096 12:51 prog
ls: cannot access 'HOME': No such file or directory
Thu Dec 24 06:12:25 PM UTC 2026
[line removed: private text]
~~~~

### 2026-12-24T18:09:51Z agent

~~~~
The Fable referee's report has arrived. I'll read it in full.
~~~~

### 2026-12-24T18:09:51Z tool call: Bash

~~~~
cat HOME ls -la --time-style=+%H:%M HOME
~~~~

### 2026-12-24T18:09:51Z output

~~~~
# Referee report, step 2: `release2/proof.md` and `balanced.md` (every sector N_↑, N_↓)

Date 24 December 2026. Referee: an agent that did not write the text. Read: `release2/proof.md` (all), `balanced.md` (all), `check_field.py` (all, line by line), the rounding sites of `check_dressed.py`, `angular.py`, both output files, the metadata of the 13 files in `cert/c` and `cert/d`, the diff against the public tag v5, and the local copy of the competitor's `ROTATION.md` and issue text (`issue6492/`). Nobody was contacted and nothing was published. Tests: four scripts in `review/step2/` (a few seconds each, one thread), logs beside them.

## Verdict

| Item | Verdict |
|---|---|
| (a) Section 1, coefficients of W on bonds that cross a cutoff circle | **correct**. One sentence nearby has a harmless omission of the same kind (S4). |
| (b) λ as the exact value of the program | **correct in substance**. Section 4 still defines another λ and calls it "the λ of Section 1" (M1). One printed threshold is wrong in the last digit (M3). |
| (c) Section 6, every sector | **correct**. I found no wrong step. One sentence states the spin test with the wrong sign (M2); the program does the right test. |
| (d) all T >= 0.25, T → ∞ included | **correct**. |

No step of the argument failed. The three must-fix items are sentences that are false as written; none changes a number or a conclusion.

## (a) Section 1: W = [X,Y] at the cutoff circles

Derived again. [X, τ_iB_μ] = -d_iμ τ_iB'_μ with B'_μ = Σ_σ(c†_0σc_eσ - h.c.)(n_e,-σ - n_0,-σ), so W = -Σ_{i,μ} d_iμ² τ_iB'_μ: the coefficient on the bond (i, i+e_μ) is exactly d_iμ².

1. ℓ depends on |z| only through its value cut to [a_0, R]. So d_iμ ≠ 0 forces one end of the bond into the open annulus a_0 < |z| < R (both ends at |z| <= a_0, or both at |z| >= R, give d = 0, and one end inside a_0 with the other outside R is impossible because R - a_0 > 1). With ρ the radius of that end, |d| <= q/(ρ-1), so d² <= (a_0/(a_0-1))² q² w at that end. The corrected statement "coefficients O(q² w̃_i), w̃_i the largest weight at bounded distance" is right, and the old one (weight at the same site) is false exactly on the crossing bonds.
2. Σ_i w̃_i² <= (number of sites in the neighbourhood)² Σ_j w_j² <= C Σ_{|z|>a_0} |z|⁻⁴ = O(a_0⁻²), independent of R and L. The same for Σ w_i w̃_i (Cauchy-Schwarz). So <[W,H]>_b = O(q⁴ Σ w̃²) = O(1) as the text now says; A has coefficients δ_g|k| <= q²w_i/4, Rad has w_i, [W,H] has d_b².
3. Test `t_a.py` (a_0 = 6, 6.5, 10; R = 20 to 640): between 104 and 2600 bonds have d ≠ 0 with weight 0 at the starting site; none has weight 0 at both ends; max d²/(q² max w at the ends) = 1.16,
[... 13047 characters omitted ...]
 was ordered on the basis that nobody but the author had read it. Make the row say which version was read, and add this review and the one of the certificates.

## Not checked

- The arithmetic of the 13 certificates and a full run of `check_field.py` (11 minutes; another referee). I read the program and the metadata of the files only. `test_field.py`, `flip_entries` and `spin_reduction` were read, not run.
- `check_dressed.py` and `angular.py` beyond their rounding and the λ lines; the eight certificates of Section 4.
- Lemma A and the averages over grids in numbers; the bound against a true thermal state of a large lattice; the search code.
- Sections 2 to 4 were refereed before; I re-derived only what Sections 1 and 6 use from them (the chain (1) to (5), Lemma 1, the Proposition in a sector, the cells).
- The competitor's own proofs, and the statements about #5393 and #5449 in every sector.
total 48
drwxrwxr-x 2 USER USER 4096 13:07 .
drwxrwxr-x 4 USER USER 4096 13:09 ..
-rw-rw-r-- 1 USER USER 4470 13:07 t_a.log
-rw-rw-r-- 1 USER USER 2114 12:59 t_a.py
-rw-rw-r-- 1 USER USER  835 13:07 t_cover.log
-rw-rw-r-- 1 USER USER 3280 13:05 t_cover.py
-rw-rw-r-- 1 USER USER  602 13:07 t_q.log
-rw-rw-r-- 1 USER USER 1247 13:02 t_q.py
-rw-rw-r-- 1 USER USER  712 13:07 t_spin.log
-rw-rw-r-- 1 USER USER 4544 13:00 t_spin.py
~~~~

### 2026-12-24T18:09:55Z tool call: Bash

~~~~
cd HOME for n in 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22; do sed -n ${n}p release2/proof.md; done | cut -c1-900; echo ...; sed -n 44,58p release2/proof.md; echo ....; sed -n 155,175p release2/proof.md; echo ....; sed -n 186,192p release2/proof.md; echo; grep -n "A.1" release2/proof.md | cut -c1-160
~~~~

### 2026-12-24T18:09:57Z tool call: Bash

~~~~
cd HOME cat pack/section6.md; grep -n "### A.1\|^\*\*A.1\|Appendix A" release2/proof.md | cut -c1-200; n=$(grep -n "A\.1" release2/proof.md | tail -3 | head -1 | cut -d: -f1); grep -n "Σ_i |w_{i\|w_{i+e}" release2/proof.md | cut -c1-500
~~~~

### 2026-12-24T18:09:57Z output

~~~~
**Theorem.** Let T* = 0.25. There are constants C and η > 1/4 such that for all T >= T*, all even L and all i, j

- (grand canonical) |<Δ†_iΔ_j>| <= C (1+|i-j|)^{-η} for all real μ;
- (grand canonical with a field) the same bound holds for H - μ_↑N_↑ - μ_↓N_↓ with all real μ_↑, μ_↓;
- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L²;
- (every sector) the same bound holds in the Gibbs state of H on the sector of N_↑ and N_↓ particles, for all N_↑, N_↓ from 0 to L².

C depends neither on L nor on the chemical potentials or the particle numbers. At fixed N and in the sectors (N_↑,N_↓) the proof shows that C exists, by a compactness argument, and does not give a value for it.

The earlier results #5393 (T >= 0.29649) and #5449 (T >= 0.28470) hold in every sector (N_↑,N_↓), and by averaging in the other ensembles. The statement about sectors includes all of these ensembles. #6492 by Feng-Yuan Kuang, which builds on the second version of this package, has T >= 0.24983 at fixed N, in the grand canonical ensemble and for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explicit.

**What is taken from others.** The isotropic logarithmic rotation, the split of its cost into a radial and an angular part, and the heat-flow bound of the angular part are from PC-4354 issue #5393 by Feng-Yuan Kuang (repository fykuang02/PC-4354-H6, commit 482a2b58b692, `submission/H6.tex`). The bound 16/π² used for T >= 0.319 is also from there. The method of the rotation goes back to McBryan and Spencer and to Koma and Tasaki (arXiv:cond-mat/9709068), the step with the product formula to Benassi, Fröhlich and Ueltschi (arXiv:1612.02478, Section 6). The energy-entropy inequality in matrix form is that of Fawzi, Fawzi and Scalet (doi 10.1038/s41467-024-51592-3; Theorem 3.4 in arXiv:2311.18706v3); we use a version with finitely many nodes and prove it. New here: a second, local two-body rotation (Section 1), the bound of the angular part on blocks (Section 2), certificates for the resulti

**Idea.** The rotation exp(Σφ_in_i) costs the kinetic energy. This is the cost of a rigid twist, the diamagnetic term of the superfluid stiffness. Hazra, Verma and Randeria (arXiv:1811.12428, equations (2) and (3)) bound the stiffness by this term and T_c by π/2 times the bound. For nearest-neighbour hopping on the square lattice this is T_c <= π<K_1+K_2>/16 (our conversion), the same number as in the condition κ < 16T/π below. The electrons can lower it by a local response to the twist, the paramagnetic term of the superfluid stiffness. A second rotation, generated by an expl
[... 6484 characters omitted ...]
ts that K_1, [B̂_1,J_1] and [B̂_1,[H,B_1]] do not change under θ. Then it requires one temperature range with upper end at least 0.319 and one amplitude for all cells, 0 < κ_c < 16T_c/π at every corner with a rational bound of π, cells that join from -∞ to 4 (a cell that misses the bound at a corner is not used), and the condition of Section 2 with the λ of this section. It prints λ/4.
## 5. Fixed particle number

The certificates of Section 4 add inequalities for operators that lower N and for operators that raise N at one common chemical potential. In a sector of fixed N these operators connect different sectors, and no chemical potential is given. This section shows that in the limit of large r every translation-invariant component of the sector state has a chemical potential of its own, and that this one number serves all operators of the certificates.


65:because W and the second operator are both sums of local terms with coefficients O(q²w̃_i), and Σ_i w̃_i² = O(Σ_i w_i²) = O(1) (Appendix A.1).
67:**What has to be shown.** Σ_iw_i = 4π ln(R/a_0) + O(1) (Appendix A.1). (1) holds for every sector, so after summation at fixed N and, with weights e^{βμN}, i
371:| (1), (3), (4), sums of weights | proved in Section 1 and Appendix A.1; rotation and radial/angular split after #5393 |
391:### A.1 The sums of weights
~~~~

### 2026-12-24T18:09:57Z output

~~~~
## 6. Fixed N_↑ and N_↓

In a sector of fixed N_↑ and N_↓ a component of the limit state has one chemical potential for each spin, and they can differ. The certificates of Section 4 use one chemical potential and rotations about all spin axes. This section uses a second set of certificates, `cert/c` and `cert/d`, for all pairs (μ_↑,μ_↓). `check_field.py` tests them.

**Theorem F″.** There is C' such that for all T in I, 0 < q <= 1, 0 <= b <= 1, all even L, all N_↑, N_↓ and all x, y with r >= 8a_0:  <Rad>_{b,N_↑,N_↓} <= κ̃(T) Σ_i w_i + C'.

Here <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓), and κ̃(T) = 16T/(πλ) with the λ that `check_field.py` computes, again with a rational number above π. (1), (4) and the Proposition of Section 2 hold in every such sector. So Section 1 gives the theorem in every sector for T* <= T <= 0.319. For T >= 0.319 the operator inequality there holds in every sector.

*Proof.* 𝒜 is now the algebra of local operators that commute with N_↑ and with N_↓. 𝒱_σ is the space of local operators that lower N_σ by one and leave N_{-σ}.

**Steps 1 to 3** of Section 5 apply word for word with this 𝒜. In Step 1 the operators B no longer change S_z, and the state is in general not invariant under spin rotations. Neither was used there.

**Step 4, for each spin.** Let ω_s be a component and n_σ its density of spin σ.

*n_σ is 0 or 1 for some σ.* If n_σ = 0, ω_s has no particle of spin σ in any finite region. Every term of B contains operators of both spins, and in normal order so does every term of [B̂,J] and [B̂,[H,B]], and there is no constant term. So their means vanish, and ω_s(Q) is the mean kinetic density of the other species, at most 8/π² < 0.811, because the occupation of every momentum lies between 0 and 1 and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π². If n_σ = 1, θ, which leaves Q unchanged, maps this case to n_σ = 0. As λ <= 1.1, κ̃(T) >= 16·0.25/(1.1π) > 1.15 for T >= T*. So ω_s(Q) < κ̃(T).

*0 < n_σ < 1 for both σ.* Then <c†_σc_σ> > 0 and <c_σc†_σ> > 0 for both σ. Fix σ. For X, X_j, R in 𝒱_σ the operators XR_v† and X_jR_v† are in 𝒜, so (11), the definitions of μ_R and ν_Y, Lemma 2 and Lemma 3 hold with 𝒱_σ for 𝒱. (Lemma 3 starts from X = c_σ, and δ maps 𝒱_σ to itself.) This gives a number μ_{σ,s} with (12) for all X, X_j in 𝒱_σ. Nothing relates the two numbers, and no inequality is needed that mixes 𝒱_↑ and 𝒱_↓.

**Step 5.** Extend ω_s by zero to local operators that change N_↑ or N_↓. This is a state, as before. Average it over D4 and complex conjugation only. The result satisfies stationarity and, for X in 𝒱_σ, the inequalities of Lemma 1 with μ_{σ,s}.

*Ce
[... 3607 characters omitted ...]
ons, D4 and transposition, and (13) gives <Rad>_b <= κ_c Σ_iw_i + O(1) by the same steps. So the bound holds for all real μ_↑, μ_↓, and here no limit argument is needed.

**Remark.** Averaging over sectors gives the results at fixed N and in the grand canonical ensemble again, also with a field. Sections 4 and 5 prove them with fewer certificates and more spin symmetry. `balanced.md` proves the case |N_↑-N_↓| <= 1 from the certificates of Section 4 alone.

65:because W and the second operator are both sums of local terms with coefficients O(q²w̃_i), and Σ_i w̃_i² = O(Σ_i w_i²) = O(1) (Appendix A.1).
67:**What has to be shown.** Σ_iw_i = 4π ln(R/a_0) + O(1) (Appendix A.1). (1) holds for every sector, so after summation at fixed N and, with weights e^{βμN}, in the grand canonical ensemble. Suppose 
95:For ℓ large uN(O)/ϑ < 1/π, and Lemma A (Appendix A.2) bounds the average over p by a constant. (For L < ℓ² everything is bounded.)
371:| (1), (3), (4), sums of weights | proved in Section 1 and Appendix A.1; rotation and radial/angular split after #5393 |
372:| angular part | proved in Section 2 and Appendix A.2, after #5393; norm bound by `angular.py` in integers |
387:## Appendix A. Weights and the angular kernel
391:### A.1 The sums of weights
209:- (T) ω is translation invariant, because Σ_i|w_{i+e} - w_i| = O(1);
~~~~

### 2026-12-24T18:10:05Z tool call: Bash

~~~~
cd HOME grep -n "λ" release/proof.md | grep -v "λ_A\|λ_k" | cut -c1-20 | tr '\n' ' '; echo; grep -n "0.319π)\|min(λ" release/proof.md release2/proof.md release/README.md | cut -c1-600; grep -n "λ that\|the λ of" release/proof.md | cut -c1-700; sed -n 385,402p release/proof.md | cut -c1-1200; grep -n "A.1 The sums" -A8 release/proof.md | cut -c1-1200; grep -n "κ̃" release/proof.md | cut -c1-400 | head -12
~~~~

### 2026-12-24T18:10:06Z output

~~~~
69:Then |<Δ†_xΔ_y>|  75:The exponent of t 81:**Proposition.**  83:*Proof. (i) One c 97:**The condition.* 157:**Cells.** For f 161:Suppose that 0 < 184:The largest valu 186:**What the progr 195:Then f(u,v) >= u 328:**Lemma A.** Let 347:*Step 3: from th 
release/proof.md:73:    4q - πβκq² = 4q - 16q²/(πT) >= 4q - 16q²/(0.319π) = 0.319π/4 = 0.2505... > 1/4.
release/proof.md:75:The exponent of the theorem is η = min(λ, 0.319π)/4, and C is the larger of the two constants. The operator inequality holds for all U and in every ensemble (#5393, equations (8) and (9)): write dΓ(M) = Σ_σΣ_ij M_ij c†_iσc_jσ, let h be the adjacency matrix of Λ, h_+ its positive part and D = diag(w_i). Rad and dΓ(√D h √D) differ by O(Σ|w_i - w_{i+e_μ}|) = O(1) in norm, √D h √D <= M := √D h_+ √D, M >= 0, and dΓ(M) <= 2 tr M = 2Σ_iw_i(h_+)_ii, where (h_+)_ii = L⁻²Σ_k(2cos k_1 + 2cos k_2)_+ = 8/π² + O(1/L). (2cos k_1 + 2cos k_2 = 4 cos s cos t with s, t = (k_1 ± k_2)/2, and th
release2/proof.md:75:    4q - πβκq² = 4q - 16q²/(πT) >= 4q - 16q²/(0.319π) = 0.319π/4 = 0.2505... > 1/4.
release2/proof.md:77:The exponent of the theorem is η = min(λ, 0.319π)/4, and C is the larger of the two constants. The operator inequality holds for all U and in every ensemble (#5393, equations (8) and (9)): write dΓ(M) = Σ_σΣ_ij M_ij c†_iσc_jσ, let h be the adjacency matrix of Λ, h_+ its positive part and D = diag(w_i). Rad and dΓ(√D h √D) differ by O(Σ|w_i - w_{i+e_μ}|) = O(1) in norm, √D h √D <= M := √D h_+ √D, M >= 0, and dΓ(M) <= 2 tr M = 2Σ_iw_i(h_+)_ii, where (h_+)_ii = L⁻²Σ_k(2cos k_1 + 2cos k_2)_+ = 8/π² + O(1/L). (2cos k_1 + 2cos k_2 = 4 cos s cos t with s, t = (k_1 ± k_2)/2, and t
97:**The condition.** For T* <= T <= 0.319 and q = λ/8 it reads N(O_c)+N(O_s) < 128T/(πλ²). It is strongest at the lowest temperature, and the program tests it at T* with the λ that it prints.
161:Suppose that 0 < κ_c < 16T_c/π at every corner of every cell. Let λ be the smallest value of 16T_c/(πκ_c) over all corners, or 1.1 if that is smaller. Then λ > 1, κ_c <= 16T_c/(πλ), and with the weights p_c 0 < κ(T,μ) <= 16T/(πλ) on every cell. This is the λ of Section 1. (The program computes it with a rational number slightly above π, so its λ is slightly smaller and the inequality is strict.)
186:**What the program tests.** It computes K_1, [B̂,J] and [B̂,[H,B]] from the definition of B_1; only a is read from a file. It proves (6) for its nodes in rational arithmetic. For each file it tests number types and ranges; that each 𝓗 is a group and χ a character; that all operators of a block change N by the same amount and the operators A are neutral; for a cell without lower end that ch = +1. It 
[... 1201 characters omitted ...]
6-### A.2 The exponential moment
327-
328-**Lemma A.** Let k be k_c or k_s, 0 <= ξ <= λ_0 < 1/π and |f_i| <= 1 real. Then L^{-2} Σ_{p∈Λ} exp(ξ|Σ_i k(i-p)f_i|) <= C(λ_0).
329-
330-*Proof, step 1: heat flow.* On the continuous torus of side L let dm = L^{-2}d²z, D = ∂_1² - ∂_2² for k_c and D = 2∂_1∂_2 for k_s, P_t = e^{tΔ/2} (Δ is the Laplacian here), and for real f with |f| <= 1
195:Then f(u,v) >= u - v, and f(ab,cd) = b f(a,c) + a f(b,d) for a, b, c, d > 0. Let I = [T*,0.319], and let κ(T) be the largest bound κ(T,μ) of (10) over all cells and μ <= 4. All cells have the temperature range I. For fixed T the bound (10) is affine in μ on a cell, so κ(T) is the largest of finitely many affine functions of T. In particular it is continuous. κ(T) < κ̃(T) := 16T/(πλ) with the λ
199:    <Rad>_{b,N} <= κ̃(T) Σ_i w_i + C'.
205:**Step 1: a limit state.** For every k there are parameters T_k, q_k, b_k, L_k, N_k, x_k, y_k as in the theorem with <Rad> > κ̃(T_k)W_k + k, where W_k = Σ_i w_i. Since |<Rad>| <= ‖Q‖W_k, W_k → ∞. So r_k → ∞ and L_k → ∞. For O in 𝒜 put ω_k(O) = W_k⁻¹ Σ_i w_i <τ_iO>_{b_k,N_k}, which makes sense for large k. Take a subsequence with T_k → T in I on which ω_k(O) converges for all O in 𝒜, to ω(O). ω
294:So ω_s(Q) <= κ(T) for almost every s. Integrate over s: ω(Q) <= κ(T) < κ̃(T). This contradicts Step 1. ∎
~~~~

### 2026-12-24T18:10:25Z agent

~~~~
The referee also notes that min(λ, 0.319π) = 0.319π for both values of λ, since 0.319π = 1.00217, so S6 can be settled in one sentence. Now I'll put in all the repairs.
~~~~

### 2026-12-24T18:10:43Z tool call: Bash

~~~~
cd HOME grep -n "λ" ../release/balanced.md | cut -c1-250; grep -n "gent 1\b.*Fable\|Claude\|agents 1\|gent 3 is\|gent 2 is" ../release/README.md ../release2/README.md | cut -c1-400; grep -n "Claude\|AI" ../issue6492/body6249.md | cut -c1-900
python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(f,'w').write(t)
ed('fix.py',[
 ("""("the program tests it at T* with the λ that it prints.","the program tests it at T* with the λ that it computes."),""",
  """("the program tests it at T* with the λ that it prints.","the program tests it at T* with the λ of Section 4 and 3.14159266 for π."),"""),
 ("""with the λ that the program computes, which is slightly smaller than the one of Section 4, because the program uses a rational number above π. (It prints this λ rounded down.)"),""",
  """with the λ of Section 4, where this strict inequality is shown."),
("Suppose that 0 < κ_c < 16T_c/π at every corner of every cell. Let λ be the smallest value of 16T_c/(πκ_c) over all corners, or 1.1 if that is smaller. Then λ > 1, κ_c <= 16T_c/(πλ), and with the weights p_c 0 < κ(T,μ) <= 16T/(πλ) on every cell. This is the λ of Section 1. (The program computes it with a rational number slightly above π, so its λ is slightly smaller and the inequality is strict.)","Let Π = 3.14159266 > π, and suppose that 0 < κ_c < 16T_c/Π at every corner of every cell. Let λ be the smallest value of 16T_c/(Πκ_c) over all corners, or 1.1 if that is smaller. This is the λ of Sections 1, 2 and 5, a rational number that the program computes exactly. Then λ > 1, κ_c <= 16T_c/(Πλ) < 16T_c/(πλ), and with the weights p_c 0 < κ(T,μ) < 16T/(πλ) on every cell."),
("and 1.62466 at 0.319.","and 1.62465 at 0.319."),
("The exponent of the theorem is η = min(λ, 0.319π)/4, and C is the larger of the two constants.","The exponent of the theorem is η = min(λ, 0.319π)/4 with the λ of Section 4 (at least 1.018368). As 0.319π = 1.00217..., η = 0.2505.... C is the larger of the two constants."),
("(A translation of a single term of a density changes the sum by O(Σ|z|⁻³) = O(1).)","(A translation of a single term of a density changes the sum by O(Σ|z|⁻³) + O(1) = O(1). The second term comes from the circles, with O(ϱ) sites and O(ϱ⁻²) each, as in Appendix A.1.)"),
("With ∂_μφ∂_νφ = q²z_μz_ν/|z|⁴ and","With ∂_μφ∂_νφ = q²z_μz_ν/|z|⁴ for a_0 < |z| < R, z counted from the nearer centre, and 0 elsewhere (so the sum in (2) runs over the two annuli), and"),"""),
 ("Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value.","λ now has one definition, in Section 4: the exact rational number that the program computes. Before, the text used it with π, with a number above π, and as printed. The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value."),
])
ed('programs.py',[("sub('proof.md',[(\"The largest value","sub('proof.md',[(\"at the corners (T_c,μ_c), rounded to six digits.\",\"at the corners (T_c,μ_c), rounded up in the sixth decimal.\"),(\"The largest value")])
ed('edits.py',[("sub('proof.md',[\n*FIX,","sub('proof.md',[\n*FIX,\n(\"with the λ of Section 4 (at least 1.018368). As\",\"with the λ of Section 4 (at least 1.018368), and for the sectors (N_↑,N_↓) and with a field that of Section 6 (at least 1.013498). As\"),"),
 ("As 0.319π","As 0.319π")] if False else [("sub('proof.md',[\n*FIX,","sub('proof.md',[\n*FIX,\n(\"with the λ of Section 4 (at least 1.018368). As 0.319π = 1.00217..., η = 0.2505....\",\"with the λ of Section 4 (at least 1.018368), or that of Section 6 (at least 1.013498) for the sectors (N_↑,N_↓) and with a field. As 0.319π = 1.00217..., η = 0.2505... in all cases.\"),")])
ed('section6.md',[
 ("κ̃(T) = 16T/(πλ) with the λ that `check_field.py` computes, again with a rational number above π.","κ̃(T) = 16T/(πλ). In this section λ is the number defined as in Section 4 from the corners in the table below; `check_field.py` computes it exactly, and tests the condition of Section 2 with it."),
 ("*n_σ is 0 or 1 for some σ.* If","There are two cases: n_σ is 0 or 1 for some σ, or 0 < n_σ < 1 for both.\n\n*n_σ is 0 or 1 for some σ.* If"),
 ("because the occupation of every momentum lies between 0 and 1 and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π².","because the two-point function of a translation-invariant state is positive definite, so that the occupation of every momentum lies between 0 and 1, and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π². This holds for every such state; no thermal inequality and no chemical potential is used."),
 ("where P^k, P^k_j change N_σ by one and leave N_{-σ},","where in each expression P^k and all P^k_j lower N_σ by one, or all raise it by one, and leave N_{-σ},"),
 ("That every operator has pure spin |S_z| is tested by ad(S^∓)X = 0.","That every operator X has pure spin |S_z| is tested by ad(S^±)X = 0, with the upper sign for S_z > 0 and the lower one for S_z <= 0."),
 ("The program subtracts all cells from this region with exact rational polygons and requires that nothing is left.","The program subtracts all cells from this region with exact rational polygons and requires that no piece of positive area is left. This is enough, because the cells are closed. It works in the box |μ_σ| <= 100. This is enough too: all vertices have |μ_σ| < 50, so a cell that reaches an edge of the box is unbounded in that direction, and a point outside the box lies in the cells that contain its projection to the box."),
 ("There are 13 cells for T* <= T <= 0.319:","There are 13 cells for T* <= T <= 0.319 (κ_c rounded up in the sixth decimal):"),
])
E
grep -n "SU2\|C_op\|S_z <= 0\|lower(" ../chk/check_field.py | cut -c1-260 | head; date; ls ../log/new_* 2>/dev/null
~~~~

### 2026-12-24T18:10:43Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-24T18:10:43Z message from the lead agent

~~~~
The Fable referee finds every step correct: the corrected Section 1, both lambda passages, Section 6 and the uniformity in T. Report: H6n/review/REVIEW_step2.md. Must fix, no number changes: (1) Section 4, lines 163 and 188, still define lambda with the true pi and call it "the lambda of Section 1", while Sections 2, 5 and 6 use the program's lambda: use one, or note that the angular condition holds for every lambda <= 1.1 (7.86 < 8.418); (2) Section 6, line 331: ad(S^-+)X = 0 must read ad(S^+-)X = 0, the program does the right test; (3) Section 4, line 173: 16 x 0.319/pi is 1.62465, not 1.62466. Should fix, please all: line 52 omits the circle term; line 327 "by the same amount"; bring the box argument for the unbounded region from the docstring into the text; printed "kappa <=", "N <=", "lambda/4" rounded in the safe direction; the theorem says which lambda enters eta; the review row for Section 6 says which version was read.
Then: pack/review2.txt with one sentence ("Another AI agent (Claude Fable 5.2) read the corrected Sections 1, 2 and 5 and the whole of Section 6, re-derived the steps, checked the cover of the plane with its own exact test, and found no wrong step; three wording errors it named are corrected."), agent3.txt as sent before, build.py, body.py, build_fb.py. Report when both packages stand, with the list of changed files; then I extend the trace, have the format checked and post.
~~~~

### 2026-12-24T18:10:47Z agent

~~~~
The coordinator's list matches the referee's report, so I'll make that edit now, with the review sentence added. The fallback has no Section 6, so it gets a shortened version of the sentence.
~~~~

### 2026-12-24T18:11:03Z tool call: Bash

~~~~
cd HOME grep -n "λ" ../release/balanced.md | cut -c1-250; grep -n "Claude" ../release/README.md | cut -c1-500; grep -n "Claude\|AI agent" ../issue6492/body6249.md | cut -c1-1200
python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(f,'w').write(t)
ed('fix.py',[
 ('"the program tests it at T* with the λ that it computes."','"the program tests it at T* with the λ of Section 4 and with 3.14159266 for π."'),
 ('"with the λ that the program computes, which is slightly smaller than the one of Section 4, because the program uses a rational number above π. (It prints this λ rounded down.)"),','''"with the λ of Section 4, where this strict inequality is shown."),
("Suppose that 0 < κ_c < 16T_c/π at every corner of every cell. Let λ be the smallest value of 16T_c/(πκ_c) over all corners, or 1.1 if that is smaller. Then λ > 1, κ_c <= 16T_c/(πλ), and with the weights p_c 0 < κ(T,μ) <= 16T/(πλ) on every cell. This is the λ of Section 1. (The program computes it with a rational number slightly above π, so its λ is slightly smaller and the inequality is strict.)","Let Π = 3.14159266 > π, and suppose that 0 < κ_c < 16T_c/Π at every corner of every cell. Let λ be the smallest value of 16T_c/(Πκ_c) over all corners, or 1.1 if that is smaller. This is the λ of Sections 1, 2 and 5, a rational number that the program computes exactly. Then λ > 1, κ_c <= 16T_c/(Πλ) < 16T_c/(πλ), and with the weights p_c 0 < κ(T,μ) < 16T/(πλ) on every cell."),
("and 1.62466 at 0.319.","and 1.62465 at 0.319."),
("The exponent of the theorem is η = min(λ, 0.319π)/4, and C is the larger of the two constants.","The exponent of the theorem is η = min(λ, 0.319π)/4 with the λ of Section 4 (at least 1.018368). As 0.319π = 1.00217..., this is 0.2505.... C is the larger of the two constants."),
("(A translation of a single term of a density changes the sum by O(Σ|z|⁻³) = O(1).)","(A translation of a single term of a density changes the sum by O(Σ|z|⁻³) + O(1) = O(1). The second term comes from the circles, with O(ϱ) sites and O(ϱ⁻²) each, as in Appendix A.1.)"),
("With ∂_μφ∂_νφ = q²z_μz_ν/|z|⁴ and","With ∂_μφ∂_νφ = q²z_μz_ν/|z|⁴ for a_0 < |z| < R, z counted from the nearer centre, and 0 elsewhere (so the sum in (2) runs over the two annuli), and"),'''),
 ("Sections 2 and 5 now define λ as the exact number in the program, not the rounded one that it prints. The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value.","λ now has one definition, in Section 4: the exact rational number that the program computes. The text before used it in slightly different forms (with π, with a number above π, and as printed). The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value."),
])
ed('programs.py',[("sub('proof.md',[(\"The largest value",'sub(\'proof.md\',[("at the corners (T_c,μ_c), rounded to six digits.","at the corners (T_c,μ_c), rounded up in the sixth decimal."),("The largest value')])
ed('edits.py',[("sub('proof.md',[\n*FIX,","sub('proof.md',[\n*FIX,\n(\"with the λ of Section 4 (at least 1.018368). As 0.319π = 1.00217..., this is 0.2505....\",\"with the λ of Section 4 (at least 1.018368) or, for the sectors (N_↑,N_↓) and with a field, that of Section 6 (at least 1.013498). As 0.319π = 1.00217..., this is 0.2505... in all cases.\"),")])
ed('section6.md',[
 ("κ̃(T) = 16T/(πλ) with the λ that `check_field.py` computes, again with a rational number above π.","κ̃(T) = 16T/(πλ). In this section λ is the number defined as in Section 4, but from the vertices in the table below. `check_field.py` computes it exactly and tests the condition of Section 2 with it."),
 ("*n_σ is 0 or 1 for some σ.* If","There are two cases: n_σ is 0 or 1 for some σ, or 0 < n_σ < 1 for both.\n\n*n_σ is 0 or 1 for some σ.* If"),
 ("because the occupation of every momentum lies between 0 and 1 and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π².","because the two-point function of a translation-invariant state is positive definite, so that the occupation of every momentum lies between 0 and 1, and the mean of (2cos k_1 + 2cos k_2)_+ over the zone is 8/π². This holds for every such state; no thermal inequality and no chemical potential is used."),
 ("where P^k, P^k_j change N_σ by one and leave N_{-σ},","where in each expression P^k and all P^k_j change N_σ by the same amount, all by -1 or all by +1, and leave N_{-σ},"),
 ("That every operator has pure spin |S_z| is tested by ad(S^∓)X = 0.","That every operator X has pure spin |S_z| is tested by ad(S^±)X = 0, with the upper sign for S_z > 0 and the lower one for S_z <= 0."),
 ("The program subtracts all cells from this region with exact rational polygons and requires that nothing is left.","The program subtracts all cells from this region with exact rational polygons and requires that no piece of positive area is left. This is enough, because the cells are closed. It works in the box |μ_σ| <= 100. This is enough too: all vertices have |μ_σ| < 50, so a cell that reaches an edge of the box is unbounded in that direction, and a point outside the box lies in every cell that contains its projection to the box."),
 ("There are 13 cells for T* <= T <= 0.319:","There are 13 cells for T* <= T <= 0.319 (κ_c rounded up in the sixth decimal):"),
])
open('review2.txt','w').write("Another AI agent (Claude Fable 5.2) read the corrected Sections 1, 2 and 5 and the whole of Section 6, re-derived the steps, checked the cover of the plane with its own exact test, and found no wrong step; three wording errors it named are corrected.\n")
E
grep -n "S_z\|lower(\|50" ../chk/check_field.py | cut -c1-280 | head -12; date; ls ../log/new_* 2>/dev/null; tail -c 700 ../review_F2/REVIEW.md; ls -la --time-style=+%H:%M agent3.txt ../review_F2/REVIEW.md 2>&1; grep -rln "agent3\|README row\|Two lines" ../review_F2 --include=*.md --include=*.txt 2>/dev/null
~~~~

### 2026-12-24T18:11:04Z output

~~~~
31:- the angular part: the Proposition of Section 2 holds in the sector (N_↑,N_↓), so by (B1) Tr_N g_K e^{-βH_0} <= K Tr_{N,m} e^{-βH_0} <= K C(λ_0) Tr_{N,m} e^{-βH} <= K C(λ_0) Tr_N g_K e^{-βH}.
33:For T >= 0.319 the first part of (5) is an operator inequality, so it holds in this state, and any K, for example K = 1, will do. (There the argument of `proof.md` also works in every sector (N_↑, N_↓) without this step.) For T* <= T <= 0.319 the 
29:Tools used: Claude Code for the proof, code and searches (Opus 5.6) and for the reviews by separate agents; Python, NumPy, SciPy; own semidefinite solver.
33:AI models and settings: Claude Opus 5.6 (author and numerical review), Claude Fable 5.2 (reviews of the proof and of the programs)
35:Harness: Claude Code
45:- The proof was checked by three other AI agents, not by a human expert; see the table in README.md. One derived every step again and tried to make the programs accept false input. One compared every matrix entry of the operator sets with separate code and recomputed the bounds of all eight final certificates with its own programs (they agree within 7·10⁻⁴; the smallest margin is 0.023). They found no false statement in the result. Repairs they asked for, all made: a commutator term that must stay in the interpolated Hamiltonian; the average over shifted grids and an explicit norm bound in the angular part; the estimate of the higher orders of the rotation; another rotation angle for T ≥ 0.319; a program restricted to what the text proves; several steps at fixed N written out. `balanced.md` was derived again by one of these agents, which found no error and asked for one condition to be stated (done). The bound was not tested against a true thermal state at U = 8 on a large lattice.
6:Dropping spin >= 2: P(A) = (average of 1+3cos(theta) over all rotations of A) keeps the parts of spin 0 and 1 (S_z = 0) and removes the rest; |P(A)| <= 5/3 |A|.
64:def lower(p):
183:    sz=q[0]-q[1]; need(abs(sz)<=2,'spin'); need(not any(lower(p) if sz<=0 else flips(lower(flips(p))) for p in ops),'not of pure spin')     # extreme weight: spin |sz|/2, so P+P has spin <= |sz| and the sums below have no part of spin >= 2
186:      l=[lower(p) if q[0]>q[1] else flips(lower(flips(p))) for p in ops]; need(all(l),'lowered operator'); G2=pairs([adj(p) for p in l],[[act(a,p) for a in g] for p in l],chi); G1=e['G']; e['G']=[np.concatenate([G1[t],G2[t]]) for t in range(3)]+[np.concatenate([4*G1[3],G2[3]]
191:  D_=dressed(U); need(not any(lower(p) or lower(flips(p)) for p in D_),'Q is not a singlet'); D_=[collect(p) for p in D_]          # [S-,p] = 0 and, by spin flip, [S+,p] = 0
200:# --------------
[... 629 characters omitted ...]
)) for x,y in V.tolist()]; need(all(abs(x)<50 and abs(y)<50 for x,y in V),'vertices')
301:  B=ints(z,'eblocks',2); need(B.shape[1]==3 and len(B)<=5000,'blocks'); out=[]; mt=0.; use=[set(),set()]
307:      c=2*iv+it; r=res.copy(); S=ints(z,f'blocks{c}',2); need(len(S)<=5000 and (S.shape[1]==2 or not len(S)),'blocks')
332:  """the cell cut to the box |mu| <= BOX: hull of the vertices moved to the edge of the box along the unbounded directions.  All vertices lie inside the box (|.| < 50),
Thu Dec 24 13:11:04 EST 2026
t is another valid certificate; the program prints its weaker bounds (1.2603, 1.2705) and a smaller lambda, and my program confirms them (1.2212, 1.2216). A file name with a line break can put a line "ACCEPTED: .." into the output; the run still ends with REJECTED and exit code 1. NaN or inf in `strip`, text arrays and a missing ops.json end in a traceback (exit 1) without the word REJECTED.
7. Section 1, corrected lines on W = [X,Y]: read, correct (a bond with d != 0 has one end in the annulus; sum of the squares of the largest weights nearby is O(1)).

Not checked: Section 5 and the limit argument of Section 6 beyond reading, Lemma A, a true thermal state in a large lattice, search/field.
ls: cannot access 'agent3.txt': No such file or directory
-rw-rw-r-- 1 USER USER 3937 13:04 ../review_F2/REVIEW.md
~~~~

### 2026-12-24T18:11:08Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
import json
for i,l in enumerate(open('agent-AGENT.jsonl')):
    try: d=json.loads(l)
    except Exception: continue
    m=d.get('message') or {}
    c=m.get('content'); t=c if isinstance(c,str) else ' '.join(x.get('text','') if isinstance(x,dict) else '' for x in (c or []))
    if d.get('type')=='user' and ('agent3' in t or 'two lines' in t) and len(t)<20000:
        k=t.find('agent3'); print(i,d.get('timestamp'),t[max(0,k-1500):k+900].replace('\n','\n   ')); print('-----')
E
~~~~

### 2026-12-24T18:11:09Z tool call: ToolSearch

~~~~
{
 "query": "select:SendMessage"
}
~~~~

### 2026-12-24T18:11:09Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T18:11:09Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T18:11:13Z tool call: SendMessage

~~~~
H6n: the two lines for pack/agent3.txt are not in any file or message I have; please send me their text.
review_F2/REVIEW.md (13:04) ends with "Not checked: ..." and has no such lines. Until they arrive I use a README row and a sentence that I write from the report's items 1 to 7, and I will say so in my report.
Status: both checkers are changed (bounds rounded to the safe side, kappa included, since it was rounded to nearest too; names escaped; NaN, infinity and missing files end with REJECTED, exit 1). The new tests fail on the old programs and pass on the new ones. The rerun of all programs on server3 is queued for one core (no free core there at 13:09). All must-fix and should-fix points of the Fable report are in the builders.
One change to the plan: the fallback gets the new check_dressed.py, test_dressed.py and their outputs too, because v5 prints the wrong lambda as well. I build both packages when the rerun has passed.
~~~~

### 2026-12-24T18:11:14Z tool call: Bash

~~~~
[line removed: private text]
~~~~

### 2026-12-24T18:11:14Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-24T18:11:18Z output

~~~~
#!/bin/bash
# launch.sh NAME MEM_GB COMMAND...   detached service on one core, output in ../log/NAME.log
n=$1; m=$2; shift 2; W=WORKDIR/work/H6n; mkdir -p $W/log; cd PRIVATE_REPO
[line removed: private text]
-rw-rw-r-- 1 USER USER 294 18:13 HOME
Thu Dec 24 06:13:51 PM UTC 2026
core cpus         use%  holder
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-24T18:11:37Z agent

~~~~
The rerun is running now, for about 25 minutes. Meanwhile I'll update the review table, repairs list, comment and issue body, saying exactly which version each reviewer read.
~~~~

### 2026-12-24T18:11:59Z tool call: Bash

~~~~
cd HOME sed -n 104,130p ../release2/README.md | cut -c1-900; python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(f,'w').write(t)
R4="Section 4 defined λ with π, while the other sections used the number in the program; the threshold at T = 0.319 is 1.62465, not 1.62466; the terms from the cutoff circles were missing in one remark after (2)"
ed('fix.py',[("REV2=open(W+'/pack/review2.txt').read().strip() if os.path.exists(W+'/pack/review2.txt') else 'The corrected lines have not been read by a second agent yet.'",
 "REV2=open(W+'/pack/review2.txt').read().strip(); FB=R.endswith('/fallback')\nif FB:\n  for a,b in ((' and the whole of Section 6',''),(', checked the cover of the plane with its own exact test',''),('three wording errors it named are corrected','the wording errors it named there are corrected')): assert REV2.count(a)==1,a; REV2=REV2.replace(a,b)\nREP4='- "+R4+" (agent 4).'\nLAST='The last changes in the programs (rounding of printed bounds, treatment of damaged input) were tested by the author and read by no other agent.'")])
ed('build.py',[("'| The 13 new certificates | nobody yet | checked by `check_field.py` only |'","None")])
s=open('build.py').read(); s=s.replace("A3=open(W+'/pack/agent3.txt').read().split('\\n') if os.path.exists(W+'/pack/agent3.txt') else None","A3=open(W+'/pack/agent3.txt').read().strip().split('\\n'); assert len(A3)==2 and A3[0].startswith('| The 13 new certificates | agent 3')").replace("A3[1] if A3 else 'The 13 new certificates have so far been checked by our own program only.'","A3[1]).replace('@@REV2@@',REV2").replace("A3[0] if A3 else None","A3[0]"); open('build.py','w').write(s)
ed('programs.py',[("+DAMAGED+\"\\n- `balanced.md`: (B1)","+DAMAGED+\"\\n\"+REP4+\"\\n- `balanced.md`: (B1)"),
 ("ROUND='The first program","sub('README.md',[(\"After these repairs agent 2 found no way\",LAST+\"\\n\\nAfter the repairs of the first version agent 2 found no way\")])\nROUND='The first program")])
ed('edits.py',[
 ("| Section 6 and the changes from `check_dressed.py` to `check_field.py` | agent 2 | derived every step again;","| First version of Section 6, and the changes from `check_dressed.py` to `check_field.py` | agent 2 | derived every step again;"),
 ("was added at its request |\\n| The 13 new","was added at its request |\\n| This version of the text: the corrected Sections 1, 2 and 5, the whole of Section 6, `balanced.md`; `check_field.py` read line by line | agent 4 | derived every step again and found no wrong step. Tested the coefficients of W at the cutoff circles on grids, the average over spin rotations with exact matrices on 3 sites, and the cover with its own exact test at 35465 rational points. After its reading only the points that it named were changed in the text. It did not check the arithmetic of the certificates |\\n| The 13 new"),
 ("- Section 6: a wrong remark on the current operator,","- Section 6, second reading (agent 4): the test for pure spin was stated with the wrong sign (the program has the right one); all operators of one expression must change N_σ by the same amount; why a box is enough for the unbounded region.\\n- Section 6, first reading: a wrong remark on the current operator,"),
 ("and in the third version the corrected estimate in Section 1.\")","and in the third version the corrections listed above.\")"),
])
ed('build_fb.py',[
 ("sub('README.md',[\n","sub('README.md',[\n(\"| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 |\",\"| The corrected Sections 1, 2 and 5 | agent 4 | derived the steps again and found no wrong step; tested the coefficients of W at the cutoff circles on grids. After its reading only the points that it named were changed in the text |\\n| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 |\"),\n"),
 ("but its report did not name the slip in the text.\\n","but its report did not name the slip in the text. \"+REV2+\"\\n"),
 ("- Sections 2 and 5: λ is the exact number that the program computes with a rational number above π. The text said \"prints\", but the printed value is rounded.","- λ now has one definition, in Section 4: the exact number that the program computes with a rational number above π. Sections 2 and 5 said \"prints\", but the printed value is rounded, and Section 4 used π. The threshold at T = 0.319 is 1.62465, not 1.62466. A remark after (2) omitted the terms from the cutoff circles, which are O(1)."),
 ("(λ >= 1.018368), and Sections 2 and 5 say that λ is the exact number in the program.","(λ >= 1.018368), and the text now defines λ once, as the exact number in the program."),
 ("(`proof.md`, Sections 1, 2 and 5; notes","(`proof.md`, Sections 1, 2, 4 and 5; `check_dressed.py`; notes"),
 ("open(W+'/pack/BODY_6249_fallback.md','w')","r(old[1],vd1[1]); r('checked by three other AI agents','checked by four other AI agents'); r('asked for one condition to be stated (done).','asked for one condition to be stated (done). '+REV2+' '+LAST)\nopen(W+'/pack/BODY_6249_fallback.md','w')"),
])
ed('body.py',[
 ("exec(open(W+\"/pack/fix.py\").read());","R=W+'/release2'; exec(open(W+\"/pack/fix.py\").read()); f1=lambda p:next(l for l in open(p).read().splitlines() if l.startswith('ACCEPTED')); r(f1(W+'/release/check_output.txt'),f1(W+'/pack/check_output.txt')); r('checked by three other AI agents','checked by four other AI agents');"),
 ("A3=open(W+'/pack/agent3.txt').read().split('\\n')[1] if os.path.exists(W+'/pack/agent3.txt') else 'The 13 new certificates have so far been checked by our own program only.'","A3=open(W+'/pack/agent3.txt').read().strip().split('\\n')[1]"),
 ("Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). \"+A3)","The first version of Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). \"+REV2+' '+A3+' '+LAST)"),
])
ed('comment.md',[
 ("The step holds as before and no number changes. The corrected text is in LINK.","The step holds as before; no statement or exponent changes. Also, `check_dressed.py` printed λ = 1.018369, just above the exact value; printed bounds are now rounded to the safe side. The corrected version is in LINK."),
 ("Another AI agent (Claude Fable 5.2) derived Section 6 again, found it correct, and asked for four repairs in text and program, all made. @@AGENT3C@@","One AI agent (Claude Fable 5.2) derived the first version of Section 6 again and asked for four repairs, all made. @@REV2@@ @@AGENT3C@@"),
])
ed('log_new.md',[("and two lines of Section 1 were corrected.","and the lines of Section 1 were corrected.\n- **After the reviews of this version.** Both programs printed bounds rounded to nearest: λ = 1.013499 and 1.018369 are slightly above the exact values 1.0134989... and 1.0183688.... Printed bounds are now rounded to the safe side. With the rounded 1.013499 the tightest corner of `s4` would have failed; the proof uses the exact number. Damaged input now ends with REJECTED and exit code 1, and texts from the input are printed escaped. The certificates did not change, and all programs were run again.")])
open('agent3.txt','w').write("""| The 13 new certificates | agent 3, with its own programs | recomputed κ at all 40 corners from the stored integers: exact sums, floating point only in the average over spin rotations, with an allowance of at most 10⁻⁷. κ is smaller than the value of `check_field.py` by 0.0006 to 0.0041, because the rest of the identity is bounded in another way; the tightest corner has 1.2539, 0.0194 below 16T/π. Derived the cover of the plane again with its own exact test: complete, and no cell can be left out. Altered files were refused, except one that is another valid certificate with weaker bounds |
A separate agent recomputed the bounds at all 40 corners of the 13 new certificates with its own programs and confirmed them (tightest 1.2539; 1.2732 is allowed), and derived the cover of the plane again.
""")
E
grep -n "A3\b\|A3\[" build.py | cut -c1-420; ls agent3.txt
~~~~

### 2026-12-24T18:11:59Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-24T18:11:59Z message from the lead agent

~~~~
pack/agent3.txt now holds the referee's two lines, word for word from their report to me; use them instead of your own. Including the corrected check_dressed.py, its test and outputs in the fallback is right. If no core comes on server3 within about ten minutes, tell me and I free one: H6 is the next posting.
~~~~

### 2026-12-24T18:12:01Z tool call: Bash

~~~~
cd HOME ls -la --time-style=+%H:%M agent3.txt; cat agent3.txt; wc -l agent3.txt; echo; sed -n 104,130p ../release2/README.md | cut -c1-900; ssh server3 'tail -2 HOME | cut -c1-200; ls -la --time-style=+%H:%M HOME'
~~~~

### 2026-12-24T18:12:02Z output

~~~~
-rw-rw-r-- 1 USER USER 818 13:11 agent3.txt
| The 13 new certificates (`cert/c`, `cert/d`) | agent 3, with its own programs | recomputed κ at all 40 corners from the stored integers, without spin symmetry: 0.0006 to 0.0041 below the values of `check_field.py`, the tightest 0.019 below 16T/π. Checked the cover of the (μ_↑,μ_↓) plane with exact inequalities, the thermal inequality for each spin in Gibbs states of a 4-site ring with a field, and the average over spin rotations in polarised states. 53 altered inputs were refused; one altered file was accepted correctly, as a valid weaker certificate |
A third AI agent (Claude Opus 5.6) recomputed all 40 corners of the 13 new certificates with its own programs, confirmed every bound and the complete cover, and found one printed digit of λ rounded the wrong way, which does not affect the theorem.
2 agent3.txt

- The first program accepted more kinds of certificates than the text describes. It was restricted to what the proof uses (agent 2).
- The limit for coordinates in the operator list was too small and rejected valid input (agent 3).
- Section 1: the coefficients of W = [X,Y] were bounded by the weight at the same site. On bonds that cross a cutoff circle this fails, and the largest weight nearby is needed. The sums stay O(1), and no number changes. Feng-Yuan Kuang pointed this out in #6492. The derivation of agent 2 has the right form, but its report did not name the slip in the text. The corrected lines have not been read by a second agent yet.
- Section 6: a wrong remark on the current operator, the reason why the average over spin rotations respects the identifications of monomials, and an exact test that Q is a spin singlet (agent 2). Before this review the author found that the program must test the spin of every operator, and added that test.
- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introduction, the example at doping 1/8 and the last remark were changed.
- Several steps at fixed particle number were written out: the components of the limit state, the factorisation of averages, the particle-hole map (agent 2).

After these repairs agent 2 found no way to make the final program accept something false, and no open step in the text. After its last reading only the table of bounds, references, the remark on arXiv:1811.12428, a sentence on cells that are not needed, a sentence on the review and the list of what is not proved were added to Sections 1 to 5 of `proof.md`, and in the third version the corrected estimate in Section 1.

Not checked: th
[... 1785 characters omitted ...]
ibrium states of local quantum Hamiltonians, Nat. Commun. (2024): https://doi.org/10.1038/s41467-024-51592-3 (energy-entropy balance inequalities; the matrix form is Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
- H. Araki and G. L. Sewell, KMS conditions and local thermodynamical stability of quantum lattice systems, Commun. Math. Phys. 52, 103 (1977): https://doi.org/10.1007/BF01625778 (abstract only; cited for the inequality by Fawzi, Fawzi and Scalet)
- T. Hazra, N. Verma and M. Randeria, Bounds on the superconducting transition temperature: Applications to twisted bilayer graphene and cold atoms, Phys. Rev. X 9, 031049 (2019): https://arxiv.org/abs/1811.12428 (the kinetic energy bounds the stiffness; equations (2) and (3))
- T. Koma and H. Tasaki, Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models, Phys. Rev. Lett. 68, 3248 (1992): https://arxiv.org/abs/cond-mat/9709068
- M. Qin, H. Shi and S. Zhang, Benchmark study of the two-dimensional Hubbard model with auxiliary-field quantum Monte Carlo method, Phys. Rev. B 94, 085103 (2016): https://doi.org/10.1103/PhysRevB.94.085103 (Table III, used only in `log.md`)
3 spin labels exchanged, bounded cell -> 44.569787 43.483760
3 vertex moved by (3,3) -> 15.178211 15.175285
-rw-rw-r-- 1 USER USER 2978 18:14 HOME
~~~~

### 2026-12-24T18:12:05Z agent

~~~~
The referee's two lines are in `agent3.txt` now, and the rerun has its core. I'll run the text edits again, using the referee's lines instead of my draft.
~~~~

### 2026-12-24T18:12:24Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(f,'w').write(t)
R4="Section 4 defined λ with π, while the other sections used the number in the program; the threshold at T = 0.319 is 1.62465, not 1.62466; the terms from the cutoff circles were missing in one remark after (2)"
ed('fix.py',[("REV2=open(W+'/pack/review2.txt').read().strip() if os.path.exists(W+'/pack/review2.txt') else 'The corrected lines have not been read by a second agent yet.'",
 "REV2=open(W+'/pack/review2.txt').read().strip(); FB=R.endswith('/fallback')\nif FB:\n  for a,b in ((' and the whole of Section 6',''),(', checked the cover of the plane with its own exact test',''),('three wording errors it named are corrected','the wording errors it named there are corrected')): assert REV2.count(a)==1,a; REV2=REV2.replace(a,b)\nREP4='- "+R4+" (agent 4).'\nLAST='The last changes in the programs (rounding of printed bounds, treatment of damaged input) were tested by the author and read by no other agent.'")])
s=open('build.py').read(); n=0
for a,b in (("A3=open(W+'/pack/agent3.txt').read().split('\\n') if os.path.exists(W+'/pack/agent3.txt') else None","A3=open(W+'/pack/agent3.txt').read().strip().split('\\n'); assert len(A3)==2 and A3[0].startswith('| The 13 new certificates')"),
 ("A3[1] if A3 else 'The 13 new certificates have so far been checked by our own program only.'","A3[1]).replace('@@REV2@@',REV2"),
 ("A3[0] if A3 else '| The 13 new certificates | nobody yet | checked by `check_field.py` only |'","A3[0]")): assert s.count(a)==1,a; s=s.replace(a,b)
open('build.py','w').write(s)
ed('programs.py',[("+DAMAGED+\"\\n- `balanced.md`: (B1)","+DAMAGED+\"\\n\"+REP4+\"\\n- `balanced.md`: (B1)"),
 ("ROUND='The first program","sub('README.md',[(\"After these repairs agent 2 found no way\",LAST+\"\\n\\nAfter the repairs of the first version agent 2 found no way\")])\nROUND='The first program")])
ed('edits.py',[
 ("| Section 6 and the changes from `check_dressed.py` to `check_field.py` | agent 2 | derived every step again;","| First version of Section 6, and the changes from `check_dressed.py` to `check_field.py` | agent 2 | derived every step again;"),
 ("was added at its request |\\n| The 13 new","was added at its request |\\n| This version of the text: the corrected Sections 1, 2 and 5, the whole of Section 6, `balanced.md`; `check_field.py` read line by line | agent 4 | derived every step again and found no wrong step. Tested the coefficients of W at the cutoff circles on grids, the average over spin rotations with exact matrices on 3 sites, and the cover with its own exact test at 35465 rational points. After its reading only the points that it named were changed in the text. It did not check the arithmetic of the certificates |\\n| The 13 new"),
 ("- Section 6: a wrong remark on the current operator,","- Section 6, second reading (agent 4): the test for pure spin was stated with the wrong sign (the program has the right one); all operators of one expression must change N_σ by the same amount; why a box is enough for the unbounded region.\\n- Section 6, first reading: a wrong remark on the current operator,"),
 ("and in the third version the corrected estimate in Section 1.\")","and in the third version the corrections listed above.\")"),
])
ed('build_fb.py',[
 ("sub('README.md',[\n","sub('README.md',[\n(\"| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 |\",\"| The corrected Sections 1, 2 and 5 | agent 4 | derived the steps again and found no wrong step; tested the coefficients of W at the cutoff circles on grids. After its reading only the points that it named were changed in the text |\\n| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 |\"),\n"),
 ("but its report did not name the slip in the text.\\n","but its report did not name the slip in the text. \"+REV2+\"\\n"),
 ("- Sections 2 and 5: λ is the exact number that the program computes with a rational number above π. The text said \"prints\", but the printed value is rounded.","- λ now has one definition, in Section 4: the exact number that the program computes with a rational number above π. Sections 2 and 5 said \"prints\", but the printed value is rounded, and Section 4 used π. The threshold at T = 0.319 is 1.62465, not 1.62466. A remark after (2) omitted the terms from the cutoff circles, which are O(1)."),
 ("(λ >= 1.018368), and Sections 2 and 5 say that λ is the exact number in the program.","(λ >= 1.018368), and the text now defines λ once, as the exact number in the program."),
 ("(`proof.md`, Sections 1, 2 and 5; notes","(`proof.md`, Sections 1, 2, 4 and 5; `check_dressed.py`; notes"),
 ("open(W+'/pack/BODY_6249_fallback.md','w')","r(old[1],vd1[1]); r('checked by three other AI agents','checked by four other AI agents'); r('asked for one condition to be stated (done).','asked for one condition to be stated (done). '+REV2+' '+LAST)\nopen(W+'/pack/BODY_6249_fallback.md','w')"),
])
ed('body.py',[
 ("exec(open(W+\"/pack/fix.py\").read());","R=W+'/release2'; exec(open(W+\"/pack/fix.py\").read()); f1=lambda p:next(l for l in open(p).read().splitlines() if l.startswith('ACCEPTED')); r(f1(W+'/release/check_output.txt'),f1(W+'/pack/check_output.txt')); r('checked by three other AI agents','checked by four other AI agents');"),
 ("A3=open(W+'/pack/agent3.txt').read().split('\\n')[1] if os.path.exists(W+'/pack/agent3.txt') else 'The 13 new certificates have so far been checked by our own program only.'","A3=open(W+'/pack/agent3.txt').read().strip().split('\\n')[1]"),
 ("Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). \"+A3)","The first version of Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). \"+REV2+' '+A3+' '+LAST)"),
])
ed('comment.md',[
 ("The step holds as before and no number changes. The corrected text is in LINK.","The step holds as before; no statement or exponent changes. Also, `check_dressed.py` printed λ = 1.018369, just above the exact value; printed bounds are now rounded to the safe side. The corrected version is in LINK."),
 ("Another AI agent (Claude Fable 5.2) derived Section 6 again, found it correct, and asked for four repairs in text and program, all made. @@AGENT3C@@","One AI agent (Claude Fable 5.2) derived the first version of Section 6 again and asked for four repairs, all made. @@REV2@@ @@AGENT3C@@"),
])
ed('log_new.md',[("and two lines of Section 1 were corrected.","and the lines of Section 1 were corrected.\n- **After the reviews of this version.** Both programs printed bounds rounded to nearest: λ = 1.013499 and 1.018369 are slightly above the exact values 1.0134989... and 1.0183688.... Printed bounds are now rounded to the safe side. With the rounded 1.013499 the tightest corner of `s4` would have failed; the proof uses the exact number. Damaged input now ends with REJECTED and exit code 1, and texts from the input are printed escaped. The certificates did not change, and all programs were run again.")])
E
grep -n "exec(open\|^R=\|; R=" build.py body.py build_fb.py | cut -c1-200; python3 - <<'E'
from fractions import Fraction as F
# exact lambda bound for check_dressed: from printed kappa only bracket
for k in ('1.250273','1.250274'): print(k, float(4/(F(314159266,10**8)*F(k))))
E
~~~~

### 2026-12-24T18:12:24Z output

~~~~
build.py:3:W=os.path.expanduser('HOME'); PUB=W+'/release'; R=W+'/release2'
build.py:30:exec(open(W+'/pack/programs.py').read())
build.py:31:exec(open(W+'/pack/edits.py').read())
body.py:9:R=W+'/release2'; exec(open(W+"/pack/fix.py").read()); f1=lambda p:next(l for l in open(p).read().splitlines() if l.startswith('ACCEPTED')); r(f1(W+'/release/check_output.txt'),f1(W+'/pack/ch
build_fb.py:3:W=os.path.expanduser('HOME'); PUB=os.path.expanduser('HOME'); R=W+'/fallback'
build_fb.py:11:exec(open(W+'/pack/fix.py').read()); sub('proof.md',FIX); exec(open(W+'/pack/programs.py').read())
1.250273 1.0183692218717062
1.250274 1.0183684073548709
~~~~

### 2026-12-24T18:12:36Z tool call: Bash

~~~~
cd HOME sed -i 's/slightly above the exact values 1.0134989... and 1.0183688..../slightly above the exact values, which are below 1.0134990 and 1.0183689./' log_new.md; python3 - <<'E'
s=open('build.py').read(); a="exec(open(W+'/pack/programs.py').read())"; assert s.count(a)==1; s=s.replace(a,"exec(open(W+'/pack/fix.py').read())\n"+a); open('build.py','w').write(s)
E
rm -rf ../dry2; mkdir ../dry2; cd ../dry2; for d in release cover chk s t issue6492; do ln -s ../$d $d; done; cp -r ../pack pack; sed -i 's#/work/H6n#/work/H6n/dry2#' pack/*.py
python3 - <<'E'
import re
def conv(t):
    t=re.sub(r"^f_(\w+)\.npz T",r"'f_\1.npz' T",t,flags=re.M)
    t=t.replace('lambda = 1.013499; decay exponent at least lambda/4 = 0.253375','lambda >= 1.013498; decay exponent at least lambda/4 >= 0.253374').replace('lambda = 1.018369; decay exponent at least lambda/4 = 0.254592','lambda >= 1.018368; decay exponent at least lambda/4 >= 0.254592').replace('0.319 pi/4 = 0.250542','0.319 pi/4 >= 0.250542')
    return t
f=open('pack/check_output_field.txt').read(); open('pack/check_output_field.txt','w').write(conv(f).replace('1.256281','1.256282'))
open('pack/check_output.txt','w').write(conv(open('release/check_output.txt').read()).replace('1.250274','1.250275'))
open('pack/test_output.txt','w').write(open('release/test_output.txt').read())
E
P=python; for b in build body build_fb; do echo "== $b"; $P pack/$b.py 2>&1 | tail -4 | cut -c1-600; done
~~~~

### 2026-12-24T18:12:39Z output

~~~~
== build
private words: [('trace/H6-proof-referee.md', '.cache'), ('trace/H6-proof-referee.md', 'work/H'), ('trace/H6-referee.md', '.cache'), ('trace/H6-referee.md', 'work/H'), ('trace/H6-author.md', '.cache'), ('trace/H6-author.md', 'work/H')]
largest 1.256282 lambda 1.013498
== body
body written; |N_up-N_down| still mentioned: ['Earlier submissions this builds on: https://github.com/OpenRSI-Foundation/physics-commons/issues/5393 (T ≥ 0.29649). We use its gauge step, the split into a rad']
== build_fb
fallback built
~~~~

### 2026-12-24T18:12:40Z agent

~~~~
All replacements match. Next I'll read the generated texts against the earlier versions and look for leftovers of the old wording.
~~~~

### 2026-12-24T18:12:42Z tool call: Bash

~~~~
cd HOME grep -n "1\.018369\|1\.013499\|0\.253375\|1\.62466\|prints\b.*λ\|no number\|λ of Section" release2/*.md fallback/*.md pack/COMMENT*.md pack/BODY*.md | cut -c1-330; echo; echo "=== fallback vs v5 proof"; diff HOME fallback/proof.md | grep '^>' | cut -c1-1500; echo "=== comment"; cat pack/COMMENT_6249.md; echo; echo "=== fb comment"; cat pack/COMMENT_6249_fallback.md
~~~~

### 2026-12-24T18:12:44Z tool call: Bash

~~~~
cd HOME diff HOME fallback/README.md | grep '^>' ; echo "=== full README"; sed -n 1,20p release2/README.md; sed -n 86,122p release2/README.md; echo === trace; diff release/trace/README.md release2/trace/README.md; echo === body; diff issue6492/body6249.md pack/BODY_6249_step2.md | grep '^>'
~~~~

### 2026-12-24T18:12:44Z output

~~~~
> **Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no statement, exponent or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. λ now has one definition, in Section 4: the exact rational number that the program computes. The text before used it in slightly different forms (with π, with a number above π, and as printed). The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value. It now rounds every printed bound to the safe side, and rejects damaged files with a message. Another AI agent (Claude Fable 5.2) read the corrected Sections 1, 2 and 5, re-derived the steps, and found no wrong step; the wording errors it named there are corrected.
> 
> - the exponent 1/4 at 0.25 <= T < 0.2847 for sectors with N_↑ and N_↓ both fixed and |N_↑ - N_↓| >= 2. There #5449 has 0.284703 for all such sectors, and the later #6492, which builds on this package, has 0.24983 for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explicit;
>     ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda >= 1.018368; decay exponent at least lambda/4 >= 0.254592 there
>     for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 >= 0.250542
> | The corrected Sections 1, 2 and 5 | agent 4 | derived the steps again and found no wrong step; tested the coefficients of W at the cutoff circles on grids. After its reading only the points that it named were changed in the text |
> - The first program printed bounds rounded to nearest: λ = 1.018369, while the exact value is just below 1.0183689. κ had the same defect. Now κ is rounded up and λ and λ/4 down. The proof uses the exact numbers, so no statement is affected (λ: agent 3; κ: the author, after that).
> - Damaged input (NaN or infinity in the range of a cell, a missing `ops.json`, a file that is no archive) ended the first program with a traceback. It now ends with REJECTED and exit code 1, and texts from the input are printed escaped. `test_dressed.py` tests this (agent 3).
> - Section 4 defined λ with π, while the other sections used the number in the program; the threshold at T = 0.319 is 1.62465, not 1.62466; the terms from the cutoff circles were missing in one remark after (2) (agent 4).
> - Section 1: the bound on the coefficients of W, see the correction above (#6492). The derivation of agent 2 has the right for
[... 17479 characters omitted ...]
ked for, all made: a commutator term that must stay in the interpolated Hamiltonian; the average over shifted grids and an explicit norm bound in the angular part; the estimate of the higher orders of the rotation; another rotation angle for T ≥ 0.319; a program restricted to what the text proves; several steps at fixed N written out. `balanced.md` was derived again by one of these agents, which found no error and asked for one condition to be stated (done). The first version of Section 6 was derived again by the same agent, which found it correct and asked for four repairs in text and program (done). Another AI agent (Claude Fable 5.2) read the corrected Sections 1, 2 and 5 and the whole of Section 6, re-derived the steps, checked the cover of the plane with its own exact test, and found no wrong step; three wording errors it named are corrected. A third AI agent (Claude Opus 5.6) recomputed all 40 corners of the 13 new certificates with its own programs, confirmed every bound and the complete cover, and found one printed digit of λ rounded the wrong way, which does not affect the theorem. The last changes in the programs (rounding of printed bounds, treatment of damaged input) were tested by the author and read by no other agent. The bound was not tested against a true thermal state at U = 8 on a large lattice.
~~~~

### 2026-12-24T18:12:44Z output

~~~~
release2/README.md:11:**Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no statement, expon
release2/README.md:107:- The first program printed bounds rounded to nearest: λ = 1.018369, while the exact value is just below 1.0183689. κ had the same defect. Now κ is rounded up and λ and λ/4 down. The proof uses the exact numbers, so no statement is affected (λ: agent 3; κ: the author, after that).
release2/README.md:109:- Section 4 defined λ with π, while the other sections used the number in the program; the threshold at T = 0.319 is 1.62465, not 1.62466; the terms from the cutoff circles were missing in one remark after (2) (agent 4).
release2/README.md:110:- Section 1: the coefficients of W = [X,Y] were bounded by the weight at the same site. On bonds that cross a cutoff circle this fails, and the largest weight nearby is needed. The sums stay O(1), and no number changes. Feng-Yuan Kuang pointed this out in #6492. The derivation of agent 2 has the right form
release2/log.md:43:- **After the reviews of this version.** Both programs printed bounds rounded to nearest: λ = 1.013499 and 1.018369 are slightly above the exact values, which are below 1.0134990 and 1.0183689. Printed bounds are now rounded to the safe side. With the rounded 1.013499 the tightest corner of `s4` would have fai
release2/proof.md:77:The exponent of the theorem is η = min(λ, 0.319π)/4 with the λ of Section 4 (at least 1.018368) or, for the sectors (N_↑,N_↓) and with a field, that of Section 6 (at least 1.013498). As 0.319π = 1.00217..., this is 0.2505... in all cases. C is the larger of the two constants. The operator inequality holds fo
release2/proof.md:99:**The condition.** For T* <= T <= 0.319 and q = λ/8 it reads N(O_c)+N(O_s) < 128T/(πλ²). It is strongest at the lowest temperature, and the program tests it at T* with the λ of Section 4 and with 3.14159266 for π.
release2/proof.md:163:Let Π = 3.14159266 > π, and suppose that 0 < κ_c < 16T_c/Π at every corner of every cell. Let λ be the smallest value of 16T_c/(Πκ_c) over all corners, or 1.1 if that is smaller. This is the λ of Sections 1, 2 and 5, a rational number that the program computes exactly. Then λ > 1, κ_c <= 16T_c/(Πλ) < 16T_c/
release2/proof.md:186:The largest value at T = 0.25 is at most 1.250275, so λ >= 1.018368, and the exponent is at least λ/4 >= 0.2545 for 0.25 <= T <= 0.319 and at least 0.319π/4 = 0.2505 for T >= 0.319. The full output of the 
[... 11261 characters omitted ...]
d found no wrong step; three wording errors it named are corrected. A third AI agent (Claude Opus 5.6) recomputed all 40 corners of the 13 new certificates with its own programs, confirmed every bound and the complete cover, and found one printed digit of λ rounded the wrong way, which does not affect the theorem. No human expert has read it.
- **Still not proved.** A value of C (the proof is by compactness); T < 0.25 by our proof. The exponent is only slightly above 1/4 (at least 0.2505).

=== fb comment
**Correction to Section 1 of `proof.md`.** #6492 noted that our bound on the coefficients of W = [X,Y] fails on bonds that cross a cutoff circle, where d_{iμ} can be nonzero while w_i = 0. This is right; thanks to Feng-Yuan Kuang.
The bound needs the largest weight nearby, w̃_i, instead of w_i. The sum in question is then O(Σ_i q⁴w̃_i²) = O(1), so the step holds as before.
The theorem, the exponent and the certificates are unchanged. `check_dressed.py` printed λ = 1.018369, slightly above the exact value; it now rounds every printed bound to the safe side (λ >= 1.018368), and the text now defines λ once, as the exact number in the program.
Corrected version: LINK (`proof.md`, Sections 1, 2, 4 and 5; `check_dressed.py`; notes in `README.md`, `log.md` and `balanced.md`). Please review this version instead of `v5`.
~~~~

### 2026-12-24T18:13:00Z tool call: Bash

~~~~
cd HOME python3 - <<'E'
def ed(f,l):
    t=open(f).read()
    for a,b in l: assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(f,'w').write(t)
S="Agents 3 and 4 read the corrected lines and found them right."
ed('edits.py',[("did not name the slip in the text. \"+REV2+\"","did not name the slip in the text. "+S),("After its reading only the points that it named were changed in the text. It did not","After its reading only the points that it and agent 3 named were changed in the text. It did not")])
ed('build_fb.py',[("did not name the slip in the text. \"+REV2+\"","did not name the slip in the text. "+S)])
E
grep -c "Agents 3 and 4" edits.py build_fb.py; date; ssh server3 'cd HOME for f in new_*.log; do echo "== $f"; tail -2 $f | cut -c1-160; done'
~~~~

### 2026-12-24T18:13:02Z output

~~~~
edits.py:1
build_fb.py:1
Thu Dec 24 13:13:01 EST 2026
== new_angular.log
elapsed_s 1.58 kb 60908
EXIT 0
== new_certb.log
  block 46/46 eeb 8 operators, 14654 moments t=31s
46 blocks, 15476 moments, 9184 independent, t=35s
== new_test_field.log
elapsed_s 84.37 kb 281032
EXIT 0
~~~~

### 2026-12-24T18:13:04Z agent

~~~~
The rerun is going through: both short programs and `test_field.py` are done. While `check_dressed.py` runs, I'll compare the finished test output with the saved one.
~~~~

### 2026-12-24T18:13:06Z tool call: Bash

~~~~
cd HOME HOME pull H6n/log >/dev/null 2>&1; diff <(grep -v "elapsed\|EXIT\|^\$ " pack/test_output_field.txt) <(grep -v "^  block\|elapsed\|EXIT\|^\$ " log/new_test_field.log) | cut -c1-230; diff <(grep '^|a|' release/test_output.txt) <(grep '^|a|' log/new_angular.log); head -c 400 pack/test_output_field.txt; tail -3 pack/test_output_field.txt
~~~~

### 2026-12-24T18:13:07Z output

~~~~
22c22
< 3 NaN strip -> rejected (ValueError: cannot convert NaN to integer ratio)
---
> 3 NaN strip -> rejected (Bad: strip)
51a52,62
> 6 weak file with a line break in its name -> REJECTED: NO COMPLETE COVER
> 6 NaN in the range -> REJECTED: strip
> 6 infinity in the range -> REJECTED: strip
> 6 range as text -> REJECTED: strip
> 6 range as objects -> REJECTED: damaged input, ValueError 'Object arrays cannot be loaded when allow_pickle=False'
> 6 no range -> REJECTED: damaged input, KeyError "'strip is not a file in the archive'"
> 6 no ops.json -> REJECTED: damaged input, FileNotFoundError "[Errno 2] No such file or directory: 'DIR/ops.json'"
> 6 NaN in ops.json -> REJECTED: NaN or infinity in ops.json
> 6 ops.json is not JSON -> REJECTED: damaged input, JSONDecodeError 'Expecting value: line 1 column 1 (char 0)'
> 6 the file is no archive -> REJECTED: damaged input, ValueError 'This file contains pickled (object) data. If you trust the file you can load it unsafely using the `allow_pickle=` keyword argument or `pickle.load()`.'
> 6 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
1,3c1,3
< |a| <= 100/4096: N(O_c)+N(O_s) <= 4.4393
< |a| <= 150/4096: N(O_c)+N(O_s) <= 6.0236
< |a| <= 170/4096: N(O_c)+N(O_s) <= 6.7254
---
> |a| <= 100/4096: N(O_c)+N(O_s) <= 4.4394
> |a| <= 150/4096: N(O_c)+N(O_s) <= 6.0237
> |a| <= 170/4096: N(O_c)+N(O_s) <= 6.7255
$ python test_field.py test_data_field
1 spin reduction: 531 of 2500 monomials reduced, error in P(state) 8.3e-17, in the state itself 1.1e-01
2 108 vectors: smallest energy-entropy value 1.33e-04 (chemical potential shifted by 6: -5.00e+00); smallest square 3.04e-03
3 unchanged -> 1.196527 1.193582
3 unbounded in all directions -> rejected (Bad: unbounded direction)
3 unbounded the wrong way -> r5 T = 0.2, a = 200, small bounds: angular part -> rejected: angular part
ALL TESTS PASSED
elapsed 1.3 min, 0.27 GB
~~~~

### 2026-12-24T18:13:10Z agent

~~~~
The differences are the intended ones only. I'll write the step that turns the logs into the saved output files, keeping the existing formats.
~~~~

### 2026-12-24T18:13:16Z tool call: Bash

~~~~
cd HOME head -4 release/check_output.txt | cut -c1-160; grep -c block release/check_output.txt release/test_output.txt; head -2 pack/check_output_field.txt | cut -c1-160; tail -1 pack/check_output_field.txt; grep -n "REJECTED\|^1 products\|block 46" release/test_output.txt | cut -c1-120 | head
cat > pack/outputs.py <<'E'
"""saved outputs of the package from the logs of the rerun (../log/new_*.log); every run must have ended with the expected exit code and verdict"""
import os,re
W=os.path.expanduser('HOME')
def get(n,code,must):
  l=open(f'{W}/log/new_{n}.log').read().rstrip('\n').split('\n'); assert l[-1]==f'EXIT {code}',(n,l[-1]); m=[x for x in l if re.fullmatch(r'elapsed_s [\d.]+ kb \d+',x)]; assert len(m)==1; s,k=m[0].split()[1::2]
  b=[x for x in l[1:] if not x.startswith(('  block ','elapsed_s ','EXIT ','Command exited with'))]; assert any(x.startswith(must) for x in b),n; assert not any('Traceback' in x or 'Warning' in x for x in b),n
  return l[0],b,'elapsed %.1f min, %.2f GB'%(float(s)/60,int(k)/1e6)
c,b,e=get('field',0,'ACCEPTED'); open(W+'/pack/check_output_field.txt','w').write('\n'.join([c]+b+[e])+'\n')
c,b,e=get('dressed',0,'ACCEPTED'); open(W+'/pack/check_output.txt','w').write('\n'.join([c]+b)+'\n')
c,b,e=get('test_field',0,'ALL TESTS PASSED'); open(W+'/pack/test_output_field.txt','w').write('\n'.join([c]+b+[e])+'\n')
o=[]
for n,code,must in (('angular',0,'|a|'),('certb',1,'REJECTED: NO COMPLETE COVER'),('test_dressed',0,'ALL TESTS PASSED')): c,b,e=get(n,code,must); o+=[c]+b
open(W+'/pack/test_output.txt','w').write('\n'.join(o)+'\n'); print('outputs written')
E
tail -5 log/new_angular.log | cut -c1-100; tail -5 log/new_certb.log | cut -c1-200; date
~~~~

### 2026-12-24T18:13:16Z output

~~~~
$ python check_dressed.py cert/a cert/b
50 blocks, 54892 moments, 31411 independent, t=158s
T [0.25,0.319] mu [-1,0.25] a = -160/4096 kappa <= 1.200893 1.247835 1.230663 1.250272 residual 1.7e-04 margin 0.02540 t=186s
T [0.25,0.319] mu [0.25,0.75] a = -160/4096 kappa <= 1.242546 1.248477 1.241582 1.247260 residual 1.6e-04 margin 0.02476 t=213s
release/check_output.txt:2
release/test_output.txt:3
$ python check_field.py cert/c cert/d
50 blocks, 109526 moments, 82251 independent, t=148s
elapsed 11.0 min, 0.90 GB
15:REJECTED: NO COMPLETE COVER
16:1 products and commutators, largest error 0
|a| <= 150/4096: N(O_c)+N(O_s) <= 6.0237
|a| <= 170/4096: N(O_c)+N(O_s) <= 6.7255
|a| <= 200/4096: N(O_c)+N(O_s) <= 7.8511
elapsed_s 1.58 kb 60908
EXIT 0
T [0.25,0.319] mu [-inf,-1] a = -160/4096 kappa <= 1.241184 1.239212 residual 8.2e-05 margin 0.03205 t=36s
REJECTED: NO COMPLETE COVER
Command exited with non-zero status 1
elapsed_s 36.13 kb 214072
EXIT 1
Thu Dec 24 13:13:16 EST 2026
~~~~

### 2026-12-24T18:13:18Z agent

~~~~
The rerun is on the last three programs, about 25 more minutes, and a background command will wake me when it ends. The builders, texts and output converter are ready. When it finishes, I'll build both packages, compare hashes against the rerun folder and report.
~~~~

### 2026-12-24T18:31:55Z tool call: Bash

~~~~
cat SCRATCH date; cd HOME HOME pull H6n/log 2>&1 | tail -2; ssh server3 'cd HOME sha256sum new_*.log' > log/new.sha; (cd log; sha256sum -c new.sha); grep -v "^  block" log/new_field.log | cut -c1-330; grep -v "^  block" log/new_dressed.log | cut -c1-260; tail -14 log/new_test_dressed.log | cut -c1-200
~~~~

### 2026-12-24T18:32:07Z output

~~~~
Thu Dec 24 06:34:27 PM UTC 2026
done
EXIT 0
== new_angular.log
|a| <= 170/4096: N(O_c)+N(O_s) <= 6.7255
|a| <= 200/4096: N(O_c)+N(O_s) <= 7.8511
elapsed_s 1.58 kb 60908
EXIT 0
== new_certb.log
REJECTED: NO COMPLETE COVER
Command exited with non-zero status 1
elapsed_s 36.13 kb 214072
EXIT 1
== new_dressed.log
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda >= 1.018368; decay exponent at least lambda/4 >= 0.254592 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 >= 0.250542
elapsed_s 337.85 kb 740720
EXIT 0
== new_field.log
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda >= 1.013498; decay exponent at least lambda/4 >= 0.253374 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 >= 0.250542
elapsed_s 666.06 kb 946228
EXIT 0
== new_test_dressed.log
8 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
elapsed_s 112.61 kb 377100
EXIT 0
== new_test_field.log
6 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
elapsed_s 84.37 kb 281032
EXIT 0

[exited with code 0]
Thu Dec 24 13:31:56 EST 2026
new_angular.log: OK
new_certb.log: OK
new_dressed.log: OK
new_field.log: OK
new_test_dressed.log: OK
new_test_field.log: OK
$ python check_field.py cert/c cert/d
50 blocks, 109526 moments, 82251 independent, t=149s
'f_s1.npz' T [0.25,0.319] vertices (1,-3) (2.25,-1.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.206670 1.236073 1.251830 1.258324 residual 1.5e-03 margin 0.02141 t=217s
'f_s2.npz' T [0.25,0.319] vertices (2.25,-1.75) (2.75,-1.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.244756 1.244012 1.250913 1.249770 residual 1.5e-03 margin 0.02232 t=283s
'f_s3.npz' T [0.25,0.319] vertices (2.75,-1.25) (3.25,-0.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.252015 1.247153 1.245707 1.241347 residual 1.4e-03 margin 0.02122 t=362s
'f_s4.npz' T [0.25,0.319] vertices (3.25,-0.75) (3.75,-0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.256282 1.247959 1.239400 1.233728 residual 3.2e-03 margin 0.01695 t=427s
'f_s5.npz' T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243412 1.236094 1.224684 1.220319 residual 4.1e-03 margin 0.02982 t=485s
'f_s6.npz' T [0.25,0.319] vertices (4.25,0.25) (5,1) unbounded [] both spins alike a = -160/4096 kappa <= 1.210554 1.200569 1.186060 1.185219 residual 2.5e-03 margin 0.06268 t=551s
'f_s7.npz' T
[... 2699 characters omitted ...]
/4096, allowed 9.821
ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda >= 1.018368; decay exponent at least lambda/4 >= 0.254592 there
for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 >= 0.250542
elapsed_s 337.85 kb 740720
EXIT 0
8 weak file with a line break in its name -> REJECTED: NO COMPLETE COVER
8 NaN in the range -> REJECTED: cell
8 infinity in the range -> REJECTED: cell
8 range as text -> REJECTED: cell
8 range as objects -> REJECTED: damaged input, ValueError 'Object arrays cannot be loaded when allow_pickle=False'
8 no range -> REJECTED: damaged input, KeyError "'cell is not a file in the archive'"
8 no ops.json -> REJECTED: damaged input, FileNotFoundError "[Errno 2] No such file or directory: 'DIR/ops.json'"
8 NaN in ops.json -> REJECTED: NaN or infinity in ops.json
8 ops.json is not JSON -> REJECTED: damaged input, JSONDecodeError 'Expecting value: line 1 column 1 (char 0)'
8 the file is no archive -> REJECTED: damaged input, ValueError 'This file contains pickled (object) data. If you trust the file you can load it unsafely using the `allow_pickle=` keyword argument or 
8 empty file -> REJECTED: damaged input, EOFError 'No data left in file'
ALL TESTS PASSED
elapsed_s 112.61 kb 377100
EXIT 0
~~~~

### 2026-12-24T18:32:10Z agent

~~~~
All six runs ended as expected. Now I'll convert the outputs, build both packages and verify them.
~~~~

### 2026-12-24T18:32:15Z tool call: Bash

~~~~
cd HOME P=python; $P - <<'E'
import re
def ks(f): return [float(x) for l in open(f) if 'kappa <= ' in l and 'residual' in l for x in l.split('kappa <= ')[1].split(' residual')[0].split()]
for a,b in (('src_backup/pack_1310/check_output_field.txt','log/new_field.log'),('release/check_output.txt','log/new_dressed.log')):
    x,y=ks(a),ks(b); d=[round((v-u)*1e6) for u,v in zip(x,y)]; print(len(x),len(y),'changes in 1e-6:',sorted(set(d)))
E
$P pack/outputs.py && for b in build body build_fb; do echo "== $b"; $P pack/$b.py 2>&1 | tail -4 | cut -c1-300; done
rm -rf dry2
echo "== hashes against the folder that was run"; (cd clean2; find . -type f \( -name "*.py" -o -name "*.npz" -o -name "*.json" \) ! -path "*/__pycache__/*" | sort | xargs sha256sum) > log/run.sha; wc -l < log/run.sha; (cd release2; sha256sum -c --quiet ../log/run.sha) && echo release2-ok
(cd fallback; for f in check_dressed.py angular.py test_dressed.py; do cmp $f ../clean2/$f; done; diff -rq cert/a ../clean2/cert/a; diff -rq cert/b ../clean2/cert/b; diff -rq test_data ../clean2/test_data) && echo fallback-ok
echo "== worker"; ssh server3 'cd HOME sha256sum -c --quiet -' < log/run.sha && echo worker-same
V=HOME echo "== full vs v5"; diff -rq $V release2; echo "== fallback vs v5"; diff -rq $V fallback; find release2 fallback -name "__pycache__" -o -name "*.pyc" | head
grep -n "@@\|LINK" -r release2 fallback --include=*.md --include=*.txt --include=*.py | grep -v trace/ | head
~~~~

### 2026-12-24T18:32:17Z tool call: Bash

~~~~
cd HOME sed -n 173,186p release2/proof.md | cut -c1-420; n=$(grep -n "^## 6. Fixed" release2/proof.md | cut -d: -f1); sed -n "$n,\$p" release2/proof.md | sed -n 1,75p; grep -n "9\.822\|9\.82\|1\.239211\|1\.250272\|1\.247835" -r release2/*.md fallback/*.md | cut -c1-200; tail -12 release2/log.md | cut -c1-300; cat pack/COMMENT_6249.md | wc -l; sed -n 1p pack/COMMENT_6249.md; grep -n "Verdict\|Where" pack/COMMENT_6249.md | cut -c1-420
~~~~

### 2026-12-24T18:32:25Z output

~~~~
40 40 changes in 1e-6: [0, 1]
30 30 changes in 1e-6: [0, 1]
outputs written
== build
private words: [('trace/H6-proof-referee.md', '.cache'), ('trace/H6-proof-referee.md', 'work/H'), ('trace/H6-referee.md', '.cache'), ('trace/H6-referee.md', 'work/H'), ('trace/H6-author.md', '.cache'), ('trace/H6-author.md', 'work/H')]
largest 1.256282 lambda 1.013498
== body
body written; |N_up-N_down| still mentioned: ['Earlier submissions this builds on: https://github.com/OpenRSI-Foundation/physics-commons/issues/5393 (T ≥ 0.29649). We use its gauge step, the split into a rad']
== build_fb
fallback built
== hashes against the folder that was run
53
release2-ok
fallback-ok
== worker
worker-same
== full vs v5
Files HOME and release2/README.md differ
Files HOME and release2/angular.py differ
Files HOME and release2/balanced.md differ
Only in release2/cert: c
Only in release2/cert: d
Files HOME and release2/check_dressed.py differ
Only in release2: check_field.py
Files HOME and release2/check_output.txt differ
Only in release2: check_output_field.txt
Files HOME and release2/log.md differ
Files HOME and release2/proof.md differ
Files HOME and release2/search/README.md differ
Only in release2/search: field
Only in release2: test_data_field
Files HOME and release2/test_dressed.py differ
Only in release2: test_field.py
Files HOME and release2/test_output.txt differ
Only in release2: test_output_field.txt
Files HOME and release2/trace/README.md differ
== fallback vs v5
Files HOME and fallback/README.md differ
Files HOME and fallback/angular.py differ
Files HOME and fallback/balanced.md differ
Files HOME and fallback/check_dressed.py differ
Files HOME and fallback/check_output.txt differ
Files HOME and fallback/log.md differ
Files HOME and fallback/proof.md differ
Files HOME and fallback/test_dressed.py differ
Files HOME and fallback/test_output.txt differ
Files HOME and fallback/trace/README.md differ
~~~~

### 2026-12-24T18:32:25Z output

~~~~
**Result.** The program finds these bounds κ_c at the corners (T_c,μ_c), rounded up in the sixth decimal. Needed: κ_c < 16T_c/π, that is 1.27323 at T = 0.25 and 1.62465 at 0.319.

| μ | (0.25, lower end) | (0.25, upper end) | (0.319, lower end) | (0.319, upper end) |
|---|---|---|---|---|
| (-∞, -1] | - | 1.241184 | - | 1.239212 |
| [-1, 0.25] | 1.200893 | 1.247836 | 1.230663 | 1.250273 |
| [0.25, 0.75] | 1.242546 | 1.248478 | 1.241582 | 1.247260 |
| [0.75, 1.25] | 1.249332 | 1.242713 | 1.244236 | 1.237796 |
| [1.25, 1.75] | 1.250274 | 1.233825 | 1.242289 | 1.227304 |
| [1.75, 2.25] | 1.237067 | 1.217711 | 1.228735 | 1.212180 |
| [2.25, 3] | 1.201517 | 1.177782 | 1.191757 | 1.175360 |
| [3, 4] | 1.176801 | 1.204031 | 1.169342 | 1.208799 |

The largest value at T = 0.25 is at most 1.250274, so λ >= 1.018368, and the exponent is at least λ/4 >= 0.2545 for 0.25 <= T <= 0.319 and at least 0.319π/4 = 0.2505 for T >= 0.319. The full output of the program is in `check_output.txt`. The program rounds every bound that it prints to the safe side: κ_c up, λ and λ/4 down.
## 6. Fixed N_↑ and N_↓

In a sector of fixed N_↑ and N_↓ a component of the limit state has one chemical potential for each spin, and they can differ. The certificates of Section 4 use one chemical potential and rotations about all spin axes. This section uses a second set of certificates, `cert/c` and `cert/d`, for all pairs (μ_↑,μ_↓). `check_field.py` tests them.

**Theorem F″.** There is C' such that for all T in I, 0 < q <= 1, 0 <= b <= 1, all even L, all N_↑, N_↓ and all x, y with r >= 8a_0:  <Rad>_{b,N_↑,N_↓} <= κ̃(T) Σ_i w_i + C'.

Here <.>_{b,N_↑,N_↓} is the Gibbs state of H_b on the sector (N_↑,N_↓), and κ̃(T) = 16T/(πλ). In this section λ is the number defined as in Section 4, but from the vertices in the table below. `check_field.py` computes it exactly and tests the condition of Section 2 with it. (1), (4) and the Proposition of Section 2 hold in every such sector. So Section 1 gives the theorem in every sector for T* <= T <= 0.319. For T >= 0.319 the operator inequality there holds in every sector.

*Proof.* 𝒜 is now the algebra of local operators that commute with N_↑ and with N_↓. 𝒱_σ is the space of local operators that lower N_σ by one and leave N_{-σ}.

**Steps 1 to 3** of Section 5 apply word for word with this 𝒜. In Step 1 the operators B no longer change S_z, and the state is in general not invariant under spin rotations. Neither was used there.

**Step 4, for each spin.** Let ω_s be a component and n_σ its density of spin σ.

There are two cases: n_σ is 0 or 1 for some σ, or 0 < n_σ < 1 for both.

*n_σ is 0 or 1 for some σ.* If n_σ = 0, ω_s
[... 10601 characters omitted ...]
explicit. Section 6 and its certificates were made without it. Its remark on bonds that cross a cutoff circle is right, and the lines of Section 1 we
- **After the reviews of this version.** Both programs printed bounds rounded to nearest: λ = 1.013499 and 1.018369 are slightly above the exact values, which are below 1.0134990 and 1.0183689. Printed bounds are now rounded to the safe side. With the rounded 1.013499 the tightest corner of `s4` wou
11
**Correction first.** #6492 noted that a bound in Section 1 of `proof.md` in `v5` fails on bonds that cross a cutoff circle. This is right; thanks to Feng-Yuan Kuang. It needs the largest weight nearby instead of the weight at the site. The step holds as before; no statement or exponent changes. Also, `check_dressed.py` printed λ = 1.018369, just above the exact value; printed bounds are now rounded to the safe side. The corrected version is in LINK.
7:- **Where.** Section 6 of the same `proof.md`. A component of the limit state has one chemical potential for each spin. 13 new cells (`cert/c`, `cert/d`) cover the plane (μ_↑, μ_↓). The largest cost at T = 0.25 is 1.2563; 1.2732 is allowed.
9:- **Verdict.** "ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda >= 1.013498; decay exponent at least lambda/4 >= 0.253374 there"
~~~~

### 2026-12-24T18:32:37Z tool call: Bash

~~~~
cd HOME P=python; python3 - <<'E'
f='pack/programs.py'; t=open(f).read(); a="Now κ is rounded up and λ and λ/4 down."; assert t.count(a)==1; open(f,'w').write(t.replace(a,"Now κ is rounded up and λ and λ/4 down; the norm bound N, also in `angular.py`, is rounded up."))
E
for b in build body build_fb; do $P pack/$b.py >/dev/null || echo FAIL $b; done; (cd release2; sha256sum -c --quiet ../log/run.sha) && echo ok; grep -c "also in .angular.py" release2/README.md fallback/README.md
ls review_F2/*.log; wc -l review_F2/tamper.log; cut -c1-130 review_F2/tamper.log | tail -70; cat review_F2/cli.log | cut -c1-160
~~~~

### 2026-12-24T18:32:38Z output

~~~~
ok
release2/README.md:1
fallback/README.md:1
review_F2/cli.log
review_F2/fa_c.log
review_F2/prog_c.log
review_F2/tamper.log
review_F2/test_P.log
review_F2/ver_d.log
review_F2/ver_s1.log
review_F2/ver_s2.log
review_F2/ver_s3.log
review_F2/ver_s4.log
review_F2/ver_s4b.log
review_F2/ver_s5.log
review_F2/ver_s6.log
review_F2/ver_s7.log
62 review_F2/tamper.log
exact lambda 1.01349890594763529 with true pi 1.01349890801561107 lambda/4 0.253374726486909 printed 1.013499 0.253375
corners where kappa <= 16T/(pi lambda) fails strictly with the exact lambda: []
with the rounded 1.013499: [((3.25, -0.75), 1.2562811214351608)]
largest kappa (1.2562811214351608, 0.25, [(3.25, -0.75), (3.75, -0.25)])
unchanged                                                      -> ACCEPTED lambda=1.013498906  
without low                                                    -> refused: Bad: NO COMPLETE COVER  
without q1                                                     -> refused: Bad: NO COMPLETE COVER  
without q2                                                     -> refused: Bad: NO COMPLETE COVER  
without q3                                                     -> refused: Bad: NO COMPLETE COVER  
without q4                                                     -> refused: Bad: NO COMPLETE COVER  
without q5                                                     -> refused: Bad: NO COMPLETE COVER  
without strip 1                                                -> refused: Bad: NO COMPLETE COVER  
without strip 2                                                -> refused: Bad: NO COMPLETE COVER  
without strip 3                                                -> refused: Bad: NO COMPLETE COVER  
without strip 4                                                -> refused: Bad: NO COMPLETE COVER  
without strip 5                                                -> refused: Bad: NO COMPLETE COVER  
without strip 6                                                -> refused: Bad: NO COMPLETE COVER  
without strip 7                                                -> refused: Bad: NO COMPLETE COVER  
q2 replaced by a copy of q1                                    -> refused: Bad: NO COMPLETE COVER  q2:1.1502,1.1444
q2 replaced by a copy of q3                                    -> refused: Bad: NO COMPLETE COVER  q2:1.1859,1.1756
low replaced by a copy of q1                                   -> refused: Bad: NO COMPLETE COVER  low:1.1502,1.1444
strip 4 replaced by a copy of strip 3                          -> refused: Bad: NO COMPLETE COVER  
q1 content with the label of q2                                -> refused: Bad: NO COMPLETE COVER  q2:8.7744,8.7686
q3 content
[... 3564 characters omitted ...]
   -> refused: Bad: charge
ops.json: square block declared energy-entropy                 -> refused: Bad: charge of an energy-entropy block
ops.json: stationary operator with charge                      -> refused: Bad: neutral operators only
RESULT all altered inputs refused
RESULT exit 0
== cert/d alone
exit 1
8:not covered: (6,2) (5,3) (3,3) (2,2)
9:not covered: (5,3) (4,4) (3,3)
10:not covered: (5,2) (2,2) (1,1) (5,1)
11:not covered: (4,1) (1,1) (1,0) (4,0)
12:not covered: (3,0) (1,0) (1,-1) (3,-1)
13:not covered: (2,-1) (1,-1) (1,-2) (2,-2)
14:not covered: (1,0) (1,1) (0,0)
15:not covered: (1,-1) (1,0) (0,0) (-1,-1)
16:not covered: (1,-2) (1,-1) (-1,-1) (0,-2)
17:not covered: (1,-3) (1,-2) (0,-2)
18:REJECTED: NO COMPLETE COVER
== file name with a line that imitates the verdict
exit 1
4:ACCEPTED: 0 < kappa(T,mu) <= 16 T_(pi lambda) for all mu_up, mu_down .npz T [0.25,0.319] vertices (1,-2) unbounded [(1, 0), (0, -1)]  a = -160/4096 kappa <= 1
5:not covered: (10,-2) (7,1) (1,1) (-2,-2)
6:not covered: (7,1) (4,4) (1,1)
7:not covered: (-100,-100) (1,-100) (1,-2) (-2,-2)
8:REJECTED: NO COMPLETE COVER
== empty folder
exit 1
FileNotFoundError: [Errno 2] No such file or directory: 'HOME'
== no argument
exit 1
1:REJECTED: exactly one strip and one amplitude needed
== python -O
exit 1
do not run with -O
RESULT exit 0
~~~~

### 2026-12-24T18:32:45Z tool call: Bash

~~~~
cd HOME grep -c -- "-> refused" review_F2/tamper.log; cat >> log.md <<'E'

## 24 December, after the two reviews
- Programs: `chk/mk_dressed.py` makes check_dressed.py and angular.py from the posted ones, `chk/mk.py` makes check_field.py from that. Printed bounds rounded to the safe side (kappa, N up; lambda, lambda/4, allowed, margin down), file names and messages escaped, damaged input ends with REJECTED and exit 1. New tests: series 6 (test_field) and 8 (test_dressed); they fail on the old programs.
- Rerun on server3, one core, clean folder `clean2`: log/new_*.log. ACCEPTED, lambda >= 1.013498 and >= 1.018368; every kappa equal to the old print or 1e-6 more; all tests passed. `log/run.sha`: hashes of the 53 files, same in release2 and on server3.
- Texts: M1 to M3 and S1 to S7 of review/REVIEW_step2.md, points of review_F2/REVIEW.md. Shared parts in pack/fix.py and pack/programs.py. The fallback has the new check_dressed.py, angular.py, test_dressed.py and outputs too.
E
[line removed: private text]
~~~~

### 2026-12-24T18:32:46Z output

~~~~
53
0
pack/BODY_6249_fallback.md
pack/BODY_6249_step2.md
pack/COMMENT_6249.md
pack/COMMENT_6249_fallback.md
pack/COMMENT_6249_step1.md
pack/review2.txt
      2 pack/BODY_6249_fallback.md:LINK
      2 pack/BODY_6249_step2.md:LINK
      1 pack/COMMENT_6249.md:LINK
      1 pack/COMMENT_6249_fallback.md:LINK
47M	release2
17M	fallback
~~~~

### 2026-12-24T18:32:56Z tool call: SubagentHandback

~~~~
H6: both packages are built, with every must-fix and should-fix point of the two reviews done. Nothing is posted, committed or pushed. No bound, exponent or certificate changed.

**Folders** (below HOME)
- Full: `release2/`, with `pack/COMMENT_6249.md` (11 lines) and `pack/BODY_6249_step2.md`
- Fallback: `fallback/`, with `pack/COMMENT_6249_fallback.md` (4 lines) and `pack/BODY_6249_fallback.md`
- You fill in `LINK`: twice in each body, once in each comment.

**Rerun on server3** (one core, clean folder)
- `check_field.py cert/c cert/d`: ACCEPTED, lambda >= 1.013498, lambda/4 >= 0.253374, 11.1 min, 0.95 GB.
- `check_dressed.py cert/a cert/b`: ACCEPTED, lambda >= 1.018368, lambda/4 >= 0.254592, 5.6 min.
- `test_field.py` and `test_dressed.py`: ALL TESTS PASSED. `cert/b` alone is rejected, as before.
- The 53 program, certificate and data files are identical in `release2/`, in the folder that was run, and on server3. Nothing of mine is running there now.

**Programs**
- **Rounding:** kappa was rounded to nearest too, which neither lambda finding named: the exact maximum 1.25628112 was printed as 1.256281. Kappa and N now round up; lambda, lambda/4, the allowed N and the margins round down. The 70 printed kappa values are unchanged or 1e-6 higher.
- **Damaged input:** NaN or infinity, missing or broken files, and wrong types end with REJECTED and exit 1. File names and error texts are printed escaped. The new tests fail on the old programs.
- **Not reviewed:** no other agent has read these last program changes. The README and both bodies say so; the comments do not.

**Texts**
- `proof.md` defines lambda once, in Section 4, as the program's exact number; Section 6 has its own. The sign in Section 6 and 1.62465 are corrected, and the circle term, "same amount", the box argument and which lambda enters eta are in.
- Your `agent3.txt` lines are used unchanged; their count of 53 refused inputs matches the referee's log.
- `review2.txt` is your sentence. In the fallback I cut the parts about Section 6 and the cover.
- The README has a new row for the second Fable reader, called agent 4. The row for the earlier reading now says "First version of Section 6".

**Changed against v5**
- Both packages: `README.md`, `proof.md`, `balanced.md`, `log.md`, `check_dressed.py`, `angular.py`, `test_dressed.py`, `check_output.txt`, `test_output.txt`, `trace/README.md`
- Full package only: `search/README.md` changed; new are `check_field.py`, `test_field.py`, `check_output_field.txt`, `test_output_field.txt`, `cert/c`, `cert/d`, `test_data_field/`, `search/field/`

**When you extend the trace**
- `trace/README.md` now says the records end on 24 December between 02:06 and 02:59 UTC, and do not cover `balanced.md`, Section 6 or the corrections. Change that paragraph and the line on `H6-author.md`.
- Edit the finished folder: running `pack/build.py` or `pack/build_fb.py` again deletes and rewrites `release2/` or `fallback/`.
- My scan for private words finds `.cache` and `work/H` only in the three trace files that are already public.

The other public checkers have the same unescaped names and missing NaN guard, as you noted. I changed only H6.
~~~~

### 2026-12-24T18:32:56Z output

~~~~
{"success":true,"message":"Report delivered to your caller."}
~~~~

