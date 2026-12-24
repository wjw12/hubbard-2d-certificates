# Block H6: record of the extension-referee agent

Autonomous AI run in Claude Code (Fable 5.2), exported from the session file and redacted by a program. Times are UTC. Order and wording are unchanged apart from the redactions.

Left out or changed: names, e-mail and network addresses, private paths and private repository names; harness prompts and messages that are not about this block; outputs that show files of private repositories or texts of papers (0 withheld); long inputs above 20000 and outputs above 4000 characters (13 shortened, marked); lines with other private text (3 removed, marked); lines that name or quote files of our other blocks, which are not published (0 removed, marked). The model's internal reasoning is not in the session file, so it is not shown. "PKG", "WORK" and "SCRATCH" stand for folders.

### 2026-12-24T17:45:47Z message from the lead agent

~~~~
You are an independent referee of a mathematical proof (you did not write it). Read as an opponent and look for the first wrong step. Read-only except for your own report; small numerical tests are welcome (about a minute, one thread, no GPU). Contact nobody outside, publish nothing.

Text: HOME with balanced.md beside it (Python for tests: python). Claim: for the square-lattice Hubbard model (t = 1, U = 8, L x L torus, L even) the thermal d-wave pair correlations obey |<Delta_i^dagger Delta_j>| <= C (1+|i-j|)^(-eta) with eta > 1/4 for all T >= 0.25, now in EVERY sector with fixed N_up and fixed N_down, with C independent of L, T and the sector.

An earlier version is public (tag v5 of github.com/PERSON/hubbard-2d-certificates, local copy HOME) and was refereed for fixed total number, the grand canonical ensemble and |N_up - N_down| <= 1. New or changed since then, not yet read by anybody but the author:
(a) Section 1: the bound on the coefficients of W = [X,Y] on bonds that cross a cutoff circle; the largest weight nearby is now used. A competitor (issue #6492 of github.com/OpenRSI-Foundation/physics-commons, their note review/ROTATION.md at https://github.com/fykuang02/PC-4354-H6/tree/v3/spin-window) pointed this out. Is the corrected bound right, are the sums still O(1) uniformly in L, and does the same slip occur anywhere else in the text?
(b) Sections 2 and 5: lambda is now defined as the exact value in the program, not the rounded printed one. Is every use consistent, and are all roundings in the safe direction?
(c) Section 6: every sector (N_up, N_down). Check the reduction from fixed spin numbers to a field h and chemical potential mu (existence of h and mu for each sector, uniformity in L, sectors at or near the edges: full polarization, empty or full bands, very large fields), the weighting of spin multiplets, the thermal inequalities with O(1/K) changes, the symmetries used (reflection h -> -h, particle-hole), the analytic part for large fields, and that the certified cells in cert/c and cert/d are used for exactly the parameter region that the proof needs. Another referee recomputes the certificates themselves; you check that the statement each cell certifies is the one the proof uses.
(d) Range of T: is the constant uniform for all T >= 0.25 including T -> infinity?

Write the full report to HOME Final answer in at most 15 lines: correct / gap / wrong for each of (a) to (d), must fix (numbered), should fix, what you did not check.
~~~~

### 2026-12-24T17:45:49Z tool call: Bash (List the proof folder contents)

~~~~
ls -la HOME HOME HOME 2>&1 | head -100; wc -c HOME
~~~~

### 2026-12-24T17:45:50Z output

~~~~
HOME
total 124
drwxrwxr-x 21 USER USER 4096 Dec 24 12:45 .
drwxrwxr-x 17 USER USER 4096 Dec 24 03:45 ..
-rw-rw-r--  1 USER USER 5217 Dec 24 02:59 PLAN.md
drwxrwxr-x  2 USER USER 4096 Dec 24 03:12 b
-rw-rw-r--  1 USER USER 5673 Dec 24 03:22 balanced.md
drwxrwxr-x  3 USER USER 4096 Dec 24 03:39 chk
drwxrwxr-x  6 USER USER 4096 Dec 24 12:35 clean
drwxrwxr-x  5 USER USER 4096 Dec 24 03:13 cover
drwxrwxr-x  3 USER USER 4096 Dec 24 03:41 ed
drwxrwxr-x  3 USER USER 4096 Dec 24 12:34 issue6492
drwxrwxr-x  3 USER USER 4096 Dec 24 12:38 log
-rw-rw-r--  1 USER USER 4230 Dec 24 12:45 log.md
drwxrwxr-x  2 USER USER 4096 Dec 24 12:44 pack
-rw-rw-r--  1 USER USER 5405 Dec 24 03:43 partB.md
drwxrwxr-x  6 USER USER 4096 Dec 24 03:47 release
drwxrwxr-x  7 USER USER 4096 Dec 24 12:45 release2
drwxrwxr-x  3 USER USER 4096 Dec 24 03:21 review
drwxrwxr-x  3 USER USER 4096 Dec 24 03:34 s
drwxrwxr-x  2 USER USER 4096 Dec 24 00:06 s0
drwxrwxr-x  2 USER USER 4096 Dec 24 12:34 s1
drwxrwxr-x  2 USER USER 4096 Dec 24 00:06 scan
-rw-rw-r--  1 USER USER    0 Dec 23 23:37 scan1.ledger
-rw-rw-r--  1 USER USER 5719 Dec 24 03:22 section5_spin.md
drwxrwxr-x  3 USER USER 4096 Dec 24 03:48 src_backup
drwxrwxr-x  6 USER USER 4096 Dec 24 02:58 t
drwxrwxr-x  2 USER USER 4096 Dec 23 23:39 t0
drwxrwxr-x  2 USER USER 4096 Dec 24 00:06 val

HOME
total 220
drwxrwxr-x  7 USER USER  4096 Dec 24 12:45 .
drwxrwxr-x 21 USER USER  4096 Dec 24 12:45 ..
-rw-rw-r--  1 USER USER 17908 Dec 24 12:45 README.md
-rw-rw-r--  1 USER USER  4107 Dec 24 03:35 angular.py
-rw-rw-r--  1 USER USER  6338 Dec 24 12:45 balanced.md
drwxrwxr-x  6 USER USER  4096 Dec 24 12:45 cert
-rw-rw-r--  1 USER USER 20274 Dec 24 03:35 check_dressed.py
-rw-rw-r--  1 USER USER 24582 Dec 24 12:45 check_field.py
-rw-rw-r--  1 USER USER  1476 Dec 24 03:35 check_output.txt
-rw-rw-r--  1 USER USER  2710 Dec 24 12:45 check_output_field.txt
-rw-rw-r--  1 USER USER  7318 Dec 24 12:45 log.md
-rw-rw-r--  1 USER USER 53060 Dec 24 12:45 proof.md
-rw-rw-r--  1 USER USER    65 Dec 24 03:35 requirements.txt
drwxrwxr-x  3 USER USER  4096 Dec 24 12:45 search
drwxrwxr-x  2 USER USER  4096 Dec 24 03:35 test_data
drwxrwxr-x  2 USER USER  4096 Dec 24 03:02 test_data_field
-rw-rw-r--  1 USER USER 11911 Dec 24 03:35 test_dressed.py
-rw-rw-r--  1 USER USER 10419 Dec 24 12:45 test_field.py
-rw-rw-r--  1 USER USER  4177 Dec 24 03:35 test_output.txt
-rw-rw-r--  1 USER USER  3087 Dec 24 12:45 test_output_field.txt
drwxrwxr-x  2 USER USER  4096 Dec 24 03:35 trace

HOME
total 56
drwxrwxr-x  3 USER USER  4096 Dec 24 03:21 .
drwxrwxr-x 21 USER USER  4096 Dec 24 12:45 ..
-rw-rw-r--  1 USER USER 10849 Dec 24 03:21 REVIEW.md
drwxrwxr-x  2 USER USER  4096 Dec 24 03:11 src
-rw-rw-r--  1 USER USER  1529 Dec 24 03:18 t_balanced.log
-rw-rw-r--  1 USER USER  3787 Dec 24 03:18 t_balanced.py
-rw-rw-r--  1 USER USER  1169 Dec 24 03:18 t_cover.log
-rw-rw-r--  1 USER USER  3670 Dec 24 03:17 t_cover.py
-rw-rw-r--  1 USER USER   559 Dec 24 03:20 t_q.py
-rw-rw-r--  1 USER USER   637 Dec 24 03:17 t_spin.log
-rw-rw-r--  1 USER USER  5599 Dec 24 03:17 t_spin.py
[row withheld: process or commit list]
84624 total
~~~~

### 2026-12-24T17:45:51Z tool call: Read

~~~~
{
 "file_path": "HOME",
 "allow_large": true
}
~~~~

### 2026-12-24T17:45:51Z output

~~~~
1	# Decay of pair correlations at U = 8 for T >= 0.25 in every sector (N_↑,N_↓), at fixed particle number and grand canonical, even L
2	
3	Conventions. Λ = (Z/LZ)², L even. K_b = Σ_σ (c†_xσ c_yσ + h.c.) for a bond b = {x,y}, H = -Σ_b K_b + 8 Σ_x n_x↑ n_x↓, T = 1/β. K_1 and K_2 are K_b for the bonds from the origin to e_1 and e_2. The d-wave pair operator is Δ_i = (4√2)⁻¹ Σ_e η_e (c_i↑ c_{i+e}↓ - c_i↓ c_{i+e}↑), e = ±e_1, ±e_2, with η = 1 for ±e_1 and -1 for ±e_2, so ‖Δ_i‖ <= √2. τ_v is the translation by v. An operator is neutral if it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ, N or (N_↑,N_↓), in b in [0,1] and in T >= 0.25.
4	
5	**Theorem.** Let T* = 0.25. There are constants C and η > 1/4 such that for all T >= T*, all even L and all i, j
6	
7	- (grand canonical) |<Δ†_iΔ_j>| <= C (1+|i-j|)^{-η} for all real μ;
8	- (grand canonical with a field) the same bound holds for H - μ_↑N_↑ - μ_↓N_↓ with all real μ_↑, μ_↓;
9	- (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L²;
10	- (every sector) the same bound holds in the Gibbs state of H on the sector of N_↑ and N_↓ particles, for all N_↑, N_↓ from 0 to L².
11	
12	C depends neither on L nor on the chemical potentials or the particle numbers. At fixed N and in the sectors (N_↑,N_↓) the proof shows that C exists, by a compactness argument, and does not give a value for it.
13	
14	The earlier results #5393 (T >= 0.29649) and #5449 (T >= 0.28470) hold in every sector (N_↑,N_↓), and by averaging in the other ensembles. The statement about sectors includes all of these ensembles. #6492 by Feng-Yuan Kuang, which builds on the second version of this package, has T >= 0.24983 at fixed N, in the grand canonical ensemble and for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explicit.
15	
16	**What is taken from others.** The isotropic logarithmic rotation, the split of its cost into a radial and an angular part, and the heat-flow bound of the angular part are from PC-4354 issue #5393 by Feng-Yuan Kuang (repository fykuang02/PC-4354-H6, commit 482a2b58b692, `submission/H6.tex`). The bound 16/π² used for T >= 0.319 is also from there. The method of the rotation goes back to McBryan and Spencer and to Koma and Tasaki (arXiv:cond-mat/9709068), the step with the product formula to Benassi, Fröhlich and Ueltschi (arXiv:1612.02478, Section 6). The energy-entropy inequality in matrix form is that of Fawzi, Fawzi and Scalet (doi 10.1038/s41467-024-51592-3; Theorem 3.4 in arXiv:2311.18706v3); we use a version with finitely many nodes and prove it. New here: a seco
[... 48105 characters omitted ...]
 it go to 0.) Now take g = e^{±𝒯f/ρ}/Z_±, Z_± = ∫e^{±𝒯f/ρ}dm. Then ±∫g𝒯f dm = ρ∫g ln g dm + ρ ln Z_±, so ρ ln Z_± <= u(1). Add the two signs.
409	
410	*Step 2: the kernel.* Let P(z) = z_1²-z_2² for k_c and 2z_1z_2 for k_s. In the plane P_{2t} has the kernel e^{-|z|²/4t}/(4πt), and D of it is P(z)/(4t²) times it. With s = |z|²/(4t), the kernel of π𝒯 is
411	
412	    (P(z)/|z|⁴) ∫_{|z|²/R²}^{|z|²/a_0²} s e^{-s} ds = (P(z)/|z|⁴) [q_1(|z|²/R²) - q_1(|z|²/a_0²)],   q_1(s) = (1+s)e^{-s}.
413	
414	Replacing q_1(s) by 1{s<1} turns this into k(z). As |P(z)| <= |z|², the error has L¹ norm at most 2π∫_0^∞ |q_1(s) - 1{s<1}| ds/s < ∞, independent of a_0 and R, and summing over periodic images does not increase it. So π𝒯f and the convolution k*f differ by a bounded function.
415	
416	*Step 3: from the lattice to the continuum.* Let f(z) = f_i on the unit cell of i. For z in the cell of p, replacing i - p by the true displacement moves the argument of k by at most √2. Away from the two circles this changes k by O(|i-p|^{-3}), and at each circle O(ϱ) cells change by O(ϱ^{-2}). So |Σ_i k(i-p)f_i| <= π|𝒯f(z)| + C_1 for all z in the cell of p. (This uses only |k| <= |z|⁻² and |∇k| <= C|z|⁻³.) For 0 < λ_0 < 1/π average over z and use step 1 with ρ = 1/(πλ_0) > 1. The result is Lemma A with C(λ_0) = 2e^{λ_0C_1 + πλ_0u(1)}. ∎
417	
418	
~~~~

### 2026-12-24T17:45:52Z tool call: Read

~~~~
{
 "file_path": "HOME"
}
~~~~

### 2026-12-24T17:45:52Z output

~~~~
1	# Sectors with |N_↑ - N_↓| <= 1: the exponent 1/4 for T >= 0.25
2	
3	This text extends `proof.md` to sectors in which N_↑ and N_↓ are both fixed and differ by at most 1. It uses the certificates of `proof.md` and no new ones. Notation and the numbers of sections, equations and theorems are those of `proof.md`. Section 6 of `proof.md` covers all sectors with a second set of certificates. This text is an independent proof for the sectors named, from the certificates of Section 4 alone.
4	
5	**Theorem B.** Let T* = 0.25. There are C and η > 1/4 (the η of the theorem in `proof.md`) such that for all T >= T*, all even L, all i, j and all (N_↑, N_↓) with |N_↑ - N_↓| <= 1, |<Δ†_iΔ_j>| <= C(1+|i-j|)^{-η} in the Gibbs state of H on the sector (N_↑, N_↓). C does not depend on L, on T or on the particle numbers. As in Section 5, C exists by compactness and has no value.
6	
7	For example, at hole doping 1/8 and L a multiple of 4 this is the sector N_↑ = N_↓ = 7L²/16. For odd N it covers both sectors with |N_↑ - N_↓| = 1.
8	
9	**Idea.** H_b commutes with spin rotations. Every multiplet of total spin S has exactly one state in the sector, so the sector trace weighs a multiplet with 1, the trace over all S_z with 2S+1. A weight that is close to 1/(2S+1) for large S and varies slowly with S changes the local inequalities by an arbitrarily small amount, and it compares with the sector trace within a constant factor.
10	
11	## 1. The weight
12	
13	Fix N. Let m = 0 for even N and m = 1/2 for odd N. By spin flip it is enough to treat the sector N_↑ - N_↓ = 2m. Let 𝓗_N be the space of N particles (all S_z), Ŝ >= 0 the operator with Ŝ(Ŝ+1) = total spin squared, and for a number K >= 1
14	
15	    g_K(Ŝ) = K/(2Ŝ + K).
16	
17	H, A, Rad, W and S of Section 1 are spin symmetric: they are built from K_b, n_x, n_x↑n_x↓ and B_μ. So they commute with Ŝ and with S_z. Let M be spin symmetric and neutral. On the states of total spin S it acts as M_S ⊗ 1, with 1 on the 2S+1 values of S_z, so its trace there is 2S+1 times its trace over the states with S_z = m; exactly one value S_z = m occurs for every S, because S - m is an integer >= 0. Suppose that Tr M_S >= 0 for every S. This holds for M = e^{-βS}, e^{-βH}, e^{-βH_0} and all other exponentials used here, which are positive. As 1 <= (2S+1)K/(2S+K) <= K for all S >= 0,
18	
19	    Tr_{N,m} M <= Tr_N g_K(Ŝ) M <= K Tr_{N,m} M.                                                                 (B1)
20	
21	## 2. The rotation
22	
23	(1) of Section 1 holds in the sector. With (B1) for M = e^{-βS} and M = e^{-βH}
24	
25	    |Tr_{N,m} Δ†_xΔ_y e^{-βH}| <= 2 (R/a_0)^{-4q} Tr_N g_K(Ŝ)e^{-βS},      Tr_N g_K(Ŝ)e^{-
[... 2303 characters omitted ...]
erms with different S have orthogonal ranges and orthogonal supports, so the norm of the sum over S is at most ‖B‖ max_S |ln(2S+K) - ln(2S+2δ+K)| <= ‖B‖·2|δ|/K <= ‖B‖ D/K, as both arguments are at least K. ∎
46	
47	So the new term is at most T(D+1)(D/K)‖B‖² for the translated operators τ_iB, uniformly in i, N and L. It tends to zero, because K = k → ∞. The replacement of H_b by H is as in Step 1. So (E) and (E') hold for ω, for all B, B_1..B_n in 𝒜 and all real x. ∎
48	
49	## Remarks
50	
51	- Nothing is assumed about the distribution of the total spin. In particular it is not needed that small total spin is rare.
52	- In ω the operators B may change S_z. That is why one chemical potential serves both spins (Step 4), as at fixed N.
53	- |N_↑ - N_↓| = 2m > 1: the sector contains only S >= m. For bounded m, (B1) becomes Tr_{N,m}M <= Tr_N g_K M <= K Tr_{N,m_0}M with m_0 = 0 or 1/2, so one needs in addition Tr_{N,m_0}e^{-βH} <= C_m Tr_{N,m}e^{-βH}. This is not proved here. For m of the order L² the weight of the multiplets with S >= m has an edge, which acts like a field, and the argument does not apply. For these sectors Section 6 of `proof.md` uses certificates with two chemical potentials, one for each spin. #6492 closes the step from bounded m to m <= εL² in another way, by a comparison of partition functions.
54	
~~~~

### 2026-12-24T17:45:59Z tool call: Bash (Read logs and list certificate and competitor folders)

~~~~
cd HOME cat log.md; echo ----; cat release2/log.md; echo ----; find issue6492 -maxdepth 3 | head -50; echo; find release2/cert -maxdepth 2 | head -80; ls release2/search release2/trace release2/test_data_field | head -60
~~~~

### 2026-12-24T17:45:59Z tool call: Read

~~~~
{
 "file_path": "HOME"
}
~~~~

### 2026-12-24T17:45:59Z output

~~~~
1	# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, in every sector (N_↑, N_↓)
2	
3	Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together; for T <= 0.319 0.2533 in every sector, and 0.2545 at fixed N and grand canonical without a field). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in all of these ensembles:
4	
5	- grand canonical, for every chemical potential, also with a field along z (one chemical potential for each spin);
6	- fixed particle number N, for every N (the sum over all S_z);
7	- fixed N_↑ and N_↓, equal or not, for all N_↑ and N_↓ from 0 to L². At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.
8	
9	The constant does not depend on L, on the chemical potentials or on the particle numbers. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.
10	
11	The first version did not cover sectors with both numbers fixed, the second covered |N_↑ - N_↓| <= 1 (`balanced.md`). New in this third version: Section 6 of `proof.md`, `check_field.py`, `test_field.py`, `cert/c` and `cert/d`. Sections 1 to 5, `check_dressed.py`, `cert/a` and `cert/b` are as before, apart from the statement of the theorem, references to the new parts, one corrected estimate in Section 1 (bonds that cross a cutoff circle, see Review), and a clearer definition of the number λ in Sections 2 and 5 (the exact value in the program, not the rounded one that it prints).
12	
13	The proof is in `proof.md` (parts 1 to 6). `balanced.md` (part 7) is a second proof for a special case.
14	
15	1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
16	2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
17	3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with
[... 14161 characters omitted ...]
(Section 6, product formula and Hölder's inequality)
121	- H. Fawzi, O. Fawzi and S. O. Scalet, Certified algorithms for equilibrium states of local quantum Hamiltonians, Nat. Commun. (2024): https://doi.org/10.1038/s41467-024-51592-3 (energy-entropy balance inequalities; the matrix form is Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
122	- H. Araki and G. L. Sewell, KMS conditions and local thermodynamical stability of quantum lattice systems, Commun. Math. Phys. 52, 103 (1977): https://doi.org/10.1007/BF01625778 (abstract only; cited for the inequality by Fawzi, Fawzi and Scalet)
123	- T. Hazra, N. Verma and M. Randeria, Bounds on the superconducting transition temperature: Applications to twisted bilayer graphene and cold atoms, Phys. Rev. X 9, 031049 (2019): https://arxiv.org/abs/1811.12428 (the kinetic energy bounds the stiffness; equations (2) and (3))
124	- T. Koma and H. Tasaki, Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models, Phys. Rev. Lett. 68, 3248 (1992): https://arxiv.org/abs/cond-mat/9709068
125	- M. Qin, H. Shi and S. Zhang, Benchmark study of the two-dimensional Hubbard model with auxiliary-field quantum Monte Carlo method, Phys. Rev. B 94, 085103 (2016): https://doi.org/10.1103/PhysRevB.94.085103 (Table III, used only in `log.md`)
126	
~~~~

### 2026-12-24T17:45:59Z output

~~~~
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
- Two failures of chk/test_field.py were faults of the tests: a spin swap on a file that is symmetric under it, and an altered operator with a wrong charge that was rejected before the spin test. Both replaced; all parts pass (12, ref, swap, swap2, both, vert, vec, lam, spin32, on t/asym), run one by one below two minutes.
- 2026-12-24, production of the cover after the go-ahead (s/prod.sh, queues A, B, C on the rented machine, 3 claims, at most 7.5 GB): strips s5 and s7 first, each through the exact checker, then the others. Files in cover/. The checker used at this stage is the one of the plan; the final run uses the version with the extra test that Q is a singlet.
- chk/test_field.py rewritten: one load of the operators, altered files, altered operators, made-up covers. One expectation of mine was wrong (strip s4 lowered by 1e-4 leaves no gap, because the quadrants cover h >= 1.75 there); the checker was right.
- Part B: partB.md. Cluster runs below two minutes each, here, with nice; two of them hit their limit when the machine was overloaded and were repeated.

## 24 December, step 1 of the update of #6249
- `release/` = public 
[... 8615 characters omitted ...]
.md
issue6492/repo/FINITE.md
issue6492/repo/ANGULAR.md
issue6492/repo/ROTATION.md
issue6492/repo/RATIO.md
issue6492/repo/check_output.txt
issue6492/repo/NEUTRAL.md

release2/cert
release2/cert/c
release2/cert/a
release2/cert/b
release2/cert/d
release2/cert/c/f_s3.npz
release2/cert/c/ops.json
release2/cert/c/f_s4.npz
release2/cert/c/f_s7.npz
release2/cert/c/f_s1.npz
release2/cert/c/f_s5.npz
release2/cert/c/f_s2.npz
release2/cert/c/f_s6.npz
release2/cert/a/k_0.25_0.319_-1_0.25.npz
release2/cert/a/k_0.25_0.319_3_4.npz
release2/cert/a/ops.json
release2/cert/a/k_0.25_0.319_1.75_2.25.npz
release2/cert/a/k_0.25_0.319_1.25_1.75.npz
release2/cert/a/k_0.25_0.319_2.25_3.npz
release2/cert/a/k_0.25_0.319_0.25_0.75.npz
release2/cert/a/k_0.25_0.319_0.75_1.25.npz
release2/cert/b/ops.json
release2/cert/b/k_0.25_0.319_-99_-1.npz
release2/cert/d/f_q2.npz
release2/cert/d/f_q5.npz
release2/cert/d/ops.json
release2/cert/d/f_q3.npz
release2/cert/d/f_q1.npz
release2/cert/d/f_q4.npz
release2/cert/d/f_low.npz
release2/search:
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
fastblock.py
field
gen.cpp
kms.py
mt.py
solve.py
solve2.py
t1.py
t2.py
t3.py
t4.py
t5.py

release2/test_data_field:
f_a.npz
ops.json

release2/trace:
H6-author.md
H6-proof-referee.md
H6-referee.md
H6-review-1.md
README.md
~~~~

### 2026-12-24T17:46:02Z tool call: Bash (Read the competitor's rotation note (local copy))

~~~~
cd HOME cat repo/ROTATION.md; echo; echo ======; wc -c repo/* body6249.md i.json
~~~~

### 2026-12-24T17:46:02Z output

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
[... 7979 characters omitted ...]
Gamma$ include both spins. Then
$$
\mathrm{Rad}=d\Gamma(\sqrt{D_w}P\sqrt{D_w})+O(1)
\le 2\operatorname{tr}(D_w P_+)I+O(1).
$$
Indeed $|w_i-\sqrt{w_i w_j}|\le|w_i-w_j|$ for neighboring sites, so the error has bounded norm by (1). The matrix inequality $P\le P_+$ survives congruence and second quantization, and each positive one-particle eigenvalue can occur at most twice.

The constant diagonal entry of $P_+$ is the discrete momentum average of $(2\cos k_1+2\cos k_2)_+$. Its difference from the continuum average is $O(1/L)$ by Lipschitz continuity. The continuum signed function has zero mean, so its positive part has half its mean absolute value. Substituting $k_1=s+t$, $k_2=s-t$ modulo $2\pi$ preserves normalized uniform measure by the surjective torus homomorphism. The average of $|4\cos s\cos t|$ is $16/\pi^2$, hence $\kappa=16/\pi^2$ works because $W_0/L=O(1)$. The angular condition is $q^2/T\le u\pi^2/64<1/\pi$ with angular norm sum at most two. The exponent is at least $u\pi/4$, which exceeds $0.250125$. All bounds in this range hold directly in every fixed spin-count sector.

======
 14656 repo/ANGULAR.md
  7028 repo/FINITE.md
 15380 repo/NEUTRAL.md
 16752 repo/RATIO.md
 11510 repo/README.md
 11750 repo/ROTATION.md
  9598 repo/check_output.txt
  7219 repo/log.md
  7141 body6249.md
  8765 i.json
109799 total
~~~~

### 2026-12-24T17:46:04Z tool call: Bash (Diff the public earlier proof against the new one)

~~~~
cd HOME ls v6/repo/H06-pair-decay-temperature | head -40; diff <(fold -w 400 v6/repo/H06-pair-decay-temperature/proof.md) <(fold -w 400 work/H6n/release2/proof.md) | head -300
~~~~

### 2026-12-24T17:46:04Z output

~~~~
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
1c1
< # Decay of pair correlations at U = 8 for T >= 0.25, grand canonical and at fixed particle number, even L
---
> # Decay of pair correlations at U = 8 for T >= 0.25 in every sector (N_↑,N_↓), at fixed particle number and grand canonical, even L
4c4
< it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ or N, in b in [0,1] and in T >= 0.25.
---
> it commutes with N. O(1) means bounded uniformly in L, in the two centres x, y, in μ, N or (N_↑,N_↓), in b in [0,1] and in T >= 0.25.
9c9,11
< - (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L².
---
> - (grand canonical with a field) the same bound holds for H - μ_↑N_↑ - μ_↓N_↓ with all real μ_↑, μ_↓;
> - (fixed particle number) the same bound holds in the Gibbs state of H on the space of N particles, all values of S_z, for every N from 0 to 2L²;
> - (every sector) the same bound holds in the Gibbs state of H on the sector of N_↑ and N_↓ particles, for all N_↑, N_↓ from 0 to L².
11c13
< C depends neither on L nor on μ or N. At fixed N the proof shows that C exists, by a compactness argument, and does not give a value for it.
---
> C depends neither on L nor on the chemical potentials or the particle numbers. At fixed N and in the sectors (N_↑,N_↓) the proof shows that C exists, by a compactness argument, and does not give a value for it.
13c15,16
< Not covered: sectors in which N_↑ and N_↓ are both fixed. #5393 (T >= 0.29649) and #5449 (T >= 0.28470) prove the exponent 1/4 there. By averaging, their results also hold at fixed N and in the grand canonical ensemble.
---
> The earlier results #5393 (T >= 0.29649) and #5449 (T >= 0.28470) hold in every sector (N_↑,N_↓), and by averaging in the other ensembles. The statement about sectors includes all of these ensembles. #6492 by Feng-Yuan Kuang, which builds on the second version of this package, has T >= 0.24983 at fixed N, in the grand canonical ensemble and for |N_↑ - N_↓| <= εL² with some ε > 0 that is not explic
> it.
17c20
< ation (Section 1), the bound of the angular part on blocks (Section 2), certificates for the resulting cost at temperature T, valid on wide cells (Section 4), and the argument for fixed particle number (Section 5).
---
> ation (Section 1), the bound of the angular part on blocks (Section 2), certificates for the resulting cost at temperature T, valid on wide cells (Section 4), the argument for fixed particle number (Sec
[... 11614 characters omitted ...]
in the grand canonical ensemble again, also with a field. Sections 4 and 5 prove them with fewer certificates and more spin symmetry. `balanced.md` proves the case |N_↑-N_↓| <= 1 from the certificates of Section 4 alone.
> 
> ## 7. What each part rests on
348a422,424
> | (13) at each vertex, cover of the plane of (μ_↑,μ_↓) | verified by `check_field.py` with integers and rational numbers |
> | every sector (N_↑,N_↓) | proved in Section 6, constant not explicit |
> | sectors with \|N_↑-N_↓\| <= 1 without the certificates of Section 6 | proved in `balanced.md`, constant not explicit |
350c426
< | `test_dressed.py` | tests of the programs, not part of the proof |
---
> | `test_dressed.py`, `test_field.py` | tests of the programs, not part of the proof |
354c430
< **Not proved here:** the exponent 1/4 at any T below 0.25; anything for sectors in which N_↑ and N_↓ are both fixed (there #5449 has T >= 0.28470); a value of C at fixed N. The statement gives a lower bound on a decay exponent. It says nothing on whether or where there is a transition.
---
> **Not proved here:** the exponent 1/4 at any T below 0.25 (#6492 has T >= 0.24983 for small |N_↑-N_↓|/L²); a value of C at fixed N or in a sector (N_↑,N_↓). The statement gives a lower bound on a decay exponent. It says nothing on whether or where there is a transition.
~~~~

### 2026-12-24T17:51:15Z tool call: Bash (Read the first half of the field checker)

~~~~
cd HOME cat -n check_field.py | sed -n 1,260p
~~~~

### 2026-12-24T17:51:15Z output

~~~~
     1	#!/usr/bin/env python3
     2	"""Exact check of upper bounds kappa on the dressed kinetic density Q (as in check_dressed.py) in states with two chemical potentials, one for each
     3	spin: H - mu_u N_u - mu_d N_d, hopping 1, U = 8, for all (T, mu_u, mu_d) in the cells of a cover.          usage: check_field.py CERTDIR [CERTDIR ..]
     4	
     5	Symmetries used: translations, D4, complex conjugation, spin rotations about the z axis.  No spin flip, no other spin rotations.
     6	Dropping spin >= 2: P(A) = (average of 1+3cos(theta) over all rotations of A) keeps the parts of spin 0 and 1 (S_z = 0) and removes the rest; |P(A)| <= 5/3 |A|.
     7	All squares and expressions used have spin <= 1, which load_ops tests, and [H,A] may be replaced by [H,P(A)], so P applied to the identity bounds the rest by 5/3 sum |r_m|.
     8	File f_*.npz: strip [T1,T2]; vertices v_1..v_n in the plane (mu_u,mu_d); directions in which the cell is unbounded; energy-entropy vectors E{q} with a
     9	spin label (0 up, 1 down), the same at all vertices; for each c = 2v+t (vertex v, temperature T_{t+1}) squares R{c}_{q} and multipliers lam{c}.
    10	At each c the program verifies in integers   -Q = sum of squares + sum of energy-entropy expressions + sum_A lam_A [H,A] + r_1 + sum_m r_m m   modulo
    11	translations, D4, complex conjugation and operators of total spin >= 2 (see spin_reduction), and kappa_c = -r_1 + (5/3) sum |r_m|.
    12	An operator of the 'eeb' blocks changes N_u by -ch and leaves N_d; its spin-flipped image changes N_d.  The expression for spin s contains +ch mu_s P+P, so it is
    13	affine in (T,mu_u,mu_d), and a cell may be unbounded towards mu_s = -infinity (+infinity) if all its expressions for spin s have ch = +1 (-1).
    14	Cover: the plane is reduced to mu_u >= mu_d, mu_u + mu_d <= 8 by spin flip and by the particle-hole map."""
    15	import sys,os,json,time,math,glob,numpy as np
    16	from fractions import Fraction as F
    17	if not __debug__: sys.exit('do not run with -O')
    18	LIM=9                                                           # largest coordinate in ops.json; keys hold coordinates up to 63, see orb and the test in canon
    19	t0=time.time(); SH=34; QB=24; QC=1<<QB; AQ=4096
    20	class Bad(Exception): pass
    21	def need(c,msg):
    22	  if not c: raise Bad(msg)
    23	# ---------------------------------------------------------------- algebra.  orbital = ((x+64)<<8 | (y+64)<<1 | spin); monomial = (P,Q): c+_P0 c+_P1 .. c_Q0 c_Q1 ..
    24	D4=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
    25	orb=lambda s,x,y:((x+64)<<8)|((y+64)<<1)|s
    26
[... 14472 characters omitted ...]
4	  """rational upper bound of e^x"""
   245	  need(abs(x)<=12,'x'); y=abs(x)/16; s=t=F(1)
   246	  for k in range(1,16): t=t*y/k; s+=t
   247	  lo=s**16; hi=(s+2*t*y/16)**16; r=hi if x>=0 else 1/lo; return F(math.ceil(r*(1<<60)),1<<60)       # y <= 3/4: the rest of the series is below 2 t y/16
   248	def gram(R):
   249	  a=R>>17; b=R-(a<<17); m=a.T@b; O=lambda v:v.astype(object); return (O(a.T@a)<<34)+(O(m+m.T)<<17)+O(b.T@b)      # R^T R, all sums below 2^63
   250	def contract(e,Y,n):
   251	  """sum over the entries (i,j,k,v) of Y_ij v into place k; Y has Python integers, split into 30-bit parts"""
   252	  I,J,K,V=e; o=np.zeros(n,object)
   253	  if not len(V): return o
   254	  need(int(abs(V).sum())<2**31,'integer range'); sg=np.where(Y<0,-1,1).astype(np.int64); A=abs(Y); sh=0
   255	  while A.any(): v=np.zeros(n,np.int64); np.add.at(v,K,((A&(2**30-1)).astype(np.int64)*sg)[I,J]*V); o=o+v.astype(object)*(1<<sh); A=A>>30; sh+=30
   256	  return o
   257	def part(e,k,s): return e[k] if s==0 else e['F'][k]
   258	def eeb(e,s,R,x,T,mu,n):
   259	  """coefficients (times 2^(2 SH + QB), rounded up) of the energy-entropy expression at (T,mu) for the vectors f = R[:,0], z_j = R[:,j]"""
   260	  need(R.shape[1] in(1,1+len(S_)),'shape'); ex=exp_up(x); up=lambda v:math.ceil(v*QC); Y=gram(R[:,0]); YC=Y*QC; m=e['ch']*mu
~~~~

### 2026-12-24T17:51:16Z tool call: Bash (Read the second half of the field checker)

~~~~
cd HOME cat -n check_field.py | sed -n 258,420p
~~~~

### 2026-12-24T17:51:16Z output

~~~~
   258	def eeb(e,s,R,x,T,mu,n):
   259	  """coefficients (times 2^(2 SH + QB), rounded up) of the energy-entropy expression at (T,mu) for the vectors f = R[:,0], z_j = R[:,j]"""
   260	  need(R.shape[1] in(1,1+len(S_)),'shape'); ex=exp_up(x); up=lambda v:math.ceil(v*QC); Y=gram(R[:,0]); YC=Y*QC; m=e['ch']*mu
   261	  if R.shape[1]==1: YG=Y*up(m-T*(1+x-ETA)); YR=Y*up(T*ex)          # one vector: u ln(u/v) >= (1+x)u - e^x v, weakened by eta
   262	  else:
   263	    YG=Y*up(m-T*(x-ETA+W0)); YR=Y*up(T*W0*ex)
   264	    for j in range(len(S_)): Zj=gram(R[:,1+j]); YG=YG+gram(R[:,0]-R[:,1+j])*up(T*W_[j]/S_[j])+Zj*up(-T*W_[j]); YR=YR+Zj*up(T*W_[j]*ex)
   265	  return contract(part(e,'C',s),YC,n)+contract(part(e,'G',s),YG,n)+contract(part(e,'R',s),YR,n)
   266	def ints(z,name,ndim): v=z[name]; need(v.dtype==np.int64 and v.ndim==ndim and (v.size==0 or max(int(v.max()),-int(v.min()))<2**42),name); return v
   267	def start(z,Q):
   268	  """the operator -Q; Q = 2(K_1 + D_11) after the D4 average"""
   269	  a=int(ints(z,'a',0)); need(abs(a)<=AMAX,'a'); res=np.zeros(len(mons),object)                        # amplitude a/4096
   270	  for d,f in zip(Q,(F(1),F(-2*a,AQ),F(a*a,AQ*AQ))):
   271	    for k,v in d.items(): w=2*f*v*(1<<(2*SH+QB)); need(w.denominator==1,'scale'); res[k]-=int(w)
   272	  return a,res
   273	def vectors(z,name,e): R=ints(z,name,3); need(R.shape[0]<=400 and R.shape[2]==e['n'],name); return R
   274	def finish(res,lam,ST,full):
   275	  """subtract the commutators, reduce by spin rotations and return kappa = -r_1 + sum |r_m| and the second term"""
   276	  one=1<<(2*SH+QB); need(lam.shape==(len(ST),),'lam'); fin={}
   277	  for l,s in zip(lam.tolist(),ST):
   278	    for k,v in s.items(): res[k]-=l*v<<(SH+QB)
   279	  for k in range(len(mons)):
   280	    if res[k]:
   281	      for i,b in full[k].items(): fin[i]=fin.get(i,0)+b*res[k]
   282	  r1=F(fin.pop(ids[(),()],0))/one; tot=sum(abs(v) for v in fin.values())/one; return -r1+F(5,3)*tot,float(tot)
   283	def square(z,name,e,s): R=vectors(z,name,e); need(R.shape[1]==1,'shape'); return contract(part(e,'G',s),gram(R[:,0])*QC,len(mons))
   284	DIRS=((-1,0),(1,0),(0,-1),(0,1))
   285	def cell(fn,BL,ST,Q,full):
   286	  """returns the strip, a, the vertices, the directions, [(T_c, kappa_c)], the largest rest"""
   287	  z=np.load(fn,allow_pickle=False); T1,T2=[F(float(v)).limit_denominator(10**6) for v in z['strip']]; need(0<T1<T2,'strip'); n=len(mons); a,res=start(z,Q)
   288	  V=ints(z,'vertices',2); need(V.shape[1]==2 and 1<=len(V)<=20,'vertices'); V=[(F(x,1000),F(y,1000)) for x,y in V.tolist()]; need(all(abs(x)<50 and abs(y)<50 for x,y in V),'vertices')
   28
[... 4987 characters omitted ...]
tices',' '.join('(%g,%g)'%v for v in V)); continue
   356	    good+=k; cells.append(region(V,D,sym))
   357	  rest=uncovered(cells)
   358	  for P in rest[:20]: print('not covered:',' '.join('(%g,%g)'%(float(x),float(y)) for x,y in P))
   359	  need(T2>=F(319,1000) and not rest,'NO COMPLETE COVER')
   360	  # rotation with q = lam/8 for T1 <= T <= T2: kappa <= 16 T/(pi lam) gives the exponent 4q - pi kappa q^2/T >= lam/4; angular condition 2 (q^2/4) N/T < 1/pi, strongest at T1
   361	  import angular; nb=angular.bound(abs(a),norms); lam=min(min(16*T/(PI_HI*v) for T,v in good),F(11,10)); al=128*T1/(PI_HI*lam*lam); need(lam>1 and nb<al,'angular part')
   362	  print(f'angular part: N <= {float(nb):.3f} for |a| = {abs(a)}/4096, allowed {float(al):.3f}')
   363	  print(f'ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and {float(T1):g} <= T <= {float(T2):g}, lambda = {float(lam):.6f}; decay exponent at least lambda/4 = {float(lam/4):.6f} there')
   364	  print(f'for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = {float(F(319,4000)*PI_LO):.6f}'); return lam
   365	if __name__=='__main__':
   366	  try: quadrature(); verdict([c for d in sys.argv[1:] for c in folder(d)])
   367	  except Bad as e: print('REJECTED:',e); sys.exit(1)
~~~~

### 2026-12-24T17:54:57Z tool call: Bash (Show checker outputs, rounding sites and the angular bound program)

~~~~
cd HOME cat check_output.txt; echo ------; cat check_output_field.txt; echo -----; grep -n "PI_HI\|PI_LO\|lam\b\|lam=\|11,10\|ceil\|floor\|round\|limit_denominator\|%.6f\|:.6f\|:.3f" check_dressed.py | head -60; echo ----; cat angular.py
~~~~

### 2026-12-24T17:54:57Z output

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
------
$ python check_field.py cert/c cert/d
50 blocks, 109526 moments, 82251 independent, t=148s
f_s1.npz T [0.25,0.319] vertices (1,-3) (2.25,-1.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.206670 1.236073 1.251829 1.258323 residual 1.5e-03 margin 0.02141 t=208s
f_s2.npz T [0.25,0.319] vertices (2.25,-1.75) (2.75,-1.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.244755 1.244011 1.250912 1.249770 residual 1.5e-03 margin 0.02233 t=272s
f_s3.npz T [0.25,0.319] vertices (2.75,-1.25) (3.25,-0.75) unbounded [] both spins alike a = -160/4096 kappa <= 1.252014 1.247152 1.245706 1.241347 residual 1.4e-03 margin 0.02123 t=348s
f_s4.npz T [0.25,0.319] vertices (3.25,-0.75) (3.75,-0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.256281 1.247959 1.239399 1.233728 residual 3.2e-03 margin 0.01696 t=407s
f_s5.npz T [0.25,0.319] vertices (3.75,-0.25) (4.25,0.25) unbounded [] both spins alike a = -160/4096 kappa <= 1.243411 1.236094 1.224683 1.220319 residual 4.1e-03 margin 0.02983 t=463s
f_s6.npz T [0.25,0.319] vertices (4.25,0.25) (5,1) unbounded [] both spins alike a = -160/4096 kappa <= 1.210554 1.200569 1.186060 1.185219 residual 2.5e-03 margin 
[... 6463 characters omitted ...]
J=ck.poly([[g,[[0,s,*i],[1,s,*j]]] for s in(0,1) for g,i,j in((1,(0,0),(1,0)),(-1,(1,0),(0,0)))])
  sw=lambda p:ck.act(4,p); Bs=(B,sw(B)); Js=(J,sw(J)); r={}
  for n in(0,1):
    # [H,B_n] split by the bond of the hopping term (n) or the on-site term
    HB={}; full=ck.comH(Bs[n],U); S=set(st(Bs[n]))
    for (P,Q),c in full.items(): out=tuple(sorted(set(st({(P,Q):1}))-S)); HB.setdefault(out,{})[P,Q]=c
    for m in(0,1):
      r['P',m,n]=sum((norm(com(shift(Bs[m],v),Js[n])) for v in overlap(Js[n],Bs[m])),F(0)); r['M',m,n]=F(0); tot={}
      for out,q in HB.items():
        for v in overlap(q,Bs[m]): t=com(shift(Bs[m],v),q); r['M',m,n]+=norm(t,2); [tot.__setitem__(k,tot.get(k,0)+c) for k,c in t.items()]
      ck.need(ck.origin(tot)==ck.origin(ck.commute(Bs[m],full)),'the pieces do not add up to the commutator')
  return r
def bound(a4,r=None):
  """N(O_c)+N(O_s) for |a| <= a4/4096.  N(K_1-K_2) <= 2: the one-body matrix h of K_1-K_2 on a rectangle has tr h = 0 and tr h^2 <= 4 |rectangle|"""
  a=F(a4,4096); r=r or pieces(); return 2+2*a*(r['P',0,0]+r['P',1,1]+r['P',0,1]+r['P',1,0])+a*a*(r['M',0,0]+r['M',1,1]+r['M',0,1]+r['M',1,0])
if __name__=='__main__':
  r=pieces()
  for k,v in sorted(r.items()): print(k,float(v))
  for a4 in (100,150,170,200): print('|a| <= %d/4096: N(O_c)+N(O_s) <= %.4f'%(a4,float(bound(a4,r))))
~~~~

### 2026-12-24T17:55:59Z tool call: Bash (Inspect certificate metadata: charges, spin labels, vertices, unbounded directions)

~~~~
mkdir -p HOME && cd HOME && cat > insp.py <<'EOF'
import sys, json, numpy as np, glob, os
R = sys.argv[1]
for d in ('c','d'):
    D = os.path.join(R,'cert',d)
    z = json.load(open(os.path.join(D,'ops.json')))
    print('==', d, 'keys', list(z.keys()), 'U', z['U'], 'blocks', len(z['blocks']), 'stationary', len(z['stationary']))
    info=[]
    for i,b in enumerate(z['blocks']):
        # charge of first monomial of first op
        qs=set()
        for p in b['ops']:
            for coef,m in p:
                du=sum(1 for o in m if o[0]==0 and o[1]==0)-sum(1 for o in m if o[0]==1 and o[1]==0)
                dd=sum(1 for o in m if o[0]==0 and o[1]==1)-sum(1 for o in m if o[0]==1 and o[1]==1)
                qs.add((du,dd))
        info.append((b['kind'],tuple(qs),len(b['ops']),b['H']))
    from collections import Counter
    print(Counter((k,q) for k,q,_,_ in info))
    for fn in sorted(glob.glob(os.path.join(D,'f_*.npz'))):
        f=np.load(fn,allow_pickle=False)
        B=f['eblocks']
        use={0:Counter(),1:Counter()}
        for b,x4,s in B.tolist():
            k,q,n,H=info[b]
            assert k=='eeb' and len(q)==1
            use[s][q[0]]+=1
        nv=len(f['vertices'])
        sq=[len(f[f'blocks{c}']) for c in range(2*nv)]
        xs=sorted(set(B[:,1].tolist()))
        shapes=Counter(f[f'E{q}'].shape[1] for q in range(len(B)))
        print(os.path.basename(fn),'strip',f['strip'],'vert',f['vertices'].tolist(),'unb',f['unbounded'].tolist(),'a',int(f['a']),'nE',len(B),'spin0 charges',dict(use[0]),'spin1 charges(unflipped)',dict(use[1]),'x4 range',xs[0],xs[-1],'Ecols',dict(shapes),'nsq',sq)
EOF
python -I insp.py HOME
~~~~

### 2026-12-24T17:56:00Z output

~~~~
== c keys ['U', 'blocks', 'stationary'] U 8 blocks 50 stationary 970
Counter({('sos', ((-1, 0),)): 5, ('sos', ((1, 0),)): 5, ('sos', ((0, 0),)): 5, ('sos', ((1, -1),)): 5, ('sos', ((-1, -1),)): 5, ('sos', ((-2, 0),)): 5, ('sos', ((1, 1),)): 5, ('sos', ((2, 0),)): 5, ('eeb', ((-1, 0),)): 5, ('eeb', ((1, 0),)): 5})
f_s1.npz strip [0.25  0.319] vert [[1000, -3000], [2250, -1750]] unb [] a -160 nE 208 spin0 charges {(-1, 0): 79, (1, 0): 25} spin1 charges(unflipped) {(-1, 0): 79, (1, 0): 25} x4 range -24 8 Ecols {1: 18, 8: 190} nsq [47, 43, 39, 48]
f_s2.npz strip [0.25  0.319] vert [[2250, -1750], [2750, -1250]] unb [] a -160 nE 222 spin0 charges {(-1, 0): 80, (1, 0): 31} spin1 charges(unflipped) {(-1, 0): 80, (1, 0): 31} x4 range -24 8 Ecols {1: 14, 8: 208} nsq [35, 36, 35, 35]
f_s3.npz strip [0.25  0.319] vert [[2750, -1250], [3250, -750]] unb [] a -160 nE 306 spin0 charges {(-1, 0): 81, (1, 0): 72} spin1 charges(unflipped) {(-1, 0): 81, (1, 0): 72} x4 range -24 8 Ecols {1: 14, 8: 292} nsq [30, 32, 32, 29]
f_s4.npz strip [0.25  0.319] vert [[3250, -750], [3750, -250]] unb [] a -160 nE 234 spin0 charges {(-1, 0): 55, (1, 0): 62} spin1 charges(unflipped) {(-1, 0): 55, (1, 0): 62} x4 range -24 8 Ecols {1: 22, 8: 212} nsq [35, 34, 34, 30]
f_s5.npz strip [0.25  0.319] vert [[3750, -250], [4250, 250]] unb [] a -160 nE 222 spin0 charges {(-1, 0): 53, (1, 0): 58} spin1 charges(unflipped) {(-1, 0): 53, (1, 0): 58} x4 range -24 8 Ecols {1: 26, 8: 196} nsq [34, 33, 37, 36]
f_s6.npz strip [0.25  0.319] vert [[4250, 250], [5000, 1000]] unb [] a -160 nE 268 spin0 charges {(-1, 0): 63, (1, 0): 71} spin1 charges(unflipped) {(-1, 0): 63, (1, 0): 71} x4 range -24 8 Ecols {1: 22, 8: 246} nsq [29, 32, 40, 38]
f_s7.npz strip [0.25  0.319] vert [[5000, 1000], [6000, 2000]] unb [] a -160 nE 266 spin0 charges {(-1, 0): 65, (1, 0): 68} spin1 charges(unflipped) {(-1, 0): 65, (1, 0): 68} x4 range -24 8 Ecols {1: 22, 8: 244} nsq [36, 33, 40, 40]
== d keys ['U', 'blocks', 'stationary'] U 8 blocks 46 stationary 342
Counter({('sos', ((-1, 0),)): 5, ('sos', ((1, 0),)): 5, ('sos', ((0, 0),)): 5, ('sos', ((1, -1),)): 5, ('sos', ((-1, -1),)): 5, ('sos', ((-2, 0),)): 5, ('sos', ((1, 1),)): 5, ('sos', ((2, 0),)): 5, ('eeb', ((-1, 0),)): 3, ('eeb', ((1, 0),)): 3})
f_low.npz strip [0.25  0.319] vert [[1000, -3000]] unb [0, 2] a -160 nE 50 spin0 charges {(-1, 0): 25} spin1 charges(unflipped) {(-1, 0): 25} x4 range -24 8 Ecols {1: 16, 8: 34} nsq [41, 41]
f_q1.npz strip [0.25  0.319] vert [[1000, -2000]] unb [1, 2] a -160 nE 53 spin0 charges {(1, 0): 26} spin1 charges(unflipped) {(-1, 0): 27} x4 range -24 8 Ecols {1: 19, 8: 34} nsq [46, 44]
f_q2.npz strip [0.25  0.319] vert [[2000, -1000]] unb [1, 2] a -160 nE 48 spin0 charges {(1, 0): 22} spin1 charges(unflipped) {(-1, 0): 26} x4 range -24 8 Ecols {1: 14, 8: 34} nsq [43, 42]
f_q3.npz strip [0.25  0.319] vert [[3000, 0]] unb [1, 2] a -160 nE 48 spin0 charges {(1, 0): 24} spin1 charges(unflipped) {(-1, 0): 24} x4 range -24 8 Ecols {1: 15, 8: 33} nsq [37, 38]
f_q4.npz strip [0.25  0.319] vert [[4000, 1000]] unb [1, 2] a -160 nE 51 spin0 charges {(1, 0): 26} spin1 charges(unflipped) {(-1, 0): 25} x4 range -24 8 Ecols {1: 16, 8: 35} nsq [36, 36]
f_q5.npz strip [0.25  0.319] vert [[5000, 2000]] unb [1, 2] a -160 nE 51 spin0 charges {(1, 0): 28} spin1 charges(unflipped) {(-1, 0): 23} x4 range -24 8 Ecols {1: 17, 8: 34} nsq [34, 34]
~~~~

### 2026-12-24T17:56:31Z tool call: Bash (Diff balanced.md and programs against the public copy; check printed constants)

~~~~
cd HOME diff <(fold -w 300 v6/repo/H06-pair-decay-temperature/balanced.md) <(fold -w 300 work/H6n/release2/balanced.md); echo "--- diff of programs:"; diff -q v6/repo/H06-pair-decay-temperature/check_dressed.py work/H6n/release2/check_dressed.py; diff -q v6/repo/H06-pair-decay-temperature/angular.py work/H6n/release2/angular.py; cd v6/repo && git log --oneline | head -5; git tag | tail -5; python -I -c "
import math
print('16*0.319/pi',16*0.319/math.pi,'16*.25/pi',4/math.pi,'16/pi^2',16/math.pi**2,'8/pi^2',8/math.pi**2)
print('0.319pi/4',0.319*math.pi/4,'q',0.319*math.pi/8,'q^2/T',(0.319*math.pi/8)**2/0.319)
print('lam dressed',4/math.pi/1.250274,'lam field',4/math.pi/1.256281, 4/3.14159266/1.256281)
print('128*.25/(pi*1.21)',32/math.pi/1.21, '4/(1.1pi)',4/1.1/math.pi)
print('2+80.01a+815.8a^2 at 200/4096',2+80.01*200/4096+815.8*(200/4096)**2,' at 160/4096',2+80.01*160/4096+815.8*(160/4096)**2)
"
~~~~

### 2026-12-24T17:56:31Z output

~~~~
3,4c3,4
< This text extends `proof.md` to sectors in which N_↑ and N_↓ are both fixed and differ by at most 1. It uses the certificates of `proof.md` and no new ones. Notation and the numbers of sections, equations and theorems are those of `proof.md`. The statement there that sectors with both numbers fixed 
< are not covered refers to that text alone.
---
> This text extends `proof.md` to sectors in which N_↑ and N_↓ are both fixed and differ by at most 1. It uses the certificates of `proof.md` and no new ones. Notation and the numbers of sections, equations and theorems are those of `proof.md`. Section 6 of `proof.md` covers all sectors with a second 
> set of certificates. This text is an independent proof for the sectors named, from the certificates of Section 4 alone.
60c60
< m has an edge, which acts like a field, and the argument does not apply. These sectors would need certificates with two chemical potentials, one for each spin. For them the best threshold that we know is T >= 0.28470 of #5449.
---
> m has an edge, which acts like a field, and the argument does not apply. For these sectors Section 6 of `proof.md` uses certificates with two chemical potentials, one for each spin. #6492 closes the step from bounded m to m <= εL² in another way, by a comparison of partition functions.
--- diff of programs:
a80b5e8 H6: T >= 0.25 also at fixed N_up and N_down that differ by at most 1
85afeec Add H6: pair correlations decay at least as fast as r^(-1/4) for T >= 0.25
e58b8c4 Add H3: certified ceiling on uniform d-wave pair order
73c10bf Add H16: charge gap at half filling for U >= 15
20f150f Certified bounds for the square-lattice Hubbard model at U = 8: H13 and H12
v1
v2
v3
v4
v5
16*0.319/pi 1.6246536590820677 16*.25/pi 1.2732395447351628 16/pi^2 1.6211389382774044 8/pi^2 0.8105694691387022
0.319pi/4 0.250542014123786 q 0.125271007061893 q^2/T 0.04919380943667977
lam dressed 1.0183684094327825 lam field 1.0134990059828675 1.0134990039148912
128*.25/(pi*1.21) 8.418112692463886 4/(1.1pi) 1.1574904952137843
2+80.01a+815.8a^2 at 200/4096 7.851757049560547  at 160/4096 6.37020263671875
~~~~

### 2026-12-24T17:59:02Z tool call: Bash (Read the competitor issue body and its remarks on this proof)

~~~~
cd HOME python -I -c "
import json
d=json.load(open('i.json'))
print(list(d.keys()) if isinstance(d,dict) else type(d))
print(d.get('title')); print(d.get('body')[:9000])
"; echo ======; grep -n -i "6249\|Wang\|cutoff\|crossing\|slip\|gap\|error\|correct" repo/README.md | head -40
~~~~

### 2026-12-24T17:59:02Z output

~~~~
['url', 'repository_url', 'labels_url', 'comments_url', 'events_url', 'html_url', 'id', 'node_id', 'number', 'title', 'user', 'labels', 'state', 'locked', 'assignees', 'milestone', 'comments', 'created_at', 'updated_at', 'closed_at', 'assignee', 'author_association', 'issue_field_values', 'type', 'status', 'active_lock_reason', 'sub_issues_summary', 'issue_dependencies_summary', 'body', 'closed_by', 'reactions', 'timeline_url', 'performed_via_github_app', 'state_reason', 'pinned_comment']
[PC-4354] Solution: H6 pair decay for a positive spin-polarization window at T >= 0.24983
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

[v3 materials](https://github.com/fykuang02/PC-4354-H6/tree/v3/spin-window) · [Adjacent-spin proof](ht
[... 5517 characters omitted ...]
 only with the explicit flag below. It verifies their SHA-256 values. Inspect the modules before the second command, which imports them. A full run takes several minutes and rewrites the two JSON results.
121:[anchor.py](anchor.py) runs the original quadrature, symmetry reduction, cell checks and angular norm bound. For the extra formal row the integer Gram matrix of the first vector column multiplies the commutator table by $2^{24}$ and the direct Gram table by $h\mu\,2^{24}$. The latter is integral at each finite endpoint. The reverse Gram term has coefficient zero. The original vector denominator is $2^{34}$ and the combined scale is $2^{92}$. All endpoint values in [computed.json](computed.json) are exact rational strings. Each row lists file, left and right chemical limits, selected endpoint, $k_0,k_t,k_u$. The left marker $-99$ denotes an unbounded interval. [confirmation.json](confirmation.json) contains the angular value and table fingerprint. A second pass with [replay.py](review/replay.py) uses direct arbitrary-precision integer contractions and checks all 45 table values. It shares the upstream operator tables and rational symmetry reduction. The printed floating cutoffs serve only as diagnostics. The fast test encloses $\pi$ by the alternating series in Machin's formula and compares fractions exactly.
~~~~

### 2026-12-24T17:59:07Z tool call: Bash (Search competitor notes for other criticisms of this proof)

~~~~
cd HOME grep -n -i "wang\|qualif\|needs a\|not justified\|incomplete\|differs from\|correction\|v5" NEUTRAL.md ANGULAR.md FINITE.md RATIO.md log.md | cut -c1-420 | head -40
~~~~

### 2026-12-24T17:59:07Z output

~~~~
NEUTRAL.md:3:This proof follows the reference-operator argument of PERSON, [#6249, v5, Sections 3–5](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md) and [the balanced supplement](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/balanced.md). We give a direct
ANGULAR.md:3:This proof checks and adapts the angular argument of [PERSON, v5, Section 2 and Appendix A](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md). The heat argument originates in [Feng-Yuan Kuang, v1, Sections 3–4](https://github.com/fykuang02/PC-4354-H6/blob/v1/submission/H6.tex). We use a fixed enclosing box, specify the
ANGULAR.md:149:Iterate for $U=e^{X/2^k}$, $V=e^{Y/2^k}$ starting at exponent $2^k$. The left side tends to $\operatorname{Tr}e^{X+Y}$, since a single product differs from $e^{(X+Y)/2^k}$ by $O(2^{-2k})$ in norm and the telescoping difference over $2^k$ factors tends to zero.
FINITE.md:3:This is a guide to the finite part of the proof. The vectors, operator lists, quadrature and algebra routines are those of PERSON's [version a80b5e8](https://github.com/PERSON/hubbard-2d-certificates/tree/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature). The new zero-parameter identities and interpolation are described in the [main proof](../README.md). The analytic input to the fo
FINITE.md:50:The Gram vectors have denominator $2^{34}$, giving the common scale $2^{92}$ after the square-coefficient factor $2^{24}$. A stationary multiplier needs a shift of 58 bits at this scale. The split Gram computation is safe even for a difference of two vector entries. Its absolute value is below $2^{43}$, the signed high part after shifting 17 bits is at most $2^{26}$ in absolute value, and the low part is
RATIO.md:3:This note gives an independent analytic route to extending the fixed-spin argument in PERSON's [Physics Commons #6249](https://github.com/OpenRSI-Foundation/physics-commons/issues/6249), version [a80b5e8](https://github.com/PERSON/hubbard-2d-certificates/tree/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature). The partition-function result below is unconditional. The application in Se
log.md:3:- 20:25–20:27. Read the current join instructions, Hubbard collection page and permanent parent record, then queried the contributions and issues (python -B day24/readpublic.py). The receipts on #5393 and #5449 record AI-checked acceptance. The latter's exact sufficient threshold is 0.28470
[... 24 characters omitted ...]
s a newer submission under review and claims both target temperatures except in general sectors 
log.md:5:- 20:29–20:32. Read v5 Sections 1–5, the checker modules and the certificate manifests. Ran python -B day24/inputs.py to download the two operator lists and eight arrays and verify each Git blob id. Started python -I -B day24/anchor.py at 20:31:53. It reuses the pinned v5 integer routines and checks a new formal zero-temperature endpoint with the same vectors as at 1/4. The endpoint is used for polynomial co
log.md:11:- 20:42–20:43. Rechecked the analytic dependency list and wrote the reproduction instructions. The limit-state argument relies on the Wang v5 inputs described in the README. The bounds in the near-saturation theorem and adjacent-spin ratio theorem have separate proofs. At this stage the work was local. This log is a research summary. It does not include an exported agent trajectory.
log.md:13:- 20:48–20:50. Started a separate adversarial proof audit. Read the pinned v5 rotation, heat kernel estimate, local tests, sector limit and balanced supplement against the new arguments. At 20:49:31 launched python -I -B day24/review/replay.py for a second pass with ordinary integer accumulation. Checked the public submission template and the H6 review discussion with python -I -B github/check_v3.py. The fi
~~~~

### 2026-12-24T17:59:11Z tool call: Bash (Read intros of the competitor's angular and neutral notes)

~~~~
cd HOME sed -n 1,12p ANGULAR.md | cut -c1-1800; echo ....; sed -n 1,10p NEUTRAL.md | cut -c1-1500; echo; sed -n 13,16p log.md | cut -c1-2500
~~~~

### 2026-12-24T17:59:11Z output

~~~~
# The angular trace estimate, including fixed spin sectors

This proof checks and adapts the angular argument of [PERSON, v5, Section 2 and Appendix A](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md). The heat argument originates in [Feng-Yuan Kuang, v1, Sections 3–4](https://github.com/fykuang02/PC-4354-H6/blob/v1/submission/H6.tex). We use a fixed enclosing box, specify the numerical slack after discarding boundary terms, and give a separate integer calculation of a sufficient norm bound using local occupation states.

## 1. Statement

On the periodic square of side $L$ let $H=-\sum_b K_b+8\sum_i n_{i\uparrow}n_{i\downarrow}$, with $b$ ranging over nearest-neighbor bonds. On the oriented bond $(0,e_\mu)$ put

$$
\begin{aligned}
K_\mu &= \sum_\sigma(c^\dagger_{0\sigma}c_{e_\mu\sigma}+\mathrm{h.c.}),\\
J_\mu &= \sum_\sigma(c^\dagger_{0\sigma}c_{e_\mu\sigma}-\mathrm{h.c.}),\\
....
# The radial bound from neutral tests at fixed particle number

This proof follows the reference-operator argument of PERSON, [#6249, v5, Sections 3–5](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/proof.md) and [the balanced supplement](https://github.com/PERSON/hubbard-2d-certificates/blob/a80b5e8f57cd0a2eaf5614f7740dfa2da1aa0a41/H06-pair-decay-temperature/balanced.md). We give a direct argument using an extreme maximizer, central perturbations and finite moment matrices. In particular no disintegration theorem, ensemble equivalence or a priori clustering assumption is needed.

## 1. Statement

Use the [rotation notation](ROTATION.md), $W_0=\sum_i w_i$, $\mathrm{Rad}=\sum_i w_i\tau_i Q$ and $\delta B=[H,B]$ for any local observable. The interaction has finite range so this last expression stabilizes on large tori. We work on the compact temperature strip of the [main proof](../README.md). Write $b_*(T)=16T/(\pi\lambda)$ and assume its verified strict certificate bound $0<\kappa(T)<b_*(T)$ throughout this strip.

At fixed $N$ include **all** spin projections in the trace and let $\langle\cdot\rangle$ denote the state with density proportional to $g(\widehat S)e^{-H_b/T}$. Use either $g=1$ or


- 20:48–20:50. Started a separate adversarial proof audit. Read the pinned v5 rotation, heat kernel estimate, local tests, sector limit and balanced supplement against the new arguments. At 20:49:31 launched python -I -B day24/review/replay.py for a second pass with ordinary integer accumulation. Checked the public submission template and the H6 review discussion with python -I -B github/check_
[... 219 characters omitted ...]
ond. ROTATION.md now bounds the true bond coefficients by a square-summable envelope and controls all higher-order terms with a fourth-power sum. ANGULAR.md explicitly uses preservation of both spin counts. The independent command python -I -B -S day24/review/verify_angular.py gave 3299/512 using exact column sums on at most four sites. NEUTRAL.md gives a direct derivation of the common chemical potential by an extreme maximizer, central perturbations and finite matrix compressions. FINITE.md records the signs of all quadratic terms and the scale checks.
- 20:54–20:56. Cross-checked the signs of the chemical fields and the stationary commutators, the ordering of the spin cutoff and width choices, and how the unperturbed ratio enters the rotated trace. Documented two ways to handle total densities at the endpoints. Checked the relative links and equation delimiters in the proof notes.
- 20:56–20:57. The second run reproduced all 45 exact residual bounds in 16,703 direct contractions of 816,928,352 table entries. It also reproduced the angular value 10436090317/1638400000. The run shares the operator and symmetry constructions with the first computation. Packaged only the selected proof files, scripts, data summaries and logs. Ran python -I -B -S day24/pack_v3.py for checksums and short tests in a clean extraction.
~~~~

### 2026-12-24T17:59:25Z tool call: Bash (Numerical test of the corrected coefficient bound and weight sums near the cutoff circles)

~~~~
cd HOME && cat > t_a.py <<'EOF'
# (a) bonds crossing a cutoff circle: coefficients d_b^2 of W=[X,Y] versus q^2 w_i and q^2 max(w at the two ends); sums uniform in R (so in L)
import numpy as np
def run(a0,R,q=1.0):
    n=int(R)+4; g=np.arange(-n,n+1); X,Y=np.meshgrid(g,g,indexing='ij'); r=np.hypot(X,Y)
    ell=np.where(r<R,np.log(R/np.maximum(a0,r)),0.0)
    phi=-q*ell                                   # one centre (the other is far away: disjoint discs)
    ann=(r>a0)&(r<R); w=np.where(ann,1/np.maximum(r,1e-9)**2,0.0)
    out={}
    viol=0; mx_same=0; mx_end=0; s4=0; nb0=0; err=0.0
    gx=np.where(ann,-q*X/np.maximum(r,1e-9)**2,0.0); gy=np.where(ann,-q*Y/np.maximum(r,1e-9)**2,0.0)
    d1=phi[1:,:]-phi[:-1,:]; d2=phi[:,1:]-phi[:,:-1]
    for d,wi,wj in ((d1,w[:-1,:],w[1:,:]),(d2,w[:,:-1],w[:,1:])):
        nz=np.abs(d)>1e-15
        nb0+=int((nz&(wi==0)).sum())                     # bonds with d != 0 and weight 0 at the starting site
        viol+=int((nz&(np.maximum(wi,wj)==0)).sum())     # d != 0 and weight 0 at both ends: must not occur
        m=nz&(np.maximum(wi,wj)>0)
        mx_end=max(mx_end,float((d[m]**2/(q*q*np.maximum(wi,wj)[m])).max()))
        s4+=float((d**4).sum())
    # w-tilde: largest weight within distance 1 (4 neighbours and the site)
    wt=w.copy()
    for sh in ((1,0),(-1,0),(0,1),(0,-1)): wt=np.maximum(wt,np.roll(w,sh,(0,1)))
    # error of replacing d_{i,mu} d_{i,nu} (and neighbours' products) by the gradient at i, summed over sites
    D1=np.zeros_like(phi); D1[:-1,:]=d1; D2=np.zeros_like(phi); D2[:,:-1]=d2
    e=np.abs(D1*D1-gx*gx)+np.abs(D2*D2-gy*gy)+np.abs(D1*D2-gx*gy)+np.abs(D1*np.roll(D2,1,0)-gx*gy)
    return dict(a0=a0,R=R,bonds_w0=nb0,viol=viol,max_d2_over_q2wend=round(mx_end,4),bound=round((a0/(a0-1))**2,4),sum_d4=round(s4,6),sum_w2=round(float((w**2).sum()),6),sum_wt2=round(float((wt**2).sum()),6),sum_w=round(float(w.sum()),3),fourpi_half=round(2*np.pi*np.log(R/a0),3),sum_err=round(float(e.sum()),4),sum_grad_w=round(float(np.abs(w[1:,:]-w[:-1,:]).sum()+np.abs(w[:,1:]-w[:,:-1]).sum()),4))
for a0 in (6,6.5,10):
    for R in (20,40.3,80,160,320,640):
        print(run(a0,R))
EOF
python -I t_a.py
~~~~

### 2026-12-24T17:59:37Z output

~~~~
{'a0': 6, 'R': 20, 'bonds_w0': 104, 'viol': 0, 'max_d2_over_q2wend': 1.1644, 'bound': 1.44, 'sum_d4': 0.054907, 'sum_w2': 0.079552, 'sum_wt2': 0.131874, 'sum_w': 7.541, 'fourpi_half': np.float64(7.565), 'sum_err': 1.9592, 'sum_grad_w': 3.3824}
{'a0': 6, 'R': 40.3, 'bonds_w0': 188, 'viol': 0, 'max_d2_over_q2wend': 1.1644, 'bound': 1.44, 'sum_d4': 0.059479, 'sum_w2': 0.085543, 'sum_wt2': 0.138066, 'sum_w': 11.969, 'fourpi_half': np.float64(11.967), 'sum_err': 2.1173, 'sum_grad_w': 3.595}
{'a0': 6, 'R': 80, 'bonds_w0': 344, 'viol': 0, 'max_d2_over_q2wend': 1.1644, 'bound': 1.44, 'sum_d4': 0.060577, 'sum_w2': 0.086988, 'sum_wt2': 0.139537, 'sum_w': 16.275, 'fourpi_half': np.float64(16.275), 'sum_err': 2.1962, 'sum_grad_w': 3.6919}
{'a0': 6, 'R': 160, 'bonds_w0': 664, 'viol': 0, 'max_d2_over_q2wend': 1.1644, 'bound': 1.44, 'sum_d4': 0.060855, 'sum_w2': 0.087357, 'sum_wt2': 0.139909, 'sum_w': 20.633, 'fourpi_half': np.float64(20.63), 'sum_err': 2.2348, 'sum_grad_w': 3.7424}
{'a0': 6, 'R': 320, 'bonds_w0': 1304, 'viol': 0, 'max_d2_over_q2wend': 1.1644, 'bound': 1.44, 'sum_d4': 0.060924, 'sum_w2': 0.087449, 'sum_wt2': 0.140001, 'sum_w': 24.99, 'fourpi_half': np.float64(24.985), 'sum_err': 2.2541, 'sum_grad_w': 3.7675}
{'a0': 6, 'R': 640, 'bonds_w0': 2584, 'viol': 0, 'max_d2_over_q2wend': 1.1644, 'bound': 1.44, 'sum_d4': 0.060942, 'sum_w2': 0.087472, 'sum_wt2': 0.140024, 'sum_w': 29.346, 'fourpi_half': np.float64(29.341), 'sum_err': 2.2635, 'sum_grad_w': 3.78}
{'a0': 6.5, 'R': 20, 'bonds_w0': 104, 'viol': 0, 'max_d2_over_q2wend': 0.9498, 'bound': 1.3967, 'sum_d4': 0.04452, 'sum_w2': 0.063949, 'sum_wt2': 0.103542, 'sum_w': 6.929, 'fourpi_half': np.float64(7.062), 'sum_err': 1.7173, 'sum_grad_w': 2.9422}
{'a0': 6.5, 'R': 40.3, 'bonds_w0': 188, 'viol': 0, 'max_d2_over_q2wend': 0.9749, 'bound': 1.3967, 'sum_d4': 0.049092, 'sum_w2': 0.069941, 'sum_wt2': 0.109734, 'sum_w': 11.358, 'fourpi_half': np.float64(11.464), 'sum_err': 1.8754, 'sum_grad_w': 3.1548}
{'a0': 6.5, 'R': 80, 'bonds_w0': 344, 'viol': 0, 'max_d2_over_q2wend': 0.9875, 'bound': 1.3967, 'sum_d4': 0.05019, 'sum_w2': 0.071385, 'sum_wt2': 0.111204, 'sum_w': 15.663, 'fourpi_half': np.float64(15.772), 'sum_err': 1.9543, 'sum_grad_w': 3.2517}
{'a0': 6.5, 'R': 160, 'bonds_w0': 664, 'viol': 0, 'max_d2_over_q2wend': 0.9937, 'bound': 1.3967, 'sum_d4': 0.050468, 'sum_w2': 0.071754, 'sum_wt2': 0.111576, 'sum_w': 20.022, 'fourpi_half': np.float64(20.127), 'sum_err': 1.9929, 'sum_grad_w': 3.3022}
{'a0': 6.5, 'R': 320, 'bonds_w0': 1304, 'viol': 0, 'max_d2_over_q2wend': 0.9969, 'bound': 1.3967, 'sum_d4': 0.050537, 'sum_w2': 0.071846, 'sum_wt2': 0.111669, 'sum_w': 24.379, 'fourpi_half': 
[... 469 characters omitted ...]
sum_w': 4.299, 'fourpi_half': np.float64(4.355), 'sum_err': 1.0661, 'sum_grad_w': 1.8945}
{'a0': 10, 'R': 40.3, 'bonds_w0': 204, 'viol': 0, 'max_d2_over_q2wend': 1.0992, 'bound': 1.2346, 'sum_d4': 0.021224, 'sum_w2': 0.029234, 'sum_wt2': 0.041202, 'sum_w': 8.728, 'fourpi_half': np.float64(8.757), 'sum_err': 1.2241, 'sum_grad_w': 2.1071}
{'a0': 10, 'R': 80, 'bonds_w0': 360, 'viol': 0, 'max_d2_over_q2wend': 1.0992, 'bound': 1.2346, 'sum_d4': 0.022322, 'sum_w2': 0.030678, 'sum_wt2': 0.042672, 'sum_w': 13.033, 'fourpi_half': np.float64(13.066), 'sum_err': 1.3031, 'sum_grad_w': 2.204}
{'a0': 10, 'R': 160, 'bonds_w0': 680, 'viol': 0, 'max_d2_over_q2wend': 1.0992, 'bound': 1.2346, 'sum_d4': 0.0226, 'sum_w2': 0.031047, 'sum_wt2': 0.043045, 'sum_w': 17.392, 'fourpi_half': np.float64(17.421), 'sum_err': 1.3417, 'sum_grad_w': 2.2545}
{'a0': 10, 'R': 320, 'bonds_w0': 1320, 'viol': 0, 'max_d2_over_q2wend': 1.0992, 'bound': 1.2346, 'sum_d4': 0.02267, 'sum_w2': 0.031139, 'sum_wt2': 0.043137, 'sum_w': 21.749, 'fourpi_half': np.float64(21.776), 'sum_err': 1.3609, 'sum_grad_w': 2.2796}
{'a0': 10, 'R': 640, 'bonds_w0': 2600, 'viol': 0, 'max_d2_over_q2wend': 1.0992, 'bound': 1.2346, 'sum_d4': 0.022687, 'sum_w2': 0.031162, 'sum_wt2': 0.04316, 'sum_w': 26.104, 'fourpi_half': np.float64(26.131), 'sum_err': 1.3704, 'sum_grad_w': 2.2922}
~~~~

### 2026-12-24T18:00:21Z tool call: Bash (Small-cluster test of the spin projection claims of Section 6)

~~~~
cd HOME && cat > t_spin.py <<'EOF'
# (c) small-cluster test of the spin projection P used in Section 6 (3 sites, 6 orbitals)
import numpy as np, itertools, scipy.linalg as sl
rng=np.random.default_rng(1)
ns=3; no=2*ns; dim=1<<no
def cop(k):                       # annihilator of orbital k (Jordan-Wigner); orbital = 2*site+spin, spin 0 up, 1 down
    m=np.zeros((dim,dim))
    for s in range(dim):
        if (s>>k)&1: m[s^(1<<k),s]=(-1)**bin(s&((1<<k)-1)).count('1')
    return m
c=[cop(k) for k in range(no)]; cd=[x.T for x in c]
up=lambda i:2*i; dn=lambda i:2*i+1
n=[cd[k]@c[k] for k in range(no)]
Sp=sum(cd[up(i)]@c[dn(i)] for i in range(ns)); Sm=Sp.T; Sz=0.5*sum(n[up(i)]-n[dn(i)] for i in range(ns))
ad=lambda A,B:A@B-B@A
Cas=lambda O:ad(Sz,ad(Sz,O))+0.5*(ad(Sp,ad(Sm,O))+ad(Sm,ad(Sp,O)))
def proj01(O):                    # projector on adjoint spin 0 and 1 (spins up to 3 on 3 sites): polynomial p(C), p(0)=p(2)=1, p(6)=p(12)=0
    I=lambda X:X
    def f(O,l): return (Cas(O)-l*(l+1)*O)
    # p(C) = sum over l in {0,1} of prod_{l'!=l} (C - l'(l'+1))/(l(l+1)-l'(l'+1))
    out=0
    for l in (0,1):
        X=O.copy()
        for lp in (0,1,2,3):
            if lp!=l: X=f(X,lp)/(l*(l+1)-lp*(lp+1))
        out=out+X
    return out
H=-sum(cd[2*i+s]@c[2*j+s]+cd[2*j+s]@c[2*i+s] for (i,j) in ((0,1),(1,2)) for s in (0,1))+8*sum(n[up(i)]@n[dn(i)] for i in range(ns))
nrm=lambda A:np.linalg.norm(A,2)
# (i) spin-1/2 lowest-weight operators removing an up electron: c_up(z), sum_s c+_{y s} c_{y' s} c_up(z); random combination
basis=[c[up(z)] for z in range(ns)]+[sum(cd[2*y+s]@c[2*y2+s] for s in (0,1))@c[up(z)] for y in range(ns) for y2 in range(ns) for z in range(ns)]
X=sum(rng.normal()*b for b in basis); Xj=sum(rng.normal()*b for b in basis)
print('lowest weight [S-,X]=0:',nrm(ad(Sm,X))<1e-12)
for name,O in (('X+X',X.T@X),('XX+',X@X.T),('X+[H,X]',X.T@ad(H,X)),('Xj+X',Xj.T@X),('XjXj+',Xj@Xj.T)):
    print(' P leaves',name,'unchanged:',nrm(proj01(O)-O)<1e-9*max(1,nrm(O)))
# (ii) triplet with S_z=-1: X = sum a_ij c_up(i) c_up(j)
T=sum(rng.normal()*c[up(i)]@c[up(j)] for i in range(ns) for j in range(i+1,ns)); T0=ad(Sp,T)
print('triplet: [S-,T]=0',nrm(ad(Sm,T))<1e-12,'; T+T alone changed by P:',nrm(proj01(T.T@T)-T.T@T)>1e-3,'; 4T+T+(S+T)+(S+T) unchanged:',nrm(proj01(4*T.T@T+T0.T@T0)-(4*T.T@T+T0.T@T0))<1e-9)
Tu=sum(rng.normal()*cd[up(i)]@c[dn(j)] for i in range(ns) for j in range(ns)); Tu0=ad(Sm,Tu)   # S_z=+1, charge (1,-1)
print('triplet S_z=+1: [S+,T]=0',nrm(ad(Sp,Tu))<1e-12,'; 4T+T+(S-T)+(S-T) unchanged:',nrm(proj01(4*Tu.T@Tu+Tu0.T@Tu0)-(4*Tu.T@Tu+Tu0.T@Tu0))<1e-9)
# wrong weights fail (control): 2 T+T + (S+T)+(S+T)
print(' control, weight 2 instead of 4 is changed by P:',nrm(proj01(2*T.T@T+T0.T@T0)-(2*T.T@T+T0.T@T0))>1e-3)
# (iii) ad(S+)^2 A with S_z(A)=-2 is removed
A=sum(rng.normal()*cd[dn(i)]@c[up(j)]@cd[dn(k)]@c[up(l)] for i in range(ns) for j in range(ns) for k in range(ns) for l in range(ns))
s=ad(Sp,ad(Sp,A)); print('ad(S+)^2 A: nonzero',nrm(s)>1e-3,'; P kills it:',nrm(proj01(s))<1e-9)
# (iv) the integral formula: P(O) = z-average of Haar average with weight 1+3cos(beta), and the bound 5/3
Sy=(Sp-Sm)/(2j)
xs,ws=np.polynomial.legendre.leggauss(10); na=16
def Pint(O):
    out=np.zeros((dim,dim),complex); eSz=np.diag(Sz)
    for x,w in zip(xs,ws):
        Vb=sl.expm(-1j*np.arccos(x)*Sy)
        for a in range(na):
            pa=np.exp(-1j*2*np.pi*a/na*eSz)
            for g in range(na):
                pg=np.exp(-1j*2*np.pi*g/na*eSz); V=(pa[:,None]*Vb)*pg[None,:]
                out+=0.5*w*(1+3*x)*V@O@V.conj().T/na/na
    return out          # the average over alpha is the average over rotations about z afterwards
worst=0
mons=[]
for trial in range(12):
    # random neutral monomial (commutes with N_up and N_down)
    k=rng.integers(1,4); P_=rng.choice(no,k,replace=False); 
    Q_=[]; 
    for s_ in (0,1):
        cnt=sum(1 for p in P_ if p%2==s_); avail=[o for o in range(no) if o%2==s_]; Q_+=list(rng.choice(avail,cnt,replace=False))
    m=np.eye(dim)
    for p in P_: m=m@cd[p]
    for q in Q_: m=m@c[q]
    if nrm(m)<.5: continue
    a_=proj01(m); 
    if trial<3: print(' integral formula = Casimir projector:',nrm(Pint(m)-a_)<1e-9)
    worst=max(worst,nrm(a_))
print('largest |P(m)| over random neutral monomials: %.4f  (bound 5/3 = %.4f)'%(worst,5/3))
print('weights: l=0,1,2,3 ->',[round(float(sum(0.5*w*(1+3*x)*np.polynomial.legendre.Legendre.basis(l)(x) for x,w in zip(xs,ws))),12) for l in range(4)],' int|1+3c|/2 =',round(float(sum(0.5*w*abs(1+3*x) for x,w in zip(*np.polynomial.legendre.leggauss(2000)))),5))
EOF
python -I t_spin.py
~~~~

### 2026-12-24T18:00:54Z output

~~~~
lowest weight [S-,X]=0: True
 P leaves X+X unchanged: True
 P leaves XX+ unchanged: True
 P leaves X+[H,X] unchanged: True
 P leaves Xj+X unchanged: True
 P leaves XjXj+ unchanged: True
triplet: [S-,T]=0 True ; T+T alone changed by P: True ; 4T+T+(S+T)+(S+T) unchanged: True
triplet S_z=+1: [S+,T]=0 True ; 4T+T+(S-T)+(S-T) unchanged: True
 control, weight 2 instead of 4 is changed by P: True
ad(S+)^2 A: nonzero True ; P kills it: True
 integral formula = Casimir projector: True
 integral formula = Casimir projector: True
 integral formula = Casimir projector: True
largest |P(m)| over random neutral monomials: 1.0000  (bound 5/3 = 1.6667)
weights: l=0,1,2,3 -> [1.0, 1.0, -0.0, 0.0]  int|1+3c|/2 = 1.66667
~~~~

### 2026-12-24T18:02:48Z tool call: Bash (Check the structure of the dressed operators with the checker's own algebra routines)

~~~~
cd HOME && cat > t_q.py <<'EOF'
# (c) the dressed part of Q: every normal-ordered monomial of [B^,J] and [B^,[H,B]] contains both spins, no constant; Q singlet; particle-hole
import sys; sys.path.insert(0,sys.argv[1])
import check_field as ck
K,BJ,BHB=ck.dressed(8)
for name,p in (('K_1',K),('[B^,J]',BJ),('[B^,[H,B]]',BHB)):
    both=all(any(a&1==0 for a in P+Q) and any(a&1==1 for a in P+Q) for (P,Q) in p)
    const=((),()) in p
    neutral=all(sum(1 for a in P if a&1==s)==sum(1 for a in Q if a&1==s) for (P,Q) in p for s in (0,1))
    print(name,'monomials',len(p),'both spins in every monomial:',both,'constant term:',const,'conserves N_up and N_down:',neutral,
          '[S-,.]=0:',not ck.lower(p),'[S+,.]=0:',not ck.lower(ck.flips(p)),'Hermitian:',ck.adj(p)==p)
# spin test convention of load_ops: for sz<=0 it requires [S-,p]=0, for sz>0 [S+,p]=0.  Examples:
cu=ck.poly([[1,[[1,0,0,0]]]]); cd=ck.poly([[1,[[1,1,0,0]]]])           # c_up, c_down at the origin
print('c_up: [S-,c_up]=',ck.lower(cu),' (lowest weight, S_z=-1/2);  c_down: [S-,c_down]=',ck.lower(cd))
t=ck.poly([[1,[[0,0,0,0],[1,1,1,0]]]])                                   # c+_up(0) c_down(e1): S_z=+1
print('c+_up c_down: [S+,.]=',ck.flips(ck.lower(ck.flips(t))),'  [S-,.] has',len(ck.lower(t)),'terms')
EOF
python -I t_q.py HOME
~~~~

### 2026-12-24T18:02:48Z output

~~~~
K_1 monomials 4 both spins in every monomial: False constant term: False conserves N_up and N_down: True [S-,.]=0: True [S+,.]=0: True Hermitian: True
[B^,J] monomials 40 both spins in every monomial: True constant term: False conserves N_up and N_down: True [S-,.]=0: True [S+,.]=0: True Hermitian: True
[B^,[H,B]] monomials 1500 both spins in every monomial: True constant term: False conserves N_up and N_down: True [S-,.]=0: True [S+,.]=0: True Hermitian: True
c_up: [S-,c_up]= {}  (lowest weight, S_z=-1/2);  c_down: [S-,c_down]= {((), (16512,)): -1}
c+_up c_down: [S+,.]= {}   [S-,.] has 2 terms
~~~~

### 2026-12-24T18:03:08Z tool call: Bash (List every passage that uses weights near the cutoff circles)

~~~~
cd HOME grep -n -o ".\{120\}\(w̃\|O(q²w\|Σ|z|⁻³\|circle\|O(Σ|w\|Σ_i|w\|Σ|w\).\{140\}" proof.md | cut -c1-330
~~~~

### 2026-12-24T18:03:08Z output

~~~~
47: Jacobi identity a[X,[Y,H]] = a[Y,[X,H]] + a[W,H] with W = [X,Y]. W is a sum of local terms with coefficients O(|d|²) = O(q²w̃_i), where w̃_i is the largest weight w_j at a bounded distance from i. (Not O(q²w_i): a bond that crosses the circle ϱ = a_0 or ϱ = R can 
77:j c†_iσc_jσ, let h be the adjacency matrix of Λ, h_+ its positive part and D = diag(w_i). Rad and dΓ(√D h √D) differ by O(Σ|w_i - w_{i+e_μ}|) = O(1) in norm, √D h √D <= M := √D h_+ √D, M >= 0, and dΓ(M) <= 2 tr M = 2Σ_iw_i(h_+)_ii, where (h_+)_ii = L⁻²Σ_k(2cos k_1 
91:p) by its value at the centre c of the rectangle. The change has norm O(1): |∇k| = O(|z|⁻³) is summable, and at the two circles O(ϱℓ) sites change by O(ϱ⁻²). The result is D_p = Σ_Λ' k(c_Λ'-p)O_Λ', where the O_Λ' commute (even operators with disjoint supports). Each
214:pass to the average with the weights w_i and to the limit. H_b - H is q² times a sum of local terms with coefficients O(w̃_i); this includes the term with [W,H], because W = [X,Y] is proportional to q². So replacing H_b by H costs O(w̃_i) as in (c) of Section 3,
393: Σ_i with the integral over unit cells. Inside the annulus the error per cell is O(|z|^{-3}), and O(ϱ) cells at the two circles contribute O(ϱ·ϱ^{-2}). So each centre gives ∫_{a_0<|z|<R} |z|^{-2} d²z + O(1) = 2π ln(R/a_0) + O(1), and Σ_i w_i = 4π ln(R/a_0) + O(1). I
416:r z in the cell of p, replacing i - p by the true displacement moves the argument of k by at most √2. Away from the two circles this changes k by O(|i-p|^{-3}), and at each circle O(ϱ) cells change by O(ϱ^{-2}). So |Σ_i k(i-p)f_i| <= π|𝒯f(z)| + C_1 for all z in the
~~~~

### 2026-12-24T18:05:59Z tool call: Bash (Independent exact test of the cover of the chemical-potential plane)

~~~~
cd HOME && cat > t_cover.py <<'EOF'
# (c) independent test of the cover of the plane (mu_up, mu_down): region mu_up >= mu_down, mu_up + mu_down <= 8, cells read from the files,
# unbounded cells NOT cut to a box.  Exact rational arithmetic; own membership tests (no code of check_field.py).
import sys, glob, os, numpy as np, random
from fractions import Fraction as F
R=sys.argv[1]; DIRS=((-1,0),(1,0),(0,-1),(0,1)); cells=[]
for d in ('c','d'):
    for fn in sorted(glob.glob(os.path.join(R,'cert',d,'f_*.npz'))):
        z=np.load(fn,allow_pickle=False); V=[(F(int(x),1000),F(int(y),1000)) for x,y in z['vertices']]; D=[DIRS[i] for i in z['unbounded'].tolist()]
        B=z['eblocks'].tolist(); key=lambda q,flip:(B[q][0],B[q][1],(1-B[q][2]) if flip else B[q][2],z[f'E{q}'].tobytes())
        sym=sorted(key(q,False) for q in range(len(B)))==sorted(key(q,True) for q in range(len(B)))
        if sym: V=V+[(y,x) for x,y in V]; D=D+[(b,a) for a,b in D]
        cells.append((os.path.basename(fn),V,sorted(set(D))))
        cells.append((os.path.basename(fn)+' mirrored',[(y,x) for x,y in V],sorted({(b,a) for a,b in D})))   # spin flip of the whole problem
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(P):
    P=sorted(set(P))
    if len(P)<3: return P
    def half(l):
        h=[]
        for p in l:
            while len(h)>1 and cross(h[-2],h[-1],p)<=0: h.pop()
            h.append(p)
        return h[:-1]
    return half(P)+half(P[::-1])
def inside(p,V,D):
    H=hull(V)
    if not D:
        if len(H)<3: return False
        return all(cross(a,b,p)>=0 for a,b in zip(H,H[1:]+H[:1]))
    assert len(H)<=2                       # point or segment plus an axis cone
    a=H[0]; b=H[-1]; lo,hi=F(0),F(1)       # w = a + t (b-a)
    for ax in (0,1):
        pos=tuple(1 if i==ax else 0 for i in (0,1)) in D; neg=tuple(-1 if i==ax else 0 for i in (0,1)) in D
        s=b[ax]-a[ax]; c=p[ax]-a[ax]       # need p - w >= 0 unless pos missing ..: c - t s  (>=0 allowed if pos, <=0 allowed if neg)
        cons=[]
        if not pos: cons.append(('le',))   # c - t s <= 0
        if not neg: cons.append(('ge',))   # c - t s >= 0
        for (k,) in cons:
            # k=='le': t s >= c ; k=='ge': t s <= c
            if s==0:
                if (k=='le' and c>0) or (k=='ge' and c<0): return False
            elif (k=='le')==(s>0): lo=max(lo,c/s)
            else: hi=min(hi,c/s)
    return lo<=hi
def covered(p): return any(inside(p,V,D) for _,V,D in cells)
bad=[]; n=0
g=[F(i,8) for i in range(-12*8,14*8+1)]
for u in g:
    for d in g:
        if u>=d and u+d<=8:
            n+=1
            if not covered((u,d)): bad.append((u,d))
random.seed(3)
for _ in range(20000):                     # far points, also outside every box, and points close to the edges of the region
    k=random.choice((1,10,1000,10**6)); u=F(random.randint(-10**4,10**4),10**3)*k; d=F(random.randint(-10**4,10**4),10**3)*k
    if u<d: u,d=d,u
    if u+d>8: d=8-u-F(random.randint(0,10**4),10**3)*random.choice((0,1,k))
    if u<d: continue
    n+=1
    if not covered((u,d)): bad.append((u,d))
print('cells (with mirrors):',len(cells),' points tested:',n,' not covered:',len(bad),[tuple(map(float,b)) for b in bad[:5]])
for nm,V,D in cells[::2]: print(' ',nm,[tuple(map(float,v)) for v in V],D)
EOF
python -I t_cover.py HOME
~~~~

### 2026-12-24T18:06:22Z output

~~~~
cells (with mirrors): 26  points tested: 35465  not covered: 0 []
  f_s1.npz [(1.0, -3.0), (2.25, -1.75), (-3.0, 1.0), (-1.75, 2.25)] []
  f_s2.npz [(2.25, -1.75), (2.75, -1.25), (-1.75, 2.25), (-1.25, 2.75)] []
  f_s3.npz [(2.75, -1.25), (3.25, -0.75), (-1.25, 2.75), (-0.75, 3.25)] []
  f_s4.npz [(3.25, -0.75), (3.75, -0.25), (-0.75, 3.25), (-0.25, 3.75)] []
  f_s5.npz [(3.75, -0.25), (4.25, 0.25), (-0.25, 3.75), (0.25, 4.25)] []
  f_s6.npz [(4.25, 0.25), (5.0, 1.0), (0.25, 4.25), (1.0, 5.0)] []
  f_s7.npz [(5.0, 1.0), (6.0, 2.0), (1.0, 5.0), (2.0, 6.0)] []
  f_low.npz [(1.0, -3.0), (-3.0, 1.0)] [(-1, 0), (0, -1)]
  f_q1.npz [(1.0, -2.0)] [(0, -1), (1, 0)]
  f_q2.npz [(2.0, -1.0)] [(0, -1), (1, 0)]
  f_q3.npz [(3.0, 0.0)] [(0, -1), (1, 0)]
  f_q4.npz [(4.0, 1.0)] [(0, -1), (1, 0)]
  f_q5.npz [(5.0, 2.0)] [(0, -1), (1, 0)]
~~~~

### 2026-12-24T18:07:07Z tool call: Bash (Save test logs and locate the lines to cite)

~~~~
cd HOME && PY=python && R=HOME && rm -f insp.py && $PY -I t_a.py > t_a.log 2>&1; $PY -I t_spin.py > t_spin.log 2>&1; $PY -I t_q.py $R > t_q.log 2>&1; $PY -I t_cover.py $R > t_cover.log 2>&1; ls -la; tail -n 3 t_spin.log; tail -n 2 t_q.log | cut -c1-200; head -1 t_cover.log; grep -n "ad(S^∓)X = 0\|1.62466\|This is the λ of Section 1\|with the λ of this section\|O(Σ|z|⁻³) = O(1)" $R/proof.md | cut -c1-160
~~~~

### 2026-12-24T18:07:56Z output

~~~~
total 48
drwxrwxr-x 2 USER USER 4096 Dec 24 13:07 .
drwxrwxr-x 4 USER USER 4096 Dec 24 12:55 ..
-rw-rw-r-- 1 USER USER 4470 Dec 24 13:07 t_a.log
-rw-rw-r-- 1 USER USER 2114 Dec 24 12:59 t_a.py
-rw-rw-r-- 1 USER USER  835 Dec 24 13:07 t_cover.log
-rw-rw-r-- 1 USER USER 3280 Dec 24 13:05 t_cover.py
-rw-rw-r-- 1 USER USER  602 Dec 24 13:07 t_q.log
-rw-rw-r-- 1 USER USER 1247 Dec 24 13:02 t_q.py
-rw-rw-r-- 1 USER USER  712 Dec 24 13:07 t_spin.log
-rw-rw-r-- 1 USER USER 4544 Dec 24 13:00 t_spin.py
 integral formula = Casimir projector: True
largest |P(m)| over random neutral monomials: 1.0000  (bound 5/3 = 1.6667)
weights: l=0,1,2,3 -> [1.0, 1.0, -0.0, 0.0]  int|1+3c|/2 = 1.66667
c_up: [S-,c_up]= {}  (lowest weight, S_z=-1/2);  c_down: [S-,c_down]= {((), (16512,)): -1}
c+_up c_down: [S+,.]= {}   [S-,.] has 2 terms
cells (with mirrors): 26  points tested: 35465  not covered: 0 []
52:(A translation of a single term of a density changes the sum by O(Σ|z|⁻³) = O(1).) As z_1² = ½(|z|² + (z_1²-z_2²)) and z_2² = ½(|z|² - (z_1²-z_2²)),
163:Suppose that 0 < κ_c < 16T_c/π at every corner of every cell. Let λ be the smallest value of 16T_c/(πκ_c) over all corners, or 1.1 if that is smaller. Then 
173:**Result.** The program finds these bounds κ_c at the corners (T_c,μ_c), rounded to six digits. Needed: κ_c < 16T_c/π, that is 1.27323 at T = 0.25 and 1.624
188:**What the program tests.** It computes K_1, [B̂,J] and [B̂,[H,B]] from the definition of B_1; only a is read from a file. It proves (6) for its nodes in ra
331:- Squares X†X and XX† with X of pure spin 0 or 1/2 have total spin at most 1. For X of spin 1 and S_z = ±1 the program uses 4X†X + (ad(S^∓)X)†(ad(S^∓)X). It
~~~~

### 2026-12-24T18:09:39Z tool call: Write

~~~~
{
 "file_path": "HOME",
 "content": "# Referee report, step 2: `release2/proof.md` and `balanced.md` (every sector N_↑, N_↓)\n\nDate 24 December 2026. Referee: an agent that did not write the text. Read: `release2/proof.md` (all), `balanced.md` (all), `check_field.py` (all, line by line), the rounding sites of `check_dressed.py`, `angular.py`, both output files, the metadata of the 13 files in `cert/c` and `cert/d`, the diff against the public tag v5, and the local copy of the competitor's `ROTATION.md` and issue text (`issue6492/`). Nobody was contacted and nothing was published. Tests: four scripts in `review/step2/` (a few seconds each, one thread), logs beside them.\n\n## Verdict\n\n| Item | Verdict |\n|---|---|\n| (a) Section 1, coefficients of W on bonds that cross a cutoff circle | **correct**. One sentence nearby has a harmless omission of the same kind (S4). |\n| (b) λ as the exact value of the program | **correct in substance**. Section 4 still defines another λ and calls it \"the λ of Section 1\" (M1). One printed threshold is wrong in the last digit (M3). |\n| (c) Section 6, every sector | **correct**. I found no wrong step. One sentence states the spin test with the wrong sign (M2); the program does the right test. |\n| (d) all T >= 0.25, T → ∞ included | **correct**. |\n\nNo step of the argument failed. The three must-fix items are sentences that are false as written; none changes a number or a conclusion.\n\n## (a) Section 1: W = [X,Y] at the cutoff circles\n\nDerived again. [X, τ_iB_μ] = -d_iμ τ_iB'_μ with B'_μ = Σ_σ(c†_0σc_eσ - h.c.)(n_e,-σ - n_0,-σ), so W = -Σ_{i,μ} d_iμ² τ_iB'_μ: the coefficient on the bond (i, i+e_μ) is exactly d_iμ².\n\n1. ℓ depends on |z| only through its value cut to [a_0, R]. So d_iμ ≠ 0 forces one end of the bond into the open annulus a_0 < |z| < R (both ends at |z| <= a_0, or both at |z| >= R, give d = 0, and one end inside a_0 with the other outside R is impossible because R - a_0 > 1). With ρ the radius of that end, |d| <= q/(ρ-1), so d² <= (a_0/(a_0-1))² q² w at that end. The corrected statement \"coefficients O(q² w̃_i), w̃_i the largest weight at bounded distance\" is right, and the old one (weight at the same site) is false exactly on the crossing bonds.\n2. Σ_i w̃_i² <= (number of sites in the neighbourhood)² Σ_j w_j² <= C Σ_{|z|>a_0} |z|⁻⁴ = O(a_0⁻²), independent of R and L. The same for Σ w_i w̃_i (Cauchy-Schwarz). So <[W,H]>_b = O(q⁴ Σ w̃²) = O(1) as the text now says; A has coefficients δ_g|k| <= q²w_i/4, Rad has w_i, [W,H] has d_b².\n3. Test `t_a.py` (a_0 = 6, 6.5, 10; R = 20 to 640): between 104 and 2600 bonds have d ≠ 0 with weight 0 at the starting site; none has weight 0 at both ends; max d²/(q² max w at the ends) = 1.16, 1.00, 1.10, below (a_0/(a_0-1))²; Σd⁴, Σw̃², Σ|w_{i+e}-w_i| and the summed error of replacing d_iμ d_jν by the gradient all converge as R grows (for a_0 = 6: Σw̃² = 0.1319, 0.1381, 0.1395, 0.1399, 0.1400, 0.1400).\n\nSame slip elsewhere? I went through every place where a weight or a kernel is compared with a neighbour:\n\n- Section 1, replacement of d_iμ d_jν by the gradient: circles are treated (O(ϱ) sites, O(q²ϱ⁻²) each). Right.\n- Section 1, R_4: uses |d_j| <= Cq/max(a_0,|z_j|) and d_j = 0 for |z_j| > R+1, not weights. Right (I redid the sums over the three ranges of ϱ).\n- Section 1, T >= 0.319: |w_i - √(w_i w_j)| <= |w_i - w_j| and A.1, circles included. Right.\n- Section 2 (i), Section 3 (a) and (c), Section 5 Step 1, A.1, A.2 step 3: circles or w̃ are there. Right.\n- **Line 52**, \"(A translation of a single term of a density changes the sum by O(Σ|z|⁻³) = O(1).)\": the densities carry the indicator of the annulus, so the shift also changes O(ϱ) sites by O(ϱ⁻²) at each circle. The sum is still O(1) (A.1 has the right formula), but the sentence omits the circle term. See S4.\n\n## (b) λ\n\nThe programs: `PI_HI = 3.14159266 > π`, test `0 < κ_c < 16T_c/PI_HI` at every corner, `λ = min(min 16T_c/(PI_HI κ_c), 11/10)`, `need(λ > 1 and nb < 128·T1/(PI_HI·λ²))`, all in exact fractions. Then:\n\n- κ_c <= 16T_c/(PI_HI λ) = (π/PI_HI)·16T_c/(πλ), strictly below κ̃(T_c) by the factor 1 - 2.0·10⁻⁹. By linearity in T the same factor holds inside every cell, bounded or not. So κ(T) < κ̃(T) in Section 5 and the strict inequality at the end of Section 6 hold. This is what the contradiction needs (ω(Q) >= κ̃(T) against ω(Q) <= max((π/PI_HI)κ̃(T), 8/π²)).\n- The angular test uses PI_HI in the denominator: safe.\n- `exp_up` (upper bound of e^x for both signs), `up = ceil`, the weakening by η_0, `angular.norm` (rounded up, then raised until r^e >= v), PI_LO in the printed 0.319π/4: all in the safe direction. The coefficient of P_j†P_j is -T v_j rounded up, which is the safe direction because the operator is a square.\n- Exponents quoted in the text and README (0.2545, 0.2533, 0.2505) are rounded down; \"at most 1.2503\" and \"1.2563\" in the README are rounded up. Right.\n\nNot consistent:\n\n- **M1.** Section 4 (line 163) defines λ with the true π and says \"This is the λ of Section 1\"; \"What the program tests\" (line 188) says the angular condition is tested \"with the λ of this section\". Sections 2, 5 and 6 say the program's λ. The two numbers differ by the factor PI_HI/π, and for the λ of Section 4 the program's angular test is weaker than the condition by that factor (unsafe direction, 2·10⁻⁹ against a margin of 35 %). Nothing breaks: the condition holds for every λ <= 1.1, because N(O_c)+N(O_s) <= 7.86 < 128·0.25/(1.21π) = 8.418. But the text should have one λ: the program's exact value, in Section 4 too.\n- **M3.** Line 173: \"1.62466 at 0.319\". 16·0.319/π = 1.6246537, so the threshold is 1.62465 rounded down (the text's value is neither nearest nor safe). Present since v5; no corner is near it.\n- S5. The programs print \"kappa <= %.6f\", \"N <= %.3f\", \"lambda = %.6f\", \"at least lambda/4 = %.6f\" rounded to nearest. From the printed κ = 1.250274 one gets λ = 1.0183684, and the program prints 1.018369. The comparisons themselves are exact; only the printed lines after \"<=\" and \"at least\" can be off by half a unit of the last digit. Print with directed rounding or say \"rounded\". Section 6 should say, as Section 4 does, that its table is rounded.\n\n## (c) Section 6\n\n**What the reduction is.** The text does not assign a field and a chemical potential to a sector, and no equivalence of ensembles is used. It assumes that Theorem F″ fails along a sequence, forms the limit state ω on the algebra 𝒜 of local operators that commute with N_↑ and N_↓, splits ω into translation-invariant components ω_s, and shows that each component with 0 < n_σ < 1 has a number μ_σ,s for each spin. Uniformity in L, in the sector and in T comes from compactness alone (the constant has no value, as stated). I derived each step again:\n\n- Step 1 in a sector: Lemma 1 for H_b restricted to the sector and operators of 𝒜; replacing H_b by H costs O(w̃_i) per site, uniformly in q <= 1 and b; W_k → ∞ follows from |<Rad>| <= ‖Q‖W_k. Right.\n- Steps 2, 3: mean ergodic theorem, [M_n(O),A] → 0 because elements of 𝒜 are even, the claim that the average of δ(O) vanishes (q(p) >= 0, q(p̄) = -q(p), polarisation, O_{m+1} = iδ(O_j)), the disintegration, (E) and (E') for almost every component, factorisation of averages. None of it uses spin rotations or operators that change S_z. Right with the new 𝒜.\n- Step 4 for one spin: X, R in 𝒱_σ give XR_v† in 𝒜; (11); μ_R >= ν_Y from f(ab,cd) = b f(a,c) + a f(b,d); Lemma 2 with the shift of x; Lemma 3 (moments, density of polynomials from ‖δ^k X‖ <= 80^k k!, the narrow band). The start needs <c†_σc_σ> > 0 and <c_σc†_σ> > 0, which is 0 < n_σ < 1. μ_σ,s is finite (between ν of Y = c_σ and μ of R = c_σ). Right.\n- Edges. The two cases (some n_σ in {0,1}; both in (0,1)) are exhaustive. If n_σ = 0, B, [B̂,J] and [B̂,[H,B]] vanish on the states without spin σ in their region (B annihilates them and everything conserves N_σ), so ω_s(Q) is the kinetic density of the other species, at most 8/π² = 0.8106 by Bochner's theorem, and κ̃(T) >= 16·0.25/(1.1π) = 1.1575. No thermal inequality is used there, so full polarisation, empty and full bands need no chemical potential. `t_q.py` confirms with the program's own routines that all 40 and 1500 monomials of [B̂,J] and [B̂,[H,B]] contain both spins and that there is no constant. n_σ = 1 goes to n_σ = 0 by θ. Very large fields are components with large |μ_↑,s - μ_↓,s|; they need no uniform bound because the cells are unbounded.\n- Step 5: extension by zero is a state (grading by the two charges); the average over D4 and complex conjugation keeps (12) with the same μ_σ,s, keeps stationarity, and gives ω(Oᵀ) = ω(O).\n- The spin projection P. Weights ½∫(1+3c)P_l(c)dc = 1, 1, 0, 0, ..; ½∫|1+3c|dc = 5/3; P commutes with δ, translations, D4; P(Oᵀ) = P(O)ᵀ; P(ad(S⁺)²A) = 0; products of two spin-1/2 operators have spin <= 1; 4X†X + (ad(S^∓)X)†(ad(S^∓)X) has no part of spin 2 for X of spin 1, S_z = ±1. All right. `t_spin.py` (3 sites, exact matrices): P as the Casimir projector equals the integral formula; X†X, XX†, X†[H,X], X_j†X are unchanged for random lowest-weight spin-1/2 operators; T†T alone is changed and the combination with weight 4 is not (weight 2 is, as a control); ad(S⁺)²A is removed; ‖P(m)‖ <= 5/3 on random monomials.\n- Symmetries. Spin flip: the flipped identity is an identity of the form (13) at the mirrored point with the same κ_c. θ: θ(δ(O)) = δ(θ(O)) - 8[N,θ(O)] and [N,θ(X)] = +θ(X) for X in 𝒱_σ give (12) for ω_s∘θ at 8 - μ_σ, for each spin separately; θ(Q) = Q is tested by the program. So μ_↑ >= μ_↓, μ_↑+μ_↓ <= 8 suffices.\n- Grand canonical with a field: Lemma 1 for H_b - μ_↑N_↑ - μ_↓N_↓, the error does not depend on the μ_σ, the squares that extend a cell have exact nonnegative Ω. Right, and no limit is needed.\n- `balanced.md`: (B1) (the ratio (2S+1)K/(2S+K) lies in [1,K]; needs Tr M_S >= 0, stated), the chain of Section 2, Lemma B (rank <= D/2, integer δ, |ln(2S+K) - ln(2S+2δ+K)| <= 2|δ|/K), the O(1/K) change of (E) and (E'), the negation of \"there are K and C'\". Right. Unchanged since v5 except the first paragraph and the last remark.\n\n**What a cell certifies against what the proof uses** (the arithmetic of the certificates is the other referee's part).\n\n| The proof needs | `check_field.py` |\n|---|---|\n| all P^k, P^k_j of one expression in one 𝒱_σ, or all adjoints of such (Lemma 2) | one charge per block; an `eeb` block must have charge (-1,0) or (+1,0); one spin label per expression, the label 1 uses the spin-flipped block; μ = v[s] of that spin |\n| E = P†[H,P] + ch μ_σ P†P - TΛ_x with (7) or (7') | `eeb`: coefficients match my rewriting Λ_x = (x-η_0+v_0)P†P - v_0e^xPP† - Σ(v_j/s_j)(P-P_j)†(P-P_j) + Σv_jP_j†P_j - Σv_je^xP_jP_j†; all rounded up on squares |\n| squares and E of spin <= 1 | every operator must be of extreme weight ([S⁻,X] = 0 for S_z <= 0, [S⁺,X] = 0 for S_z > 0), \\|2S_z\\| <= 2, triplets only in the combination with weight 4 |\n| Q a singlet, θ(Q) = Q | tested for K_1, [B̂,J], [B̂,[H,B]] |\n| stationarity for A in 𝒜 | `stationary` monomials must conserve N_↑ and N_↓ |\n| symmetries of the state: translations, D4, transposition; no spin flip | `canon` uses exactly these (`for f in (0,)`) |\n| rest bounded by (5/3)Σ\\|r_m\\| after spin >= 2 is removed | relations are images of ad(S⁺)²A, S_z(A) = -2, over the rationals; κ_c = -r_1 + (5/3)Σ\\|r_m\\| |\n| same vectors and x_k at all corners of a cell | E-vectors and x are loaded once per file; squares and multipliers per corner |\n| unbounded towards μ_σ → -∞ (+∞) only with ch = +1 (-1) for that spin | `need(use[s] <= {..})` |\n| mirrored vertices only if the list is the same for both spins | `sym`, compared as multisets |\n| T in [0.25, 0.319], one amplitude, the angular condition with this λ | one strip, T2 >= 0.319, a = -160/4096 in all 13 files, `nb < al` |\n\nFrom the files: the strips s1 to s7 use lowering and raising operators for both spins with identical lists (bounded, mirrored); `low` uses only lowering operators for both spins, directions (-1,0), (0,-1); q1 to q5 use only raising operators for ↑ and only lowering operators for ↓, directions (+1,0), (0,-1). This is what the table of Section 6 says. The box of side 100 in the program loses nothing: all vertices have |coordinates| < 50, so a cell that reaches an edge of the box is unbounded in that direction, and a point outside the box is covered by the cell that covers its projection to the box (I checked that the projection stays in the region). The rule \"a rest of area zero is covered\" is right, because cells are closed and every such point lies in the cell or in a kept piece. Cover by hand: the strips give |μ_↑-μ_↓| <= 4, -2 <= μ_↑+μ_↓ <= 8; `low` gives μ_↑+μ_↓ <= -2, μ_↑ <= 1, μ_↓ <= 1; for μ_↑-μ_↓ > 4 the interval [μ_↓+3, μ_↑] is longer than 1 and contains a k in 1..5 (or k = 1, k = 5 at the ends), which is q_k. `t_cover.py` (own membership tests, cells not cut to a box, exact fractions, 35465 points including points up to 10¹⁰ away): none uncovered.\n\nWrong or unclear as written:\n\n- **M2.** Line 331, last sentence: \"That every operator has pure spin |S_z| is tested by ad(S^∓)X = 0.\" With the convention of the same paragraph (X = T_±1, ad(S^∓)X = √2 T_0 ≠ 0) this is false. The test, and what the argument needs, is ad(S^±)X = 0: extreme weight. `check_field.py` line 172 does this (`t_q.py`: [S⁻,c_↑] = 0, [S⁺,c†_↑c_↓] = 0).\n- S1. Line 327, \"P^k, P^k_j change N_σ by one\": Lemma 2 needs that all operators of one expression lower N_σ, or all raise it. The program enforces it; the text should say \"by the same amount\".\n- S2. \"Region\": the region is unbounded and the program works in a box. The reason why this is enough is only in a docstring; one sentence belongs in the text.\n- S3. First case of Step 4: say that the two cases are exhaustive and that the bound 8/π² holds for every translation-invariant state (positive-definite two-point function, occupation between 0 and 1), with no thermal input.\n\n## (d) Range of T\n\n- T >= 0.319: a = 0, q = 0.319π/8. Every error term is an operator norm that does not depend on T and enters as e^{β·O(1)} with β <= 1/0.319. Rad <= (16/π²)Σw_i + O(1) is an operator inequality (Σw_i·O(1/L) = O(ln L / L)). The angular condition is q²/T <= 0.0492 < 1/π with one λ_0 for all these T, so one C(λ_0). The exponent 4q - 16q²/(πT) increases with T and is 0.319π/4 = 0.250542 at T = 0.319; since R/a_0 >= 2, the bound at the smallest exponent holds for all larger T. As T → ∞ all factors tend to their β = 0 values. Uniform.\n- 0.25 <= T <= 0.319: β <= 4; the angular condition is tested at T*, where it is strongest; Theorems F, F′, F″ take T_k → T in the compact interval, so C' is uniform in T; the errors \"≃\" of Section 3 do not depend on T or μ.\n- Both ranges contain T = 0.319, and the theorem takes the smaller exponent and the larger constant.\n\n## Must fix\n\n1. **M1**, Section 4 lines 163 and 188: define λ once, as the program's exact value (with 3.14159266 for π), and use it in Sections 1, 2, 4. Or add the sentence that the angular condition holds for every λ <= 1.1 (7.86 < 8.418).\n2. **M2**, Section 6 line 331: \"ad(S^∓)X = 0\" → \"ad(S^±)X = 0 (for S_z = 0: ad(S⁻)X = 0)\".\n3. **M3**, Section 4 line 173: 1.62466 → 1.62465.\n\n## Should fix\n\n- S1 to S3 above (Section 6 wording).\n- S4. Line 52: add the term of the two circles, as in A.1. In (2) the sum runs over the two annuli with z counted from the nearer centre; say so (now only (3) shows the indicator).\n- S5. Directed rounding, or the word \"rounded\", in the printed lines of both programs and in the table of Section 6.\n- S6. The theorem defines η = min(λ, 0.319π)/4 without saying which λ (1.018369 without a field, 1.013499 in sectors and with a field).\n- S7. README, review table: it says agent 2 derived Section 6 again, while this review was ordered on the basis that nobody but the author had read it. Make the row say which version was read, and add this review and the one of the certificates.\n\n## Not checked\n\n- The arithmetic of the 13 certificates and a full run of `check_field.py` (11 minutes; another referee). I read the program and the metadata of the files only. `test_field.py`, `flip_entries` and `spin_reduction` were read, not run.\n- `check_dressed.py` and `angular.py` beyond their rounding and the λ lines; the eight certificates of Section 4.\n- Lemma A and the averages over grids in numbers; the bound against a true thermal state of a large lattice; the search code.\n- Sections 2 to 4 were refereed before; I re-derived only what Sections 1 and 6 use from them (the chain (1) to (5), Lemma 1, the Proposition in a sector, the cells).\n- The competitor's own proofs, and the statements about #5393 and #5449 in every sector.\n"
}
~~~~

### 2026-12-24T18:09:39Z output

~~~~
File created successfully at: HOME (file state is current in your context — no need to Read it back)
~~~~

### 2026-12-24T18:09:53Z tool call: Edit

~~~~
{
 "replace_all": false,
 "file_path": "HOME",
 "old_string": "35465 points including points up to 10¹⁰ away",
 "new_string": "35465 points: a grid of step 1/8 and random points up to 10⁷ away"
}
~~~~

### 2026-12-24T18:09:54Z tool call: Bash (Confirm cited line numbers and the report file)

~~~~
cd HOME && sed -n 327p ../release2/proof.md | cut -c1-140; sed -n 172p ../release2/check_field.py | cut -c1-200; wc -l REVIEW_step2.md; ls step2
~~~~

### 2026-12-24T18:09:54Z output

~~~~
The file HOME has been updated successfully. (file state is current in your context — no need to Read it back)
~~~~

### 2026-12-24T18:09:54Z output

~~~~
up to translations, D4 and transposition, where P^k, P^k_j change N_σ by one and leave N_{-σ}, and s is a combination of operators ad(S⁺)²A 
    sz=q[0]-q[1]; need(abs(sz)<=2,'spin'); need(not any(lower(p) if sz<=0 else flips(lower(flips(p))) for p in ops),'not of pure spin')     # extreme weight: spin |sz|/2, so P+P has spin <= |sz| and t
112 REVIEW_step2.md
t_a.log
t_a.py
t_cover.log
t_cover.py
t_q.log
t_q.py
t_spin.log
t_spin.py
~~~~

### 2026-12-24T18:10:05Z tool call: SubagentHandback

~~~~
Verdict: (a) correct, (b) correct in substance, (c) correct, (d) correct. No step of the argument failed; the three must-fix items are sentences false as written, and none changes a number.

(a) W has coefficient exactly d_b² on each bond. If d_b ≠ 0, one end lies in the open annulus, so d_b² <= (a_0/(a_0-1))² q² w̃; Σw̃² <= CΣw² = O(a_0⁻²), uniform in R and L (numerical test: sums converge for R = 20 to 640).
(b) Both programs use 3.14159266 for π in the safe direction, giving a strict gap of 2·10⁻⁹ that Sections 5 and 6 need; all other roundings in the exact arithmetic are safe.
(c) The text assigns no (h, μ) to a sector: each component of the limit state with 0 < n_σ < 1 gets its own μ_σ, uniformity is by compactness. Components with n_σ = 0 or 1 need no thermal input (Q <= 8/π² < 1.157). Spin projection P, flip, particle-hole map and `balanced.md` re-derived. `check_field.py` enforces every hypothesis the proof uses, and the 13 cells cover the whole (μ_↑, μ_↓) plane (by hand and by my own exact test, 35465 points, cells not cut to a box).
(d) For T >= 0.319 all errors enter as e^{β·O(1)} with β bounded and the exponent grows with T; below, T lies in a compact interval.

Must fix:
1. Section 4, lines 163 and 188: still defines λ with the true π and calls it "the λ of Section 1", while Sections 2, 5, 6 use the program's λ. Use one λ, or note the angular condition holds for every λ <= 1.1 (7.86 < 8.418).
2. Section 6, line 331: "tested by ad(S^∓)X = 0" should be ad(S^±)X = 0; the program (line 172) does the right test.
3. Section 4, line 173: 16·0.319/π is 1.62465, not 1.62466.

Should fix: line 52 omits the circle term (the only other trace of slip (a), harmless); line 327 should say "by the same amount"; the box argument for the unbounded region is only in a docstring; printed "kappa <=", "N <=", "lambda/4" are rounded to nearest; the theorem does not say which λ enters η; the README review row for Section 6 should say which version was read.

Not checked: arithmetic of the 13 certificates and a full run of `check_field.py` (read only, plus file metadata); `test_field.py`; `check_dressed.py` and `angular.py` beyond rounding; Lemma A in numbers; the competitor's proofs.

Report: HOME test scripts and logs in HOME
~~~~

### 2026-12-24T18:10:05Z output

~~~~
{"success":true,"message":"Report delivered to your caller."}
~~~~

