# Block H3: record of the proof-referee agent

Autonomous AI run in Claude Code (Fable 5.2), exported from the session file and redacted by a program. Times are UTC. Order and wording are unchanged apart from the redactions.

Left out or changed: names, e-mail and network addresses, private paths and private repository names; harness prompts and messages that are not about this block; outputs that show files of private repositories or texts of papers (1 withheld); long inputs above 20000 and outputs above 4000 characters (16 shortened, marked); lines with other private text (10 removed, marked); lines that name or quote files of our other blocks, which are not published (1 removed, marked). Entries about other work that is not published yet: 3 withheld for now, marked. The model's internal reasoning is not in the session file, so it is not shown. "PKG", "WORK" and "SCRATCH" stand for folders.

### 2026-12-24T07:48:35Z message from the lead agent

~~~~
You are an independent referee for a proof in block H3 of the OpenRSI 2D Hubbard collection: an upper bound on the uniform d-wave pair amplitude A in ground states of the square-lattice Hubbard model at U = 8, density 7/8. A first result (A <= 0.24862) is public. The author now has a stronger method in momentum form. You did not write it. Try to find failures or counterexamples; do not polish.

Text to review: HOME (frozen copy in H3/frozen/ if present). Context: the public package HOME (folder of block H3: definition of A, first proof), H3/log.md (last sections), the related and already refereed method for H13 in HOME with its review HOME and the block's text in HOME (section H3).

Four parts are new and need the hardest look:
1. The state lemma: which states are covered (finite tori, all ground states including symmetry-broken limits, infinite volume), in which order limits are taken, whether averaging over translations or gauge rotations is allowed when A is not gauge invariant, and whether the bound holds for the definition of A that the block uses.
2. The chemical potential terms: from fixed mu to fixed density 7/8, intervals in mu, mixing of densities, and the use of the upper energy bound e(7/8) <= -0.721381.
3. The point group with the sign of the d-wave form factor: which symmetry the combined operator (H plus lambda times the pair term) really has, and whether the reduction to symmetric certificates loses or wrongly assumes anything.
[line removed: private text]
For each lemma: correct, wrong, or gap, with line numbers; and test it on a small case of your own (free fermions with a pairing field, where everything is known; a 2x2 or 4x2 torus by exact diagonalization), so that a wrong factor of 2 or a wrong sign would show. Check in particular that the inequality is satisfied, and not violated, by the exact BCS ground state of a quadratic Hamiltonian.

Python: python; scripts of about a minute, one thread, below 2 GB. Write only in HOME (create it). Private work: nothing goes public, no messages outside. No subagents. Another agent reviews the program check_ceiling2.py; you only need to say which hypotheses it must test.

Report in at most 25 lines: verdict per part, must-fix list, should-fix list, the list of hypotheses the checker must test, and whether a bound computed with this method may be published after the fixes.
~~~~

### 2026-12-24T07:48:39Z tool call: Bash (List H3 work folder and context file sizes)

~~~~
ls -la HOME HOME 2>/dev/null; wc -l HOME HOME HOME HOME HOME ls HOME
~~~~

### 2026-12-24T07:48:39Z output

~~~~
HOME
total 212
drwxrwxr-x 10 USER USER  4096 Dec 23 23:56 .
drwxrwxr-x 16 USER USER  4096 Dec 24 02:47 ..
-rw-rw-r--  1 USER USER  2053 Dec 23 16:04 GPU_REQUEST.md
-rw-rw-r--  1 USER USER 13977 Dec 23 23:56 PLAN.md
-rw-rw-r--  1 USER USER  1162 Dec 23 12:57 REVIEW1.md
drwxrwxr-x  2 USER USER  4096 Dec 23 16:32 __pycache__
-rwxrwxr-x  1 USER USER   438 Dec 23 17:10 chain.sh
-rw-rw-r--  1 USER USER  1074 Dec 23 15:20 conv.py
-rw-rw-r--  1 USER USER   728 Dec 23 13:22 count.py
-rw-rw-r--  1 USER USER  2130 Dec 23 12:44 diag.py
drwxrwxr-x  2 USER USER  4096 Dec 23 15:09 done
drwxrwxr-x  3 USER USER  4096 Dec 23 12:32 est
-rwxrwxr-x  1 USER USER   329 Dec 23 17:16 inclaim.sh
drwxrwxr-x  2 USER USER  4096 Dec 23 15:09 jobs
-rw-rw-r--  1 USER USER  2251 Dec 23 16:12 kd.py
-rw-rw-r--  1 USER USER  2863 Dec 23 17:07 kd2.py
-rw-rw-r--  1 USER USER 22499 Dec 23 23:44 log.md
drwxrwxr-x  2 USER USER  4096 Dec 24 00:34 logs
drwxrwxr-x  9 USER USER  4096 Dec 24 00:35 mom
-rw-rw-r--  1 USER USER     8 Dec 23 17:15 n4.pid
-rw-rw-r--  1 USER USER 16083 Dec 23 23:40 proof_waves.md
-rw-rw-r--  1 USER USER  2487 Dec 23 16:19 prune.py
drwxrwxr-x  2 USER USER  4096 Dec 23 16:10 review_P
-rw-rw-r--  1 USER USER  7984 Dec 23 13:12 rho.py
-rw-rw-r--  1 USER USER   521 Dec 23 12:35 run1.sh
-rwxrwxr-x  1 USER USER   467 Dec 23 16:03 runA.sh
-rwxrwxr-x  1 USER USER   641 Dec 23 16:03 runB.sh
-rwxrwxr-x  1 USER USER   353 Dec 23 16:18 runC.sh
-rwxrwxr-x  1 USER USER   250 Dec 23 17:07 runC2.sh
-rwxrwxr-x  1 USER USER  1007 Dec 23 16:17 runD.sh
-rwxrwxr-x  1 USER USER   318 Dec 23 15:37 runK.sh
-rwxrwxr-x  1 USER USER   238 Dec 23 21:03 runK3.sh
-rwxrwxr-x  1 USER USER   374 Dec 23 14:54 runU.sh
-rwxrwxr-x  1 USER USER   405 Dec 23 15:20 runU2.sh
-rwxrwxr-x  1 USER USER   321 Dec 23 15:36 runU3.sh
-rwxrwxr-x  1 USER USER   542 Dec 23 12:38 runner.sh
-rw-rw-r--  1 USER USER  1282 Dec 23 12:51 scan.py
-rw-rw-r--  1 USER USER   703 Dec 23 15:04 scan2.py
-rw-rw-r--  1 USER USER  7549 Dec 23 16:15 scout.py
drwxrwxr-x  3 USER USER  4096 Dec 23 21:07 sdp
[row withheld: process or commit list]
  866 total
H03-pair-order-ceiling
[line removed: files of another block or project]
H12-certified-4x4-energy
H13-energy-bounds
H16-charge-gap
README.md
~~~~

### 2026-12-24T07:48:41Z tool call: Bash (Read the proof under review with line numbers)

~~~~
cat -n HOME
~~~~

### 2026-12-24T07:48:42Z tool call: Bash (List the public H3 package and related work folders)

~~~~
ls -la HOME HOME HOME HOME HOME HOME 2>/dev/null | head -150
~~~~

### 2026-12-24T07:48:43Z output

~~~~
HOME
total 168
drwxrwxr-x 7 USER USER  4096 Dec 23 21:45 .
drwxrwxr-x 8 USER USER  4096 Dec 23 21:45 ..
-rw-rw-r-- 1 USER USER 11095 Dec 23 21:45 README.md
drwxrwxr-x 2 USER USER  4096 Dec 23 21:45 cert
-rw-rw-r-- 1 USER USER 26445 Dec 23 21:45 check_ceiling.py
-rw-rw-r-- 1 USER USER 43777 Dec 23 21:45 check_output.txt
drwxrwxr-x 2 USER USER  4096 Dec 23 21:45 energy
-rw-rw-r-- 1 USER USER  1272 Dec 23 21:45 inputs.json
-rw-rw-r-- 1 USER USER  1157 Dec 23 21:45 inputs_exact.json
-rw-rw-r-- 1 USER USER  1272 Dec 23 21:45 inputs_seam.json
-rw-rw-r-- 1 USER USER  5215 Dec 23 21:45 lines.json
-rw-rw-r-- 1 USER USER 10722 Dec 23 21:45 log.md
-rw-rw-r-- 1 USER USER 23111 Dec 23 21:45 proof.md
drwxrwxr-x 2 USER USER  4096 Dec 23 21:45 search
drwxrwxr-x 3 USER USER  4096 Dec 23 21:45 tests
drwxrwxr-x 2 USER USER  4096 Dec 23 21:45 trace

HOME
total 108
drwxrwxr-x 11 USER USER  4096 Dec 23 23:59 .
drwxrwxr-x 16 USER USER  4096 Dec 24 02:47 ..
-rw-rw-r--  1 USER USER  1756 Dec 23 21:05 GPU_REQUEST.md
-rw-rw-r--  1 USER USER  3718 Dec 23 17:05 PLAN.md
drwxrwxr-x  4 USER USER  4096 Dec 24 02:48 dmrg
drwxrwxr-x  2 USER USER  4096 Dec 24 00:04 frozen
-rw-rw-r--  1 USER USER 16764 Dec 24 00:00 log.md
drwxrwxr-x  2 USER USER  4096 Dec 24 00:04 logs
-rw-rw-r--  1 USER USER  7632 Dec 23 23:39 momentum.md
-rw-rw-r--  1 USER USER   186 Dec 23 22:42 momentum_fixes.md
-rw-rw-r--  1 USER USER  7322 Dec 23 23:53 momentum_linked.md
drwxrwxr-x  2 USER USER  4096 Dec 23 21:05 opt
drwxrwxr-x  3 USER USER  4096 Dec 23 23:59 rem
drwxrwxr-x  6 USER USER  4096 Dec 24 00:03 review
-rwxrwxr-x  1 USER USER   460 Dec 23 17:07 run_core.sh
-rwxrwxr-x  1 USER USER   708 Dec 23 16:30 runner.sh
drwxrwxr-x  4 USER USER  4096 Dec 24 00:26 sdp
drwxrwxr-x  2 USER USER  4096 Dec 24 00:07 seam
-rwxrwxr-x  1 USER USER   679 Dec 23 22:40 sib.sh
-rw-rw-r--  1 USER USER  3382 Dec 23 23:11 uniform.md
drwxrwxr-x  2 USER USER  4096 Dec 24 00:07 upper

HOME
total 92
drwxrwxr-x  6 USER USER  4096 Dec 24 00:03 .
drwxrwxr-x 11 USER USER  4096 Dec 23 23:59 ..
-rw-rw-r--  1 USER USER  5037 Dec 23 23:51 DIFF_REVIEW.md
-rw-rw-r--  1 USER USER  7667 Dec 23 23:33 LINKED_REVIEW.md
-rw-rw-r--  1 USER USER  9627 Dec 23 17:52 MOMENTUM_REVIEW.md
-rw-rw-r--  1 USER USER  7266 Dec 23 17:10 REVIEW.md
-rw-rw-r--  1 USER USER   135 Dec 23 17:52 box.log
-rw-rw-r--  1 USER USER 10602 Dec 23 23:31 check_lower_nolink.py
-rw-rw-r--  1 USER USER     9 Dec 23 17:44 check_thm2.log
-rw-rw-r--  1 USER USER  2385 Dec 23 17:35 check_thm2.py
-rw-rw-r--  1 USER USER  2340 Dec 23 17:52 check_thm2_box.py
-rw-rw-r--  1 USER USER   267 Dec 23 17:48 check_thm2_run.log
drwxrwxr-x  2 USER USER  4096 Dec 23 23:51
[... 3496 characters omitted ...]
ec 23 12:32 prod.py
-rw-rw-r--  1 USER USER       1320 Dec 23 12:32 prod2.py
-rw-rw-r--  1 USER USER        340 Dec 23 12:32 prof.py
-rw-rw-r--  1 USER USER       1001 Dec 23 12:32 prof2.py
-rw-rw-r--  1 USER USER     961240 Dec 23 12:32 q0.bin
-rw-rw-r--  1 USER USER     962740 Dec 23 12:32 q1.bin
-rw-rw-r--  1 USER USER     972480 Dec 23 12:32 q2.bin
-rw-rw-r--  1 USER USER 3163966840 Dec 23 20:32 sc_n5_3333852.bin
-rw-rw-r--  1 USER USER        769 Dec 23 12:32 scan.py
-rw-rw-r--  1 USER USER        289 Dec 23 12:32 sets.py
-rw-rw-r--  1 USER USER       4262 Dec 23 12:32 side.pkl
-rw-rw-r--  1 USER USER       1062 Dec 23 12:32 side.py
-rw-rw-r--  1 USER USER       6430 Dec 23 12:32 side2.pkl
-rw-rw-r--  1 USER USER       1105 Dec 23 12:32 side2.py
-rw-rw-r--  1 USER USER      18699 Dec 23 16:13 sos.py
-rw-rw-r--  1 USER USER      18431 Dec 23 16:13 sos_before.py
-rw-rw-r--  1 USER USER    4345780 Dec 23 12:32 t_m.bin
-rw-rw-r--  1 USER USER        428 Dec 23 12:32 test0.py
-rw-rw-r--  1 USER USER        980 Dec 23 12:32 test1.py
-rw-rw-r--  1 USER USER       1241 Dec 23 12:32 test2.py
-rw-rw-r--  1 USER USER       2673 Dec 23 15:23 test3.py
-rw-rw-r--  1 USER USER       1070 Dec 23 12:32 weights.py
-rw-rw-r--  1 USER USER       1423 Dec 23 12:32 window.py
-rw-rw-r--  1 USER USER    4345780 Dec 23 12:32 x_m.bin
~~~~

### 2026-12-24T07:48:43Z output

~~~~
     1	# Plane-wave certificates for the ceiling on d-wave pair order
     2	
     3	This note replaces Lemma 5(i) of the released proof (issue #5902, `proof.md`; "R" below) by a stronger family of inequalities: local operators with all their translates, one matrix for each momentum. Everything else of R is kept. The four points that differ from the version for the energy (there the state conserves the particle number) are proved in full: the state (Section 1), the terms with μ (Section 2), the point group with the d-wave sign (Section 3), the signs of the link inside a block that mixes charges (Section 6).
     4	
     5	Notation as in R: H, U = 8, N, K = H − μN, Δ_x, F = φ(c_{0↑}c_{(1,0)↓}), q(M) = (number of c†) − (number of c), T_r translations, [N,M] = q(M)M.
     6	
     7	**Method.** All commutators are taken with H − μN, without a pair field. The pair order enters only through the objective e − λF. Conditions of a Hamiltonian with a field are used nowhere.
     8	
     9	## 1. The state
    10	
    11	Let ω be a limit of the translation averages of ground states ψ_L ∈ S_L with 4P_L(ψ_L) → A² (R, Section 2). ω is a mixture of states of different phase of Δ: φ(Δ_0) averages to zero in ω, so ω itself says nothing about A. The certificate is therefore applied to the components of ω.
    12	
    13	**Lemma S.** Let μ ∈ ∂e(7/8). There is a probability measure ν on translation-invariant even states of the infinite lattice with
    14	1. e(φ) − μn(φ) = min over all translation-invariant states, for ν-almost all φ, with one and the same μ;
    15	2. ∫n(φ)dν = 7/8;
    16	3. A²/4 ≤ ∫|φ(Δ_0)|²dν.
    17	
    18	*Proof.* R, Lemmas 1 to 3: Jensen's inequality for box averages, ergodic decomposition of ω on the even algebra, φ(X_B†X_B) → |φ(X)|² for ergodic φ, and the fact that a continuous affine function that is ≥ G everywhere and has mean G equals G almost everywhere. ∎
    19	
    20	These φ need not have a definite electron number: φ(Δ_0) ≠ 0 is allowed. The torus projector used for the energy has w(Δ) = 0 and cannot be used here. The components may differ in density, so the density in a certificate is not fixed: the result of a certificate is a line in n(φ) (Section 8).
    21	
    22	**Lemma T (stationarity).** For such a φ, φ([H − μN, B]) = 0 for every local B, also for B that changes the electron number.
    23	
    24	*Proof.* R, Lemma 4(i). In short: for B even and self-adjoint, supported in S, let T(Y) = e^{−isB}Ye^{isB}, applied to all translates of S by mZ² with m so large that no bond joins two of them; average over the m² translations. The new state is translation invariant, and e − μn changes by m^{−2}φ(T(K_
[... 12124 characters omitted ...]
X(k) the real form (Re, −Im; Im, Re) with n = 2N), ‖X̂ − X‖₂ ≤ ε, u = 2^{−53}, γ = (n+2)u/(1−(n+2)u), c = 2(γ/(1−γ)·1.01·Σ|X̂_ii| + ε). If the Cholesky factorisation of X̂ − c·1 in double precision runs to the end, then X ≥ 0.
   140	
   141	*Proof.* Put B = computed X̂ − c·1; its diagonal has a relative rounding error of at most u. The computed factor L satisfies, entry by entry, |B − LL^T| ≤ γ_{n+1}|L||L|^T, whatever the order of the sums: each b_ij is reproduced by an inner product of at most n terms, one division or square root. ‖|L||L|^T‖₂ ≤ ‖L‖_F² = tr LL^T, and the diagonal of the same estimate gives (1−γ_{n+1})tr LL^T ≤ tr B. So λ_min(B) ≥ −γ_{n+1}/(1−γ_{n+1})·tr B, and λ_min(X) ≥ c(1−u) − u max|X̂_ii| − γ_{n+1}/(1−γ_{n+1})tr B − ε ≥ 0 by the factor 2 in c. ∎
   142	
   143	*ε.* An entry of X̂ is a sum of T products (Y/F)·cos. Y is an exact integer, converted with one rounding; F is an exact integer with one rounding; the quotient has one more; the table of cosines has an absolute error of at most u. So an entry is wrong by at most (T+5)uΣ_r|Y/F|, one more u for the symmetrisation, and the 2-norm of the error of the real form is at most its largest row sum, at most 2(T+6)u·max_aΣ_bΣ_r|Y_ab(r)/F_ab(r)|. The program uses 2.02(T+8)u. The result assumes IEEE arithmetic without overflow or underflow in LAPACK.
~~~~

### 2026-12-24T07:48:45Z tool call: Bash (Read the released first proof R)

~~~~
cat -n HOME
~~~~

### 2026-12-24T07:48:46Z tool call: Bash (Locate the H3 section in the rules text)

~~~~
grep -n "H3" HOME | head -30
~~~~

### 2026-12-24T07:48:46Z output

~~~~
     1	# A ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model: statement and proof
     2	
     3	## 1. Conventions and statement
     4	
     5	- Λ_L = (Z/L)², H_L = −Σ_{⟨xy⟩,σ}(c†_{xσ}c_{yσ} + h.c.) + U Σ_x n_{x↑}n_{x↓}, U = 8. No chemical potential is included in H_L.
     6	- Δ_x = (4√2)⁻¹ Σ_e η_e (c_{x↑}c_{x+e↓} − c_{x↓}c_{x+e↑}), e over the four neighbours, η = +1 (horizontal), −1 (vertical). P_L(ψ) = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩_ψ.
     7	- For every L let S_L be the set of all ground states of H_L (vectors or density matrices, any S_z, any momentum) with N_L electrons, N_L/L² → 7/8. A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}.
     8	- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open rectangles Λ with n|Λ| integer (Lemma 0 of the energy-bound note, `energy/proof_energy_bounds.md`; for n > 1 use E(Λ,2|Λ|−N) = E(Λ,N) + U(|Λ|−N)).
     9	- [N,M] = q(M)M for a monomial M with q(M) = (number of c†) − (number of c).
    10	
    11	**Theorem 1.** At U = 8 and density 7/8, for all ground states:
    12	
    13	(a) A ≤ 0.24862. Every number that enters this statement is checked in exact integer or rational arithmetic, including the energy bounds.
    14	
    15	(b) A ≤ 0.24469. This number is stronger, but it is not an exact certificate in the strict sense: it rests on upper bounds of energies that were evaluated in double precision with a proved bound of the rounding error. The certificates of the ceiling and the lower bound of the energy are exact here as well.
    16	
    17	| case | upper bound on e(7/8) | upper bounds at other densities | arithmetic of the upper bounds | ceiling |
    18	|---|---|---|---|---|
    19	| (a) | −0.699347714 | 1, 1/2 | exact | A ≤ 0.24862 |
    20	| (b) | −0.708408785 | 1, 15/16, 13/16, 3/4, 1/2 | double precision, proved rounding bound | A ≤ 0.24469 |
    21	| (c) | −0.699353774 | the same | double precision, proved rounding bound, trial state of (a) | A ≤ 0.24862 |
    22	
    23	All cases use e(7/8) ≥ −0.85250429 (exact arithmetic). The values at the other densities are in Section 10.
    24	
    25	Theorem 1 follows from
    26	
    27	**Theorem 2.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.
    28	
    29	The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.
[... 18922 characters omitted ...]
 |
   209	| R is a real matrix of the right shape; R^TR is formed by the program, so it is positive semidefinite (Lemma 5) | 281, 283 |
   210	| multipliers belong to monomials of even charge without repeated orbitals (Lemma 4) | 304 |
   211	| [H,A] contains all terms of H that touch A (Section 4) | 218, 313 |
   212	| the residual costs r_M·1 for P = Q and r_M·½ otherwise, in absolute value (Lemma 6) | 369 |
   213	| a monomial that does not fit the code (more than 6+6 operators, extent above 15) stops the program | 68, 72, 101, 184, 292, 300 |
   214	| no 64-bit sum can overflow | 128, 294, 306 |
   215	| all numbers in the files have the stated type and range; no missing or additional arrays | 34, 37, 40, 240 |
   216	| densities with g(δ) < 0 are excluded, all break points are used (Section 8) | 398, 400, 401 |
   217	| the result is rounded upwards | 410 |
   218	| the program is not run with -O | 31 |
   219	
   220	Not tested by the program: the statements of Sections 2 to 8, the energy bounds above, and the correctness of Python, NumPy and Numba integer arithmetic and of double-precision products and sums of integers below 2⁵³. For the matrix products this counts the partial sums of conventional matrix multiplication; a library with a Strassen-type algorithm forms other intermediate sums and is excluded.
~~~~

### 2026-12-24T07:48:46Z output

~~~~
171:H3
~~~~

### 2026-12-24T07:48:48Z tool call: Bash (Read rules preamble and the H3 section)

~~~~
sed -n 1,60p HOME echo ------; sed -n 160,200p HOME
~~~~

### 2026-12-24T07:48:49Z tool call: Bash (Read the H13 linked method and its review)

~~~~
cat -n HOME echo; echo =======; cat -n HOME
~~~~

### 2026-12-24T07:48:50Z tool call: Bash (Read last sections of the H3 log)

~~~~
sed -n 90,168p HOME
~~~~

### 2026-12-24T07:48:50Z output

~~~~
| operators in the matrix | number | c(0) | c(1) | c(2.3) |
|---|---|---|---|---|
| none | 0 | -0.87990 | -0.99237 | -1.28995 |
| c, nc, both charges | 40 | -0.87992 | -0.99242 | -1.28867 |
| plus c+cc of spread 1 | 76 | -0.87912 | -0.99194 | -1.28764 |
| plus ccc of spread 1 | 88 | -0.87912 | -0.99194 | -1.28767 |
| c+cc of spread 2 and ccc of spread 1 | 196 | -0.87916 | -0.99197 | -1.28716 |
| neighbour pair and hopping operators only | 24 | -0.87990 | -0.99237 | -1.28995 |

The matrix is not used in full: at most 196 operators next to 1089 in the moment matrix. The gain levels off at 0.003 in c(2.3), which is 0.001 in A, and at 0.001 in e0.

## Sizes and runs at 16:10

- U2 (2975 operators, ground-state inequality with 76 operators) at lambda = 1.5: -1.07045, final line, 2250 s, 1.8 GB. Gain over U1 0.0044, which is a rate of 0.019 per factor e. The error of the two values allows 0.01 to 0.03.
- Its second point (lambda = 2.3, warm start) was stopped and replaced by cold starts.
[line removed: private text]
- Acceptance rule of the pilot at 5000 operators fixed before the run: c(1.5) >= -1.062.

## After the plan review (from 16:10)

- Answers to the review: the pass rule of the pilot was wrong for the reason given (it assumed that the rate stops falling); replaced by the three readings in PLAN.md, section C. The scout at lambda = 0 is `scout.py`; the inequality test is `kd2.py`; the selection of operators is `prune.py`.
- Solver: the least-squares step for the residual (every 20 iterations) used a fresh SVD of all relations. It is now one factorisation; the result on a test set is the same to six digits, large sets run about two to three times faster.
[line removed: private text]
[line removed: private text]
[line removed: private text]
- Selection rules on a small set (573 operators, about 255 kept), c(1.5): all -1.1288; weight at 1.5 -1.1411; difference of weights -1.2325; half and half -1.1518. The difference alone drops operators that are needed at both values of lambda. To be repeated on a large set.
- Scout sets (lambda = 0, blocks split by charge, `scout.py`): B -0.8786, B5 -0.8712 (1245 operators), n2 -0.8642 (2073), n3 -0.8503 (3729; five-fermion operators of spread 2, larger ranges). n4 (7305) running.
[line removed: private text]
- Momentum version (`mom/ks2.py`, `mom/gk2.cpp`), after the pilot of the block that works on the energy bounds: same scheme, own code; new are the pair field, charges mixed in one block, charged stationarity relations, ground-state inequality in the same form. Test, spread 1, range 3, grid 8: neutral blocks -0.9523/-0.9503 (that pilot: -0.9514/-0.9502); mixed blocks at lambda = 
[... 4350 characters omitted ...]
spread 2, three annihilators of spread 2, five-fermion of spread 1 | 4 | 7 | 16 | 288 |
| S2fw (being built) | as S2f, for certificates | 4 | 7 | 20 | 288 |

Contents: per sector i (names in `meta`): `orb` (N,N,m,m) orbit index of the entry (a,b,r), `sg` its sign, `mult` size of the orbit, `row` row of A or -1, `zero`, `pi`, `ps` partner orbit and sign of the link (ps = 0: not linked), `Fa` window factor (already in A), `rep` (a,b,x,y); sparse A, BH, BN (relations are (BH - mu BN) y = 0), objective `ce - lam*cf`, indices `i1` (identity, value 1), `ro` (n_up, value 7/16), and `poly`, `mons`, `relmon`. Block `one` is a single matrix without momentum.
Entries: row >= 0: M = A y (+ constant); linked: M[i] = ps M[pi[i]], free otherwise; the rest is free.
Wanted back: the arrays X (dual, per orbit, in the scaled units of `system`), S, l and sig in the format of `savesol`, for mu = 1.5 and lambda = 0, 1, 1.5, 2.3.

## Change of plan and machines (23:45)

[line removed: private text]
- Error in ks3.py, found at 23:36 before any run was used: entries that are their own link partner were left free when their moment is zero, and treated as linked when nothing follows from the link. Corrected; all files in `mom/cons` were rebuilt except S2f (grid 16), which is valid but slightly weaker. Use S2fw.
[line removed: private text]
~~~~

### 2026-12-24T07:48:50Z output

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T07:48:50Z output

~~~~
     1	# Lower bound, final form: linked blocks and five-fermion operators
     2	
     3	Adds to momentum.md (notation and Lemmas 0, 1, Theorem 2 as there). It describes what check_lower.py verifies.
     4	
     5	**Types.** All O_a are finite sums of products of c, c+ with integer coefficients. No other property is used in Lemma 1 or Theorem 2: neither the number of factors, nor independence of the types, nor a normal ordering. So the five-fermion types need no new argument. They are
     6	
     7	  O(a,b,x,y,z) = sum_{s,t} c+_{a,t} c+_{x,s} c_{y,s} c_{b,t} c_{z,up},
     8	
     9	where the distances of the distinct sites from a common site add up to at most 1, up to translation; vanishing and repeated operators are left out. They have charge -1 and spin 1/2, spin up component, and enter the same list as c_{z,up} and c+cc of spread s. The list {O_a^+} is the hole sector.
    10	
    11	**Range and centres.** Y_ab(r) may be non-zero only if both components of d = r + c_b - c_a are at most ρ in size (c_a: centre of type a, a multiple of 1/6). The windows are v_a(x) = v(x + c_a) with v(t) = 0 for |t| >= w/2, w = M - ρ. Then F_ab(r) = 0 whenever a component of d is w or more, so all aliases d + M s vanish. The checker tests this for every entry, and takes v as an integer table, so F is exact.
    12	
    13	**Lemma 3 (link).** Let O_a, O_b be odd (every product has an odd number of factors) and let O_a and T_r O_b have disjoint supports. Then
    14	  g^h_ab(r) := w(O_a T_r O_b^+) = -w((T_r O_b)^+ O_a) = -conj g^p_ab(r), with g^p_ab(r) = w(O_a^+ T_r O_b).
    15	*Proof.* Operators on different sites anticommute factor by factor; an odd number times an odd number of exchanges gives -1. T_r O_b^+ = (T_r O_b)^+ since translations are *-automorphisms. The conjugate follows from w(A^+) = conj w(A). ∎
    16	
    17	**Corollary.** Let Y^p, Y^h be real and Y^p_ab(r) = Y^h_ab(r) for a triple (a,b,r) with disjoint supports. Then this one term drops out of Re (Y^p·g^p + Y^h·g^h). *Proof.* Y_ab(r) (g^p_ab(r) - conj g^p_ab(r)) = 2i Y_ab(r) Im g^p_ab(r). ∎ Only real parts are used below (step 4).
    18	
    19	This is an identity for every state, not a constraint on w. The tails lengthen the band ρ of the two symbols (Theorem 2 needs M > 2ρ and w <= M - ρ with the longer ρ) and nothing else. The scaling of the types used inside the solver must be the same in both sectors; the certificate contains the unscaled Y, so the checker does not depend on it.
    20	
    21	**What the checker does with the link.** For two sectors it verifies that type a of the second is the conjugate of type a of the first, as normal-ordered polynomials, t
[... 11598 characters omitted ...]
arge ±2. Charged stationarity relations carry the term mu [N, B], and the density is free with the lines in nu of the released proof.
    44	  - The symmetry reduction. The sign-free spin flip is not a symmetry: it maps the singlet pair moment to minus itself, so the present canon would set the pair field to zero and accept a certificate that proves nothing about it. The correct rule carries the factor -1 for charge ±2 (a spin rotation by pi), and the quarter turn and the diagonal reflections carry -1 for charge ±2 (rotation combined with c -> i c). Invariance under these may be assumed only after averaging the component over the group, which keeps e - lambda F; this has to be written.
    45	  - Line 87 must go; the pair moment becomes a named class with its own coefficient, like the density.
    46	  - The link inside one mixed block (ks2.py uses a relation with a factor eps for charge 2 mod 4) combines Lemma 3 with the corrected spin flip; its signs need their own derivation and a test without the shortcut, as done here.
    47	
    48	## Not checked
    49	
    50	cert_s2.json.gz (18.5 MB) was not run. The solver, the export and the repair pipeline were not read. The eleven rejected alterations and tamper.py were not rerun. Rump's theorem was not opened. H3/mom/ks2.py was only searched for its symmetry rules.
~~~~

### 2026-12-24T07:48:53Z tool call: Bash (Read the block's definition of A and energy inputs)

~~~~
sed -n 55,100p HOME echo; grep -n "0.7213\|0.721381\|e_up\|7/8" HOME HOME | head -40; cat HOME echo; cat HOME | head -50
~~~~

### 2026-12-24T07:48:54Z output

~~~~
y
 ⟨Δ
x
†
 Δ
y
⟩,   Δ
x
 = (4√2)
−1
 Σ
e
 η
e
 (
c
x
↑
c
x
+
e
↓
 − 
c
x
↓
c
x
+
e
↑
)
Here 
e
 runs over the four neighbours, with η = +1 for horizontal and −1 for vertical steps. If 
P
L
 stays above a positive constant for all large 
L
, there is uniform d-wave order. If it tends to zero, there is none. If the ground state is degenerate, say which ground states the result covers. Other pairing symmetries and pairs with nonzero momentum need their own observable.
Numerical work on finite lattices uses 
Q
L
: the average of ⟨Δ
†

HOME was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.
HOME **Exact diagonalisation with a d-wave pair field** (10-site torus, density 7/8): A = 0.10 at e = −0.699, 0.22 at −0.671, 0.36 at −0.539. The variational energy alone cannot give 0.25 with the certified upper bound: states with large pairing exist only 0.03 above the ground state.
HOME **Sums of squares with the energy only**: ceilings 0.33 (at e_up = −0.683), 0.31 (at −0.72).
HOME **Operator families** (table below, floating point, μ = 1.7, λ = 2.5·2√2, all densities equal to 7/8).
HOME set | operators added | A at e_up = −0.6855 | −0.70 | −0.72 |
HOME **Export error, found in review.** The first large certificates (mu = 1.25, 1.75) were reported from the solver log with c = −1.267487 at μ = 1.75, i.e. A = 0.2431 with e_up = −0.7084. The exact checker gave c = −1.333630 for the same file (A = 0.272), with a residual cost of 0.067.
HOME   - With the character of this one block rewritten, the same matrices give c = −1.267572, residual cost 0.0013, A = 0.24311 at density 7/8.
HOME   | A at density 7/8, e_up = −0.708408785 | 0.24311 | 0.24224 |
HOME **Exact energies**: the upper bounds at densities 1 and 1/2 were converted to integer states and evaluated with the exact program: −0.480223122 and −0.966073221. With e(7/8) ≤ −0.678631374, the only exact value at that time, the fully exact ceiling was 0.25761.
HOME **Exact energy at density 7/8**: the 32×4 state behind −0.699353774 was rounded to 12-bit integers and evaluated modulo 158 primes: −0.699347714 with rotations, −0.685478676 without. One prime takes 84 s on a free core (3.7 hours for all); our run with several processes took 4.9 core-hours on a busy machine. This lowers the fully exact ceiling to 0.24862, with the energies at densities 7/8, 1 and 1/2 only. The bounds at 15/16, 13/16 and 3/4 do not change it, because the maximum over μ lies near 1.5, where they are weaker.
HOME **Not done**: a larger operator set. With the present set and energies the ceiling is limited near μ = 1.5. A lower ceiling needs a better upper bound on e(7/8) (0.0043 in A per 0.01 in 
[... 4297 characters omitted ...]
w_9o4_63o20_6.5054.npz"
   ]
  }
 ]
}
{"U": 8, "families": [[["1/4", "3/4", "32527/5000", [["-54626062364004183/43980465111040000", "11456094498269/4398046511104"], ["-56158318769940433/43980465111040000", "11733509704515/4398046511104"], ["-28363236018618029/21990232555520000", "23343285406291/8796093022208"]]], ["3/4", "5/4", "32527/5000", [["-28363236018618029/21990232555520000", "23343285406291/8796093022208"], ["-14393662009344423/10995116277760000", "11699021628653/4398046511104"], ["-57568820707040433/43980465111040000", "11456688331545/4398046511104"]]], ["5/4", "7/4", "32527/5000", [["-57568820707040433/43980465111040000", "11456688331545/4398046511104"], ["-57840714101574567/43980465111040000", "22614680437395/8796093022208"], ["-28796298779774471/21990232555520000", "21984137392015/8796093022208"]]], ["7/4", "9/4", "32527/5000", [["-28796298779774471/21990232555520000", "21984137392015/8796093022208"], ["-115082600330010241/87960930222080000", "1363466514697/549755813888"], ["-57405161524172067/43980465111040000", "21575423116243/8796093022208"]]], ["9/4", "63/20", "32527/5000", [["-57405161524172067/43980465111040000", "21575423116243/8796093022208"], ["-115304720701858491/87960930222080000", "10048828421161/4398046511104"], ["-14129582934092673/10995116277760000", "18194424127211/8796093022208"]]]]]}
~~~~

### 2026-12-24T07:54:02Z tool call: Bash (Search for the new upper energy bound and its source)

~~~~
cd HOME grep -rn "0\.721381\|0\.7213" --include=*.md --include=*.json --include=*.txt --include=*.py --include=*.sh . 2>/dev/null | head -30
~~~~

### 2026-12-24T07:54:16Z output

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T07:54:18Z tool call: Bash (Read new input file and the upper-bound note)

~~~~
cd HOME ls -la H3/mom/ | head -80; cat H3/mom/inputs_S1cw3.json; sed -n 1,40p H13/release2/README.md; sed -n 1,100p H13/release2/upper/UPPER.md
~~~~

### 2026-12-24T07:54:18Z output

~~~~
total 2920
drwxrwxr-x  9 USER USER   4096 Dec 24 02:51 .
drwxrwxr-x 13 USER USER   4096 Dec 24 02:49 ..
drwxrwxr-x  2 USER USER   4096 Dec 23 23:56 __pycache__
-rw-rw-r--  1 USER USER 132150 Dec 24 00:26 cert_S1cw_1o4_3o4_6.5054.npz
-rw-rw-r--  1 USER USER 133063 Dec 24 00:15 cert_S1cw_1o4_6.5054.npz
-rw-rw-r--  1 USER USER  41493 Dec 23 23:52 cert_S1cw_3o2_0.npz
-rw-rw-r--  1 USER USER 132668 Dec 23 23:52 cert_S1cw_3o2_4.2426.npz
-rw-rw-r--  1 USER USER 132187 Dec 24 00:30 cert_S1cw_3o4_5o4_6.5054.npz
-rw-rw-r--  1 USER USER 132962 Dec 24 00:20 cert_S1cw_3o4_6.5054.npz
-rw-rw-r--  1 USER USER 133343 Dec 24 00:19 cert_S1cw_5o4_6.5054.npz
-rw-rw-r--  1 USER USER 132581 Dec 24 00:29 cert_S1cw_5o4_7o4_6.5054.npz
-rw-rw-r--  1 USER USER 133505 Dec 24 00:27 cert_S1cw_63o20_6.5054.npz
-rw-rw-r--  1 USER USER 132856 Dec 24 00:23 cert_S1cw_7o4_6.5054.npz
-rw-rw-r--  1 USER USER 132125 Dec 24 00:33 cert_S1cw_7o4_9o4_6.5054.npz
-rw-rw-r--  1 USER USER 132641 Dec 24 00:22 cert_S1cw_9o4_6.5054.npz
-rw-rw-r--  1 USER USER 132582 Dec 24 00:33 cert_S1cw_9o4_63o20_6.5054.npz
-rw-rw-r--  1 USER USER 528844 Dec 24 00:10 cert_S1fw_3o2_4.2426.npz
-rw-rw-r--  1 USER USER 531222 Dec 24 00:16 cert_S1fw_3o2_6.5054.npz
-rw-r--r--  1 USER USER  37743 Dec 23 23:56 check_ceiling2.py
-rw-rw-r--  1 USER USER   9266 Dec 24 02:51 close3.py
drwxrwxr-x  2 USER USER   4096 Dec 24 02:51 cons
drwxrwxr-x  2 USER USER   4096 Dec 24 00:33 done
-rw-rw-r--  1 USER USER    491 Dec 24 02:51 fam3.sh
-rw-rw-r--  1 USER USER    660 Dec 23 23:58 family.sh
-rwxrwxr-x  1 USER USER  57424 Dec 23 17:08 gk2
-rw-rw-r--  1 USER USER   6476 Dec 23 17:08 gk2.cpp
-rw-rw-r--  1 USER USER    605 Dec 23 23:58 inputs_S1cw.json
-rw-rw-r--  1 USER USER   1693 Dec 24 02:51 inputs_S1cw3.json
-rw-rw-r--  1 USER USER  15235 Dec 23 21:03 ks2.py
-rw-rw-r--  1 USER USER  13516 Dec 23 21:03 ks2_nolink.py
-rw-rw-r--  1 USER USER  16266 Dec 24 02:51 ks3.py
-rw-rw-r--  1 USER USER   1296 Dec 24 00:35 lines_S1cw.json
drwxrwxr-x  2 USER USER   4096 Dec 24 00:33 queue
-rwxrwxr-x  1 USER USER    767 Dec 23 17:15 run.sh
-rwxrwxr-x  1 USER USER    669 Dec 23 23:39 run2.sh
-rwxrwxr-x  1 USER USER    351 Dec 23 23:27 run3.sh
drwxrwxr-x  2 USER USER   4096 Dec 24 00:55 sol
-rw-rw-r--  1 USER USER   6187 Dec 23 23:53 test_waves.py
-rw-rw-r--  1 USER USER    637 Dec 24 02:51 tests.sh
drwx------  2 USER USER   4096 Dec 23 23:50 tmp9qdneeek
drwx------  2 USER USER   4096 Dec 23 23:52 tmpwfwmu2jj
-rwxrwxr-x  1 USER USER    520 Dec 23 23:27 worker.sh
{
 "U": 8,
 "e_upper": [
  [
   "7/8",
   "-0.721381"
  ],
  [
   "1",
   "-0.480266022"
  ],
  [
   "15/16",
   "-0.588554295"
  ],
  [
   "13/16",
   "-0.784
[... 14831 characters omitted ...]
 boundary of the K cells | unit matrix up to K n ε, ε the isometry defect; normalisation the same again |
| Fixed point | cell j sees T^j(ρ_0), distance at most j η |
| Ends of the segments | at most W + 2 bonds per end, 4 each |
| Orthogonality of the gates | distance to an orthogonal matrix |
| Density | computed electron number, cost at most 10 per unit |

At width 5 and 1680 multiplets the sum is 2.8e-4 per site. 2.6e-4 of it is the rounding bound for the density matrices of the edges, which is pessimistic; the rest is below 3e-5.

## 6. Certified values
| Width | multiplets | shift | value without error terms | certified upper bound |
|---|---|---|---|---|
| 4 | 200 | 0 | -0.704094 | **-0.704082** |
| 5 | 500 | 8 | -0.711742 | **-0.711717** |
| 5 | 1680 | 8 | -0.721664 | **-0.721381** |

## 7. How the files were found (no bound depends on this)
Infinite-system density matrix renormalisation with SU(2) multiplets and cells of 16 columns (8 at width 4) gives the strip. The gates minimise F for fixed strips. Without gates the energies of the uniform strips are -0.68363 (width 4), -0.69507 and -0.70582 (width 5, 500 and 1680 multiplets); the gates change the energy by -0.020, -0.017 and -0.016 per site. The tensors in the files are in single precision; the right boundary ρ_0 was computed for the rounded tensors.
~~~~

### 2026-12-24T07:54:22Z tool call: Bash (Inspect family scripts and the closing program header)

~~~~
cd HOME cat mom/fam3.sh mom/tests.sh mom/family.sh; ls frozen 2>/dev/null; ls ..; sed -n 1,60p mom/close3.py
~~~~

### 2026-12-24T07:54:22Z output

~~~~
[entry withheld for now: it is about other work that is not published yet]
~~~~

### 2026-12-24T07:58:44Z tool call: Bash (Compare frozen copy and read earlier reviews and brief)

~~~~
cd HOME cat frozen/NOTE.md; diff frozen/proof_waves.md proof_waves.md && echo SAME; cat REVIEW1.md; sed -n 1,60p review_P/REVIEW.md; sed -n 95,125p ../BRIEF.md
~~~~

### 2026-12-24T07:58:44Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-24T08:00:38Z tool call: Bash (Create review folder and shared exact-state test module)

~~~~
mkdir -p HOME && cd HOME && cat > ed_common.py <<'EOF'
"""Referee test code (independent of the author's programs): exact states on an L x L torus in Fock space.
Monomial = tuple of (dag, x, y, s), written left to right as an operator product; s = 0 up, 1 down.
Polynomial = dict {monomial: integer coefficient}."""
import numpy as np, itertools, scipy.sparse as sp
L=3; NS=L*L; NM=2*NS; DIM=1<<NM
IDX=np.arange(DIM,dtype=np.int64)
BIT=[((IDX>>m)&1).astype(bool) for m in range(NM)]
_par=np.zeros(DIM,dtype=np.int8); SGN=[]
for m in range(NM):
    SGN.append((1-2*_par).astype(np.float64)); _par=_par^BIT[m].astype(np.int8)
def mode(x,y,s): return 2*((x%L)+L*(y%L))+s
def action(mon):
    """returns (valid, dst, sign): mon|i> = sign * |dst> for valid i"""
    dst=IDX.copy(); sg=np.ones(DIM); ok=np.ones(DIM,bool)
    for (dag,x,y,s) in reversed(mon):
        m=mode(x,y,s); b=((dst>>m)&1).astype(bool)
        ok&=(~b if dag else b); sg=sg*SGN[m][dst]; dst=dst^(1<<m)
    return ok,dst,sg
def apply_mon(mon,vec):
    ok,dst,sg=action(mon); out=np.zeros(DIM); out[dst[ok]]=sg[ok]*vec[ok]; return out
def apply_poly(P,vec):
    out=np.zeros(DIM)
    for mon,c in P.items(): out+=c*apply_mon(mon,vec)
    return out
def matrix(P):
    r=[];c=[];v=[]
    for mon,co in P.items():
        ok,dst,sg=action(mon); r.append(dst[ok]); c.append(IDX[ok]); v.append(co*sg[ok])
    return sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(DIM,DIM))
# operations on monomials / polynomials
def adj_mon(mon): return tuple((1-d,x,y,s) for (d,x,y,s) in reversed(mon))
def adj(P): return {adj_mon(m):c for m,c in P.items()}
def flip(P): return {tuple((d,x,y,1-s) for (d,x,y,s) in m):c for m,c in P.items()}
def trans(P,r): return {tuple((d,x+r[0],y+r[1],s) for (d,x,y,s) in m):c for m,c in P.items()}
D4=[((1,0),(0,1)),((-1,0),(0,1)),((1,0),(0,-1)),((-1,0),(0,-1)),((0,1),(1,0)),((0,-1),(1,0)),((0,1),(-1,0)),((0,-1),(-1,0))]
def gv(g,r): return (g[0][0]*r[0]+g[0][1]*r[1], g[1][0]*r[0]+g[1][1]*r[1])
def B1(g): return 1 if g[0][0]!=0 else -1
def gmove(P,g): return {tuple((d,)+gv(g,(x,y))+(s,) for (d,x,y,s) in m):c for m,c in P.items()}
def charge_mon(mon): return sum(1 if d else -1 for (d,_,_,_) in mon)
def charge(P):
    q={charge_mon(m) for m in P}; assert len(q)==1; return q.pop()
def support(P): return {((x%L),(y%L)) for m in P for (_,x,y,_) in m}
def mul(P,Q):
    out={}
    for m1,c1 in P.items():
        for m2,c2 in Q.items(): out[m1+m2]=out.get(m1+m2,0)+c1*c2
    return out
ETA={(1,0):1,(-1,0):1,(0,1):-1,(0,-1):-1}
def hamiltonian(U,mu,hpair):
    """K = H - mu N - hpair * sum_x (Delta_x + Delta_x^+), Delta_x as in the block"""
    P={}
    def add(m,c): P[m]=P.get(m,0)+c
    for x in range(L):
        for y in range(L):
            for s in (0,1):
                for e in ((1,0),(0,1)):
                    add(((1,x,y,s),(0,x+e[0],y+e[1],s)),-1.); add(((1,x+e[0],y+e[1],s),(0,x,y,s)),-1.)
                add(((1,x,y,s),(0,x,y,s)),-mu)
            add(((1,x,y,0),(0,x,y,0),(1,x,y,1),(0,x,y,1)),U)
            for e,eta in ETA.items():
                c=-hpair*eta/(4*np.sqrt(2))
                for m,sg in ((((0,x,y,0),(0,x+e[0],y+e[1],1)),1),(((0,x,y,1),(0,x+e[0],y+e[1],0)),-1)):
                    add(m,c*sg); add(adj_mon(m),c*sg)
    return matrix(P)
def sym_state(U=8.,mu=1.5,hpair=0.9,iters=120,seed=None):
    """a non-Gaussian state with all symmetries of Section 1: p(K)|vacuum>, real"""
    K=hamiltonian(U,mu,hpair); shift=abs(K).sum(axis=1).max()
    v=np.zeros(DIM); v[0]=1.
    for _ in range(iters):
        v=shift*v-K@v; v/=np.linalg.norm(v)
    return v,K
EOF
echo ok
~~~~

### 2026-12-24T08:00:39Z output

~~~~
ok
~~~~

### 2026-12-24T08:01:07Z tool call: Bash (Run the rules and link-sign test on a 3x3 torus state)

~~~~
cd HOME && cat > t1_rules_link.py <<'EOF'
"""Test of (3.1)-(3.5) and of Lemma L (Section 6) on a non-Gaussian state with pair order, 3x3 torus, U = 8."""
import numpy as np, itertools, sys
from ed_common import *
rng=np.random.default_rng(7)
psi,K=sym_state()
E=psi@(K@psi); print('state: <K> =',E, ' residual',np.linalg.norm(K@psi-E*psi))
ev=lambda P: float(psi@apply_poly(P,psi))
# weights of electron numbers
npop=np.zeros(DIM,int)
for m in range(NM): npop+=BIT[m]
print('weight by N:',{int(n):round(float((psi[npop==n]**2).sum()),4) for n in np.unique(npop) if (psi[npop==n]**2).sum()>1e-6})
F=ev({((0,0,0,0),(0,1,0,1)):1}); print('F = <c_0up c_(1,0)dn> =',F)
Delta0={}
for e,eta in ETA.items():
    Delta0[((0,0,0,0),(0,e[0],e[1],1))]=eta; Delta0[((0,0,0,1),(0,e[0],e[1],0))]=-eta
print('<Delta_0> = ',ev(Delta0)/(4*np.sqrt(2)),' sqrt2 F =',np.sqrt(2)*F)
# ---------- (3.1)-(3.5) on random monomials of even charge
def rand_mon(nops):
    return tuple((int(rng.integers(2)),int(rng.integers(L)),int(rng.integers(L)),int(rng.integers(2))) for _ in range(nops))
bad={k:0 for k in ('3.1','3.2','3.4','3.5','3.1_nosign','3.2_nosign')}; nz=0; tot=0; mx=0.
while nz<300:
    mon=rand_mon(int(rng.choice([2,4,6])))
    q=charge_mon(mon)
    if q%2: continue
    P={mon:1}; v=ev(P)
    tot+=1
    if abs(v)<1e-6: continue
    nz+=1; m=q//2
    g=D4[int(rng.integers(8))]
    a=ev(gmove(P,g)); d=abs(a-B1(g)**m*v); mx=max(mx,d); bad['3.1']+=d>1e-9; bad['3.1_nosign']+=abs(a-v)>1e-9
    a=ev(flip(P)); d=abs(a-(-1)**m*v); mx=max(mx,d); bad['3.2']+=d>1e-9; bad['3.2_nosign']+=abs(a-v)>1e-9
    a=ev(adj(P)); d=abs(a-v); mx=max(mx,d); bad['3.4']+=d>1e-9
    a=ev(trans(P,(int(rng.integers(L)),int(rng.integers(L))))); d=abs(a-v); mx=max(mx,d); bad['3.5']+=d>1e-9
print('rules on',nz,'nonzero monomials (of',tot,'): failures',bad,' largest deviation of the true rules',mx)
# (3.3)
Sp={((1,x,y,0),(0,x,y,1)):1 for x in range(L) for y in range(L)}
mx=0.
for _ in range(60):
    P={rand_mon(int(rng.choice([2,4]))):1}; c=mul(Sp,P); c2=mul(P,Sp); mx=max(mx,abs(ev(c)-ev(c2)))
print('(3.3) largest |<[S+,M]>| over 60 monomials:',mx)
# ---------- Lemma L
SITES=[(0,0),(1,0),(0,1)]
def rand_type(q):
    """odd polynomial of charge q with S_z = -1/2 (annihilate up or create down)"""
    P={}
    for _ in range(int(rng.integers(1,3))):
        n=abs(q)+2*int(rng.integers(2)) if abs(q)==1 else 3
        while True:
            ops=[(int(rng.integers(2)),)+SITES[int(rng.integers(3))]+(int(rng.integers(2)),) for _ in range(n)]
            if sum(1 if d else -1 for d,_,_,_ in ops)!=q: continue
            sz=sum((1 if d else -1)*(1 if s==0 else -1) for d,_,_,s in ops)
            if sz!=-1: continue
            if len({(d,x,y,s) for d,x,y,s in ops})<n: continue      # no operator twice (the product would vanish)
            break
        P[tuple(ops)]=P.get(tuple(ops),0)+int(rng.choice([-2,-1,1,2,3]))
    P={m:c for m,c in P.items() if c}
    return P if P and np.linalg.norm(apply_poly(P,psi))>1e-6 else rand_type(q)
types=[]; part=[]; sA=[]; tA=[]
for q in (-1,-1,-1,1,1,-3,3,-3):
    O=rand_type(q); s=int(rng.choice([-1,1])); t=(int(rng.integers(-1,2)),int(rng.integers(-1,2)))
    # definition of the partner: f(O^+) = s T_t O'   =>   O' = s T_{-t} f(O^+)
    Op={m:s*c for m,c in trans(flip(adj(O)),(-t[0],-t[1])).items()}
    i=len(types); types+=[O,Op]; part+=[i+1,i]; sA+=[s,s]; tA+=[t,(-t[0],-t[1])]
n=len(types); qs=[charge(O) for O in types]; print('charges of the types:',qs)
# check the stated properties of the partner map: f(O_a^+) = s_a T_{t_a} O_{a'}
for a in range(n):
    lhs=flip(adj(types[a])); rhs={m:sA[a]*c for m,c in trans(types[part[a]],tA[a]).items()}
    assert np.linalg.norm(apply_poly(lhs,psi)-apply_poly(rhs,psi))<1e-12
vec={(b,rx,ry):apply_poly(trans(types[b],(rx,ry)),psi) for b in range(n) for rx in range(L) for ry in range(L)}
g=lambda a,b,r: float(vec[(a,0,0)]@vec[(b,r[0]%L,r[1]%L)])
sup=[support(O) for O in types]
res={'disjoint':[0,0,0.],'overlap':[0,0,0.]}; alt={'no (-1)^m':0,'no minus':0,'r -> -r only':0}; cnt_by_dq={}
for a in range(n):
    for b in range(n):
        for r in itertools.product(range(L),repeat=2):
            dis=not(sup[a]&{((x+r[0])%L,(y+r[1])%L) for x,y in sup[b]})
            lhs=g(a,b,r); rp=(tA[a][0]-tA[b][0]-r[0],tA[a][1]-tA[b][1]-r[1]); m=(qs[b]-qs[a])//2
            rhs=-(-1)**m*sA[a]*sA[b]*g(part[b],part[a],rp)
            if abs(lhs)<1e-7 and abs(rhs)<1e-7: continue
            k='disjoint' if dis else 'overlap'; res[k][0]+=1; res[k][1]+=abs(lhs-rhs)>1e-9; res[k][2]=max(res[k][2],abs(lhs-rhs))
            if dis:
                cnt_by_dq[qs[b]-qs[a]]=cnt_by_dq.get(qs[b]-qs[a],0)+1
                alt['no (-1)^m']+=abs(lhs+sA[a]*sA[b]*g(part[b],part[a],rp))>1e-9
                alt['no minus']+=abs(lhs-(-1)**m*sA[a]*sA[b]*g(part[b],part[a],rp))>1e-9
                alt['r -> -r only']+=abs(lhs+(-1)**m*sA[a]*sA[b]*g(part[b],part[a],(-r[0],-r[1])))>1e-9
print('Lemma L, nonzero cases [number, failures, largest deviation]:',res)
print('  disjoint nonzero cases by q_b - q_a:',dict(sorted(cnt_by_dq.items())))
print('  failures of altered formulas on the disjoint cases:',alt)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /usr/bin/time -v python t1_rules_link.py 2>&1 | grep -v "^\s\(Page\|Vol\|Invol\|Swap\|File\|Socket\|Signal\|Average\|Major\|Minor\|Exit\|Percent\|System time\|User time\|Command\)" 
~~~~

### 2026-12-24T08:02:32Z output

~~~~
state: <K> = -18.233092375117323  residual 0.06190195328094883
weight by N: {0: 0.0, 2: 0.0001, 4: 0.041, 6: 0.6415, 8: 0.3161, 10: 0.0012, 12: 0.0}
F = <c_0up c_(1,0)dn> = 0.06180081544283248
<Delta_0> =  0.08739955136497023  sqrt2 F = 0.08739955136497031
rules on 300 nonzero monomials (of 1010 ): failures {'3.1': 0, '3.2': 0, '3.4': 0, '3.5': 0, '3.1_nosign': 63, '3.2_nosign': 115}  largest deviation of the true rules 1.9984014443252818e-15
(3.3) largest |<[S+,M]>| over 60 monomials: 4.162173846247476e-17
charges of the types: [-1, 1, -1, 1, -1, 1, 1, -1, 1, -1, -3, 3, 3, -3, -3, 3]
Lemma L, nonzero cases [number, failures, largest deviation]: {'disjoint': [860, 0, 1.0408340855860843e-16], 'overlap': [1206, 636, 6.106618282311931]}
  disjoint nonzero cases by q_b - q_a: {-6: 24, -4: 102, -2: 186, 0: 236, 2: 186, 4: 102, 6: 24}
  failures of altered formulas on the disjoint cases: {'no (-1)^m': 420, 'no minus': 860, 'r -> -r only': 722}
	Elapsed (wall clock) time (h:mm:ss or m:ss): 1:23.69
	Maximum resident set size (kbytes): 1269432
~~~~

### 2026-12-24T08:03:37Z tool call: Bash (Run the point-group image, link corollary and X(k) covariance test)

~~~~
cd HOME && cat > t2_images.py <<'EOF'
"""Test of Section 5 ((5.1), (5.2), the 16 images, covariance of X(k)) and of the corollary of Lemma L with images.
State: 3x3 torus, U = 8, pair field (non-Gaussian). The matrices X(k) are formed on Z^2 (no state)."""
import numpy as np, itertools, os, time
from fractions import Fraction as Fr
from ed_common import *
rng=np.random.default_rng(11); t0=time.time()
if os.path.exists('psi.npy'): psi=np.load('psi.npy')
else: psi,_=sym_state(iters=60); np.save('psi.npy',psi)
# ---- canonical form: every monomial has distinct modes, so sorting costs only a sign
def canon_mon(mon):
    assert len({(x,y,s) for _,x,y,s in mon})==len(mon)
    key=lambda o:(-o[0],o[1],o[2],o[3]); lst=list(mon); sg=1
    for i in range(len(lst)):
        for j in range(len(lst)-1-i):
            if key(lst[j])>key(lst[j+1]): lst[j],lst[j+1]=lst[j+1],lst[j]; sg=-sg
    return tuple(lst),sg
def canon(P):
    """returns (canonical polynomial Q, sign s, shift t) with P = s T_t Q (integer coordinates, no torus)"""
    Q={}
    for m,c in P.items():
        cm,sg=canon_mon(m); Q[cm]=Q.get(cm,0)+sg*c
    Q={m:c for m,c in Q.items() if c}
    t=min((x,y) for m in Q for _,x,y,_ in m)
    Q=trans(Q,(-t[0],-t[1])); Q={canon_mon(m)[0]:c for m,c in Q.items()}
    s=1 if Q[min(Q)]>0 else -1
    return {m:s*c for m,c in Q.items()},s,t
key=lambda Q:tuple(sorted(Q.items()))
seeds=[{((0,0,0,0),):1},{((1,1,0,1),(0,0,0,1),(0,0,0,0)):1},{((0,0,0,0),(0,1,0,0),(0,0,1,1)):1,((0,0,0,0),(0,1,0,1),(0,0,1,0)):2}]
types=[]; index={}
def add(P):
    Q,s,t=canon(P)
    if key(Q) not in index: index[key(Q)]=len(types); types.append(Q); return True
    return False
todo=list(seeds)
while todo:
    P=todo.pop()
    if add(P):
        Q=canon(P)[0]; todo+=[gmove(Q,g) for g in D4]+[flip(adj(Q))]
n=len(types); qs=[charge(O) for O in types]; print('types',n,'charges',sorted(set(qs)))
GA=np.zeros((8,n),int); SG=np.zeros((8,n),int); TG=np.zeros((8,n,2),int)
for ig,g in enumerate(D4):
    for a in range(n):
        Q,s,t=canon(gmove(types[a],g)); GA[ig,a]=index[key(Q)]; SG[ig,a]=s; TG[ig,a]=t
PA=np.zeros(n,int); SA=np.zeros(n,int); TA=np.zeros((n,2),int)
for a in range(n):
    Q,s,t=canon(flip(adj(types[a]))); PA[a]=index[key(Q)]; SA[a]=s; TA[a]=t
print('nontrivial signs sigma_a(g):',int((SG<0).sum()),'of',SG.size,'; nonzero shifts t_a(g):',int((abs(TG).sum(2)>0).sum()),'; link signs s_a<0:',int((SA<0).sum()),'; link shifts nonzero:',int((abs(TA).sum(1)>0).sum()))
vec={(b,rx,ry):apply_poly(trans(types[b],(rx,ry)),psi) for b in range(n) for rx in range(L) for ry in range(L)}
gf=lambda a,b,r: float(vec[(a,0,0)]@vec[(b,r[0]%L,r[1]%L)])
print('vectors done',round(time.time()-t0,1),'s')
# ---- (5.1) and (5.2)
st=[0,0,0.]; st2=[0,0,0.]; alt=0
for ig,g in enumerate(D4):
    for a in range(n):
        for b in range(n):
            for r in itertools.product(range(L),repeat=2):
                lhs=gf(a,b,r)
                if abs(lhs)<1e-7: continue
                r2=np.array(gv(g,r))+TG[ig,b]-TG[ig,a]; m=(qs[b]-qs[a])//2
                rhs=B1(g)**m*SG[ig,a]*SG[ig,b]*gf(GA[ig,a],GA[ig,b],r2)
                st[0]+=1; st[1]+=abs(lhs-rhs)>1e-9; st[2]=max(st[2],abs(lhs-rhs))
                alt+=abs(lhs-SG[ig,a]*SG[ig,b]*gf(GA[ig,a],GA[ig,b],r2))>1e-9
                if ig==0:
                    d=abs(lhs-gf(b,a,(-r[0],-r[1]))); st2[0]+=1; st2[1]+=d>1e-9; st2[2]=max(st2[2],d)
print('(5.1) nonzero cases, failures, largest deviation:',st,'; failures without the factor B1^m:',alt)
print('(5.2) nonzero cases, failures, largest deviation:',st2)
# ---- centres (centroid of the support), covariance
def centre(Q):
    S=sorted({(x,y) for m in Q for _,x,y,_ in m}); return (Fr(sum(x for x,_ in S),len(S)),Fr(sum(y for _,y in S),len(S)))
C=[centre(Q) for Q in types]
assert all(int(c*6)==c*6 for cc in C for c in cc)
cov=all(tuple(Fr(v) for v in gv(g,C[a]))==(C[GA[ig,a]][0]+int(TG[ig,a,0]),C[GA[ig,a]][1]+int(TG[ig,a,1])) for ig,g in enumerate(D4) for a in range(n))
print('centres covariant:',cov)
# ---- Y from listed entries by the 16 images
def images(a,b,r,V,Y):
    m=(qs[b]-qs[a])//2
    for ig,g in enumerate(D4):
        a2,b2=GA[ig,a],GA[ig,b]; r2=tuple(int(v) for v in np.array(gv(g,r))+TG[ig,b]-TG[ig,a]); val=V*B1(g)**m*SG[ig,a]*SG[ig,b]
        Y[(a2,b2,r2)]=Y.get((a2,b2,r2),0)+val; k=(b2,a2,(-r2[0],-r2[1])); Y[k]=Y.get(k,0)+val
rho=Fr(5,2)
def dvec(a,b,r): return (r[0]+C[b][0]-C[a][0], r[1]+C[b][1]-C[a][1])
inrange=lambda a,b,r: all(abs(v)<=rho for v in dvec(a,b,r))
listed=[]
while len(listed)<400:
    a,b=int(rng.integers(n)),int(rng.integers(n)); r=(int(rng.integers(-3,4)),int(rng.integers(-3,4)))
    if inrange(a,b,r): listed.append((a,b,r,int(rng.integers(-50,51))))
Y={}
for a,b,r,V in listed: images(a,b,r,V,Y)
print('Y entries',len(Y),'; all in range:',all(inrange(a,b,r) for a,b,r in Y),'; Hermitian:',all(Y[(b,a,(-r[0],-r[1]))]==v for (a,b,r),v in Y.items()))
lhs=sum(v*gf(a,b,r) for (a,b,r),v in Y.items()); rhs=16*sum(V*gf(a,b,r) for a,b,r,V in listed)
print('phi(S) from the full Y:',lhs,' 16 sum V phi(..):',rhs)
# ---- corollary of Lemma L with images: linked pairs give zero
SUP=[sorted({(x,y) for m in Q for _,x,y,_ in m}) for Q in types]
def disjoint_torus(a,b,r): return not({(x%L,y%L) for x,y in SUP[a]}&{((x+r[0])%L,(y+r[1])%L) for x,y in SUP[b]})
def disjoint_plane(a,b,r): return not(set(SUP[a])&{(x+r[0],y+r[1]) for x,y in SUP[b]})
Yl={}; Yw={}; nl=0; selfp=0
while nl<300:
    a,b=int(rng.integers(n)),int(rng.integers(n)); r=(int(rng.integers(-3,4)),int(rng.integers(-3,4)))
    if not disjoint_torus(a,b,r): continue
    V=int(rng.integers(-50,51)); m=(qs[b]-qs[a])//2; rp=(int(TA[a,0]-TA[b,0]-r[0]),int(TA[a,1]-TA[b,1]-r[1])); sg=(-1)**m*SA[a]*SA[b]
    selfp+=(PA[b],PA[a],rp)==(a,b,r)
    images(a,b,r,V,Yl); images(PA[b],PA[a],rp,sg*V,Yl)
    images(a,b,r,V,Yw); images(PA[b],PA[a],rp,-sg*V,Yw); nl+=1
print('linked pairs',nl,'(own partner:',selfp,'): phi of their sum =',sum(v*gf(a,b,r) for (a,b,r),v in Yl.items()),'; with the opposite link sign:',sum(v*gf(a,b,r) for (a,b,r),v in Yw.items()))
# partner entries keep disjointness on the plane
print('partner of a disjoint pair is disjoint (plane), all cases:',all(disjoint_plane(PA[b],PA[a],(int(TA[a,0]-TA[b,0]-r[0]),int(TA[a,1]-TA[b,1]-r[1])))==disjoint_plane(a,b,r) for a in range(n) for b in range(n) for r in itertools.product(range(-3,4),repeat=2)))
# ---- X(k): covariance under D4, alias identity of Theorem 2
M=8; w=Fr(M)-rho
def make_v(even=True):
    tab={}
    for i in range(-6*M,6*M+1):
        t=Fr(i,6)
        if abs(t)<w/2: tab[t]=int(round(1000*np.cos(np.pi*float(t)/float(w)))) if even else int(round(1000*np.cos(np.pi*float(t)/float(w))*(1+0.3*float(t))))
    return tab
def Ffun(v):
    cache={}
    def f1(ca,d):      # sum over t in Z + ca of v(t) v(t+d)
        k=(ca-int(ca//1),d)
        if k not in cache: cache[k]=sum(v.get(k[0]+i,0)*v.get(k[0]+i+d,0) for i in range(-M,M+1))
        return cache[k]
    return lambda a,b,r: f1(C[a][0],dvec(a,b,r)[0])*f1(C[a][1],dvec(a,b,r)[1])
def Xk(Y,F,k):
    X=np.zeros((n,n),complex)
    for (a,b,r),val in Y.items(): X[a,b]+=val/F(a,b,r)*np.exp(-1j*(k[0]*r[0]+k[1]*r[1]))
    return X
for name,v in (('even window',make_v(True)),('window that is not even',make_v(False))):
    F=Ffun(v); assert all(F(a,b,r)>0 for a,b,r in Y)
    Finv=max(abs(F(a,b,r)-F(GA[ig,a],GA[ig,b],tuple(int(x) for x in np.array(gv(g,r))+TG[ig,b]-TG[ig,a])))/F(a,b,r) for (a,b,r) in list(Y)[:300] for ig,g in enumerate(D4))
    ev={}
    for j in itertools.product(range(M),repeat=2):
        X=Xk(Y,F,(2*np.pi*j[0]/M,2*np.pi*j[1]/M)); assert abs(X-X.conj().T).max()<1e-9*abs(X).max(); ev[j]=np.linalg.eigvalsh(X)
    dev=max(abs(ev[j]-ev[tuple(int(x)%M for x in gv(g,j))]).max() for j in ev for g in D4)/max(abs(e).max() for e in ev.values())
    wedge=min(ev[j][0] for j in ev if 0<=j[1]<=j[0]<=M//2); full=min(e[0] for e in ev.values())
    print(f'{name}: relative change of F under images {Finv:.2e}; spectrum X(gk) vs X(k), relative deviation {dev:.2e}; lowest eigenvalue wedge {wedge:.6g}, all k {full:.6g}')
F=Ffun(make_v(True))
# alias identity: F_ab(r) * M^-2 sum_j X(k_j)_ab e^{i k_j r} = Y_ab(r) for all r, in and out of range
Xs={j:Xk(Y,F,(2*np.pi*j[0]/M,2*np.pi*j[1]/M)) for j in itertools.product(range(M),repeat=2)}
mx=0.; cnt=0; scale=max(abs(v) for v in Y.values())
for a,b in [(int(rng.integers(n)),int(rng.integers(n))) for _ in range(12)]:
    for r in itertools.product(range(-2*M,2*M+1),repeat=2):
        s=sum(Xs[j][a,b]*np.exp(1j*2*np.pi*(j[0]*r[0]+j[1]*r[1])/M) for j in Xs)/M**2
        mx=max(mx,abs(F(a,b,r)*s-Y.get((a,b,r),0))); cnt+=1
print('alias identity of Theorem 2 on',cnt,'(a,b,r): largest deviation',mx,'(entries up to',scale,')')
# the same with a window that is too wide (w = M): the identity must fail
w_save=w; w=Fr(M); F2=Ffun(make_v(True)); mx=0.
Xs={j:Xk(Y,F2,(2*np.pi*j[0]/M,2*np.pi*j[1]/M)) for j in itertools.product(range(M),repeat=2)}
for a,b in [(0,0),(1,3),(2,5)]:
    for r in itertools.product(range(-2*M,2*M+1),repeat=2):
        s=sum(Xs[j][a,b]*np.exp(1j*2*np.pi*(j[0]*r[0]+j[1]*r[1])/M) for j in Xs)/M**2
        mx=max(mx,abs(F2(a,b,r)*s-Y.get((a,b,r),0)))
print('with w = M instead of M - rho: largest deviation',mx)
print('time',round(time.time()-t0,1),'s')
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t2_images.py 2>&1 | tail -30
~~~~

### 2026-12-24T08:04:57Z output

~~~~
types 26 charges [-3, -1, 1, 3]
nontrivial signs sigma_a(g): 64 of 208 ; nonzero shifts t_a(g): 116 ; link signs s_a<0: 16 ; link shifts nonzero: 0
vectors done 7.5 s
(5.1) nonzero cases, failures, largest deviation: [42896, np.int64(0), np.float64(5.995204332975845e-15)] ; failures without the factor B1^m: 11040
(5.2) nonzero cases, failures, largest deviation: [5362, 0, 4.440892098500626e-16]
centres covariant: True
Y entries 4972 ; all in range: True ; Hermitian: True
phi(S) from the full Y: -88.53791098868612  16 sum V phi(..): -88.53791098868707
linked pairs 300 (own partner: 0 ): phi of their sum = -7.299716386910404e-15 ; with the opposite link sign: 60.56818199794653
partner of a disjoint pair is disjoint (plane), all cases: True
even window: relative change of F under images 0.00e+00; spectrum X(gk) vs X(k), relative deviation 1.74e-15; lowest eigenvalue wedge -4.45028e-10, all k -4.45028e-10
window that is not even: relative change of F under images 1.40e-01; spectrum X(gk) vs X(k), relative deviation 3.07e-03; lowest eigenvalue wedge -4.79736e-10, all k -4.79736e-10
alias identity of Theorem 2 on 13068 (a,b,r): largest deviation 2.9922719777003477e-14 (entries up to 156 )
with w = M instead of M - rho: largest deviation 3.44969117136947
time 79.1 s
~~~~

### 2026-12-24T08:06:37Z tool call: Bash (Run the free-fermion pairing-field end-to-end certificate test)

~~~~
cd HOME && cat > t3_bcs.py <<'EOF'
"""Free fermions with a d-wave pair field: K = H_0 - mu N - lam * sum_x F_x, F_x = symmetrised c_{x,up} c_{x+(1,0),dn}
(= lam/(2 sqrt 2) (Delta_x + Delta_x^+)).  Exact minimum of e - mu n - lam F over all translation-invariant states:
e_BCS = mean_k (xi_k - E_k).  A plane-wave certificate (Lemma 1, Theorem 2, link of Section 6) with the two types
O_1 = c_{0,up} (charge -1), O_2 = c^+_{0,dn} (charge +1) is optimised by a linear program and must stay below e_BCS."""
import numpy as np, itertools
from scipy.optimize import linprog
def bcs(mu,lam,N=600):
    k=2*np.pi*np.arange(N)/N; kx,ky=np.meshgrid(k,k,indexing='ij')
    xi=-2*(np.cos(kx)+np.cos(ky))-mu; D=lam/4*(np.cos(kx)-np.cos(ky)); E=np.sqrt(xi**2+D**2)
    e=(xi-E).mean()
    # G(r) = <c^+_0 c_r> per spin, P(r) = <c_{0,dn} c_{r,up}>;  n_k = (1 - xi/E)/2,  <c_{-k dn} c_{k up}> = D/(2E)
    G=np.fft.ifft2((1-xi/E)/2).real; P=np.fft.ifft2(D/(2*E)).real
    return e,G,P
def cert(mu,lam,M,rho,w=None,window=True):
    """best certificate of range rho on the grid M: returns (c, Y11, Y22, Y12) as dicts over r"""
    w=M-rho if w is None else w
    v=lambda t: np.cos(np.pi*t/w) if abs(t)<w/2 else 0.
    f=lambda d: sum(v(t)*v(t+d) for t in range(-M,M+1))
    Fw=(lambda r: f(r[0])*f(r[1])/f(0)**2) if window else (lambda r:1.)     # normalised: F(0) = 1 (a common factor of v changes nothing)
    R=[r for r in itertools.product(range(-rho,rho+1),repeat=2)]
    orb={}
    for r in R: orb.setdefault(tuple(sorted(map(abs,r))),[]).append(r)
    keys=sorted(orb); j0=keys.index((0,0))
    ks=[(2*np.pi*a/M,2*np.pi*b/M) for a in range(M) for b in range(M)]
    e1=(1,0); A_ub=[]; b_ub=[]
    for kx,ky in ks:
        xi=-mu/Fw((0,0))-2*(np.cos(kx)+np.cos(ky))/Fw(e1); D=lam/4*(np.cos(kx)-np.cos(ky))/Fw(e1)
        A_ub.append([-sum(np.cos(kx*r[0]+ky*r[1])/Fw(r) for r in orb[key]) for key in keys]); b_ub.append(-np.hypot(xi,D))
    cost=np.zeros(len(keys)); cost[j0]=1.
    res=linprog(cost,A_ub=np.array(A_ub),b_ub=np.array(b_ub),bounds=[(None,None)]*len(keys),method='highs'); assert res.status==0,res.message
    A={r:res.x[i] for i,key in enumerate(keys) for r in orb[key]}
    Y11=dict(A); Y22=dict(A); Y12={}
    Y11[(0,0)]+=-mu; Y22[(0,0)]+=mu
    for e,eta in (((1,0),1),((-1,0),1),((0,1),-1),((0,-1),-1)): Y11[e]-=1; Y22[e]+=1; Y12[e]=lam/8*eta
    # lowest eigenvalue of X(k) on the grid and between the grid points
    def lowest(pts):
        lo=9.
        for kx,ky in pts:
            X=np.zeros((2,2))
            for r in R:
                c=np.cos(kx*r[0]+ky*r[1])/Fw(r); X[0,0]+=Y11[r]*c; X[1,1]+=Y22[r]*c
                if r in Y12: X[0,1]+=Y12[r]*c; X[1,0]+=Y12[r]*c
            lo=min(lo,np.linalg.eigvalsh(X)[0])
        return lo
    off=[(np.pi*(a+.5)/M*2,np.pi*(b+.5)/M*2) for a in range(M) for b in range(M)]
    return -mu-A[(0,0)],Y11,Y22,Y12,lowest(ks),lowest(off)
def phiS(Y11,Y22,Y12,G,P):
    """phi(S) in the BCS state, from g_11 = G(r), g_22 = delta - G(r), g_12 = g_21 = P(r)"""
    s=0.
    for r,v in Y11.items(): s+=v*G[r[0],r[1]]
    for r,v in Y22.items(): s+=v*((r==(0,0))-G[r[0],r[1]])
    for r,v in Y12.items(): s+=2*v*P[r[0],r[1]]
    return s
print('mu lam | exact e_BCS, F_BCS | grid M, range | certificate c | c - e_BCS | phi_BCS(S) | T_BCS - c | min eig X on grid, off grid')
worst=-9.
for mu,lam in ((1.5,6.5054),(-0.9,2.0),(0.3,6.5054),(2.9,3.0),(1.5,0.5)):
    e,G,P=bcs(mu,lam); Fb=-P[1,0]; n=2*G[0,0]; e0=-8*G[1,0]; T=e0-mu*n-lam*Fb
    assert abs(T-e)<1e-9, (T,e)        # the BCS state attains e_BCS: conventions of F, G, P are consistent
    # F by the derivative of the exact energy (Hellmann-Feynman), an independent check of the factor in F
    dl=1e-5; Fhf=-(bcs(mu,lam+dl)[0]-bcs(mu,lam-dl)[0])/(2*dl); assert abs(Fhf-Fb)<1e-6,(Fhf,Fb)
    for M,rho in ((8,3),(12,4),(16,5),(20,7)):
        c,Y11,Y22,Y12,lg,lo=cert(mu,lam,M,rho); s=phiS(Y11,Y22,Y12,G,P); worst=max(worst,c-e)
        print(f'{mu:5.2f} {lam:6.3f} | {e:.6f} {Fb:.5f} | {M:2d} {rho} | {c:.6f} | {c-e:+.2e} | {s:.3e} | {T-c:.3e} | {lg:+.1e} {lo:+.1e}')
print('largest c - e_BCS over all cases with the window of Theorem 2 (must be <= 0):',worst)
print('\ncontrols that must fail (to show that the test can see a violation):')
for mu,lam in ((1.5,6.5054),(-0.9,2.0),(2.9,3.0)):
    e,G,P=bcs(mu,lam)
    for M,rho in ((8,3),(12,4)):
        c1=cert(mu,lam,M,rho,window=False); c2=cert(mu,lam,M,rho,w=2*M)
        print(f'mu {mu} lam {lam} M {M}: no window c - e_BCS = {c1[0]-e:+.2e}, phi_BCS(S) = {phiS(*c1[1:4],G,P):+.2e};  window too wide (w = 2M): c - e_BCS = {c2[0]-e:+.2e}, phi_BCS(S) = {phiS(*c2[1:4],G,P):+.2e}')
# link signs in this block (Lemma L): normal entries g_11(r) = -g_22(-r) for r != 0, anomalous g_21(r) = +g_21(-r)
e,G,P=bcs(1.5,6.5054)
print('\nLemma L in the BCS state, r = (2,1): g_11 =',G[2,1],' -g_22(-r) =',-(0-G[-2,-1]),'; g_21(r) =',P[2,1],' g_21(-r) =',P[-2,-1])
print('A = 2 sqrt2 F: F_BCS =',-P[1,0],' Delta_0 expectation = sqrt2 F =',np.sqrt(2)*(-P[1,0]))
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t3_bcs.py 2>&1 | tail -40
~~~~

### 2026-12-24T08:06:37Z output

~~~~
mu lam | exact e_BCS, F_BCS | grid M, range | certificate c | c - e_BCS | phi_BCS(S) | T_BCS - c | min eig X on grid, off grid
Traceback (most recent call last):
  File "HOME", line 58, in <module>
    assert abs(T-e)<1e-9, (T,e)        # the BCS state attains e_BCS: conventions of F, G, P are consistent
           ^^^^^^^^^^^^^
AssertionError: (np.float64(-2.288814032294646), np.float64(-4.234042005451906))
~~~~

### 2026-12-24T08:06:53Z tool call: Bash (Fix my sign of the BCS pair function and rerun)

~~~~
cd HOME && sed -i 's|G=np.fft.ifft2((1-xi/E)/2).real; P=np.fft.ifft2(D/(2\*E)).real|G=np.fft.ifft2((1-xi/E)/2).real; P=-np.fft.ifft2(D/(2*E)).real|; s|<c_{-k dn} c_{k up}> = D/(2E)|<c_{k up} c_{-k dn}> = D/(2E), so <c_{-k dn} c_{k up}> = -D/(2E)|' t3_bcs.py && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t3_bcs.py 2>&1 | tail -40
~~~~

### 2026-12-24T08:09:40Z output

~~~~
mu lam | exact e_BCS, F_BCS | grid M, range | certificate c | c - e_BCS | phi_BCS(S) | T_BCS - c | min eig X on grid, off grid
 1.50  6.505 | -4.234042 0.14951 |  8 3 | -4.720065 | -4.86e-01 | 4.860e-01 | 4.860e-01 | -4.4e-16 -5.1e-02
 1.50  6.505 | -4.234042 0.14951 | 12 4 | -4.442741 | -2.09e-01 | 2.087e-01 | 2.087e-01 | -2.7e-14 -8.3e-02
 1.50  6.505 | -4.234042 0.14951 | 16 5 | -4.330550 | -9.65e-02 | 9.651e-02 | 9.651e-02 | -5.8e-15 -1.1e-02
 1.50  6.505 | -4.234042 0.14951 | 20 7 | -4.301202 | -6.72e-02 | 6.716e-02 | 6.716e-02 | -1.1e-13 -7.4e-03
-0.90  2.000 | -1.034704 0.10617 |  8 3 | -1.412442 | -3.78e-01 | 3.777e-01 | 3.777e-01 | -1.8e-15 -7.2e-02
-0.90  2.000 | -1.034704 0.10617 | 12 4 | -1.207959 | -1.73e-01 | 1.733e-01 | 1.733e-01 | -2.4e-14 -6.4e-02
-0.90  2.000 | -1.034704 0.10617 | 16 5 | -1.115717 | -8.10e-02 | 8.101e-02 | 8.101e-02 | -1.3e-14 -2.2e-02
-0.90  2.000 | -1.034704 0.10617 | 20 7 | -1.089347 | -5.46e-02 | 5.464e-02 | 5.464e-02 | -1.1e-14 -1.8e-02
 0.30  6.505 | -2.771905 0.16295 |  8 3 | -3.334910 | -5.63e-01 | 5.630e-01 | 5.630e-01 | -1.8e-15 -3.5e-02
 0.30  6.505 | -2.771905 0.16295 | 12 4 | -3.000732 | -2.29e-01 | 2.288e-01 | 2.288e-01 | -2.5e-15 -1.5e-02
 0.30  6.505 | -2.771905 0.16295 | 16 5 | -2.882381 | -1.10e-01 | 1.105e-01 | 1.105e-01 | -4.7e-15 -2.0e-02
 0.30  6.505 | -2.771905 0.16295 | 20 7 | -2.845495 | -7.36e-02 | 7.359e-02 | 7.359e-02 | -1.8e-14 -1.0e-02
 2.90  3.000 | -6.017315 0.07162 |  8 3 | -6.256357 | -2.39e-01 | 2.390e-01 | 2.390e-01 | -1.6e-15 -1.5e-02
 2.90  3.000 | -6.017315 0.07162 | 12 4 | -6.123290 | -1.06e-01 | 1.060e-01 | 1.060e-01 | -7.1e-15 -2.7e-02
 2.90  3.000 | -6.017315 0.07162 | 16 5 | -6.068166 | -5.09e-02 | 5.085e-02 | 5.085e-02 | -9.5e-15 -4.6e-02
 2.90  3.000 | -6.017315 0.07162 | 20 7 | -6.048173 | -3.09e-02 | 3.086e-02 | 3.086e-02 | -2.3e-14 -2.1e-02
 1.50  0.500 | -3.572176 0.03240 |  8 3 | -3.928104 | -3.56e-01 | 3.559e-01 | 3.559e-01 | -3.2e-15 -4.3e-02
 1.50  0.500 | -3.572176 0.03240 | 12 4 | -3.719555 | -1.47e-01 | 1.474e-01 | 1.474e-01 | -3.3e-15 -8.7e-02
 1.50  0.500 | -3.572176 0.03240 | 16 5 | -3.651614 | -7.94e-02 | 7.944e-02 | 7.944e-02 | -7.3e-15 -3.4e-02
 1.50  0.500 | -3.572176 0.03240 | 20 7 | -3.623612 | -5.14e-02 | 5.144e-02 | 5.144e-02 | -8.3e-15 -1.8e-02
largest c - e_BCS over all cases with the window of Theorem 2 (must be <= 0): -0.030858364430913277

controls that must fail (to show that the test can see a violation):
mu 1.5 lam 6.5054 M 8: no window c - e_BCS = -5.31e-02, phi_BCS(S) = +5.31e-02;  window too wide (w = 2M): c - e_BCS = -9.98e-02, phi_BCS(S) = +9.98e-02
mu 1.5 lam 6.5054 M 12: no window c - e_BCS = -2.46e-02, phi_BCS(S) = +2.46e-02;  window too wide (w = 2M): c - e_BCS = -4.37e-02, phi_BCS(S) = +4.37e-02
mu -0.9 lam 2.0 M 8: no window c - e_BCS = -7.21e-02, phi_BCS(S) = +7.21e-02;  window too wide (w = 2M): c - e_BCS = -1.05e-01, phi_BCS(S) = +1.05e-01
mu -0.9 lam 2.0 M 12: no window c - e_BCS = -3.09e-02, phi_BCS(S) = +3.09e-02;  window too wide (w = 2M): c - e_BCS = -4.58e-02, phi_BCS(S) = +4.58e-02
mu 2.9 lam 3.0 M 8: no window c - e_BCS = -4.80e-02, phi_BCS(S) = +4.80e-02;  window too wide (w = 2M): c - e_BCS = -6.47e-02, phi_BCS(S) = +6.47e-02
mu 2.9 lam 3.0 M 12: no window c - e_BCS = -1.91e-02, phi_BCS(S) = +1.91e-02;  window too wide (w = 2M): c - e_BCS = -2.80e-02, phi_BCS(S) = +2.80e-02

Lemma L in the BCS state, r = (2,1): g_11 = -0.004907114414439399  -g_22(-r) = -0.004907114414439397 ; g_21(r) = -0.020434033852643557  g_21(-r) = -0.020434033852643557
A = 2 sqrt2 F: F_BCS = 0.14950871377296257  Delta_0 expectation = sqrt2 F = 0.21143725071068084
~~~~

### 2026-12-24T08:09:58Z tool call: Bash (Add an odd-grid control for the window; guard the main script for import)

~~~~
cd HOME && cat > t3b_bcs_control.py <<'EOF'
"""Control for t3_bcs.py: odd grids with the largest allowed range (M = 2 rho + 1).  Without the window the certificate
reproduces the energy of the M x M torus, which can lie above the energy of the infinite lattice; with the window of
Theorem 2 it must not."""
import numpy as np
from t3_bcs import bcs,cert,phiS
import sys
worst_w=-9.; worst_n=-9.; rows=[]
for M,rho in ((5,2),(7,3),(9,4)):
    for lam in (0.3,1.0,3.0,6.5054):
        for mu in np.linspace(-3.5,3.5,15):
            e,G,P=bcs(mu,lam,N=420)
            cw=cert(mu,lam,M,rho); cn=cert(mu,lam,M,rho,window=False)
            sw=phiS(*cw[1:4],G,P); sn=phiS(*cn[1:4],G,P)
            worst_w=max(worst_w,cw[0]-e); 
            if cn[0]-e>worst_n: worst_n=cn[0]-e; best=(M,rho,lam,mu,cn[0]-e,sn,cw[0]-e,sw)
            rows.append((cw[0]-e,sw,cn[0]-e,sn))
rows=np.array(rows)
print('cases',len(rows))
print('with window:    largest c - e_BCS =',rows[:,0].max(),'; smallest phi_BCS(S) =',rows[:,1].min(),'; violations',int((rows[:,0]>1e-9).sum()))
print('without window: largest c - e_BCS =',rows[:,2].max(),'; smallest phi_BCS(S) =',rows[:,3].min(),'; violations',int((rows[:,2]>1e-9).sum()))
print('worst case without window (M, rho, lam, mu, c - e, phi(S); with window c - e, phi(S)):',best)
EOF
sed -i 's/^print(.mu lam | exact/if __name__=="__main__": print("see below")\nif __name__!="__main__": raise SystemExit\nprint(\x27mu lam | exact/' t3_bcs.py && head -50 t3_bcs.py | tail -8
~~~~

### 2026-12-24T08:09:59Z output

~~~~
            lo=min(lo,np.linalg.eigvalsh(X)[0])
        return lo
    off=[(np.pi*(a+.5)/M*2,np.pi*(b+.5)/M*2) for a in range(M) for b in range(M)]
    return -mu-A[(0,0)],Y11,Y22,Y12,lowest(ks),lowest(off)
def phiS(Y11,Y22,Y12,G,P):
    """phi(S) in the BCS state, from g_11 = G(r), g_22 = delta - G(r), g_12 = g_21 = P(r)"""
    s=0.
    for r,v in Y11.items(): s+=v*G[r[0],r[1]]
~~~~

### 2026-12-24T08:10:05Z tool call: Bash (Restructure the script and run the odd-grid control)

~~~~
cd HOME && python - <<'EOF'
s=open('t3_bcs.py').read()
i=s.index('if __name__=="__main__": print("see below")')
head=s[:i]; tail=s[i:].split('\n')
tail=[l for l in tail if not l.startswith('if __name__')]
body='\n'.join('    '+l if l.strip() else l for l in tail)
open('t3_bcs.py','w').write(head+'if __name__=="__main__":\n'+body+'\n')
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t3_bcs.py | tail -4 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t3b_bcs_control.py
~~~~

### 2026-12-24T08:12:51Z output

~~~~
Exit code 1
mu 2.9 lam 3.0 M 12: no window c - e_BCS = -1.91e-02, phi_BCS(S) = +1.91e-02;  window too wide (w = 2M): c - e_BCS = -2.80e-02, phi_BCS(S) = +2.80e-02

Lemma L in the BCS state, r = (2,1): g_11 = -0.004907114414439399  -g_22(-r) = -0.004907114414439397 ; g_21(r) = -0.020434033852643557  g_21(-r) = -0.020434033852643557
A = 2 sqrt2 F: F_BCS = 0.14950871377296257  Delta_0 expectation = sqrt2 F = 0.21143725071068084
HOME RuntimeWarning: divide by zero encountered in scalar divide
  A_ub.append([-sum(np.cos(kx*r[0]+ky*r[1])/Fw(r) for r in orb[key]) for key in keys]); b_ub.append(-np.hypot(xi,D))
HOME RuntimeWarning: invalid value encountered in scalar add
  A_ub.append([-sum(np.cos(kx*r[0]+ky*r[1])/Fw(r) for r in orb[key]) for key in keys]); b_ub.append(-np.hypot(xi,D))
Traceback (most recent call last):
  File "HOME", line 12, in <module>
    cw=cert(mu,lam,M,rho); cn=cert(mu,lam,M,rho,window=False)
       ^^^^^^^^^^^^^^^^^^
  File "HOME", line 30, in cert
    res=linprog(cost,A_ub=np.array(A_ub),b_ub=np.array(b_ub),bounds=[(None,None)]*len(keys),method='highs'); assert res.status==0,res.message
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "PRIVATE_REPO", line 649, in linprog
    lp, solver_options = _parse_linprog(lp, options, meth)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "PRIVATE_REPO", line 1026, in _parse_linprog
    lp = _clean_inputs(lp._replace(A_ub=A_ub, A_eq=A_eq))
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "PRIVATE_REPO", line 326, in _clean_inputs
    raise ValueError(
ValueError: Invalid input for linprog: A_ub must not contain values inf, nan, or None
~~~~

### 2026-12-24T08:13:00Z tool call: Bash (Restrict entries to F > 0 and rerun the control)

~~~~
cd HOME && python - <<'EOF'
s=open('t3_bcs.py').read()
s=s.replace("R=[r for r in itertools.product(range(-rho,rho+1),repeat=2)]","R=[r for r in itertools.product(range(-rho,rho+1),repeat=2) if Fw(r)>1e-12]      # Theorem 2: entries only where F > 0")
open('t3_bcs.py','w').write(s)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t3b_bcs_control.py
~~~~

### 2026-12-24T08:14:03Z output

~~~~
cases 180
with window:    largest c - e_BCS = -0.07312449258951581 ; smallest phi_BCS(S) = 0.07312449258951433 ; violations 0
without window: largest c - e_BCS = 0.09925734933026309 ; smallest phi_BCS(S) = -0.09925734933026364 ; violations 91
worst case without window (M, rho, lam, mu, c - e, phi(S); with window c - e, phi(S)): (5, 2, 0.3, np.float64(1.0), np.float64(0.09925734933026309), np.float64(-0.09925734933026364), np.float64(-0.7177390057455955), np.float64(0.7177390057455948))
~~~~

### 2026-12-24T08:14:56Z tool call: Bash (Run tests of Lemma 1 conventions, the centred block and the mu term)

~~~~
cd HOME && sed -i 's/^import numpy as np, itertools, scipy.sparse as sp$/import numpy as np, itertools, os, scipy.sparse as sp/; s/^L=3; NS=L\*L/L=int(os.environ.get("ED_L",3)); NS=L*L/' ed_common.py && head -6 ed_common.py | tail -2 && cat > t4_lemma1_centred_mu.py <<'EOF'
"""(a) Lemma 1 with displaced windows and mixed charges, (b) the centred block, on the non-Gaussian paired state of the 3x3 torus
(correlations continued periodically: phi(B^+B) >= 0 for B = sum_x v_a(x) e^{ikx} T_x O_a holds on the torus as well);
(c) the mu term of Lemma T on a 2x2 torus (run with ED_L=2 and argument mu); (d) the identity of Section 2."""
import numpy as np, itertools, sys
from fractions import Fraction as Fr
from ed_common import *
rng=np.random.default_rng(3)
if sys.argv[1:]==['mu']:
    assert L==2
    H=hamiltonian(8.,0.,0.).toarray(); npop=sum(BIT[m].astype(int) for m in range(NM))
    out=[]
    for N in (2,4):
        for N2 in (N+2,):
            best={}
            for n in (N,N2):
                idx=np.nonzero(npop==n)[0]; w,v=np.linalg.eigh(H[np.ix_(idx,idx)]); deg=int((w<w[0]+1e-9).sum()); vec=np.zeros(DIM); vec[idx]=v[:,0]; best[n]=(w[0],vec,deg)
            mu=(best[N2][0]-best[N][0])/2; psi=(best[N][1]+best[N2][1])/np.sqrt(2)
            K=H-mu*np.diag(npop); print(f'N = {N},{N2}: mu* = {mu:.6f}; degeneracies {best[N][2]},{best[N2][2]}; |K psi - E psi| = {np.linalg.norm(K@psi-(psi@K@psi)*psi):.1e}')
            mx=0.; mxw=0.; cnt=0
            for _ in range(4000):
                mon=tuple((int(rng.integers(2)),int(rng.integers(L)),int(rng.integers(L)),int(rng.integers(2))) for _ in range(int(rng.choice([2,4]))))
                q=charge_mon(mon)
                if q not in (2,-2): continue
                Bm=matrix({mon:1.}).toarray(); b=psi@Bm@psi
                if abs(b)<1e-6: continue
                com=psi@(H@Bm-Bm@H)@psi; cnt+=1; mx=max(mx,abs(com-mu*q*b)); mxw=max(mxw,abs(com+mu*q*b))
            print(f'   {cnt} charged monomials with <B> != 0: largest |<[H,B]> - mu q <B>| = {mx:.1e}; with the other sign of the mu term: {mxw:.3f}')
    # (d) identity of Section 2 with random numbers in place of the five operators
    h,H1,H2,C1,C2=rng.normal(size=5); m1,m2=0.7,1.9; mxd=0.
    for t in np.linspace(0,1,11):
        mu=(1-t)*m1+t*m2; lhs=h-(1-t)*(H1-mu*C1)-t*(H2-mu*C2)
        E1=h-H1+m1*C1; E2=h-H2+m2*C2; Em=h-(H1+H2)/2+(m2*C1+m1*C2)/2; mxd=max(mxd,abs(lhs-((1-t)**2*E1+2*t*(1-t)*Em+t*t*E2)))
    print('Section 2, quadratic formula in t: largest deviation',mxd)
    sys.exit()
psi=np.load('psi.npy'); ev=lambda P: float(psi@apply_poly(P,psi))
def centre(Q):
    S=sorted({(x,y) for m in Q for _,x,y,_ in m}); return (Fr(sum(x for x,_ in S),len(S)),Fr(sum(y for _,y in S),len(S)))
W=4; v=lambda t: (int(round(1000*np.cos(np.pi*float(t)/W))) if abs(t)<Fr(W,2) else 0)
def gram(types,cen,kvec,variant=0,sub=None):
    """Gamma_ab(k) = sum_r F_ab(r) e^{ikr} [g_ab(r mod L) - w_a w_b];  F_ab(r) = sum_x v_a(x) v_b(x+r), v_a(x) = v(x1+c_a1) v(x2+c_a2)"""
    n=len(types); vec={(b,rx,ry):apply_poly(trans(types[b],(rx,ry)),psi) for b in range(n) for rx in range(L) for ry in range(L)}
    wv=np.zeros(n) if sub is None else sub
    xs=range(-W,W+1); res=[]
    f1=lambda ca,cb,r: sum(v(x+ca)*v(x+r+cb) for x in xs)
    for k in kvec:
        Gm=np.zeros((n,n),complex)
        for a in range(n):
            for b in range(n):
                for r in itertools.product(range(-W,W+1),repeat=2):
                    if variant==0: F=f1(cen[a][0],cen[b][0],r[0])*f1(cen[a][1],cen[b][1],r[1])
                    elif variant==1: F=f1(cen[a][0],cen[b][0],-r[0])*f1(cen[a][1],cen[b][1],-r[1])       # wrong: v_b(x - r)
                    else: F=f1(cen[b][0],cen[a][0],r[0])*f1(cen[b][1],cen[a][1],r[1])                    # wrong: centres exchanged
                    if F==0: continue
                    Gm[a,b]+=F*np.exp(1j*(k[0]*r[0]+k[1]*r[1]))*(float(vec[(a,0,0)]@vec[(b,r[0]%L,r[1]%L)])-wv[a]*wv[b])
        res.append(Gm)
    return res
ks=[(0.,0.),(2*np.pi/8,0.),(2*np.pi*3/8,2*np.pi/8),(1.234,-2.2),(np.pi,np.pi),(0.4,0.4)]
# (a) odd block with charges -3,-1,+1,+3 and centres in (1/6)Z^2
odd=[{((0,0,0,0),):1},{((1,0,0,1),):1},{((1,1,0,1),(0,0,0,1),(0,0,0,0)):1},{((1,0,0,1),(1,0,0,0),(0,0,1,0)):1},{((0,0,0,0),(0,1,0,0),(0,0,1,1)):1},{((1,0,0,1),(1,1,0,1),(1,1,1,0)):1},{((1,0,0,1),(0,0,0,1),(0,0,0,0)):1}]
cen=[centre(Q) for Q in odd]; print('odd block: charges',[charge(Q) for Q in odd],'centres',[tuple(str(c) for c in cc) for cc in cen])
for name,var in (('F as in Lemma 1',0),('F with v_b(x - r)',1),('F with the centres exchanged',2)):
    Gs=gram(odd,cen,ks,var); herm=max(abs(G-G.conj().T).max()/abs(G).max() for G in Gs)
    print(f'  {name}: lowest eigenvalue / largest, over {len(ks)} momenta: {min(np.linalg.eigvalsh((G+G.conj().T)/2)[0]/np.linalg.eigvalsh((G+G.conj().T)/2)[-1] for G in Gs):+.2e}; non-Hermitian part {herm:.1e}')
# (b) centred block: even types with charges -2, 0, +2
even=[{((0,0,0,0),(0,1,0,1)):1},{((0,0,0,0),(0,0,1,1)):1},{((1,0,0,0),(0,0,0,0)):1},{((1,0,0,0),(0,1,0,0)):1},{((1,1,0,1),(1,0,0,0)):1},{((1,0,0,0),(0,0,0,0),(1,0,0,1),(0,0,0,1)):1}]
cen2=[centre(Q) for Q in even]; wv=np.array([ev(Q) for Q in even]); print('even block: charges',[charge(Q) for Q in even],'expectations',np.round(wv,4))
G0=gram(even,cen2,ks,0); Gc=gram(even,cen2,ks,0,wv)
print('  lowest/largest eigenvalue without centring: %+.2e ; centred: %+.2e'%(min(np.linalg.eigvalsh(G)[0]/np.linalg.eigvalsh(G)[-1] for G in G0),min(np.linalg.eigvalsh(G)[0]/np.linalg.eigvalsh(G)[-1] for G in Gc)))
# the statement as written: phi(S) + g00 + 2 l.w >= 0 with G = (g00, l; l, y) >= 0, y = sum_r Y(r);   Y from Lemma 1 with random X_j >= 0 at k_j and -k_j
n=len(even); vecs={(b,rx,ry):apply_poly(trans(even[b],(rx,ry)),psi) for b in range(n) for rx in range(L) for ry in range(L)}
f1=lambda ca,cb,r: sum(v(x+ca)*v(x+r+cb) for x in range(-W,W+1))
Ft={(a,b,r):f1(cen2[a][0],cen2[b][0],r[0])*f1(cen2[a][1],cen2[b][1],r[1]) for a in range(n) for b in range(n) for r in itertools.product(range(-W,W+1),repeat=2)}
Ft={k:val/1e12 for k,val in Ft.items() if val}
gt={k:float(vecs[(k[0],0,0)]@vecs[(k[1],k[2][0]%L,k[2][1]%L)]) for k in Ft}
lo=[9.,9.,9.]
for trial in range(300):
    k=rng.uniform(-np.pi,np.pi,2); u=rng.normal(size=n)+1j*rng.normal(size=n); X=np.outer(u.conj(),u)       # X_j of rank one; -k gets conj(X)
    Y={key:2*F*(X[key[0],key[1]]*np.exp(1j*(k@np.array(key[2])))).real for key,F in Ft.items()}
    S=sum(Y[key]*gt[key] for key in Y); y=np.zeros((n,n)); yF=np.zeros((n,n))
    for key,val in Y.items(): y[key[0],key[1]]+=val; yF[key[0],key[1]]+=val/Ft[key]
    assert np.linalg.eigvalsh((y+y.T)/2)[0]>-1e-9*abs(y).max()
    wp=wv+rng.normal(size=n)*0.05; l=-y@wp; g00=wp@y@wp                 # G = (1,-wp)^T y (1,-wp) is positive
    lo[0]=min(lo[0],(S+g00+2*l@wv)/abs(S)); lo[1]=min(lo[1],(S-wv@y@wv)/abs(S)); lo[2]=min(lo[2],(S-wv@yF@wv)/abs(S))
print('  centred statement over 300 random certificates, relative to |phi(S)|: with a nearby G %+.2e ; tightest G (y = sum_r Y) %+.2e ; with sum_r Y/F in place of y %+.2e'%tuple(lo))
EOF
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; ED_L=2 python t4_lemma1_centred_mu.py mu && python t4_lemma1_centred_mu.py
~~~~

### 2026-12-24T08:15:50Z output

~~~~
Exit code 1
L=int(os.environ.get("ED_L",3)); NS=L*L; NM=2*NS; DIM=1<<NM
IDX=np.arange(DIM,dtype=np.int64)
N = 2,4: mu* = 1.315802; degeneracies 1,1; |K psi - E psi| = 1.2e-14
   526 charged monomials with <B> != 0: largest |<[H,B]> - mu q <B>| = 2.0e-15; with the other sign of the mu term: 0.845
N = 4,6: mu* = 6.684198; degeneracies 1,1; |K psi - E psi| = 2.0e-14
   538 charged monomials with <B> != 0: largest |<[H,B]> - mu q <B>| = 2.2e-15; with the other sign of the mu term: 4.293
Section 2, quadratic formula in t: largest deviation 2.220446049250313e-16
odd block: charges [-1, 1, -1, 1, -3, 3, -1] centres [('0', '0'), ('0', '0'), ('1/2', '0'), ('0', '1/2'), ('1/3', '1/3'), ('2/3', '1/3'), ('0', '0')]
  F as in Lemma 1: lowest eigenvalue / largest, over 6 momenta: +5.30e-03; non-Hermitian part 9.3e-16
  F with v_b(x - r): lowest eigenvalue / largest, over 6 momenta: +5.19e-03; non-Hermitian part 9.3e-16
  F with the centres exchanged: lowest eigenvalue / largest, over 6 momenta: +5.19e-03; non-Hermitian part 9.3e-16
even block: charges [-2, -2, 0, 0, 2, 0] expectations [ 0.079  -0.079   0.3434  0.1155  0.079   0.0229]
  lowest/largest eigenvalue without centring: +1.36e-02 ; centred: +2.71e-02
Traceback (most recent call last):
  File "HOME", line 81, in <module>
    assert np.linalg.eigvalsh((y+y.T)/2)[0]>-1e-9*abs(y).max()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
~~~~

### 2026-12-24T08:16:19Z tool call: Bash (Debug the Schur-product positivity of y in my test)

~~~~
cd HOME && cat > dbg.py <<'EOF'
import numpy as np, itertools
from fractions import Fraction as Fr
rng=np.random.default_rng(3)
W=4; v=lambda t: (int(round(1000*np.cos(np.pi*float(t)/W))) if abs(t)<Fr(W,2) else 0)
cen=[(Fr(1,2),Fr(0)),(Fr(0),Fr(1,2)),(Fr(0),Fr(0)),(Fr(1,2),Fr(0)),(Fr(1,2),Fr(0)),(Fr(0),Fr(0))]; n=6
f1=lambda ca,cb,r: sum(v(x+ca)*v(x+r+cb) for x in range(-W,W+1))
Ft={(a,b,r):f1(cen[a][0],cen[b][0],r[0])*f1(cen[a][1],cen[b][1],r[1]) for a in range(n) for b in range(n) for r in itertools.product(range(-W-1,W+2),repeat=2)}
print('max |r| with F != 0:',max(max(abs(k[2][0]),abs(k[2][1])) for k,val in Ft.items() if val))
k=rng.uniform(-np.pi,np.pi,2); u=rng.normal(size=n)+1j*rng.normal(size=n); X=np.outer(u.conj(),u)
Z=np.zeros((n,n),complex)
for key,F in Ft.items(): Z[key[0],key[1]]+=F*X[key[0],key[1]]*np.exp(1j*(k@np.array(key[2])))
print(np.linalg.eigvalsh(Z)/abs(Z).max(), abs(Z-Z.conj().T).max()/abs(Z).max())
vh=[sum(v(x+c[0])*v(y+c[1])*np.exp(1j*(k[0]*x+k[1]*y)) for x in range(-W,W+1) for y in range(-W,W+1)) for c in cen]
Z2=np.array([[X[a,b]*np.conj(vh[a])*vh[b] for b in range(n)] for a in range(n)]); print(abs(Z-Z2).max()/abs(Z).max())
EOF
python dbg.py
~~~~

### 2026-12-24T08:16:21Z output

~~~~
max |r| with F != 0: 3
[-2.08548245e-14 -3.21546539e-15  1.05818754e-15  3.98369821e-15
  2.56080651e-14  1.19628367e+00] 2.0386687364278556e-14
7.986848619896834e-14
~~~~

### 2026-12-24T08:16:31Z tool call: Bash (Print the failing eigenvalues)

~~~~
cd HOME && sed -i 's|    assert np.linalg.eigvalsh((y+y.T)/2)\[0\]>-1e-9\*abs(y).max()|    ey=np.linalg.eigvalsh((y+y.T)/2); assert ey[0]>-1e-9*abs(y).max(),(ey,abs(y-y.T).max(),abs(y).max())|' t4_lemma1_centred_mu.py && OMP_NUM_THREADS=1 python t4_lemma1_centred_mu.py 2>&1 | tail -4
~~~~

### 2026-12-24T08:17:15Z output

~~~~
    ey=np.linalg.eigvalsh((y+y.T)/2); assert ey[0]>-1e-9*abs(y).max(),(ey,abs(y-y.T).max(),abs(y).max())
                                             ^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: (array([-3.76787095e-15,  3.27084462e-16,  5.23954936e-15,  4.27972224e-14,
        1.60643794e-07,  1.09771677e-06]), np.float64(2.55351295663786e-15), np.float64(8.92425199516822e-07))
~~~~

### 2026-12-24T08:17:29Z tool call: Bash (Sharpen the Lemma 1 test to an exact identity and rerun)

~~~~
cd HOME && python - <<'EOF'
s=open('t4_lemma1_centred_mu.py').read()
s=s.replace("ey=np.linalg.eigvalsh((y+y.T)/2); assert ey[0]>-1e-9*abs(y).max(),(ey,abs(y-y.T).max(),abs(y).max())","ey=np.linalg.eigvalsh((y+y.T)/2); assert ey[0]>-1e-11*sum(abs(val) for val in Y.values())")
s=s.replace("k=rng.uniform(-np.pi,np.pi,2); u=rng.normal(size=n)+1j*rng.normal(size=n); X=np.outer(u.conj(),u)       # X_j of rank one; -k gets conj(X)","k=rng.uniform(-.9,.9,2); u=rng.normal(size=n)+1j*rng.normal(size=n); X=np.outer(u.conj(),u)       # X_j of rank one; -k gets conj(X); small k, where the window does not cancel")
# exact identity test for Lemma 1
old=s[s.index("for name,var in (('F as in Lemma 1',0)"):s.index("# (b) centred block")]
new='''nO=len(odd); vo={(b,rx,ry):apply_poly(trans(odd[b],(rx,ry)),psi) for b in range(nO) for rx in range(L) for ry in range(L)}
dev=[0.,0.,0.]
for trial in range(6):
    k=rng.uniform(-np.pi,np.pi,2); u=rng.normal(size=nO)+1j*rng.normal(size=nO)
    Bpsi=sum(u[a]*v(x+cen[a][0])*v(y+cen[a][1])*np.exp(1j*(k[0]*x+k[1]*y))*vo[(a,x%L,y%L)] for a in range(nO) for x in range(-W,W+1) for y in range(-W,W+1) if v(x+cen[a][0])*v(y+cen[a][1]))
    lhs=np.vdot(Bpsi,Bpsi).real
    for var in (0,1,2):
        G=gram(odd,cen,[k],var)[0]; dev[var]=max(dev[var],abs(u.conj()@G@u-lhs)/lhs)
print('  phi(B^+B) against sum_ab conj(u_a) u_b sum_r F_ab(r) e^{ikr} g_ab(r), relative deviation: F as in Lemma 1 %.1e ; F with v_b(x - r) %.1e ; centres exchanged %.1e'%tuple(dev))
'''
s=s.replace(old,new)
open('t4_lemma1_centred_mu.py','w').write(s)
EOF
OMP_NUM_THREADS=1 python t4_lemma1_centred_mu.py 2>&1 | tail -6
~~~~

### 2026-12-24T08:18:46Z output

~~~~
odd block: charges [-1, 1, -1, 1, -3, 3, -1] centres [('0', '0'), ('0', '0'), ('1/2', '0'), ('0', '1/2'), ('1/3', '1/3'), ('2/3', '1/3'), ('0', '0')]
  phi(B^+B) against sum_ab conj(u_a) u_b sum_r F_ab(r) e^{ikr} g_ab(r), relative deviation: F as in Lemma 1 1.4e-14 ; F with v_b(x - r) 3.1e-02 ; centres exchanged 3.1e-02
even block: charges [-2, -2, 0, 0, 2, 0] expectations [ 0.079  -0.079   0.3434  0.1155  0.079   0.0229]
  lowest/largest eigenvalue without centring: +1.36e-02 ; centred: +2.71e-02
  centred statement over 300 random certificates, relative to |phi(S)|: with a nearby G +1.32e-01 ; tightest G (y = sum_r Y) +1.27e-01 ; with sum_r Y/F in place of y +3.61e-01
~~~~

### 2026-12-24T08:20:09Z tool call: Bash (Locate the plane-wave parts of the frozen checker)

~~~~
cd HOME && grep -n "def \|6a\|6b\|6c\|6d\|even\|disjoint\|link\|tail\|wedge\|window\|table" check_ceiling2.py | cut -c1-260 | head -120
~~~~

### 2026-12-24T08:20:09Z output

~~~~
30:def fail(m): print('VERDICT: REJECTED:',m,flush=True); sys.exit(1)
32:def malformed(t,v,tb): print(f'VERDICT: REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})',flush=True)
34:def integer(x,lo,hi,what):
37:def rational(x,what):
40:def noninteger(x): fail(f'non-integer number {x[:40]} in the file')
43:def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
45:def orb(s,x,y):
49:def tr(o,G,g):
52:def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
61:def encode(P,k,Q,l):                                           # translate to the corner; 9 bits per orbital (4+4+1), leading 1
76:def add(tab,cnt,a,b,h,l):
82:def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l,first=0):
84:  first=1 leaves out the term without contractions: it is the same for A B and B A if one of them is even, so it cancels in commutators"""
115:def block(tab,cnt,G,gs,ch,ptr,co,kk,PP,ll,QQ,ptr2,co2,kk2,PP2,ll2,QQ2,Xh,Xl,wt,sab):
136:def decode(a,P):
142:def canon(a,b,G):
164:def canon_all(A,B,G):
168:def arr(v):
171:def monomial(m,most):                                         # [[0 creation / 1 annihilation, spin, x, y], ...], creation operators first
179:def can(P,Q):
187:def hterms(sites):
194:def ssort(v):
200:def pmul(o,A,B,v):
213:def comm(p,U):
221:# ---- blocks of plane waves (proof.md, Sections 6a to 6d)
223:def wave_terms(tab,cnt,ptr,co,kk,PP,ll,QQ,E,V,sh,sab):
243:def normal(d):
248:def image(d,g,flip=False):
256:def posdef(H,err,what):
257:  """H: stack of real symmetric matrices, err: bound of the 2-norm of the deviation from the exact ones.  Cholesky factorisation of H - c (proof.md, Section 6d)"""
263:def waves(z,meta,tab,cnt,sab,put,flat,where):
267:  def v(t):                                                    # window: any real function that vanishes for |t| >= w/2 is allowed; t in sixths of the lattice constant
271:  def f(c,d):                                                  # sum over integers n of v(n+c) v(n+c+d), exact
294:    if len({x%2 for x in qs})!=1: fail('even and odd operators in one block')
295:    if B['centred'] and odd: fail('a centred block holds even operators')
296:    # the types must be closed under the point group (and, for linked entries, under adjoint with spin exchange) up to sign and translation
302:    def index(d):
311:    def entries(a,b):
318:    def add_images(E,V):
326:    def coded(E):                                              # all sites of T_(x,y) O_b must fit the code of the orbitals
332:      if sab==-2: fail('hash table full')
334:    if len(TV):            
[... 594 characters omitted ...]
b(r) e^{-ikr} on the wedge 0 <= k_y <= k_x <= pi of the grid; the other points follow by the point group
347:    if min(f0)<=0: fail('window')
349:    if len(Fv) and Fv.min()<=0: fail('window vanishes inside the range')
361:    tot+=len(V); print(f"  {where} block {B['name']}: {N} types, {len(V)} + {len(TV)} linked orbits, positive on the {M} x {M} grid, t={time.time()-T0:.0f}s",flush=True)
365:def certificate(name,Uw,ends=None):
368:  def text(k):
372:  meta=text('meta'); U=integer(meta['U'],0,64,'U'); mu=rational(meta['mu'],'mu'); lam=rational(meta['lam'],'lambda'); size=integer(meta['table'],10,25,'table size')
376:  def put(P,Q,v):                                                # rational v, exact
401:  def flat(ps):
423:    if len({q_%2 for q_ in qs})!=1: fail('even and odd operators in one block')
438:    if sab==-2: fail('hash table full')
444:  def term(P1,Q1,P2,Q2,v):
453:    if cntH[0]*2>tabH.shape[0]: fail('hash table full')
461:  def collect(tab,o,w):
497:  def reduce(r):
519:def window(eup,elo,U):
522:def ceiling(fams,eup,elo,U,pieces=32,verbose=True):
524:  lo,hi=window(eup,elo,U)
525:  if not lo<hi: fail('the window of chemical potentials is empty or a point: contradictory energy bounds')
526:  if verbose: print(f'window of chemical potentials [{float(lo):.4f},{float(hi):.4f}]')
553:def upward(f2):
~~~~

### 2026-12-24T08:20:11Z tool call: Bash (Read the plane-wave section of the frozen checker)

~~~~
cd HOME && sed -n 221,364p check_ceiling2.py | cut -c1-520
~~~~

### 2026-12-24T08:20:11Z output

~~~~
# ---- blocks of plane waves (proof.md, Sections 6a to 6d)
@nb.njit
def wave_terms(tab,cnt,ptr,co,kk,PP,ll,QQ,E,V,sh,sab):
  """add - 16 V O_a^+ T_(x,y) O_b for every entry (a,b,x,y); V in units 2^-bits, sh = 2^(60-bits)"""
  P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
  for n in range(len(V)):
    a,b,d=E[n,0],E[n,1],(E[n,2]*32+E[n,3])*2
    for i in range(ptr[a],ptr[a+1]):
      k1=ll[i]; l1=kk[i]
      for x in range(k1): P1[x]=QQ[i,k1-1-x]
      for x in range(l1): Q1[x]=PP[i,l1-1-x]
      for j in range(ptr[b],ptr[b+1]):
        f=-16*co[i]*co[j]; g=abs(float(f))*abs(float(V[n]))
        if g>=2.**62: return -3.
        w=f*V[n]; h=w//((1<<30)//sh); l=(w-h*((1<<30)//sh))*sh               # w sh = h 2^30 + l
        sab+=(abs(float(h))+2.**30)*64.
        if sab>=2.**62: return -3.
        for x in range(kk[j]): P2[x]=PP[j,x]+d
        for x in range(ll[j]): Q2[x]=QQ[j,x]+d
        if mul(tab,cnt,P1,k1,Q1,l1,P2,kk[j],Q2,ll[j],h,l): return -1.
    if cnt[0]*2>tab.shape[0]: return -2.
  return sab
def normal(d):
  """polynomial translated to the corner, with positive first coefficient: (key, shift, sign)"""
  X=[site(o) for P,Q in d for o in P+Q]; a,b=min(x for x,_ in X),min(y for _,y in X); r={}
  for (P,Q),c in d.items(): (P,s),(Q,t)=ssort([o-(a*32+b)*2 for o in P]),ssort([o-(a*32+b)*2 for o in Q]); r[P,Q]=c*s*t
  it=sorted(r.items()); s=1 if it[0][1]>0 else -1; return tuple((m,s*c) for m,c in it),(a,b),s
def image(d,g,flip=False):
  """sites moved by g, or (flip) adjoint with the two spin labels exchanged"""
  r={}
  for (P,Q),c in d.items():
    if flip: P1,Q1=[o^1 for o in Q[::-1]],[o^1 for o in P[::-1]]                    # (c+_P c_Q)^+ = c+_(Q reversed) c_(P reversed)
    else: P1,Q1=[int(tr(o,G,g)) for o in P],[int(tr(o,G,g)) for o in Q]
    (P1,s),(Q1,t)=ssort(P1),ssort(Q1); r[P1,Q1]=r.get((P1,Q1),0)+c*s*t
  return r
def posdef(H,err,what):
  """H: stack of real symmetric matrices, err: bound of the 2-norm of the deviation from the exact ones.  Cholesky factorisation of H - c (proof.md, Section 6d)"""
  n=H.shape[1]; u=2.**-53; g=(n+2)*u/(1-(n+2)*u); t=np.einsum('kii->k',abs(H)); c=2*(g/(1-g)*t*1.01+err)+1e-300
  if not np.isfinite(H).all(): fail(f'overflow: {what}')
  try:
    if not np.isfinite(np.linalg.cholesky(H-c[:,None,None]*np.eye(n))).all(): fail(f'not positive: {what}')
  except np.linalg.LinAlgError: fail(f'not positive: {what}')
def waves(z,meta,tab,cnt,sab,put,flat,where):
  """adds - S for all blocks of plane waves; checks their positivity"""
  M=integer(meta['grid'],3,2000,'grid'); R=integer(meta['range'],1,40,'range'); bits=integer(meta['bit
[... 6666 characters omitted ...]
]
    u=2.**-53; err=2.02*(len(use)+8)*u*np.abs(T).sum(1).reshape(N,N).sum(1).max(); chunk=max(1,int(4e6//(4*N*N)))
    for c in range(0,len(W0),chunk):
      ph=(np.array(W0[c:c+chunk])@rs.T)%M; Re=(T@cosi[ph].T).T.reshape(-1,N,N); Im=-(T@sine[ph].T).T.reshape(-1,N,N); H=np.block([[Re,-Im],[Im,Re]]); H=(H+H.transpose(0,2,1))/2; posdef(H,np.full(len(H),err),f"block {B['name']}, grid points from {W0[c]}")
    if B['centred']:                                           # Y (g - W) + (1, w(O)) G (1, w(O))^T with the lower part of G = sum_r Y(r): W cancels
      lin=B['linear']; un=integer(B['unit'],0,1<<56,'unit')
      if type(lin) is not list or len(lin)!=N: fail('neutral block')
      [integer(x,-(1<<56),1<<56,'linear') for x in lin]; low=Y.sum(1).reshape(N,N); Gm=np.zeros((N+1,N+1)); Gm[0,0]=un*2.**-bits; Gm[0,1:]=Gm[1:,0]=np.array(lin,float)*2.**-bits; Gm[1:,1:]=low.astype(float)*2.**-bits
      posdef(Gm[None],np.array([abs(Gm).sum(1).max()*4*u]),'neutral block'); put([],[],-F(un,1<<bits))
      for d,x in zip(O,lin):
        for (P,Q),c in d.items(): put(list(P),list(Q),-F(2*x*c,1<<bits))
    tot+=len(V); print(f"  {where} block {B['name']}: {N} types, {len(V)} + {len(TV)} linked orbits, positive on the {M} x {M} grid, t={time.time()-T0:.0f}s",flush=True)
  return sab,tot
NO_SHORTCUT=False
one=1<<60; N0=F(7,8)
~~~~

### 2026-12-24T08:20:33Z tool call: Bash (Read the certificate assembly part of the frozen checker)

~~~~
cd HOME && sed -n 365,470p check_ceiling2.py | cut -c1-420
~~~~

### 2026-12-24T08:20:34Z tool call: Bash (Read the reduction, window and final averaging part of the frozen checker)

~~~~
cd HOME && sed -n 470,600p check_ceiling2.py | cut -c1-520
~~~~

### 2026-12-24T08:20:34Z output

~~~~
def certificate(name,Uw,ends=None):
  """ends=None: certificate at one mu.  ends=(c1,c2): middle certificate for the interval between two of them (part 2)"""
  z=np.load(name,allow_pickle=False); t0=time.time()
  def text(k):
    a=z[k]
    if a.dtype!=np.uint8 or a.ndim!=1: fail(f'{k}: type or shape')
    return json.loads(a.tobytes().decode(),parse_float=noninteger,parse_constant=noninteger)
  meta=text('meta'); U=integer(meta['U'],0,64,'U'); mu=rational(meta['mu'],'mu'); lam=rational(meta['lam'],'lambda'); size=integer(meta['table'],10,25,'table size')
  if U!=Uw: fail('U differs from the input file')
  if not 0<=lam<=1000 or abs(mu)>100: fail('lambda or mu out of range')
  tab=np.zeros((1<<size,4),np.int64); cnt=np.zeros(1,np.int64); tabH=np.zeros((1<<size,4),np.int64); cntH=np.zeros(1,np.int64); res={}; C={}; H={}
  def put(P,Q,v):                                                # rational v, exact
    q,s=can(P,Q)
    if s: res[q]=res.get(q,0)+F(v)*one*s
  # e = 2 bonds x 2 spins x 2 directions of -c+_0u c_xu, plus U n_u n_d (c+_u c+_d c_d c_u = n_u n_d); F = <c_0u c_xd>
  put([orb(0,0,0)],[orb(0,1,0)],-8); put([orb(0,0,0),orb(1,0,0)],[orb(1,0,0),orb(0,0,0)],U); put([],[orb(0,0,0),orb(1,1,0)],-lam)
  ops=text('ops'); lams=text('lam'); sab=0.; nsq=0; tabN=None
  if type(ops) is not dict or type(lams) is not list or type(meta['blocks']) is not list or len(meta['blocks'])>1000: fail('format')
  wv=meta.get('waves',[]); lbits=integer(meta['bits'],30,50,'bits') if wv else 30
  if type(wv) is not list or len(wv)>100: fail('format')
  if sorted(z.files)!=sorted(['meta','ops','lam']+[f'R{q}' for q in range(len(meta['blocks']))]+[f'{k}{q}' for q in range(len(wv)) for k in('E','V','TE','TV')]): fail('arrays do not match the list of blocks')
  par={}
  for k,l in ops.items():
    if type(l) is not list: fail('operator format')
    par[k]=[]
    for p in l:
      if type(p) is not list or not p: fail('operator format')
      d={}
      for t in p:
        if type(t) is not list or len(t)!=2: fail('operator format')
        integer(t[0],-1024,1024,'operator coefficient'); P,Q=monomial(t[1],6); (P,s),(Q,t_)=ssort(P),ssort(Q)
        if s*t_: d[P,Q]=d.get((P,Q),0)+s*t_*t[0]
      d={a:b for a,b in d.items() if b}
      if len({len(P)-len(Q) for P,Q in d})!=1 or max(map(abs,d.values()))>1024: fail('operator without a definite charge, zero, or too large')
      par[k].append(d)
  I6=lambda v:np.array(v,np.int64)
  def flat(ps):
    ptr=[0];co=[];kk=[];PP=[];ll=[];QQ=[]
    for d in ps:
      for (P,Q),c in d.items(): co.append(c);kk.append(len(P));PP.append(arr(P));ll.append(len(Q));QQ.append(arr(Q))
      ptr.append(len(co))
    
[... 3194 characters omitted ...]
A=len(P)-len(Q)                  # at most 32 hopping and 2 interaction products per site, 8 sites, at most 4 contraction patterns each
    if sab>=2.0**62: fail('integer range')
    if cntH[0]*2>tabH.shape[0]: fail('hash table full')
    if qA:
      if ends is not None: fail('charged multiplier in a middle certificate')
      k,s=can(P,Q)
      if s: C[k]=C.get(k,0)+s*qA*(v<<(60-lbits))                         # sum_A l_A q_A A in units 2^-60
    v<<=60-lbits; S={site(o) for o in P+Q}
    for a,b in hterms(S): term([a],[b],P,Q,-v); term(P,Q,[a],[b],v)                                  # l [ -c+_a c_b , A ]
    for x in S: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,v*U); term(P,Q,[p,q],[q,p],-v*U)
  def collect(tab,o,w):
    u=tab[tab[:,0]!=0]; c=canon_all(u[:,0],u[:,1],G)
    for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
      if s: o[a,b]=o.get((a,b),0)+w*s*((h<<30)+l)
  if tabN is not None: collect(tabN,C,-1); del tabN
  collect(tab,res,1); del tab; collect(tabH,H,1); del tabH          # H = sum l_A [H,A] + H part of the ground-state blocks
  parts=[(H,F(-1)),(C,mu)] if ends is None else [(H,F(-1)),(ends[0]['H'],F(-1,2)),(ends[1]['H'],F(-1,2)),(ends[0]['C'],ends[1]['mu']/2),(ends[1]['C'],ends[0]['mu']/2)]
  for o,w in parts:
    if w:
      for k,v in o.items(): res[k]=res.get(k,0)+w*v
~~~~

### 2026-12-24T08:20:34Z output

~~~~
      for k,v in o.items(): res[k]=res.get(k,0)+w*v
  # spin rotations: phi([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
  rel=[];seen=set(); todo=list(res); known=set(todo); buf=np.zeros(16,np.int64)
  while todo:
    a,b=todo.pop(); k=decode(a,buf);P=buf[:k].tolist();l=decode(b,buf);Q=buf[:l].tolist()
    for i in range(k+l):
      P1,Q1=P[:],Q[:]
      if i<k:
        if P[i]&1: continue
        P1[i]^=1
      else:
        if not Q[i-k]&1: continue
        Q1[i-k]^=1
      x,y=np.array(P1+[0],np.int64),np.array(Q1+[0],np.int64)
      if not sort_sign(x,k)*sort_sign(y,l): continue
      e=encode(x,k,y,l)
      if e in seen: continue
      seen.add(e); r={}
      for j in range(k):
        if P1[j]&1: P2=P1[:];P2[j]^=1; q,s=can(P2,Q1); r[q]=r.get(q,0)+s
      for j in range(l):
        if not Q1[j]&1: Q2=Q1[:];Q2[j]^=1; q,s=can(P1,Q2); r[q]=r.get(q,0)-s
      r={q:v for q,v in r.items() if v and q is not None}
      for q in r:
        if q not in known: known.add(q); todo.append(q)
      if r: rel.append(r)
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items()}; o={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0)+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      elif f: o[k]=o.get(k,0)+f
    return o
  for r in rel:
    r=reduce(r)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  final={}
  for k,v in res.items():
    for a,b in reduce({k:v}).items(): final[a]=final.get(a,F(0))+b
  d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop((1,1),0))/one; nu=F(final.pop(en[0],0))/one/2; l1=sum(abs(v)*(1 if k[0]==k[1] else F(1,2)) for k,v in final.items())/one; c=r1-l1+nu*N0
  where=f'mu={mu}' if ends is None else f'middle of [{ends[0]["mu"]},{ends[1]["mu"]}]'
  print(f'{os.path.basename(name)}: {where} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
  return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},H={k:v for k,v in H.items() if v},name=name,reduced=(r1,2*nu,final))
def window(eup,elo,U):
  """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8), and |mu| <= 4+U because e has this Lipschitz constant"""
  return max([F(-4-U)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(4+U)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
def ceiling(fams,eup,elo,U,pieces=32,verbose=True):
  """fams: list of families, a
[... 3979 characters omitted ...]
(os.path.dirname(os.path.abspath(arg[0])),f)
  for g in w['families']:                                      # ends at increasing mu and one middle per interval
    cs=[certificate(path(f),U) for f in g['ends']]
    if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('family: ends in increasing order and one middle per interval')
    if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
    f=[]
    for a,b,m in zip(cs,cs[1:],g['middles']):
      m=certificate(path(m),U,(a,b))
      if m['lam']!=a['lam']: fail('middle certificate with another lambda')
      [a.pop(k) for k in('H','C')]; f.append((a['mu'],b['mu'],a['lam'],[(x['c'],x['nu']) for x in(a,m,b)]))
    fams.append(f)
  if not fams: fail('no certificates')
  if len(arg)==3: json.dump(dict(U=U,families=[[[str(i[0]),str(i[1]),str(i[2]),[[str(a),str(b)] for a,b in i[3]]] for i in f] for f in fams]),open(arg[2],'w'))
  A=upward(ceiling(fams,eup,elo,U))
  print(json.dumps(dict(U=U,density='7/8',A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
  print(f'VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}, given these energy bounds',flush=True); sys.exit(0)
~~~~

### 2026-12-24T08:20:37Z tool call: Bash (Show what changed in the working copy of the proof)

~~~~
cd HOME ls -la proof_waves.md frozen/proof_waves.md; diff frozen/proof_waves.md proof_waves.md | cut -c1-1500; ls -la . | head -30; ls review2_* 2>/dev/null
~~~~

### 2026-12-24T08:20:37Z output

~~~~
-rw-rw-r-- 1 USER USER 16083 Dec 23 23:40 frozen/proof_waves.md
-rw-rw-r-- 1 USER USER 16885 Dec 24 03:20 proof_waves.md
139c139
< **Lemma P.** Let X̂ be the computed matrix (real symmetric, n×n; for complex X(k) the real form (Re, −Im; Im, Re) with n = 2N), ‖X̂ − X‖₂ ≤ ε, u = 2^{−53}, γ = (n+2)u/(1−(n+2)u), c = 2(γ/(1−γ)·1.01·Σ|X̂_ii| + ε). If the Cholesky factorisation of X̂ − c·1 in double precision runs to the end, then X ≥ 0.
---
> **Lemma P.** Let X̂ be the computed matrix (real symmetric, n×n, n ≤ 4000; for complex X(k) the real form (Re, −Im; Im, Re) with n = 2N), ‖X̂ − X‖₂ ≤ ε, u = 2^{−53}, γ = (n+4)u/(1−(n+4)u), c > 0. Let A be the computed X̂ − c·1, L any real lower triangular matrix (all numbers finite) and R̂ the computed A − LL^T. Then
141c141
< *Proof.* Put B = computed X̂ − c·1; its diagonal has a relative rounding error of at most u. The computed factor L satisfies, entry by entry, |B − LL^T| ≤ γ_{n+1}|L||L|^T, whatever the order of the sums: each b_ij is reproduced by an inner product of at most n terms, one division or square root. ‖|L||L|^T‖₂ ≤ ‖L‖_F² = tr LL^T, and the diagonal of the same estimate gives (1−γ_{n+1})tr LL^T ≤ tr B. So λ_min(B) ≥ −γ_{n+1}/(1−γ_{n+1})·tr B, and λ_min(X) ≥ c(1−u) − u max|X̂_ii| − γ_{n+1}/(1−γ_{n+1})tr B − ε ≥ 0 by the factor 2 in c. ∎
---
>  λ_min(X) ≥ c − (1+10^{−8})‖R̂‖_F − 1.01[γ‖L‖_F² + 2u(‖A‖_F + max|X̂_ii| + c)] − ε.
143c143,147
< *ε.* An entry of X̂ is a sum of T products (Y/F)·cos. Y is an exact integer, converted with one rounding; F is an exact integer with one rounding; the quotient has one more; the table of cosines has an absolute error of at most u. So an entry is wrong by at most (T+5)uΣ_r|Y/F|, one more u for the symmetrisation, and the 2-norm of the error of the real form is at most its largest row sum, at most 2(T+6)u·max_aΣ_bΣ_r|Y_ab(r)/F_ab(r)|. The program uses 2.02(T+8)u. The result assumes IEEE arithmetic without overflow or underflow in LAPACK.
---
> *Proof.* LL^T ≥ 0 for every L. So X = LL^T + (A − LL^T) + c·1 + (X̂ − c·1 − A) + (X − X̂) gives λ_min(X) ≥ c − ‖A − LL^T‖₂ − ‖X̂ − c·1 − A‖₂ − ε. The third matrix is diagonal, its entries are roundings of one subtraction, at most u(max|X̂_ii| + c). An entry of the computed product P̂ is a sum of at most n products, in any order: |P̂ − LL^T| ≤ γ|L||L|^T entry by entry, with 2-norm at most γ‖L‖_F². The subtraction A − P̂ adds at most u|R̂| ≤ u(1+u)(|A| + |P̂|) entry by entry; the part with P̂ is covered by the γ with n+4 in place of n. The computed Frobenius norm has a relative error below n²u < 10^{−8}. The factors 2 and 1.01 cover the products of small terms and the rounding of the bound itself. ∎
>
[... 1304 characters omitted ...]
 1 USER USER  1162 Dec 23 12:57 REVIEW1.md
drwxrwxr-x  2 USER USER  4096 Dec 23 16:32 __pycache__
-rwxrwxr-x  1 USER USER   438 Dec 23 17:10 chain.sh
-rw-rw-r--  1 USER USER  1074 Dec 23 15:20 conv.py
-rw-rw-r--  1 USER USER   728 Dec 23 13:22 count.py
-rw-rw-r--  1 USER USER  2130 Dec 23 12:44 diag.py
drwxrwxr-x  2 USER USER  4096 Dec 23 15:09 done
drwxrwxr-x  3 USER USER  4096 Dec 23 12:32 est
drwxrwxr-x  2 USER USER  4096 Dec 24 02:48 frozen
drwxrwxr-x  6 USER USER  4096 Dec 24 03:16 gpu
-rwxrwxr-x  1 USER USER   329 Dec 23 17:16 inclaim.sh
drwxrwxr-x  2 USER USER  4096 Dec 23 15:09 jobs
-rw-rw-r--  1 USER USER  2251 Dec 23 16:12 kd.py
-rw-rw-r--  1 USER USER  2863 Dec 23 17:07 kd2.py
-rw-rw-r--  1 USER USER 24241 Dec 24 03:01 log.md
drwxrwxr-x  2 USER USER  4096 Dec 24 03:16 logs
drwxrwxr-x 11 USER USER  4096 Dec 24 03:15 mom
-rw-rw-r--  1 USER USER     8 Dec 23 17:15 n4.pid
-rw-rw-r--  1 USER USER 16885 Dec 24 03:20 proof_waves.md
-rw-rw-r--  1 USER USER  2487 Dec 23 16:19 prune.py
drwxrwxr-x  3 USER USER  4096 Dec 24 03:13 review2
drwxrwxr-x  3 USER USER  4096 Dec 24 03:16 review2_proof
drwxrwxr-x  2 USER USER  4096 Dec 23 16:10 review_P
-rw-rw-r--  1 USER USER  7984 Dec 23 13:12 rho.py
__pycache__
dbg.py
ed_common.py
psi.npy
t1_rules_link.py
t2_images.py
t3_bcs.py
t3b_bcs_control.py
t4_lemma1_centred_mu.py
~~~~

### 2026-12-24T08:21:23Z tool call: Bash (Run the frozen checker on one certificate with and without the link shortcut)

~~~~
cd HOME && mkdir -p run && cd run && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR=$PWD/nbcache && (ulimit -v 3000000; timeout 240 nice -n 10 python ../../frozen/check_ceiling2.py --one ../../frozen/cert_S1cw_3o2_4.2426.npz > one.log 2>&1; echo exit $? >> one.log; timeout 300 nice -n 10 python ../../frozen/check_ceiling2.py --one ../../frozen/cert_S1cw_3o2_4.2426.npz --expand > one_expand.log 2>&1; echo exit $? >> one_expand.log); tail -5 one.log one_expand.log
~~~~

### 2026-12-24T08:22:12Z output

~~~~
Exit code 1
error: unexpected argument '-5' found

  tip: to pass '-5' as a value, use '-- -5'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
~~~~

### 2026-12-24T08:22:13Z tool call: Bash (Show the results of the two checker runs)

~~~~
cd HOME && for f in one.log one_expand.log; do echo "== $f"; tail -n 6 $f | cut -c1-600; done
~~~~

### 2026-12-24T08:22:13Z output

~~~~
== one.log
  mu=3/2 block h: 44 types, 6662 + 6478 linked orbits, positive on the 160 x 160 grid, t=13s
  mu=3/2 block s: 27 types, 2489 + 0 linked orbits, positive on the 160 x 160 grid, t=15s
  mu=3/2 block v: 25 types, 2025 + 0 linked orbits, positive on the 160 x 160 grid, t=18s
cert_S1cw_3o2_4.2426.npz: mu=3/2 lambda=4.242600; 0 blocks, 11176 squares, 56 multipliers, 17169 monomials, 980 independent; r_1=-3.012956876 sum|r_m|b_m=6.312e-10; e - lambda F >= -1.11524379 + 2.168815 (n - 7/8)  t=21s
ONE CERTIFICATE: mu 1.5 lambda 4.242600: e - lambda F >= -1.11524379 + 2.168815 (n - 7/8)
exit 2
== one_expand.log
  mu=3/2 block h: 44 types, 6662 + 6478 linked orbits, positive on the 160 x 160 grid, t=13s
  mu=3/2 block s: 27 types, 2489 + 0 linked orbits, positive on the 160 x 160 grid, t=15s
  mu=3/2 block v: 25 types, 2025 + 0 linked orbits, positive on the 160 x 160 grid, t=16s
cert_S1cw_3o2_4.2426.npz: mu=3/2 lambda=4.242600; 0 blocks, 11176 squares, 56 multipliers, 31797 monomials, 980 independent; r_1=-3.012956876 sum|r_m|b_m=6.312e-10; e - lambda F >= -1.11524379 + 2.168815 (n - 7/8)  t=21s
ONE CERTIFICATE: mu 1.5 lambda 4.242600: e - lambda F >= -1.11524379 + 2.168815 (n - 7/8)
exit 2
~~~~

### 2026-12-24T08:23:07Z tool call: Bash (Read the orbital encoding and monomial format of the checker)

~~~~
cd HOME && sed -n 40,60p check_ceiling2.py | cut -c1-400; sed -n 168,200p check_ceiling2.py | cut -c1-400
~~~~

### 2026-12-24T08:23:07Z output

~~~~
def noninteger(x): fail(f'non-integer number {x[:40]} in the file')
G=np.array([(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)],dtype=np.int64)
B1=lambda g: 1 if g<4 else -1                                  # sign of x^2-y^2 under g
def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
# orbital = ((x+16)*32+(y+16))*2+spin ; a monomial is c+_{P[0]}..c+_{P[k-1]} c_{Q[0]}..c_{Q[l-1]}
def orb(s,x,y):
  if not(s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
  return ((x+16)*32+(y+16))*2+s
@nb.njit
def tr(o,G,g):
  s=o&1; y=((o>>1)&31)-16; x=(o>>6)-16; return ((G[g,0]*x+G[g,1]*y+16)*32+(G[g,2]*x+G[g,3]*y+16))*2+s
@nb.njit
def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
  s=1
  for i in range(1,k):
    j=i
    while j>0 and a[j]<a[j-1]: a[j],a[j-1]=a[j-1],a[j]; s=-s; j-=1
  for i in range(1,k):
    if a[i]==a[i-1]: return 0
  return s
@nb.njit
def arr(v):
  if len(v)>8: fail('operator too long')
  return np.array(list(v)+[0]*(8-len(v)),np.int64)
def monomial(m,most):                                         # [[0 creation / 1 annihilation, spin, x, y], ...], creation operators first
  if type(m) is not list or len(m)>most: fail('operator format')
  for o in m:
    if type(o) is not list or len(o)!=4: fail('operator format')
    integer(o[0],0,1,'operator type'); integer(o[1],0,1,'spin'); integer(o[2],-15,15,'coordinate'); integer(o[3],-15,15,'coordinate')
  if [o[0] for o in m]!=sorted(o[0] for o in m): fail('creation operators must come first')
  return [orb(o[1],o[2],o[3]) for o in m if o[0]==0],[orb(o[1],o[2],o[3]) for o in m if o[0]==1]
cc={}
def can(P,Q):
  """canonical representative (key,sign) of c+_P c_Q"""
  a,b=np.array(list(P)+[0],np.int64),np.array(list(Q)+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if not s: return None,0
  k=encode(a,len(P),b,len(Q))
  if k[0]<0: fail('range')
  if k not in cc: cc[k]=canon(k[0],k[1],G)
  x,y,t=cc[k]; return (x,y),s*t
def hterms(sites):
  """hopping bonds (both directions, both spins) that touch the sites"""
  hb=set()
  for x,y in sites:
    for d in((1,0),(-1,0),(0,1),(0,-1)): w=(x+d[0],y+d[1]); hb|={((x,y),w),(w,(x,y))}
  return [(orb(s,*a),orb(s,*b)) for a,b in hb for s in(0,1)]
site=lambda o:((o>>6)-16,((o>>1)&31)-16)
def ssort(v):
  v=list(v); s=1
  for i in range(1,len(v)):
    j=i
    while j>0 and v[j]<v[j-1]: v[j],v[j-1]=v[j-1],v[j]; s=-s; j-=1
  return tuple(v),(0 if any(v[i]==v[i-1] for i in range(1,len(v))) else s)
def pmul(o,A,B,v):
~~~~

### 2026-12-24T08:23:27Z tool call: Bash (Inspect multipliers and block types in one certificate)

~~~~
cd HOME && python - <<'EOF'
import numpy as np, json, collections
z=np.load('../frozen/cert_S1cw_3o2_4.2426.npz')
meta=json.loads(z['meta'].tobytes().decode()); lam=json.loads(z['lam'].tobytes().decode())
print({k:(v if k!='waves' else [ (w['name'],w['centred'],len(w['types'])) for w in v]) for k,v in meta.items()})
print(len(lam)); cnt=collections.Counter((len(m),sum(1 for o in m if o[0]==0)-sum(1 for o in m if o[0]==1)) for m,v in lam); print(cnt)
for m,v in lam[:8]: print(m,v*2.**-meta['bits'])
print(max(abs(v) for m,v in lam)*2.**-meta['bits'])
w=meta['waves'][0]; print(w['types'][:6]); print(w['centre6'][:6])
EOF
~~~~

### 2026-12-24T08:23:28Z output

~~~~
{'U': 8, 'mu': '3/2', 'lam': '4.2426', 'blocks': [], 'table': 22, 'waves': [('h', False, 44), ('s', True, 27), ('v', False, 25)], 'grid': 160, 'range': 7, 'bits': 44}
56
Counter({(4, 2): 24, (4, 0): 16, (4, 4): 11, (2, 2): 4, (6, 2): 1})
[[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0], [1, 1, 0, 1]] 0.08560378472623142
[[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [1, 1, 1, 0]] -0.005781405974232712
[[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [1, 1, 1, 1]] 0.0018168943217347078
[[0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 1], [1, 1, 0, 2]] -0.0006930710234769322
[[0, 0, 0, 0], [0, 1, 0, 2], [1, 0, 0, 1], [1, 1, 0, 1]] -0.002834350531884411
[[0, 0, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0], [1, 0, 1, 1]] -0.002017123435848589
[[0, 0, 0, 0], [0, 1, 0, 1], [1, 1, 0, 0], [1, 0, 1, 1]] -0.0009405312563330881
[[0, 0, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0], [1, 0, 0, 2]] -0.00031180458842072767
0.5558116451125557
[[[1, [[1, 0, 0, 0]]]], [[-1, [[0, 1, -1, 0], [1, 0, 0, 0], [1, 1, 0, 0]]]], [[-1, [[0, 1, 0, -1], [1, 0, 0, 0], [1, 1, 0, 0]]]], [[1, [[0, 0, 0, 0], [1, 0, -1, 0], [1, 0, 0, 0]]], [1, [[0, 1, 0, 0], [1, 1, -1, 0], [1, 0, 0, 0]]]], [[1, [[0, 0, 0, 0], [1, 0, 0, -1], [1, 0, 0, 0]]], [1, [[0, 1, 0, 0], [1, 1, 0, -1], [1, 0, 0, 0]]]], [[-1, [[0, 0, 0, 0], [1, 0, -1, 0], [1, 0, 0, 0]]], [-1, [[0, 1, 0, 0], [1, 0, -1, 0], [1, 1, 0, 0]]]]]
[[0, 0], [-2, 0], [0, -2], [-2, 0], [0, -2], [-2, 0]]
~~~~

### 2026-12-24T08:24:17Z tool call: Bash (Validate my Wick and commutator code against exact states)

~~~~
cd HOME && cat > wick.py <<'EOF'
"""Referee code: expectation values in a d-wave BCS state (Wick's rule with anomalous contractions), and the
expansion of [H,B] for the Hubbard H.  Operators: (dag, s, x, y), s = 0 up, 1 down; a monomial is a tuple, left to right."""
import numpy as np
def bcs_state(tp,mub,d,d2=0.,N=128):
    """ground state of sum xi_k c+c - sum D_k (c_kup c_-kdn + h.c.), xi = -2(cx+cy) - 4 tp cx cy - mub, D = d (cx-cy) + d2 (cos 2kx - cos 2ky)"""
    k=2*np.pi*np.arange(N)/N; kx,ky=np.meshgrid(k,k,indexing='ij')
    xi=-2*(np.cos(kx)+np.cos(ky))-4*tp*np.cos(kx)*np.cos(ky)-mub; D=d*(np.cos(kx)-np.cos(ky))+d2*(np.cos(2*kx)-np.cos(2*ky)); E=np.sqrt(xi**2+D**2)+1e-300
    G=np.fft.ifft2((1-xi/E)/2).real; P=-np.fft.ifft2(D/(2*E)).real          # G(r) = <c+_0 c_r>, P(r) = <c_{0,dn} c_{r,up}>
    return G,P
def contraction(o1,o2,G,P):
    d1,s1,x1,y1=o1; d2,s2,x2,y2=o2; N=G.shape[0]; dx,dy=(x2-x1)%N,(y2-y1)%N
    if d1==1 and d2==0: return G[dx,dy] if s1==s2 else 0.
    if d1==0 and d2==1: return ((dx==0 and dy==0)-G[dx,dy]) if s1==s2 else 0.
    if s1==s2: return 0.
    if d1==0: return P[dx,dy] if s1==1 else -P[dx,dy]            # <c_dn c_up> = P, <c_up c_dn> = -P
    return P[dx,dy] if s1==0 else -P[dx,dy]                      # <c+_up c+_dn> = P, <c+_dn c+_up> = -P
def pf(A):
    n=len(A)
    if n==0: return 1.
    if n==2: return A[0][1]
    if n==4: return A[0][1]*A[2][3]-A[0][2]*A[1][3]+A[0][3]*A[1][2]
    s=0.
    for j in range(1,n):
        if A[0][j]==0.: continue
        idx=[i for i in range(1,n) if i!=j]
        s+=(-1)**(j-1)*A[0][j]*pf([[A[a][b] for b in idx] for a in idx])
    return s
def wick(mon,G,P):
    n=len(mon)
    if n%2: return 0.
    A=[[0.]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): A[i][j]=contraction(mon[i],mon[j],G,P); A[j][i]=-A[i][j]
    return pf(A)
def comm_H(B,U):
    """[H,B] as a list of (coefficient, monomial); H = -sum_<ab>,s (c+_a c_b + c+_b c_a) + U sum n_up n_dn"""
    out=[]
    for j,(dg,s,x,y) in enumerate(B):
        for e in ((1,0),(-1,0),(0,1),(0,-1)):
            # [-c+_a c_b, c+_p] = -delta_bp c+_a ; [-c+_a c_b, c_q] = +delta_aq c_b : the operator moves to a neighbour
            out.append((-1. if dg else 1.,B[:j]+((dg,s,x+e[0],y+e[1]),)+B[j+1:]))
        nbar=((1,1-s,x,y),(0,1-s,x,y))                           # density of the other spin on the same site
        # [n_up n_dn, o] = [n_s,o] n_-s (o of spin up) or n_-s [n_s,o] (spin down); [n_s,c+_s] = c+_s, [n_s,c_s] = -c_s
        rep=((dg,s,x,y),)+nbar if s==0 else nbar+((dg,s,x,y),)
        out.append((U*(1. if dg else -1.),B[:j]+rep+B[j+1:]))
    return out
EOF
cat > t5_wick_validate.py <<'EOF'
"""Validation of wick.py against exact states on the 3x3 torus: (a) Wick's rule in the ground state of the quadratic
Hamiltonian with a d-wave pair field (U = 0); (b) the expansion of [H,B] in a non-Gaussian state (U = 8)."""
import numpy as np, scipy.sparse.linalg as sla
from ed_common import *
import wick
rng=np.random.default_rng(5)
mu,hp=0.4,0.9
K=hamiltonian(0.,mu,hp); w,v=sla.eigsh(K,k=2,which='SA',tol=1e-10); gs=v[:,0]; print('U = 0, pair field: lowest two eigenvalues',w)
k=2*np.pi*np.arange(L)/L; kx,ky=np.meshgrid(k,k,indexing='ij'); xi=-2*(np.cos(kx)+np.cos(ky))-mu; D=hp/np.sqrt(2)*(np.cos(kx)-np.cos(ky)); E=np.sqrt(xi**2+D**2)
print('  sum_k (xi - E) =',(xi-E).sum())
G=np.fft.ifft2((1-xi/E)/2).real; P=-np.fft.ifft2(D/(2*E)).real
mx=0.; nz=0
for _ in range(400):
    n=int(rng.choice([2,4,6])); mon=tuple((int(rng.integers(2)),int(rng.integers(2)),int(rng.integers(L)),int(rng.integers(L))) for _ in range(n))
    edm=tuple((1-dg,x,y,s) for dg,s,x,y in mon)                 # ed_common: (dag, x, y, s) with dag = 1 for creation; wick.py: 0 = creation
    a=float(gs@apply_mon(edm,gs)); b=wick.wick(mon,G,P); mx=max(mx,abs(a-b)); nz+=abs(a)>1e-6
print('  Wick against the exact state: 400 monomials,',nz,'nonzero, largest deviation',mx)
psi=np.load('psi.npy'); H=hamiltonian(8.,0.,0.); mx=0.; sc=0.
for _ in range(40):
    n=int(rng.choice([2,4,6])); B=tuple((int(rng.integers(2)),int(rng.integers(2)),int(rng.integers(L)),int(rng.integers(L))) for _ in range(n))
    ed=lambda m: tuple((1-dg,x,y,s) for dg,s,x,y in m)
    Bp=apply_mon(ed(B),psi); lhs=float(psi@(H@Bp))-float((H@psi)@Bp)
    rhs=sum(c*float(psi@apply_mon(ed(m),psi)) for c,m in wick.comm_H(B,8.)); mx=max(mx,abs(lhs-rhs)); sc=max(sc,abs(lhs))
print('  [H,B] expansion against matrices: largest deviation',mx,'(values up to',sc,')')
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t5_wick_validate.py
~~~~

### 2026-12-24T08:24:52Z output

~~~~
U = 0, pair field: lowest two eigenvalues [-21.17790528 -19.57790528]
  sum_k (xi - E) = -21.177905281132215
  Wick against the exact state: 400 monomials, 113 nonzero, largest deviation 0.4251348850537967
  [H,B] expansion against matrices: largest deviation 0.8301052318261614 (values up to 1.3322676295501878e-15 )
~~~~

### 2026-12-24T08:25:10Z tool call: Bash (Fix my operator-code convention and rerun the validation)

~~~~
cd HOME && python - <<'EOF'
s=open('wick.py').read()
s=s.replace('Operators: (dag, s, x, y), s = 0 up, 1 down; a monomial is a tuple, left to right."""','Operators: (dag, s, x, y), dag = 1 creation, 0 annihilation (the certificate files use the opposite code), s = 0 up, 1 down;\na monomial is a tuple, left to right."""')
open('wick.py','w').write(s)
s=open('t5_wick_validate.py').read()
s=s.replace("edm=tuple((1-dg,x,y,s) for dg,s,x,y in mon)                 # ed_common: (dag, x, y, s) with dag = 1 for creation; wick.py: 0 = creation","edm=tuple((dg,x,y,s) for dg,s,x,y in mon)                   # ed_common: (dag, x, y, s); wick.py: (dag, s, x, y); dag = 1 creation in both")
s=s.replace("ed=lambda m: tuple((1-dg,x,y,s) for dg,s,x,y in m)","ed=lambda m: tuple((dg,x,y,s) for dg,s,x,y in m)")
s=s.replace("Bp=apply_mon(ed(B),psi); lhs=float(psi@(H@Bp))-float((H@psi)@Bp)","Hp=H@psi; lhs=float(Hp@apply_mon(ed(B),psi))-float(psi@apply_mon(ed(B),Hp))       # <H B> - <B H>, H real symmetric")
open('t5_wick_validate.py','w').write(s)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t5_wick_validate.py
~~~~

### 2026-12-24T08:25:44Z output

~~~~
U = 0, pair field: lowest two eigenvalues [-21.17790528 -19.57790528]
  sum_k (xi - E) = -21.177905281132215
  Wick against the exact state: 400 monomials, 113 nonzero, largest deviation 7.16093850883226e-15
  [H,B] expansion against matrices: largest deviation 8.534839501805891e-16 (values up to 0.11741768588979701 )
~~~~

### 2026-12-24T08:26:29Z tool call: Bash (Test production certificates against exact BCS states)

~~~~
cd HOME && cat > t6_bcs_vs_cert.py <<'EOF'
"""Falsification test of the released-format certificates with exact BCS states.
Claim of Section 7 (R, 6.2): for EVERY translation-invariant state with the symmetries of Section 1 (minimiser or not)
   phi(h~ - lam c_0up c_(1,0)dn - HH + mu_c CC) >= c + nu (n - 7/8),   HH = sum_B l_B [H,B], CC = sum_B l_B q_B B,
and for a middle certificate (Section 2)  phi(E_m - HH_m) >= c_m + nu_m (n - 7/8), HH_m its neutral multipliers.
d-wave BCS states of quadratic Hamiltonians have these symmetries; all expectation values follow from Wick's rule.
c, nu: output of the frozen check_ceiling2.py (lines_S1cw.json, exact rationals; one.log for lambda = 4.2426)."""
import numpy as np, json, sys, time, itertools
from fractions import Fraction as Fr
from scipy.optimize import minimize
import wick
U=8.; t0=time.time(); MOM='HOME'
def load(name):
    z=np.load(MOM+name); meta=json.loads(z['meta'].tobytes().decode()); lam=json.loads(z['lam'].tobytes().decode())
    mult=[(tuple((1-o[0],o[1],o[2],o[3]) for o in m),v*2.**-meta['bits']) for m,v in lam]       # file: 0 = creation
    return float(Fr(meta['mu'])),float(Fr(meta['lam'])),mult
def HC(mult):
    """HH and CC as dicts monomial -> coefficient"""
    H={}; C={}
    for B,l in mult:
        q=sum(1 if o[0] else -1 for o in B)
        for c,m in wick.comm_H(B,U): H[m]=H.get(m,0.)+l*c
        if q: C[B]=C.get(B,0.)+l*q
    return H,C
# vectorised Wick: G, P are arrays [state, dx, dy]
def contr(o1,o2,G,P):
    d1,s1,x1,y1=o1; d2,s2,x2,y2=o2; N=G.shape[1]; dx,dy=(x2-x1)%N,(y2-y1)%N
    if d1==1 and d2==0: return G[:,dx,dy] if s1==s2 else None
    if d1==0 and d2==1: return ((dx==0 and dy==0)-G[:,dx,dy]) if s1==s2 else None
    if s1==s2: return None
    if d1==0: return P[:,dx,dy] if s1==1 else -P[:,dx,dy]
    return P[:,dx,dy] if s1==0 else -P[:,dx,dy]
def pfv(A,idx):
    if not idx: return 1.
    i=idx[0]; s=0.
    for n,j in enumerate(idx[1:]):
        a=A[i][j]
        if a is None: continue
        r=pfv(A,[k for k in idx[1:] if k!=j])
        if r is not None and not (np.isscalar(r) and r==0.): s=s+(-1)**n*a*r
    return s
def ev(op,G,P):
    tot=np.zeros(G.shape[0])
    for mon,c in op.items():
        n=len(mon)
        A=[[contr(mon[i],mon[j],G,P) if i<j else None for j in range(n)] for i in range(n)]
        tot+=c*pfv(A,list(range(n)))
    return tot
def states(params,N=96):
    Gs=[];Ps=[]
    for tp,mub,d,d2 in params:
        G,P=wick.bcs_state(tp,mub,d,d2,N); Gs.append(G); Ps.append(P)
    return np.array(Gs),np.array(Ps)
base={((1,0,0,0),(0,0,1,0)):-8.,((1,0,0,0),(1,1,0,0),(0,1,0,0),(0,0,0,0)):U}          # h~ = -8 c+_0up c_(1,0)up + U n_up n_dn
pair={((0,0,0,0),(0,1,1,0)):1.}                                                       # c_0up c_(1,0)dn
dens={((1,0,0,0),(0,0,0,0)):2.}
def make_op(lam,parts):
    op=dict(base); op[next(iter(pair))]=-lam
    for d,w in parts:
        for m,c in d.items(): op[m]=op.get(m,0.)+w*c
    return op
L=json.load(open(MOM+'lines_S1cw.json'))['families'][0]
cases=[]
mus=['1/4','3/4','5/4','7/4','9/4','63/20']; tag=lambda m:m.replace('/','o'); ends={}
for i,m in enumerate(mus):
    mu,lam,mult=load(f'cert_S1cw_{tag(m)}_6.5054.npz'); H,C=HC(mult); ends[m]=(mu,H,C)
    c,nu=(L[i][3][0] if i<5 else L[4][3][2]); cases.append((f'end mu={m} lam=6.5054',make_op(lam,[(H,-1.),(C,mu)]),float(Fr(c)),float(Fr(nu))))
for i,(a,b) in enumerate(zip(mus,mus[1:])):
    mu,lam,mult=load(f'cert_S1cw_{tag(a)}_{tag(b)}_6.5054.npz'); Hm,Cm=HC(mult); assert not Cm
    c,nu=L[i][3][1]; cases.append((f'middle [{a},{b}]',make_op(lam,[(Hm,-1.),(ends[a][1],-.5),(ends[b][1],-.5),(ends[a][2],ends[b][0]/2),(ends[b][2],ends[a][0]/2)]),float(Fr(c)),float(Fr(nu))))
mu,lam,mult=load('cert_S1cw_3o2_4.2426.npz'); H,C=HC(mult); cases.append(('end mu=3/2 lam=4.2426',make_op(lam,[(H,-1.),(C,mu)]),-1.11524379,2.168815))
print('operators built',round(time.time()-t0,1),'s; monomials per case:',[len(c[1]) for c in cases])
par=[(tp,mub,d,d2) for tp in (-0.3,0.,0.25) for mub in np.linspace(-3.5,2.5,9) for d in (-0.6,0.,0.05,0.2,0.6,2.,8.) for d2 in (0.,)]
par+=[(tp,mub,d,d2) for tp in (0.,) for mub in (-1.5,-0.5,0.) for d in (0.3,1.5) for d2 in (-0.5,0.5)]
G,P=states(par); n=ev(dens,G,P); F=ev(pair,G,P); e=ev(base,G,P)
print(len(par),'BCS states; density from',n.min().round(3),'to',n.max().round(3),'; F from',F.min().round(4),'to',F.max().round(4),'; Hartree-Fock energy from',e.min().round(3),'to',e.max().round(3))
worst=[]
for name,op,c,nu in cases:
    slack=ev(op,G,P)-c-nu*(n-7/8); i=int(slack.argmin())
    # local search from the worst state
    def fun(x):
        g,p=states([tuple(x)],64); return float(ev(op,g,p)[0]-c-nu*(ev(dens,g,p)[0]-7/8))
    r=minimize(fun,par[i],method='Nelder-Mead',options=dict(maxfev=60,xatol=1e-3,fatol=1e-5))
    g,p=states([tuple(r.x)]); final=float(ev(op,g,p)[0]-c-nu*(ev(dens,g,p)[0]-7/8))
    worst.append(min(final,slack.min()))
    print(f'{name}: smallest slack on the scan {slack.min():+.5f} at (tp, mu_b, d, d2) = {par[i]}; after local search {final:+.5f} at {np.round(r.x,3)}, n = {float(ev(dens,g,p)[0]):.4f}, F = {float(ev(pair,g,p)[0]):.4f}; violations {int((slack<0).sum())}; t={time.time()-t0:.0f}s',flush=True)
print('smallest slack over all cases (must be >= 0):',min(worst))
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 900 python t6_bcs_vs_cert.py
~~~~

### 2026-12-24T08:27:51Z output

~~~~
operators built 39.9 s; monomials per case: [1003, 1003, 1003, 1003, 1003, 1003, 1003, 1003, 1003, 1003, 1003, 1003]
201 BCS states; density from 0.0 to 1.84 ; F from -0.1302 to 0.194 ; Hartree-Fock energy from -0.824 to 6.211
end mu=1/4 lam=6.5054: smallest slack on the scan +0.74650 at (tp, mu_b, d, d2) = (-0.3, np.float64(-1.25), 0.6, 0.0); after local search +0.72551 at [-0.085 -1.054  0.905  0.002], n = 0.7215, F = 0.1369; violations 0; t=43s
end mu=3/4 lam=6.5054: smallest slack on the scan +0.75140 at (tp, mu_b, d, d2) = (-0.3, np.float64(-1.25), 0.6, 0.0); after local search +0.72243 at [-0.046 -0.947  1.002  0.002], n = 0.7467, F = 0.1409; violations 0; t=47s
end mu=5/4 lam=6.5054: smallest slack on the scan +0.78221 at (tp, mu_b, d, d2) = (0.0, -0.5, 1.5, 0.5); after local search +0.74466 at [ 0.    -0.821  1.06   0.066], n = 0.7628, F = 0.1424; violations 0; t=49s
end mu=7/4 lam=6.5054: smallest slack on the scan +0.80953 at (tp, mu_b, d, d2) = (0.0, np.float64(-0.5), 0.6, 0.0); after local search +0.77207 at [-1.000e-03 -8.300e-01  1.003e+00 -4.000e-03], n = 0.7649, F = 0.1405; violations 0; t=52s
end mu=9/4 lam=6.5054: smallest slack on the scan +0.81669 at (tp, mu_b, d, d2) = (0.0, np.float64(-0.5), 0.6, 0.0); after local search +0.78443 at [-0.001 -0.794  0.991 -0.004], n = 0.7737, F = 0.1406; violations 0; t=55s
end mu=63/20 lam=6.5054: smallest slack on the scan +0.78106 at (tp, mu_b, d, d2) = (0.0, np.float64(-0.5), 0.6, 0.0); after local search +0.74832 at [-0.001 -0.793  0.983 -0.004], n = 0.7735, F = 0.1403; violations 0; t=57s
middle [1/4,3/4]: smallest slack on the scan +0.74719 at (tp, mu_b, d, d2) = (-0.3, np.float64(-1.25), 0.6, 0.0); after local search +0.72165 at [-0.068 -0.996  0.974  0.001], n = 0.7382, F = 0.1400; violations 0; t=59s
middle [3/4,5/4]: smallest slack on the scan +0.76558 at (tp, mu_b, d, d2) = (-0.3, np.float64(-1.25), 0.6, 0.0); after local search +0.73127 at [-0.032 -0.913  1.039  0.002], n = 0.7540, F = 0.1422; violations 0; t=62s
middle [5/4,7/4]: smallest slack on the scan +0.79485 at (tp, mu_b, d, d2) = (0.0, -0.5, 1.5, 0.5); after local search +0.75749 at [ 0.    -0.814  1.028  0.061], n = 0.7631, F = 0.1413; violations 0; t=64s
middle [7/4,9/4]: smallest slack on the scan +0.81200 at (tp, mu_b, d, d2) = (0.0, np.float64(-0.5), 0.6, 0.0); after local search +0.77729 at [-1.000e-03 -8.120e-01  1.003e+00 -4.000e-03], n = 0.7698, F = 0.1408; violations 0; t=66s
middle [9/4,63/20]: smallest slack on the scan +0.79794 at (tp, mu_b, d, d2) = (0.0, np.float64(-0.5), 0.6, 0.0); after local search +0.76456 at [-1.00e-03 -7.89e-01  1.02e+00 -4.00e-03], n = 0.7770, F = 0.1419; violations 0; t=68s
end mu=3/2 lam=4.2426: smallest slack on the scan +0.73755 at (tp, mu_b, d, d2) = (0.25, np.float64(-0.5), 0.6, 0.0); after local search +0.71900 at [-0.025 -0.907  0.676  0.   ], n = 0.7245, F = 0.1228; violations 0; t=72s
smallest slack over all cases (must be >= 0): 0.7190010647375852
~~~~

### 2026-12-24T08:28:14Z tool call: Bash (Run controls with deliberate errors to measure the sensitivity of the BCS test)

~~~~
cd HOME && python - <<'EOF'
s=open('t6_bcs_vs_cert.py').read()
i=s.index("L=json.load(open(MOM+'lines_S1cw.json'))")
lib=s[:i]
ctl=lib+r'''
# ---- controls: the same scan with deliberate errors in the operator; a sensitive test must then show violations
L=json.load(open(MOM+'lines_S1cw.json'))['families'][0]
par=[(tp,mub,d,d2) for tp in (-0.3,0.,0.25) for mub in np.linspace(-3.5,2.5,13) for d in (-2.,-0.6,0.,0.05,0.2,0.6,2.,8.) for d2 in (0.,)]
G,P=states(par); n=ev(dens,G,P)
for m,idx in (('1/4',(0,0)),('5/4',(2,0)),('63/20',(4,2))):
    mu,lam,mult=load(f"cert_S1cw_{m.replace('/','o')}_6.5054.npz"); H,C=HC(mult); c,nu=map(lambda x:float(Fr(x)),L[idx[0]][3][idx[1]])
    eH=ev(H,G,P); eC=ev(C,G,P); eb=ev(base,G,P); F=ev(pair,G,P)
    var={'as in the proof':eb-lam*F-eH+mu*eC,'mu term with the other sign':eb-lam*F-eH-mu*eC,'commutator with the other sign':eb-lam*F+eH-mu*eC,'without the mu term':eb-lam*F-eH,
         'lambda doubled (factor 2 in F)':eb-2*lam*F-eH+mu*eC,'pair term with the other sign (F -> -F)':eb+lam*F-eH+mu*eC}
    print(f'end mu={m}: size of the terms on the scan: max |phi(HH)| {abs(eH).max():.3f}, max |mu phi(CC)| {abs(mu*eC).max():.3f}, max lam |F| {abs(lam*F).max():.3f}')
    for k,v in var.items():
        sl=v-c-nu*(n-7/8); print(f'   {k}: smallest slack {sl.min():+.4f}, violations {int((sl<0).sum())} of {len(par)}')
'''
open('t6b_controls.py','w').write(ctl)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 600 python t6b_controls.py
~~~~

### 2026-12-24T08:30:55Z output

~~~~
end mu=1/4: size of the terms on the scan: max |phi(HH)| 1.039, max |mu phi(CC)| 0.058, max lam |F| 1.262
   as in the proof: smallest slack +0.7563, violations 0 of 312
   mu term with the other sign: smallest slack +0.8273, violations 0 of 312
   commutator with the other sign: smallest slack -0.1820, violations 21 of 312
   without the mu term: smallest slack +0.7918, violations 0 of 312
   lambda doubled (factor 2 in F): smallest slack -0.2829, violations 30 of 312
   pair term with the other sign (F -> -F): smallest slack -0.2749, violations 16 of 312
end mu=5/4: size of the terms on the scan: max |phi(HH)| 1.026, max |mu phi(CC)| 0.169, max lam |F| 1.262
   as in the proof: smallest slack +0.7765, violations 0 of 312
   mu term with the other sign: smallest slack +0.8619, violations 0 of 312
   commutator with the other sign: smallest slack -0.0177, violations 2 of 312
   without the mu term: smallest slack +0.8258, violations 0 of 312
   lambda doubled (factor 2 in F): smallest slack -0.2829, violations 30 of 312
   pair term with the other sign (F -> -F): smallest slack +0.0285, violations 0 of 312
end mu=63/20: size of the terms on the scan: max |phi(HH)| 0.556, max |mu phi(CC)| 0.424, max lam |F| 1.262
   as in the proof: smallest slack +0.7811, violations 0 of 312
   mu term with the other sign: smallest slack +0.2936, violations 0 of 312
   commutator with the other sign: smallest slack -0.1074, violations 8 of 312
   without the mu term: smallest slack +0.5467, violations 0 of 312
   lambda doubled (factor 2 in F): smallest slack -0.2801, violations 30 of 312
   pair term with the other sign (F -> -F): smallest slack +0.0450, violations 0 of 312
~~~~

### 2026-12-24T08:31:21Z tool call: Bash (Evaluate the final averaging step with old and new energy bounds from saved lines)

~~~~
cd HOME && export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR=$PWD/nbcache && cp ../../mom/inputs_S1cw3.json in3.json && cp ../../mom/inputs_S1cw.json in1.json && for f in in1 in3; do echo "== $f"; timeout 200 python ../../frozen/check_ceiling2.py $f.json --lines ../../mom/lines_S1cw.json 2>&1 | tail -n 9 | cut -c1-300; done
~~~~

### 2026-12-24T08:32:11Z output

~~~~
== in1
window of chemical potentials [0.3029,2.9782]
mu in [0.3029,0.7500]: 1 families; A <= 0.25672 if all components have density 7/8, A <= 0.50649 in general
mu in [0.7500,1.2500]: 1 families; A <= 0.26505 if all components have density 7/8, A <= 0.50371 in general
mu in [1.2500,1.7500]: 1 families; A <= 0.26646 if all components have density 7/8, A <= 0.45691 in general
mu in [1.7500,2.2500]: 1 families; A <= 0.26528 if all components have density 7/8, A <= 0.38433 in general
mu in [2.2500,2.9782]: 1 families; A <= 0.23642 if all components have density 7/8, A <= 0.34422 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote ../../mom/lines_S1cw.json (--save), these energies give A <= 0.50649
== in3
window of chemical potentials [0.3228,2.9186]
mu in [0.3228,0.7500]: 1 families; A <= 0.22382 if all components have density 7/8, A <= 0.46275 in general
mu in [0.7500,1.2500]: 1 families; A <= 0.25547 if all components have density 7/8, A <= 0.46439 in general
mu in [1.2500,1.7500]: 1 families; A <= 0.25688 if all components have density 7/8, A <= 0.44585 in general
mu in [1.7500,2.2500]: 1 families; A <= 0.25570 if all components have density 7/8, A <= 0.37406 in general
mu in [2.2500,2.9186]: 1 families; A <= 0.23640 if all components have density 7/8, A <= 0.33647 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote ../../mom/lines_S1cw.json (--save), these energies give A <= 0.4644
~~~~

### 2026-12-24T08:34:32Z tool call: Bash (Check the operator identity of a production certificate in exact BCS states)

~~~~
cd HOME && python - <<'EOF'
s=open('t6_bcs_vs_cert.py').read()
i=s.index("L=json.load(open(MOM+'lines_S1cw.json'))")
lib=s[:i]
new=lib+r'''
# ---- operator identity of a released-format certificate, evaluated in exact BCS states without any of the checker's code:
#   phi(E) - [r_1 + nu n]  must equal  phi(S_tot) = sum_blocks [16 sum V phi(O_a^+ T_r O_b) + unit + 2 sum_a linear_a phi(O_a)]  up to sum |r_M| b_M (6e-10),
# where the linked entries are left out (their expectation cancels by Lemma L).  r_1, nu: printed by the frozen checker (run/one.log).
name='cert_S1cw_3o2_4.2426.npz'; r1=-3.012956876; nu=2.168815; resid=6.312e-10
z=np.load(MOM+name); meta=json.loads(z['meta'].tobytes().decode()); bits=meta['bits']; mu,lam,mult=load(name); H,C=HC(mult); opE=make_op(lam,[(H,-1.),(C,mu)])
conv=lambda m: tuple((1-o[0],o[1],o[2],o[3]) for o in m)
adjm=lambda m: tuple((1-d,s,x,y) for d,s,x,y in reversed(m))
shift=lambda m,r: tuple((d,s,x+r[0],y+r[1]) for d,s,x,y in m)
par=[(0.,-0.8,1.0,0.),(0.,-0.8,-1.0,0.),(-0.2,-1.5,0.3,0.1),(0.1,0.3,0.05,0.),(0.,-2.5,4.0,0.),(0.2,1.0,0.6,-0.3),(0.,-0.5,0.,0.),(-0.3,-1.2,2.0,0.5)]
G,P=states(par,64); n=ev(dens,G,P); lhs=ev(opE,G,P)-r1-nu*n
tot=np.zeros(len(par)); npf=0
for q,B in enumerate(meta['waves']):
    T=[[(c,conv(m)) for c,m in p] for p in B['types']]; E=z[f'E{q}']; V=z[f'V{q}']; sb=np.zeros(len(par)); op={}
    for (a,b,x,y),v in zip(E.tolist(),V.tolist()):
        for ca,ma in T[a]:
            for cb,mb in T[b]:
                m=adjm(ma)+shift(mb,(x,y)); op[m]=op.get(m,0.)+16*v*2.**-bits*ca*cb
    npf+=len(op); sb+=ev(op,G,P)
    if B['centred']:
        sb+=B['unit']*2.**-bits
        lin={}
        for p,l in zip(T,B['linear']):
            for c,m in p: lin[m]=lin.get(m,0.)+2*l*2.**-bits*c
        sb+=ev(lin,G,P)
    print(f"block {B['name']}: {len(V)} listed entries ({len(z[f'TV{q}'])} linked ones left out), phi(S + centred terms) in the {len(par)} states:",np.round(sb,6),f't={time.time()-t0:.0f}s',flush=True)
    tot+=sb
print('phi(E) - r_1 - nu n :',np.round(lhs,9))
print('phi(S_tot) directly :',np.round(tot,9))
print('difference          :',lhs-tot,' (allowed: the residual',resid,'plus the 9 printed digits of r_1 and 6 of nu)')
print('F of the states     :',np.round(ev(pair,G,P),4),' densities',np.round(n,3))
'''
open('t7_identity_bcs.py','w').write(new)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 900 python t7_identity_bcs.py
~~~~

### 2026-12-24T08:34:48Z output

~~~~
block h: 6662 listed entries (6458 linked ones left out), phi(S + centred terms) in the 8 states: [0.638215 1.437571 0.846104 1.008332 1.010576 1.528039 0.894657 0.770238] t=14s
block s: 2489 listed entries (0 linked ones left out), phi(S + centred terms) in the 8 states: [0.099671 0.11293  0.041787 0.203489 0.065186 0.395022 0.099151 0.097024] t=15s
block v: 2025 listed entries (0 linked ones left out), phi(S + centred terms) in the 8 states: [0.00033  0.000341 0.000334 0.000324 0.00034  0.000338 0.000326 0.000333] t=15s
phi(E) - r_1 - nu n : [0.73789595 1.55050983 0.88880859 1.21082137 1.07658731 1.92111229
 0.99379809 0.86742228]
phi(S_tot) directly : [0.73821654 1.55084188 0.88822464 1.21214495 1.07610187 1.92339909
 0.99413354 0.86759505]
difference          : [-0.00032059 -0.00033205  0.00058395 -0.00132358  0.00048544 -0.0022868
 -0.00033545 -0.00017277]  (allowed: the residual 6.312e-10 plus the 9 printed digits of r_1 and 6 of nu)
F of the states     : [ 0.1408 -0.1408  0.0862  0.0417  0.1706  0.1251  0.      0.1643]  densities [0.772 0.772 0.541 1.026 0.567 1.272 0.774 0.734]
~~~~

### 2026-12-24T08:34:59Z tool call: Bash (Compare the frozen and working certificate files)

~~~~
cd HOME && ls -la frozen/*.npz mom/cert_S1cw_3o2_4.2426.npz && cmp frozen/cert_S1cw_3o2_4.2426.npz mom/cert_S1cw_3o2_4.2426.npz; python - <<'EOF'
import numpy as np, json
for d in ('frozen','mom'):
    z=np.load(f'HOME'); print(d,[ (k,z[k].shape) for k in z.files if k[0] in 'VT'])
EOF
~~~~

### 2026-12-24T08:35:01Z output

~~~~
-rw-rw-r-- 1 USER USER  41493 Dec 23 23:52 frozen/cert_S1cw_3o2_0.npz
-rw-rw-r-- 1 USER USER 132668 Dec 23 23:52 frozen/cert_S1cw_3o2_4.2426.npz
-rw-rw-r-- 1 USER USER 528844 Dec 24 00:10 frozen/cert_S1fw_3o2_4.2426.npz
-rw-rw-r-- 1 USER USER 132707 Dec 24 03:15 mom/cert_S1cw_3o2_4.2426.npz
frozen/cert_S1cw_3o2_4.2426.npz mom/cert_S1cw_3o2_4.2426.npz differ: byte 15, line 1
frozen [('V0', (6662,)), ('TE0', (6478, 4)), ('TV0', (6478,)), ('V1', (2489,)), ('TE1', (0, 4)), ('TV1', (0,)), ('V2', (2025,)), ('TE2', (0, 4)), ('TV2', (0,))]
mom [('V0', (6662,)), ('TE0', (6458, 4)), ('TV0', (6458,)), ('V1', (2489,)), ('TE1', (0, 4)), ('TV1', (0,)), ('V2', (2025,)), ('TE2', (0, 4)), ('TV2', (0,))]
~~~~

### 2026-12-24T08:35:09Z tool call: Bash (Rerun the identity check on the frozen certificate file)

~~~~
cd HOME && ls -la --time-style=+%d-%H:%M cert_S1cw_*6.5054.npz lines_S1cw.json | awk '{print $6, $7}'; cd ../review2_proof && sed -i "s|name='cert_S1cw_3o2_4.2426.npz'; r1=-3.012956876; nu=2.168815; resid=6.312e-10|MOM='HOME'; name='cert_S1cw_3o2_4.2426.npz'; r1=-3.012956876; nu=2.168815; resid=6.312e-10       # the frozen file, the one the checker was run on|" t7_identity_bcs.py && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 900 python t7_identity_bcs.py
~~~~

### 2026-12-24T08:35:11Z output

~~~~
24-00:26 cert_S1cw_1o4_3o4_6.5054.npz
24-00:15 cert_S1cw_1o4_6.5054.npz
24-00:30 cert_S1cw_3o4_5o4_6.5054.npz
24-00:20 cert_S1cw_3o4_6.5054.npz
24-00:19 cert_S1cw_5o4_6.5054.npz
24-00:29 cert_S1cw_5o4_7o4_6.5054.npz
24-00:27 cert_S1cw_63o20_6.5054.npz
24-00:23 cert_S1cw_7o4_6.5054.npz
24-00:33 cert_S1cw_7o4_9o4_6.5054.npz
24-00:22 cert_S1cw_9o4_6.5054.npz
24-00:33 cert_S1cw_9o4_63o20_6.5054.npz
24-00:35 lines_S1cw.json
block h: 6662 listed entries (6478 linked ones left out), phi(S + centred terms) in the 8 states: [0.632371 1.438644 0.840707 1.004111 1.004073 1.522613 0.891783 0.763821] t=1s
block s: 2489 listed entries (0 linked ones left out), phi(S + centred terms) in the 8 states: [0.101164 0.115737 0.04372  0.205165 0.06683  0.397344 0.10106  0.098422] t=1s
block v: 2025 listed entries (0 linked ones left out), phi(S + centred terms) in the 8 states: [0.00037  0.000389 0.000374 0.000359 0.000381 0.00038  0.000362 0.000373] t=1s
phi(E) - r_1 - nu n : [0.73390509 1.55476956 0.88480177 1.20963512 1.07128424 1.92033763
 0.99320546 0.86261558]
phi(S_tot) directly : [0.73390512 1.55476959 0.88480179 1.20963516 1.07128426 1.92033768
 0.99320549 0.86261561]
difference          : [-2.97090004e-08 -2.97093024e-08 -2.08528734e-08 -3.94659501e-08
 -2.18481440e-08 -4.89059608e-08 -2.97987095e-08 -2.82742708e-08]  (allowed: the residual 6.312e-10 plus the 9 printed digits of r_1 and 6 of nu)
F of the states     : [ 0.1408 -0.1408  0.0862  0.0417  0.1706  0.1251  0.      0.1643]  densities [0.772 0.772 0.541 1.026 0.567 1.272 0.774 0.734]
~~~~

### 2026-12-24T08:35:29Z tool call: Bash (Scan block positivity of the production certificate over BCS states)

~~~~
cd HOME && cat >> t7_identity_bcs.py <<'EOF'
# ---- positivity of every block on a scan of BCS states (N = 96 momentum grid), smallest values
par=[(tp,mub,d,d2) for tp in (-0.3,0.,0.25) for mub in np.linspace(-4.5,4.5,19) for d in (-2.,-0.3,0.,0.02,0.1,0.3,1.,3.,10.) for d2 in (0.,0.4)]
G,P=states(par,96); n=ev(dens,G,P)
for q,B in enumerate(meta['waves']):
    T=[[(c,conv(m)) for c,m in p] for p in B['types']]; E=z[f'E{q}']; V=z[f'V{q}']; op={}
    for (a,b,x,y),v in zip(E.tolist(),V.tolist()):
        for ca,ma in T[a]:
            for cb,mb in T[b]:
                m=adjm(ma)+shift(mb,(x,y)); op[m]=op.get(m,0.)+16*v*2.**-bits*ca*cb
    sb=ev(op,G,P)
    if B['centred']:
        lin={}
        for p,l in zip(T,B['linear']):
            for c,m in p: lin[m]=lin.get(m,0.)+2*l*2.**-bits*c
        sb=sb+B['unit']*2.**-bits+ev(lin,G,P)
    i=int(sb.argmin()); print(f"block {B['name']}: smallest phi over {len(par)} BCS states {sb.min():+.3e} at (tp, mu_b, d, d2) = {par[i]} (n = {n[i]:.3f}); negative values: {int((sb<0).sum())}; t={time.time()-t0:.0f}s",flush=True)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 900 python t7_identity_bcs.py | tail -n 4
~~~~

### 2026-12-24T08:36:00Z output

~~~~
F of the states     : [ 0.1408 -0.1408  0.0862  0.0417  0.1706  0.1251  0.      0.1643]  densities [0.772 0.772 0.541 1.026 0.567 1.272 0.774 0.734]
block h: smallest phi over 1026 BCS states +6.323e-01 at (tp, mu_b, d, d2) = (0.25, np.float64(-0.5), 1.0, 0.0) (n = 0.773); negative values: 0; t=22s
block s: smallest phi over 1026 BCS states +2.220e-02 at (tp, mu_b, d, d2) = (0.25, np.float64(-3.5), 1.0, 0.0) (n = 0.218); negative values: 0; t=23s
block v: smallest phi over 1026 BCS states +3.584e-04 at (tp, mu_b, d, d2) = (0.25, np.float64(0.5), 0.02, 0.0) (n = 0.971); negative values: 0; t=23s
~~~~

### 2026-12-24T08:36:43Z tool call: Bash (Point the tests at the frozen file and prepare a rerun script with logs)

~~~~
cd HOME && rm -f dbg.py && python - <<'EOF'
for f in ('t6_bcs_vs_cert.py','t6b_controls.py','t7_identity_bcs.py'):
    s=open(f).read()
    s=s.replace("def load(name):\n    z=np.load(MOM+name)","def load(name,folder=None):\n    z=np.load((folder or MOM)+name)")
    s=s.replace("mu,lam,mult=load('cert_S1cw_3o2_4.2426.npz'); H,C=HC(mult); cases.append(","mu,lam,mult=load('cert_S1cw_3o2_4.2426.npz','HOME'); H,C=HC(mult); cases.append(")
    open(f,'w').write(s)
EOF
grep -n "frozen" t6_bcs_vs_cert.py t7_identity_bcs.py | cut -c1-200; mkdir -p logs; cat > runall.sh <<'EOF'
#!/bin/bash
# reruns all referee tests, one thread; outputs in logs/
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; PY=python
$PY t1_rules_link.py > logs/t1.log 2>&1
$PY t2_images.py > logs/t2.log 2>&1
$PY t3_bcs.py > logs/t3.log 2>&1
$PY t3b_bcs_control.py > logs/t3b.log 2>&1
ED_L=2 $PY t4_lemma1_centred_mu.py mu > logs/t4_mu.log 2>&1
$PY t4_lemma1_centred_mu.py > logs/t4.log 2>&1
$PY t5_wick_validate.py > logs/t5.log 2>&1
$PY t6_bcs_vs_cert.py > logs/t6.log 2>&1
$PY t6b_controls.py > logs/t6b.log 2>&1
$PY t7_identity_bcs.py > logs/t7.log 2>&1
echo done > logs/DONE
EOF
chmod +x runall.sh; echo ready
~~~~

### 2026-12-24T08:36:43Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-24T08:36:43Z message from the lead agent

~~~~
One change while you read proof_waves.md: Lemma P in Section 9 (positive definiteness from a floating-point Cholesky factor) has a new version in the working copy, and the program now bounds the residual X - c - L L^T itself instead of assuming a textbook Cholesky in the library. The frozen program is H3/frozen/v2/check_ceiling2.py (NOTE.md beside it says what changed; all existing certificates give the same constants). Please review the new Lemma P against that program, also the rounding of the residual computation itself, and ignore the old wording. Everything else that you have checked stays valid.
~~~~

### 2026-12-24T08:36:54Z tool call: Bash (Patch tests to the frozen file, prepare rerun script, list the v2 frozen folder)

~~~~
cd HOME && rm -f dbg.py && python - <<'EOF'
for f in ('t6_bcs_vs_cert.py','t6b_controls.py','t7_identity_bcs.py'):
    s=open(f).read()
    s=s.replace("def load(name):\n    z=np.load(MOM+name)","def load(name,folder=None):\n    z=np.load((folder or MOM)+name)")
    s=s.replace("mu,lam,mult=load('cert_S1cw_3o2_4.2426.npz'); H,C=HC(mult); cases.append(","mu,lam,mult=load('cert_S1cw_3o2_4.2426.npz','HOME'); H,C=HC(mult); cases.append(")
    open(f,'w').write(s)
EOF
grep -c "frozen" t6_bcs_vs_cert.py t7_identity_bcs.py; mkdir -p logs; cat > runall.sh <<'EOF'
#!/bin/bash
# reruns all referee tests, one thread; outputs in logs/
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; PY=python
$PY t1_rules_link.py > logs/t1.log 2>&1
$PY t2_images.py > logs/t2.log 2>&1
$PY t3_bcs.py > logs/t3.log 2>&1
$PY t3b_bcs_control.py > logs/t3b.log 2>&1
ED_L=2 $PY t4_lemma1_centred_mu.py mu > logs/t4_mu.log 2>&1
$PY t4_lemma1_centred_mu.py > logs/t4.log 2>&1
$PY t5_wick_validate.py > logs/t5.log 2>&1
$PY t6_bcs_vs_cert.py > logs/t6.log 2>&1
$PY t6b_controls.py > logs/t6b.log 2>&1
$PY t7_identity_bcs.py > logs/t7.log 2>&1
echo done > logs/DONE
EOF
chmod +x runall.sh; ls HOME HOME 2>/dev/null; cat HOME 2>/dev/null
~~~~

### 2026-12-24T08:36:54Z output

~~~~
t6_bcs_vs_cert.py:2
t7_identity_bcs.py:3
HOME
NOTE.md
cert_S1cw_3o2_0.npz
cert_S1cw_3o2_4.2426.npz
cert_S1fw_3o2_4.2426.npz
check_ceiling2.py
gk2.cpp
inputs_S1cw.json
proof_waves.md
test_waves.py
v2

HOME
NOTE.md
check_ceiling2.py
gk2.cpp
test_waves.py
Corrected checker after the review in review2/.
Changes against frozen/check_ceiling2.py:
1. All text taken from files is cleaned before it is printed; block names only [A-Za-z0-9_], 1 to 20 characters.
2. posdef: the residual X - c - L L^T is bounded in the program; nothing is assumed about the library Cholesky (Lemma P in the working copy of proof_waves.md, Section 9).
3. Header, usage and section numbers.
Rerun: logs/recheck.log, logs/test_waves2.log. All constants and lines of the earlier certificates are identical.
~~~~

### 2026-12-24T08:36:57Z tool call: Bash (Start the test reruns in the background; read new Lemma P and the program diff)

~~~~
cd HOME && (nohup review2_proof/runall.sh > /dev/null 2>&1 &) ; sed -n 135,150p proof_waves.md; echo ----; diff frozen/check_ceiling2.py frozen/v2/check_ceiling2.py | cut -c1-900
~~~~

### 2026-12-24T08:36:57Z output

~~~~
## 9. What the program does in floating point

The operator identity, the window (integers), F, Y and the last step use integers and rational numbers. Only the positivity of X(k) and of G is tested in floating point:

**Lemma P.** Let X̂ be the computed matrix (real symmetric, n×n, n ≤ 4000; for complex X(k) the real form (Re, −Im; Im, Re) with n = 2N), ‖X̂ − X‖₂ ≤ ε, u = 2^{−53}, γ = (n+4)u/(1−(n+4)u), c > 0. Let A be the computed X̂ − c·1, L any real lower triangular matrix (all numbers finite) and R̂ the computed A − LL^T. Then

 λ_min(X) ≥ c − (1+10^{−8})‖R̂‖_F − 1.01[γ‖L‖_F² + 2u(‖A‖_F + max|X̂_ii| + c)] − ε.

*Proof.* LL^T ≥ 0 for every L. So X = LL^T + (A − LL^T) + c·1 + (X̂ − c·1 − A) + (X − X̂) gives λ_min(X) ≥ c − ‖A − LL^T‖₂ − ‖X̂ − c·1 − A‖₂ − ε. The third matrix is diagonal, its entries are roundings of one subtraction, at most u(max|X̂_ii| + c). An entry of the computed product P̂ is a sum of at most n products, in any order: |P̂ − LL^T| ≤ γ|L||L|^T entry by entry, with 2-norm at most γ‖L‖_F². The subtraction A − P̂ adds at most u|R̂| ≤ u(1+u)(|A| + |P̂|) entry by entry; the part with P̂ is covered by the γ with n+4 in place of n. The computed Frobenius norm has a relative error below n²u < 10^{−8}. The factors 2 and 1.01 cover the products of small terms and the rounding of the bound itself. ∎

The program takes L from the library routine for the Cholesky factorisation of A with c = 2(1.01γ/(1−γ)·Σ|X̂_ii| + ε), forms R̂ itself, and accepts if the right-hand side exceeds 10^{−3}c. So nothing is assumed about the routine: a wrong L gives a large residual and the certificate is rejected. The products LL^T are formed by a matrix product that computes every entry as a sum of n products (no fast multiplication).

*ε.* An entry of X̂ is a sum of T products (Y/F)·cos. Y is an exact integer, converted with one rounding; F is an exact integer with one rounding; the quotient has one more; the table of cosines has an absolute error of at most u. So an entry is wrong by at most (T+5)uΣ_r|Y/F|, one more u for the symmetrisation, and the 2-norm of the error of the real form is at most its largest row sum, at most 2(T+6)u·max_aΣ_bΣ_r|Y_ab(r)/F_ab(r)|. The program uses 2.02(T+8)u. The result assumes IEEE arithmetic without overflow; an underflow changes an entry by less than 10^{−300}, which the factor 1.01 covers.
----
2,4c2,4
< """Exact check of a ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model
< H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.
< usage: check_ceiling.py inputs.json [--save lines.json]
---
> """Check of a ceiling on uniform d-wave pai
[... 6877 characters omitted ...]
tipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
---
>   print(f'{clean(os.path.basename(name))}: {where} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
562c584
<   if not(len(arg)==1 or len(arg)==3 and arg[1] in('--save','--lines')): fail('usage: check_ceiling.py inputs.json [--save lines.json | --lines lines.json]')
---
>   if not(len(arg)==1 or len(arg)==3 and arg[1] in('--save','--lines')): fail('usage: check_ceiling2.py inputs.json [--save lines.json | --lines lines.json] [--expand]  or  check_ceiling2.py --one certificate.npz [--expand]')
570c592
<     A=upward(ceiling(fams,eup,elo,U)); print(f'VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote {arg[2]} (--save), these energies give A <= {float(A)}'); sys.exit(2)
---
>     A=upward(ceiling(fams,eup,elo,U)); print(f'VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote {clean(arg[2])} (--save), these energies give A <= {float(A)}'); sys.exit(2)
~~~~

### 2026-12-24T08:37:04Z tool call: Bash (Read the new positivity routine and its call sites in the v2 checker)

~~~~
cd HOME && sed -n 274,285p check_ceiling2.py | cut -c1-700; grep -n "posdef(" check_ceiling2.py | cut -c1-330; grep -n "^import\|^from\|threadpool\|OMP\|matmul\|einsum\|np.dot\|@" check_ceiling2.py | grep -v "nb.njit" | cut -c1-200 | head -30; ls -la ../../logs/recheck.log ../../logs/test_waves2.log 2>/dev/null; tail -n 5 ../../logs/recheck.log 2>/dev/null | cut -c1-300
~~~~

### 2026-12-24T08:37:05Z output

~~~~
def posdef(H,err,what):
  """H: stack of real symmetric matrices, err: bound of the 2-norm of the deviation from the exact ones.  Proof that the exact ones are positive (Section 9):
  for ANY triangular L, X >= c - |H - c - L L^T| - rounding - err.  L comes from the library, the residual is formed here and its rounding is bounded"""
  n=H.shape[1]; u=2.**-53; g=(n+4)*u/(1-(n+4)*u); d=np.einsum('kii->ki',H); t=abs(d).sum(1); c=2*(g/(1-g)*t*1.01+err)+1e-300
  if not np.isfinite(H).all() or not np.isfinite(c).all() or n>4000: fail(f'overflow: {what}')
  A=H-c[:,None,None]*np.eye(n)
  try: L=np.tril(np.linalg.cholesky(A))
  except np.linalg.LinAlgError: fail(f'not positive: {what}')
  R=A-np.matmul(L,L.transpose(0,2,1)); res=np.sqrt((R*R).sum((1,2)))*(1+1e-8); rnd=1.01*(g*(L*L).sum((1,2))+2*u*(np.sqrt((A*A).sum((1,2)))+abs(d).max(1)+c)); low=(c-res-rnd-err)/c
  if not np.isfinite(low).all() or not (low>1e-3).all(): fail(f'not positive: {what}')
def waves(z,meta,tab,cnt,sab,put,flat,where):
  """adds - S for all blocks of plane waves; checks their positivity"""
274:def posdef(H,err,what):
375:      ph=(np.array(W0[c:c+chunk])@rs.T)%M; Re=(T@cosi[ph].T).T.reshape(-1,N,N); Im=-(T@sine[ph].T).T.reshape(-1,N,N); H=np.block([[Re,-Im],[Im,Re]]); H=(H+H.transpose(0,2,1))/2; posdef(H,np.full(len(H),err),f"block {B['name']}, grid points from {W0[c]}")
380:      posdef(Gm[None],np.array([abs(Gm).sum(1).max()*4*u]),'neutral block'); put([],[],-F(un,1<<bits))
44:import sys,os,re,json,time,math,numpy as np,numba as nb,mpmath
45:from fractions import Fraction as F
61:def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
277:  n=H.shape[1]; u=2.**-53; g=(n+4)*u/(1-(n+4)*u); d=np.einsum('kii->ki',H); t=abs(d).sum(1); c=2*(g/(1-g)*t*1.01+err)+1e-300
282:  R=A-np.matmul(L,L.transpose(0,2,1)); res=np.sqrt((R*R).sum((1,2)))*(1+1e-8); rnd=1.01*(g*(L*L).sum((1,2))+2*u*(np.sqrt((A*A).sum((1,2)))+abs(d).max(1)+c)); low=(c-res-rnd-err)/c
375:      ph=(np.array(W0[c:c+chunk])@rs.T)%M; Re=(T@cosi[ph].T).T.reshape(-1,N,N); Im=-(T@sine[ph].T).T.reshape(-1,N,N); H=np.block([[Re,-Im],[Im,Re]]); H=(H+H.transpose(0,2,1))/2; posdef(H,np.full(l
449:    R=R.astype(np.int64); R1=R>>15; R0=R-(R1<<15); f=lambda A,B:(A.astype(float).T@B.astype(float))     # |R1|<=2^16, 0<=R0<2^15, at most 2^16 rows: all sums at most 2^48, exact
-rw-rw-r-- 1 USER USER 9416 Dec 24 03:36 ../../logs/recheck.log
-rw-rw-r-- 1 USER USER 7178 Dec 24 03:36 ../../logs/test_waves2.log
  mu=3/2 block s: 27 types, 2489 + 0 linked orbits, positive on the 160 x 160 grid, t=5s
  mu=3/2 block v: 25 types, 2025 + 0 linked orbits, positive on the 160 x 160 grid, t=5s
cert_S1cw_3o2_4.2426.npz: mu=3/2 lambda=4.242600; 0 blocks, 11176 squares, 56 multipliers, 31797 monomials, 980 independent; r_1=-3.012956876 sum|r_m|b_m=6.312e-10; e - lambda F >= -1.11524379 + 2.168815 (n - 7/8)  t=7s
ONE CERTIFICATE: mu 1.5 lambda 4.242600: e - lambda F >= -1.11524379 + 2.168815 (n - 7/8)
exit 2
~~~~

### 2026-12-24T08:39:36Z tool call: Bash (Test the new Lemma P residual bound and acceptance rule in exact arithmetic)

~~~~
cd HOME && cat > t8_lemmaP.py <<'EOF'
"""Test of the new Lemma P (Section 9, working copy) against posdef of frozen/v2/check_ceiling2.py.
(a) rounding of the residual: for random and for hostile L, the exact Frobenius norm of A - L L^T (rational arithmetic) must be below
    (1+1e-8) res + 1.01 (g sum L^2 + 2u |A|_F), with res, sums computed exactly as in the program (np.matmul on a stack).
(b) the conclusion: whenever the program's test passes (low > 1e-3) with err = 0, the matrix H must be positive definite (exact LDL^T in rationals).
    Matrices: exactly singular or slightly indefinite integer matrices (must be rejected for every L), and near the limit of acceptance."""
import numpy as np, time
from fractions import Fraction as Fr
rng=np.random.default_rng(1); u=2.**-53; t0=time.time()
def program(H,err,L=None):
    """copy of posdef (v2) for one stack; returns (low, c, res, rnd, A, L) or None if the library refuses"""
    n=H.shape[1]; g=(n+4)*u/(1-(n+4)*u); d=np.einsum('kii->ki',H); t=abs(d).sum(1); c=2*(g/(1-g)*t*1.01+err)+1e-300
    A=H-c[:,None,None]*np.eye(n)
    if L is None:
        try: L=np.tril(np.linalg.cholesky(A))
        except np.linalg.LinAlgError: return None
    R=A-np.matmul(L,L.transpose(0,2,1)); res=np.sqrt((R*R).sum((1,2)))*(1+1e-8); rnd=1.01*(g*(L*L).sum((1,2))+2*u*(np.sqrt((A*A).sum((1,2)))+abs(d).max(1)+c)); low=(c-res-rnd-err)/c
    return low,c,res,rnd,A,L,g
fr=lambda M:[[Fr(float(x)) for x in row] for row in M]
def exact_resF2(A,L):
    n=len(A); a=fr(A); l=fr(L); s=Fr(0)
    for i in range(n):
        for j in range(n):
            s+=(a[i][j]-sum(l[i][k]*l[j][k] for k in range(n)))**2
    return s
def exact_posdef(M):
    """exact LDL^T of a rational symmetric matrix: True iff positive definite"""
    n=len(M); a=[row[:] for row in M]
    for k in range(n):
        if a[k][k]<=0: return False
        for i in range(k+1,n):
            f=a[i][k]/a[k][k]
            for j in range(k+1,n): a[i][j]-=f*a[k][j]
    return True
# ---- (a)
worst=0.; cnt=0
for trial in range(240):
    n=int(rng.choice([3,8,20,40])); kind=trial%4
    B=rng.normal(size=(n,n))*10.**rng.uniform(-3,3,size=(n,1)) if kind!=1 else rng.normal(size=(n,n))
    H=(B@B.T)[None]; H=(H+H.transpose(0,2,1))/2
    out=program(H,np.zeros(1))
    if out is None: continue
    low,c,res,rnd,A,L,g=out
    if kind==2: L=L*(1+1e-9*rng.normal(size=L.shape))                    # a wrong factor
    if kind==3: L=L+np.triu(rng.normal(size=L.shape),1)*1e-3*abs(L).max()  # not triangular, large error
    low,c,res,rnd,A,L,g=program(H,np.zeros(1),L)
    exact=exact_resF2(A[0],L[0]); bound=Fr(float(res[0]))+Fr(1.01)*(Fr(g)*Fr(float((L*L).sum()))+2*Fr(u)*Fr(float(np.sqrt((A*A).sum()))))
    ratio=float(exact)**.5/float(bound); worst=max(worst,ratio); cnt+=1
    assert exact<=bound*bound,(trial,ratio)
print(f'(a) {cnt} cases: exact |A - L L^T|_F / (bound of the lemma) at most {worst:.6f} (must be <= 1); t={time.time()-t0:.0f}s')
# rounding only: L the exact factor of an integer matrix scaled so that the products are not exact
worst=0.
for trial in range(60):
    n=int(rng.choice([8,20,40])); Gm=rng.integers(-2**26,2**26,size=(n,n)).astype(float); L=np.tril(Gm)[None]*(1+2.**-30)
    P=np.matmul(L,L.transpose(0,2,1)); A=P.copy()                       # A := computed product, so the computed residual is exactly 0
    R=A-np.matmul(L,L.transpose(0,2,1)); assert not R.any()
    g=(n+4)*u/(1-(n+4)*u); exact=float(exact_resF2(A[0],L[0]))**.5; bound=1.01*g*float((L*L).sum()); worst=max(worst,exact/bound)
print(f'    computed residual 0 by construction, 60 cases: exact |P^ - L L^T|_F / (1.01 g |L|_F^2) at most {worst:.2e} (must be <= 1)')
# ---- (b)
acc=0; rej=0; bad=0; lows=[]
for trial in range(400):
    n=int(rng.choice([2,5,12,24])); kind=trial%5
    Gi=rng.integers(-40,41,size=(n,n-1)).astype(float); S=Gi@Gi.T                       # exactly singular, integer entries
    if kind==0: H=S                                                                       # lowest eigenvalue 0
    elif kind==1: H=S-np.eye(n)*2.**-int(rng.integers(20,45))                             # slightly negative
    elif kind==2: H=S+np.eye(n)*np.trace(S)*u*n*10.**rng.uniform(-2,1.5)                  # around the limit of acceptance
    elif kind==3: H=S*2.**-60+np.eye(n)*np.trace(S)*2.**-60*u*n*10.**rng.uniform(-1,1.5)  # the same at a small scale
    else: B=rng.normal(size=(n,n)); H=B@B.T
    H=((H+H.T)/2)[None]
    for mode in (0,1,2):
        Lin=None
        if mode==1: Lin=np.linalg.cholesky(H+np.eye(n)*abs(H).max()*1e-13)                # a factor of a shifted matrix
        if mode==2: Lin=np.concatenate([Gi,np.zeros((n,1))],1)[None] if kind<=2 else None # the exact factor of the singular part
        if mode==2 and Lin is None: continue
        out=program(H,np.zeros(1),Lin)
        if out is None or not np.isfinite(out[0]).all() or not (out[0]>1e-3).all(): rej+=1; continue
        acc+=1; lows.append(float(out[0][0]))
        if not exact_posdef(fr(H[0])): bad+=1; print('   ACCEPTED BUT NOT POSITIVE: trial',trial,'mode',mode,'kind',kind)
        if kind<=1: bad+=1; print('   accepted a matrix with lowest eigenvalue <= 0: trial',trial)
print(f'(b) accepted {acc}, rejected {rej}; accepted matrices that are not positive definite (exact test): {bad}; smallest accepted margin low = {min(lows):.3e}; t={time.time()-t0:.0f}s')
# non-finite input and huge L
H=np.eye(4)[None]; r=program(H,np.zeros(1),np.full((1,4,4),1e200)); print('    L with entries 1e200: low =',r[0],'-> rejected by the test for finite numbers:',not np.isfinite(r[0]).all() or not (r[0]>1e-3).all())
r=program(H,np.zeros(1),np.full((1,4,4),np.nan)); print('    L with NaN: low =',r[0],'-> rejected:',not np.isfinite(r[0]).all() or not (r[0]>1e-3).all())
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 600 python t8_lemmaP.py
~~~~

### 2026-12-24T08:39:48Z output

~~~~
Exit code 1
(a) 205 cases: exact |A - L L^T|_F / (bound of the lemma) at most 1.000000 (must be <= 1); t=8s
    computed residual 0 by construction, 60 cases: exact |P^ - L L^T|_F / (1.01 g |L|_F^2) at most 4.87e-02 (must be <= 1)
Traceback (most recent call last):
  File "HOME", line 71, in <module>
    if mode==1: Lin=np.linalg.cholesky(H+np.eye(n)*abs(H).max()*1e-13)                # a factor of a shifted matrix
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "PRIVATE_REPO", line 887, in cholesky
    r = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "PRIVATE_REPO", line 147, in _raise_linalgerror_nonposdef
    raise LinAlgError("Matrix is not positive definite")
numpy.linalg.LinAlgError: Matrix is not positive definite
~~~~

### 2026-12-24T08:39:54Z tool call: Bash (Fix my test harness and rerun the Lemma P test)

~~~~
cd HOME && python - <<'EOF'
s=open('t8_lemmaP.py').read()
s=s.replace("""        if mode==1: Lin=np.linalg.cholesky(H+np.eye(n)*abs(H).max()*1e-13)                # a factor of a shifted matrix
""","""        if mode==1:                                                                       # a factor of a shifted matrix
            try: Lin=np.linalg.cholesky(H+np.eye(n)*abs(H).max()*1e-13)
            except np.linalg.LinAlgError: continue
""")
open('t8_lemmaP.py','w').write(s)
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 600 python t8_lemmaP.py; ls logs/
~~~~

### 2026-12-24T08:40:08Z output

~~~~
HOME RuntimeWarning: overflow encountered in matmul
  R=A-np.matmul(L,L.transpose(0,2,1)); res=np.sqrt((R*R).sum((1,2)))*(1+1e-8); rnd=1.01*(g*(L*L).sum((1,2))+2*u*(np.sqrt((A*A).sum((1,2)))+abs(d).max(1)+c)); low=(c-res-rnd-err)/c
HOME RuntimeWarning: overflow encountered in multiply
  R=A-np.matmul(L,L.transpose(0,2,1)); res=np.sqrt((R*R).sum((1,2)))*(1+1e-8); rnd=1.01*(g*(L*L).sum((1,2))+2*u*(np.sqrt((A*A).sum((1,2)))+abs(d).max(1)+c)); low=(c-res-rnd-err)/c
(a) 205 cases: exact |A - L L^T|_F / (bound of the lemma) at most 1.000000 (must be <= 1); t=7s
    computed residual 0 by construction, 60 cases: exact |P^ - L L^T|_F / (1.01 g |L|_F^2) at most 4.87e-02 (must be <= 1)
(b) accepted 130, rejected 873; accepted matrices that are not positive definite (exact test): 0; smallest accepted margin low = 4.352e-02; t=14s
    L with entries 1e200: low = [-inf] -> rejected by the test for finite numbers: True
    L with NaN: low = [nan] -> rejected: True
t1.log
t2.log
t3.log
~~~~

### 2026-12-24T08:40:54Z tool call: Bash (Wait for the background reruns and show the last log lines)

~~~~
cd HOME && for i in $(seq 1 50); do [ -e logs/DONE ] && break; sleep 10; done; ls logs; tail -n 3 logs/t6.log | cut -c1-330; tail -n 6 logs/t7.log | cut -c1-260; grep -c . logs/t1.log logs/t2.log logs/t3.log logs/t3b.log logs/t4.log logs/t4_mu.log logs/t5.log logs/t6b.log
~~~~

### 2026-12-24T08:43:55Z output

~~~~
Command was moved to the background (ID: bcxma2waf) after running for 180s. Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PRIVATE_REPO directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-24T08:44:15Z tool call: Bash (Locate which densities dominate the mixed-density bound)

~~~~
cd HOME && python - <<'EOF'
import json, numpy as np
from fractions import Fraction as Fr
L=json.load(open('../mom/lines_S1cw.json'))['families'][0]
eup={Fr(7,8):-0.721381,Fr(1):-0.480266022,Fr(15,16):-0.588554295,Fr(13,16):-0.784791268,Fr(3,4):-0.868774470,Fr(1,2):-0.966147961}
for (m1,m2,lam,q),mu in zip(L,(0.5,1.0,1.5,2.0,2.7)):
    m1,m2,lam=float(Fr(m1)),float(Fr(m2)),float(Fr(lam)); q=[(float(Fr(a)),float(Fr(b))) for a,b in q]; t=(mu-m1)/(m2-m1)
    c=(1-t)**2*q[0][0]+2*t*(1-t)*q[1][0]+t*t*q[2][0]; nu=(1-t)**2*q[0][1]+2*t*(1-t)*q[1][1]+t*t*q[2][1]
    d=np.linspace(-7/8,9/8,4001)
    g=np.min([(e-mu*(float(n)-7/8)+mu*d-c-nu*d)/lam for n,e in eup.items()],axis=0)
    ok=g>=0; dd=d[ok]; gg=g[ok]**2; best=(gg[np.argmin(abs(dd))],0,0)
    P=dd[dd<0]; Q=dd[dd>0]
    for p,gp in zip(P[::10],gg[dd<0][::10]):
        v=(gp*Q-gg[dd>0]*p)/(Q-p); i=v.argmax()
        if v[i]>best[0]: best=(v[i],p,Q[i])
    # exclusion by e(n) >= -4n and e(n) >= U(n-1) - 4(2-n): need lower bound <= e_up(7/8) + mu (n-7/8)
    n=d+7/8; allowed=ok&(-4*n<=eup[Fr(7,8)]+mu*d)&(8*(n-1)-4*(2-n)<=eup[Fr(7,8)]+mu*d)
    dd2=d[allowed]; gg2=g[allowed]**2; best2=(gg2[np.argmin(abs(dd2))],0,0); P=dd2[dd2<0]; Q=dd2[dd2>0]
    for p,gp in zip(P[::10],gg2[dd2<0][::10]):
        v=(gp*Q-gg2[dd2>0]*p)/(Q-p); i=v.argmax()
        if v[i]>best2[0]: best2=(v[i],p,Q[i])
    print(f'mu={mu}: c={c:.4f} nu={nu:.3f}; A(7/8 only)={np.sqrt(8*g[np.argmin(abs(d))]**2):.4f}; general A={np.sqrt(8*best[0]):.4f} from densities n={best[1]+7/8:.3f} and {best[2]+7/8:.3f}; with the two trivial lower bounds on e(n): A={np.sqrt(8*best2[0]):.4f} from n={best2[1]+7/8:.3f} and {best2[2]+7/8:.3f}')
EOF
~~~~

### 2026-12-24T08:44:15Z output

~~~~
mu=0.5: c=-1.2714 nu=2.649; A(7/8 only)=0.2022; general A=0.4537 from densities n=0.000 and 1.091; with the two trivial lower bounds on e(n): A=0.3965 from n=0.258 and 1.091
mu=1.0: c=-1.3042 nu=2.645; A(7/8 only)=0.2437; general A=0.4601 from densities n=0.000 and 1.216; with the two trivial lower bounds on e(n): A=0.3951 from n=0.320 and 1.216
mu=1.5: c=-1.3122 nu=2.562; A(7/8 only)=0.2569; general A=0.4120 from densities n=0.000 and 1.431; with the two trivial lower bounds on e(n): A=0.3390 from n=0.370 and 1.330
mu=2.0: c=-1.3079 nu=2.478; A(7/8 only)=0.2511; general A=0.3250 from densities n=0.000 and 2.000; with the two trivial lower bounds on e(n): A=0.2695 from n=0.412 and 1.353
mu=2.7: c=-1.3030 nu=2.273; A(7/8 only)=0.2110; general A=0.2801 from densities n=0.000 and 2.000; with the two trivial lower bounds on e(n): A=0.2277 from n=0.461 and 1.389
~~~~

### 2026-12-24T08:44:23Z tool call: Bash (Check whether the background reruns have finished)

~~~~
cd HOME && for i in $(seq 1 10); do [ -e logs/DONE ] && break; sleep 10; done; ls logs; tail -n 2 logs/t6.log 2>/dev/null | cut -c1-300; tail -n 8 logs/t7.log 2>/dev/null | cut -c1-240
~~~~

### 2026-12-24T08:46:03Z output

~~~~
t1.log
t2.log
t3.log
t3b.log
t4.log
t4_mu.log
t5.log
t6.log
middle [5/4,7/4]: smallest slack on the scan +0.79485 at (tp, mu_b, d, d2) = (0.0, -0.5, 1.5, 0.5); after local search +0.75749 at [ 0.    -0.814  1.028  0.061], n = 0.7631, F = 0.1413; violations 0; t=26s
middle [7/4,9/4]: smallest slack on the scan +0.81200 at (tp, mu_b, d, d2) = (0.0, np.float64(-0.5), 0.6, 0.0); after local search +0.77729 at [-1.000e-03 -8.120e-01  1.003e+00 -4.000e-03], n = 0.7698, F = 0.1408; violations 0; t=29s
~~~~

### 2026-12-24T08:46:29Z tool call: Bash (Check completion of the reruns and the key lines of the last logs)

~~~~
cd HOME && for i in $(seq 1 11); do [ -e logs/DONE ] && break; sleep 10; done; ls logs | tr '\n' ' '; echo; tail -n 1 logs/t6.log | cut -c1-200; grep -h "difference\|smallest phi" logs/t7.log | cut -c1-230
~~~~

### 2026-12-24T08:46:29Z output

~~~~
DONE t1.log t2.log t3.log t3b.log t4.log t4_mu.log t5.log t6.log t6b.log t7.log 
smallest slack over all cases (must be >= 0): 0.7150689411596751
difference          : [-2.97090004e-08 -2.97093024e-08 -2.08528734e-08 -3.94659501e-08
block h: smallest phi over 1026 BCS states +6.323e-01 at (tp, mu_b, d, d2) = (0.25, np.float64(-0.5), 1.0, 0.0) (n = 0.773); negative values: 0; t=6s
block s: smallest phi over 1026 BCS states +2.220e-02 at (tp, mu_b, d, d2) = (0.25, np.float64(-3.5), 1.0, 0.0) (n = 0.218); negative values: 0; t=7s
block v: smallest phi over 1026 BCS states +3.584e-04 at (tp, mu_b, d, d2) = (0.25, np.float64(0.5), 0.02, 0.0) (n = 0.971); negative values: 0; t=7s
~~~~

### 2026-12-24T08:46:35Z tool call: Bash (Log the Lemma P test and collect the key result lines from all logs)

~~~~
cd HOME && sed -i 's|^echo done > logs/DONE|$PY t8_lemmaP.py > logs/t8.log 2>\&1\necho done > logs/DONE|' runall.sh && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python t8_lemmaP.py > logs/t8.log 2>&1; grep -v Warning logs/t8.log | grep -v "R=A-np" | cut -c1-220; grep -h "Lemma L, nonzero\|failures of altered\|rules on" logs/t1.log | cut -c1-260; grep -h "(5.1)\|linked pairs\|window" logs/t2.log | cut -c1-250; tail -n 3 logs/t3b.log | cut -c1-200; grep -h "largest c - e_BCS" logs/t3.log; cat logs/t4_mu.log | cut -c1-200; ls
~~~~

### 2026-12-24T08:46:47Z output

~~~~
(a) 205 cases: exact |A - L L^T|_F / (bound of the lemma) at most 1.000000 (must be <= 1); t=7s
    computed residual 0 by construction, 60 cases: exact |P^ - L L^T|_F / (1.01 g |L|_F^2) at most 4.87e-02 (must be <= 1)
(b) accepted 130, rejected 873; accepted matrices that are not positive definite (exact test): 0; smallest accepted margin low = 4.352e-02; t=12s
    L with entries 1e200: low = [-inf] -> rejected by the test for finite numbers: True
    L with NaN: low = [nan] -> rejected: True
rules on 300 nonzero monomials (of 1010 ): failures {'3.1': 0, '3.2': 0, '3.4': 0, '3.5': 0, '3.1_nosign': 63, '3.2_nosign': 115}  largest deviation of the true rules 1.9984014443252818e-15
Lemma L, nonzero cases [number, failures, largest deviation]: {'disjoint': [860, 0, 1.0408340855860843e-16], 'overlap': [1206, 636, 6.106618282311931]}
  failures of altered formulas on the disjoint cases: {'no (-1)^m': 420, 'no minus': 860, 'r -> -r only': 722}
(5.1) nonzero cases, failures, largest deviation: [42896, np.int64(0), np.float64(5.995204332975845e-15)] ; failures without the factor B1^m: 11040
linked pairs 300 (own partner: 0 ): phi of their sum = -7.299716386910404e-15 ; with the opposite link sign: 60.56818199794653
even window: relative change of F under images 0.00e+00; spectrum X(gk) vs X(k), relative deviation 1.74e-15; lowest eigenvalue wedge -4.45028e-10, all k -4.45028e-10
window that is not even: relative change of F under images 1.40e-01; spectrum X(gk) vs X(k), relative deviation 3.07e-03; lowest eigenvalue wedge -4.79736e-10, all k -4.79736e-10
with window:    largest c - e_BCS = -0.07312449258951581 ; smallest phi_BCS(S) = 0.07312449258951433 ; violations 0
without window: largest c - e_BCS = 0.09925734933026309 ; smallest phi_BCS(S) = -0.09925734933026364 ; violations 91
worst case without window (M, rho, lam, mu, c - e, phi(S); with window c - e, phi(S)): (5, 2, 0.3, np.float64(1.0), np.float64(0.09925734933026309), np.float64(-0.09925734933026364), np.float64(-0.717
largest c - e_BCS over all cases with the window of Theorem 2 (must be <= 0): -0.030858364430913277
N = 2,4: mu* = 1.315802; degeneracies 1,1; |K psi - E psi| = 1.2e-14
   526 charged monomials with <B> != 0: largest |<[H,B]> - mu q <B>| = 2.0e-15; with the other sign of the mu term: 0.845
N = 4,6: mu* = 6.684198; degeneracies 1,1; |K psi - E psi| = 2.0e-14
   538 charged monomials with <B> != 0: largest |<[H,B]> - mu q <B>| = 2.2e-15; with the other sign of the mu term: 4.293
Section 2, quadratic formula in t: largest deviation 2.220446049250313e-16
__pycache__
ed_common.py
logs
psi.npy
run
runall.sh
t1_rules_link.py
t2_images.py
t3_bcs.py
t3b_bcs_control.py
t4_lemma1_centred_mu.py
t5_wick_validate.py
t6_bcs_vs_cert.py
t6b_controls.py
t7_identity_bcs.py
t8_lemmaP.py
wick.py
~~~~

### 2026-12-24T08:47:42Z tool call: SubagentHandback

~~~~
**Referee report: H3 `proof_waves.md` (frozen copy; Section 9 and `posdef` from the working copy and `frozen/v2`, as the coordinator asked).**
1. **Verdict:** I found no wrong step. The four new parts and the new Lemma P are correct; five text repairs are needed. The method does not yet beat 0.24862: with the saved S1cw lines and the new energies the theorem-level bound is A ≤ 0.4644, and 0.2569 holds only "if all components have density 7/8" (l.133).
2. **Part 1, state (l.11–33): correct.** It covers every ground state (vector or mixture, any momentum, any S_z) of every periodic L×L torus at fixed N_L with N_L/L² → 7/8, which is the block's A. The order is L → ∞ along a maximising sequence, then box size → ∞; M is never a system size. P_L is gauge and translation invariant, no gauge average is made, and the phase is turned per component before averaging only maps that fix Δ_0. Unstated but also covered: every translation-invariant infinite-volume minimiser of e − μn with μ in the window obeys |φ(Δ_0)| ≤ √2·g(n(φ) − 7/8).
3. **Part 2, μ (l.35–46, 127–133): correct, one wording gap.** [H − μN, B] = [H,B] − μq(B)B holds to 2e-15 on a 2×2 torus state degenerate between N and N+2 (the other sign misses by 0.8 to 4.3). −0.721381 enters only (8.1) and bounds the same e(7/8) (open boxes, fixed N); −0.845086 enters only the window. Gap: l.41 "every state, minimiser or not" is true for end certificates only.
4. **Part 3, point group (l.48–58, 82–93): correct, hypotheses understated.** The symmetry is translations, SU(2), D4 with c → ic on axis-exchanging elements, and complex conjugation; no U(1), no sign-free spin flip. (3.1)–(3.5), (5.1), (5.2), the 16 images and X(gk) = D X(k) D† hold to 1e-14 on a non-Gaussian paired state (3×3 torus, U = 8); without B1^m, 11040 of 42896 cases fail. A window that is not even breaks the wedge reduction at 3e-3.
5. **Part 4, link (l.95–113): correct**, sign and r′ included, for q_b − q_a = 0, ±2, ±4, ±6 with random s_a, t_a (860 non-zero disjoint cases, deviation 1e-16). Three altered formulas fail in 420 to 860 cases, and overlapping supports fail as they must. No boundary condition enters. `--expand` on the frozen certificate gives identical constants (c = −1.11524379).
6. **Lemma P (working copy l.139–147 against `posdef` in `frozen/v2`): correct**; formula and program agree term by term. In exact rational arithmetic the bound on |A − LLᵀ|_F held in 205 cases including hostile L, none of 130 accepted matrices failed an exact LDLᵀ, singular and indefinite matrices were always rejected, and inf or NaN in L is rejected.
7. **BCS tests: satisfied, never violated.** (a) U = 0 with a pair field, block (c↑, c†↓), certificate optimised by a linear program: c ≤ e_BCS in all 200 cases; without the window 91 of 180 violate. (b) Frozen certificate: φ(E) − r₁ − νn = φ(S_tot) in 8 BCS states to 5e-8 (the printed digits), and every block is ≥ 0 on 1026 BCS states. (c) Inequality of §7 on 12 certificates × 201 states plus local search: slack ≥ 0.71. Controls catch a wrong commutator sign, a factor 2 in F, and F → −F; they do not catch a wrong sign of the μ term, which rests on the derivation, the 2×2 test and reading the code.
**Must fix**
8. l.133 and any release text: only the general (mixed-density) number of a complete accepted family is a theorem. The 0.4644 comes from measures with one component at n = 0 and one above n = 1.
9. l.41, 46: a middle certificate uses φ([H,A]) = 0 for its neutral multipliers, so its bound holds for minimisers (any μ), not for every state. The conclusion is unaffected.
10. l.68, 84, 93: state as hypotheses that v lives on (1/6)Z, is even and the same in both directions; that types are pairwise different up to sign and translation (so D is a permutation); and that the range is tested in d for all images and partners.
11. Result statement: both energy inputs and the positivity tests are double precision with proved rounding bounds, so this is a result of kind (b) of the released proof. It depends on the second H13 release, whose referee report is still open.
12. Lemma P: say the norms are the computed ones, and replace the underflow sentence. An underflowing square can change a computed norm by about 1e-150; this is harmless because of the 1e-3·c margin and c ≥ 2ε ≥ 1e-30 for any non-zero block.
**Should fix**
13. l.31: α_g is a group action only on the even algebra. l.39/43: "≥" if blocks of kind (ii) stay allowed. l.99: t_a is used for two different things. After l.109: the partner of a disjoint pair is disjoint, the map is an involution, and no entry is its own partner (an orbit can be; the rule already handles it).
14. §1: add the coverage sentence of point 2. §8: cut the density set rigorously. A component of density n at μ has e(n) = e(7/8) + μ(n − 7/8), so n is excluded when a lower bound of e(n) exceeds e_up(7/8) + μ(n − 7/8). The trivial bounds −4n and U(n−1) − 4(2−n) alone take S1cw from about 0.46 to about 0.40 (my floating-point estimate).
15. `mom/cert_S1cw_3o2_4.2426.npz` was rewritten after the freeze (6458 linked entries against 6478 in the frozen file). Release lines only from one checker run on the released files.
**Hypotheses the checker must test**
16. Types: integer, non-zero, charge computed; one parity per block; centred means even, linked means odd; pairwise different up to sign and translation.
17. Maps computed, never read: g·a, t_a(g), σ_a(g) for the 8 elements; a′, t_a, s_a from f(O†) as normal-ordered polynomials; centres in (1/6)Z² with g(c_a) = c_{g·a} + t_a(g).
18. Window fixed by the program, even, same in both directions, zero for |t| ≥ (M − ρ)/2, exact; M > 2ρ; every entry of the final Y has |d| ≤ ρ with d = r + c_b − c_a, and F > 0 there.
19. Signs: image value V·B1(g)^((q_b−q_a)/2)·σ_aσ_b at (g·a, g·b, gr + t_b − t_a) and at the transposed place; partner value (−1)^((q_b−q_a)/2)·s_as_b·V at (b′, a′, t_a − t_b − r); supports disjoint on Z², not modulo M; linked entries stay in X(k); `--expand` gives the same constants.
20. Positivity: all grid points with 0 ≤ k_y ≤ k_x ≤ π; ε includes Y/F and the tables; residual formed by the program; n ≤ 4000; every non-finite number rejected. Centred block: lower part Σ_r Y(r), not Y/F.
21. Identity and last step: 16·V per listed entry; [H,B] − μ_c·q_B·B with q_B computed; reduction only by (3.1)–(3.5); pair monomial in the residual; middle without charged multipliers and with weights −½, −½ on 𝓗₁, 𝓗₂, μ₂/2 on 𝓒₁, μ₁/2 on 𝓒₂; window covered; families on a common subdivision of μ; the printed result is the general one, rounded up.
22. **Publication:** yes, after points 8 to 12, the number that `check_ceiling2.py` (v2) prints "in general" for complete families may be published as a bound of kind (b), once the other referee accepts the program and the H13 energies stand. The density-7/8 number may not.
23. **Not checked:** the solver and `close3.py`, `test_waves.py`, the checker beyond the lines compared with the text, the families at densities 4/5 and 19/20, S1fw, and the H13 bounds themselves. Lemmas 0 to 4 of the released proof were re-derived by hand only.
24. Scripts and logs are in `HOME` (`runall.sh` reruns everything into `logs/`).
~~~~

### 2026-12-24T08:47:42Z output

~~~~
{"success":true,"message":"Report delivered to your caller."}
~~~~

### 2026-12-24T17:32:36Z message from the lead agent

~~~~
The coordinator sent a message while you were working:
Thank you for the careful report; your must-fix points go to the author. One new page decides the next certificates: HOME Claim: from the ground states on the tori one gets ONE translation-invariant ground state with density exactly 7/8 and pair field >= A/2, with the help of tower states D^k psi (idea from the Foundation's NOTES.md for H3, local copy WORKDIR/rivals/hubbard-2d-lean/H03-pair-ceiling). It would replace the mixture of densities and the families with other slopes. Please read it as an opponent: (1) does it cover every ground state (pure or mixed, any momentum, any S_z) of every periodic torus at fixed N_L with N_L/L^2 -> 7/8, that is, the block's A = 2 limsup sqrt(P_L); (2) the tower states: norms, their energy cost, their particle number N + 2k against the density after the limit, the order of limits, what replaces the ergodic decomposition; (3) is the limit state a ground state in the sense that the certificates use (minimiser of e - mu n for some mu in the window, stationarity relations valid), and which symmetries survive (point group, SU(2), complex conjugation); (4) factor 2 and phase of the pair field; (5) does the last step of the checker follow (ceiling()). Small numerical tests are welcome (one minute, one thread). Report in at most 12 lines with SendMessage or as your final report: correct, wrong or gap per item, must fix.

Address this before completing your current task.
~~~~

### 2026-12-24T17:32:39Z tool call: Bash (Read the new one-state page and list the referenced notes folder)

~~~~
cd HOME && ls -la one_state.md && cat -n one_state.md; ls -la WORKDIR/rivals/hubbard-2d-lean/H03-pair-ceiling 2>/dev/null | head -30
~~~~

### 2026-12-24T17:32:39Z output

~~~~
-rw-rw-r-- 1 USER USER 4416 Dec 24 03:49 one_state.md
     1	# One state with density 7/8 and the full pair order
     2	
     3	This replaces the ergodic decomposition (R, Lemma 3; Lemma S of proof_waves.md) and the average over components with different densities (R, Section 8). Notation as there: D_L = L⁻²Σ_xΔ_x, P_L(ψ) = ⟨ψ,D_L†D_Lψ⟩, A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}, S_L the ground states with N_L electrons, N_L/L² → 7/8; e(φ) = φ(h_0), n(φ) = φ(n_{0↑}+n_{0↓}).
     4	
     5	**Lemma S′.** There is a translation-invariant even state φ on the infinite lattice with
     6	
     7	 n(φ) = 7/8, e(φ) = e(7/8), φ(Δ_0) real and φ(Δ_0) ≥ A/2.
     8	
     9	It satisfies e(φ) − μn(φ) = min over all translation-invariant states, for every μ ∈ ∂e(7/8).
    10	
    11	*Proof.* Let A > 0 (for A = 0 take any limit of translation averages, with the phase turned). Choose L = L_j → ∞ and ψ_L ∈ S_L with P_L(ψ_L) → A²/4. If ψ_L is a density matrix, one of its eigenvectors has at least the same P_L, is again a ground state with N_L electrons, and is used instead. So ψ = ψ_L is a unit vector. P = P_L(ψ), E = E(Λ_L,N_L).
    12	
    13	*Constants.* d₀ = ‖Δ_0‖, κ = ‖[H_L,Δ_0]‖ (the same for all L ≥ 8, since Δ_0 is local). Then ‖D‖ ≤ d₀, ‖[H_L,D]‖ ≤ κ. [Δ_x,Δ_y†] = 0 if the supports are disjoint, i.e. unless |x−y|₁ ≤ 2 (13 sites y), because Δ_x and Δ_y† are even. So ‖[D,D†]‖ ≤ L⁻⁴·L²·13·2d₀² = b/L², b = 26d₀².
    14	
    15	*Tower.* χ_k = D^kψ, m_k = ‖χ_k‖², k = 0, 1, 2, ...; m_0 = 1, m_1 = P. For k ≥ 1
    16	
    17	 m_k = ⟨χ_{k−1},D†χ_k⟩ ≤ m_{k−1}^{1/2}‖D†χ_k‖, ‖D†χ_k‖² = ⟨χ_k,D†Dχ_k⟩ + ⟨χ_k,[D,D†]χ_k⟩ ≤ m_{k+1} + (b/L²)m_k.
    18	
    19	So, as long as m_k > 0, m_{k+1}/m_k ≥ m_k/m_{k−1} − b/L², hence
    20	
    21	(1) m_{k+1}/m_k ≥ P − kb/L².
    22	
    23	Fix K ≥ 2. For L large P − Kb/L² ≥ A²/8 > 0, so m_k ≥ (A²/8)^k > 0 for k ≤ K.
    24	
    25	*The vector.* Φ = K^{−1/2}Σ_{k=0}^{K−1}χ_k/m_k^{1/2}. The χ_k have N_L − 2k electrons, so they are orthogonal, ‖Φ‖ = 1, and with (1)
    26	
    27	 ⟨Φ,DΦ⟩ = K⁻¹Σ_{k=0}^{K−2}⟨χ_{k+1},Dχ_k⟩/(m_{k+1}m_k)^{1/2} = K⁻¹Σ_{k=0}^{K−2}(m_{k+1}/m_k)^{1/2} ≥ (1−1/K)(P − Kb/L²)^{1/2}.
    28	
    29	*Density and energy.* ⟨Φ,NΦ⟩/L² = (N_L − K + 1)/L² → 7/8. H_L conserves N, so ⟨Φ,H_LΦ⟩ = K⁻¹Σ_k⟨χ_k,H_Lχ_k⟩/m_k, and H_Lχ_k = Eχ_k + Σ_{i=0}^{k−1}D^i[H_L,D]D^{k−1−i}ψ gives
    30	
    31	 |⟨χ_k,H_Lχ_k⟩/m_k − E| ≤ k d₀^{k−1}κ m_k^{−1/2} ≤ C(K), independent of L.
    32	
    33	So ⟨Φ,H_LΦ⟩/L² → e(7/8).
    34	
    35	*Limit.* Let φ_{K,L} be the translation average of ⟨Φ,·Φ⟩. It vanishes on odd elements, since all components of Φ have the same parity of N. For a subsequence of L it converges on all
[... 845 characters omitted ...]
 7/8 = 0. For μ ∈ ∂e(7/8): λF(φ) ≤ e_up(n′) − μ(n′ − 7/8) − [(1−t)²c₁ + 2t(1−t)c_m + t²c₂] for every listed n′ and every family. A ≤ √8 times the maximum over the window of μ of the minimum over families and n′.
    41	- Phase separation is included: a finite torus with two phases side by side has D_L equal to the average over the whole torus, and a superposition of different total densities does not occur at fixed N_L. The slopes ν and families with other slopes are not needed.
    42	
    43	Source of the idea: states D^kψ at neighbouring electron numbers ("tower") go back to Horsch and von der Linden and to Koma and Tasaki [to be checked before citing]; the Lean proof of A ≤ 0.2345 (hubbard-2d-lean, H03-pair-ceiling, NOTES.md) uses tower states for one functional with density 7/8 and suggested this route.
total 8172
drwxrwxr-x  2 USER USER    4096 Dec 24 03:43 .
drwxrwxr-x 14 USER USER    4096 Dec 24 03:43 ..
-rw-rw-r--  1 USER USER    7139 Dec 24 03:43 Hubbard.lean
-rw-rw-r--  1 USER USER   15742 Dec 24 03:43 NOTES.md
-rw-rw-r--  1 USER USER     631 Dec 24 03:43 README.md
-rw-rw-r--  1 USER USER 8318419 Dec 24 03:43 Solution.lean
-rw-rw-r--  1 USER USER    3195 Dec 24 03:43 lake-manifest.json
-rw-rw-r--  1 USER USER     192 Dec 24 03:43 lakefile.toml
-rw-rw-r--  1 USER USER      24 Dec 24 03:43 lean-toolchain
~~~~

### 2026-12-24T17:32:42Z tool call: Bash (Read the rival notes that use tower states)

~~~~
cd WORKDIR/rivals/hubbard-2d-lean/H03-pair-ceiling && cat README.md && cat -n NOTES.md | cut -c1-900
~~~~

### 2026-12-24T17:32:42Z output

~~~~
# H3: pair ceiling

In every ground state at U = 8 and doping 1/8, uniform d-wave pair order has amplitude A at most 0.2345 (pair density at most 0.013736177). The density alone allows about 0.57.

- Theorem: `hubbard_pair_ceiling` in `Solution.lean`. The definitions are in `Hubbard.lean`.
- Found by Claude Opus 5.6 (Claude Code) in 24 hours. OpenRSI-Physics.
- `NOTES.md` holds the model's own working notes: the structure of the proof, the open gaps and the approaches that failed. Entries marked as numerical, paper or conjecture are not proved in Lean. Paths under `work/` refer to its scratch files, which are not included.
     1	# Notes: ceiling on the long-range d-wave pair density (U = 8, doping 1/8)
     2	
     3	Status labels: **[Lean]** proved in Lean, **[paper]** proved on paper only, **[conj]** conjectured / numerical only.
     4	
     5	## Result
     6	- **[Lean]** `Hubbard.PairCeiling 8 (13736177/1000000000)`: the file `Solution.lean` in this directory, accepted by the official checker on
     7	  2026-12-23 at 02:14 (valid, milestone L3, score 44.0103, 4638 s, peak memory of the process tree 26.2 GB).
     8	  A second run in a clean copy of the task directory gave the same verdict (4539 s, 26.2 GB).
     9	  Earlier steps: `30333/1000000`, `20157/1000000`, `17257/1000000`, `13801/1000000`.
    10	- The exact bound of the certificate is `2 t^2` with `t = 10359241281/125000000000`; it was rounded up to nine digits.
    11	- The file contains `set_option Elab.async false`. It only makes Lean check the theorems one after the other, which keeps the memory
    12	  low (an earlier file without it was rejected for exceeding the 30 GB limit). It has no influence on what is proved.
    13	- No statement of this proof has the status [paper]: everything used by `Solution.lean` is proved in Lean
    14	  (axioms `propext`, `Classical.choice`, `Quot.sound`).
    15	
    16	## Data of the present certificate
    17	| interval of mu | operators (positivity / ground state) | bound P of the interval |
    18	|---|---|---|
    19	| [-4, 1] | 360 / 48 | 0.013688 |
    20	| [1, 2.25] | 406 / 60 | 0.013736 (limiting) |
    21	| [2.25, 9.5] | 262 / 40 | 0.013661 |
    22	
    23	Operator sets in the notation of `work/sdp/mme.py`:
    24	- ground state: `on:4;bd:1:S8;ob:-1,-1:0,-1:S4;ob:-2,0:-1,0:S4` (first interval), the same with `on:9` (second), `on:9;bd:1:S4` (third);
    25	- positivity: `on:16;bd:5:S4,hS,hn;bd:1:cP` (first and second), `on:9;bd:4:S4,hS,hn` (third), always together with the spin-1/2 pieces of the
    26	  commutators of the ground-state operators with `H`.
    27	
    28	## Structure of the proof
    29	1
[... 13394 characters omitted ...]
in one file with everything else: the official checker stopped it after 17 minutes at the 30 GB limit (20 to 26 GB
   138	  for the pair checks on top of the library). Bond dimension 160 with the better pattern has the same energy and needs 21 GB; with the pair checks cut into 11 groups, bond dimension 190 also
   139	  fits (18.9 GB for the largest group alone).
   140	- 4 x 16 clusters with walls: random starts get stuck between -0.690 and -0.697, states joined from 4 x 12 and 4 x 4 pieces reach -0.710675 (chi 160).
   141	  Two joined 4 x 12 clusters (4 x 24): only 0.0009 per site better at chi 100.
   142	- Different bond dimensions along the chain at equal cost: about 0.0002 per site, not worth the change.
   143	- Speeding up the summation check (measured in the kernel): one check for all three intervals, constants written into the check, or a leaner loop over
   144	  the commutator words all need the same time as the present form. Once per theorem the kernel computes the rows of the factors (1.7 s), their reversed
   145	  and twisted forms (2.7 s), the commutator rows (0.5 s) and the table rows (0.9 s); this is about 6 s of the 35 s of a typical summation theorem.
   146	- A check of the table function outside its range (index 192 for the 4 x 12 cluster) is false; the final theorem uses the guarded form.
~~~~

### 2026-12-24T17:36:04Z tool call: Bash (Test the tower-state inequalities on an exact toy and by exact diagonalisation)

~~~~
cd HOME && cat > t9_tower.py <<'EOF'
"""Tests for one_state.md (Lemma S'): tower states chi_k = D^k psi.
(A) exactly solvable case: on-site pairs b_x = c_dn c_up on V sites, psi_M = (sum_x b_x^+)^M |0>, D = V^-1 sum_x b_x (pseudo-spin J = V/2):
    m_{k+1}/m_k = (M-k)(V-M+k+1)/V^2, P = m_1, |[D,D^+]| <= 1/V.  The coherent state has |<b>| = sqrt(rho(1-rho)), so sqrt(P) is sharp.
(B) exact diagonalisation: ground state of the Hubbard model (U = 8) with 8 electrons on the 3x3 torus, D = L^-2 sum_x Delta_x (d wave):
    every inequality of the proof with the true norms d0 = |Delta_0|, kappa = |[H,Delta_0]|, |[D,D^+]|."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, time
t0=time.time()
print('(A) on-site pairs, exact')
for V,rho,K in ((10**4,0.4375,5),(10**4,0.4375,40),(10**6,0.4375,40),(400,0.1,10)):
    M=int(rho*V); r=[(M-k)*(V-M+k+1)/V**2 for k in range(K)]; P=r[0]; b_over_V=1/V
    ok=all(r[k]>=P-k*b_over_V-1e-15 for k in range(K)); pair=sum(np.sqrt(r[k]) for k in range(K-1))/K
    print(f'   V={V}, pairs {M}, K={K}: P={P:.6f}; (1) m_(k+1)/m_k >= P - k|[D,D+]| holds: {ok}; <Phi,D Phi> = {pair:.6f} >= (1-1/K) sqrt(P - K/V) = {(1-1/K)*np.sqrt(P-K/V):.6f}; sqrt(P) = {np.sqrt(P):.6f}, coherent state {np.sqrt(M/V*(1-M/V)):.6f}; density of Phi {2*(M-(K-1)/2)/V:.5f}')
print('(B) 3x3 torus, U = 8, 8 electrons')
from ed_common import *
H=hamiltonian(8.,0.,0.); npop=sum(BIT[m].astype(int) for m in range(NM)).astype(float); N0=8
w,v=sla.eigsh(H+sp.diags(6.*(npop-N0)**2),k=1,which='SA',tol=1e-11); psi=v[:,0]; E=float(psi@(H@psi))
print(f'   E = {E:.8f}, <N> = {psi@(npop*psi):.6f}, |H psi - E psi| = {np.linalg.norm(H@psi-E*psi):.1e}; t={time.time()-t0:.0f}s')
def delta(x,y):
    P={}
    for e,eta in ETA.items():
        P[((0,x,y,0),(0,x+e[0],y+e[1],1))]=eta/(4*np.sqrt(2)); P[((0,x,y,1),(0,x+e[0],y+e[1],0))]=-eta/(4*np.sqrt(2))
    return P
D0=matrix(delta(0,0)); Dm=sum(matrix(delta(x,y)) for x in range(L) for y in range(L))/L**2
top=lambda A: float(sla.eigsh(A,k=1,which='LA',tol=1e-9)[0][0])
d0=np.sqrt(top((D0.T@D0).tocsr())); C=(H@D0-D0@H).tocsr(); kappa=np.sqrt(top((C.T@C).tocsr())); Cm=(Dm@Dm.T-Dm.T@Dm).tocsr()
cn=max(abs(top(Cm)),abs(top(-Cm))); nb=len({((a+b)%L,(c+d)%L) for a in range(-2,3) for c in range(-2,3) if abs(a)+abs(c)<=2 for b in (0,) for d in (0,)})
print(f'   d0 = {d0:.6f}, kappa = {kappa:.5f}, |D| = {np.sqrt(top((Dm.T@Dm).tocsr())):.5f} <= d0, |[D,D+]| = {cn:.6f} <= (sites within distance 2: {nb}) * 2 d0^2 / L^2 = {nb*2*d0**2/L**2:.5f}; on a large torus b = 26 d0^2 = {26*d0**2:.3f}; t={time.time()-t0:.0f}s')
chi=[psi]; 
for k in range(4): chi.append(Dm@chi[-1])
m=[float(c@c) for c in chi]; P=m[1]; print('   m_k =',[f'{x:.3e}' for x in m],' P =',P)
for k in range(1,4):
    Dd=Dm.T@chi[k]; lhs=m[k]; s1=np.sqrt(m[k-1])*np.linalg.norm(Dd); com=float(chi[k]@(Cm@chi[k])); n2=float(Dd@Dd)
    en=float(chi[k]@(H@chi[k]))/m[k]; nk=float(chi[k]@(npop*chi[k]))/m[k]
    print(f'   k={k}: m_k = {lhs:.3e} <= sqrt(m_(k-1)) |D+ chi_k| = {s1:.3e}; |D+ chi_k|^2 - m_(k+1) = {n2-m[k+1]:.3e} = <chi_k,[D,D+]chi_k> = {com:.3e} <= |[D,D+]| m_k = {cn*m[k]:.3e}; ratio m_(k+1)/m_k = {m[k+1]/m[k]:.4e} >= m_k/m_(k-1) - |[D,D+]| = {m[k]/m[k-1]-cn:.4e}; N = {nk:.4f}; |<H>_k - E| = {abs(en-E):.4f} <= k d0^(k-1) kappa / sqrt(m_k) = {k*d0**(k-1)*kappa/np.sqrt(m[k]):.2f}')
K=4; Phi=sum(chi[k]/np.sqrt(m[k]) for k in range(K))/np.sqrt(K)
print(f'   Phi (K = {K}): norm {Phi@Phi:.12f}; <Phi,D Phi> = {float(Phi@(Dm@Phi)):.6f} = K^-1 sum sqrt(m_(k+1)/m_k) = {sum(np.sqrt(m[k+1]/m[k]) for k in range(K-1))/K:.6f}; <N> = {float(Phi@(npop*Phi)):.6f} = N - K + 1 = {N0-K+1}; sqrt(P) = {np.sqrt(P):.6f}; <Phi,Delta_0 Phi> of the translation average is real: imaginary part 0 (real arithmetic); t={time.time()-t0:.0f}s')
EOF
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 600 python t9_tower.py 2>&1 | tee logs/t9.log | cut -c1-520
~~~~

### 2026-12-24T17:36:31Z output

~~~~
(A) on-site pairs, exact
   V=10000, pairs 4375, K=5: P=0.246138; (1) m_(k+1)/m_k >= P - k|[D,D+]| holds: True; <Phi,D Phi> = 0.396883 >= (1-1/K) sqrt(P - K/V) = 0.396495; sqrt(P) = 0.496122, coherent state 0.496078; density of Phi 0.87460
   V=10000, pairs 4375, K=40: P=0.246138; (1) m_(k+1)/m_k >= P - k|[D,D+]| holds: True; <Phi,D Phi> = 0.483481 >= (1-1/K) sqrt(P - K/V) = 0.479773; sqrt(P) = 0.496122, coherent state 0.496078; density of Phi 0.87110
   V=1000000, pairs 437500, K=40: P=0.246094; (1) m_(k+1)/m_k >= P - k|[D,D+]| holds: True; <Phi,D Phi> = 0.483675 >= (1-1/K) sqrt(P - K/V) = 0.483638; sqrt(P) = 0.496079, coherent state 0.496078; density of Phi 0.87496
   V=400, pairs 40, K=10: P=0.090250; (1) m_(k+1)/m_k >= P - k|[D,D+]| holds: True; <Phi,D Phi> = 0.257716 >= (1-1/K) sqrt(P - K/V) = 0.229897; sqrt(P) = 0.300416, coherent state 0.300000; density of Phi 0.17750
(B) 3x3 torus, U = 8, 8 electrons
   E = -7.28431563, <N> = 8.000000, |H psi - E psi| = 1.7e-11; t=19s
   d0 = 0.500000, kappa = 7.56637, |D| = 0.28868 <= d0, |[D,D+]| = 0.055556 <= (sites within distance 2: 9) * 2 d0^2 / L^2 = 0.50000; on a large torus b = 26 d0^2 = 6.500; t=26s
   m_k = ['1.000e+00', '4.878e-02', '3.173e-03', '1.641e-04', '3.272e-32']  P = 0.04878342892971188
   k=1: m_k = 4.878e-02 <= sqrt(m_(k-1)) |D+ chi_k| = 5.851e-02; |D+ chi_k|^2 - m_(k+1) = 2.508e-04 = <chi_k,[D,D+]chi_k> = 2.508e-04 <= |[D,D+]| m_k = 2.710e-03; ratio m_(k+1)/m_k = 6.5032e-02 >= m_k/m_(k-1) - |[D,D+]| = -6.7721e-03; N = 6.0000; |<H>_k - E| = 0.6201 <= k d0^(k-1) kappa / sqrt(m_k) = 34.26
   k=2: m_k = 3.173e-03 <= sqrt(m_(k-1)) |D+ chi_k| = 3.527e-03; |D+ chi_k|^2 - m_(k+1) = 9.096e-05 = <chi_k,[D,D+]chi_k> = 9.096e-05 <= |[D,D+]| m_k = 1.763e-04; ratio m_(k+1)/m_k = 5.1726e-02 >= m_k/m_(k-1) - |[D,D+]| = 9.4769e-03; N = 4.0000; |<H>_k - E| = 0.8306 <= k d0^(k-1) kappa / sqrt(m_k) = 134.33
   k=3: m_k = 1.641e-04 <= sqrt(m_(k-1)) |D+ chi_k| = 1.701e-04; |D+ chi_k|^2 - m_(k+1) = 9.117e-06 = <chi_k,[D,D+]chi_k> = 9.117e-06 <= |[D,D+]| m_k = 9.117e-06; ratio m_(k+1)/m_k = 1.9937e-28 >= m_k/m_(k-1) - |[D,D+]| = -3.8294e-03; N = 2.0000; |<H>_k - E| = 0.0260 <= k d0^(k-1) kappa / sqrt(m_k) = 442.99
   Phi (K = 4): norm 1.000000000000; <Phi,D Phi> = 0.175830 = K^-1 sum sqrt(m_(k+1)/m_k) = 0.175830; <N> = 5.000000 = N - K + 1 = 5; sqrt(P) = 0.220870; <Phi,Delta_0 Phi> of the translation average is real: imaginary part 0 (real arithmetic); t=27s
~~~~

### 2026-12-24T17:36:48Z tool call: Bash (Evaluate the released lines with old and new energies to see the density-7/8 numbers)

~~~~
cd HOME && export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR=$PWD/nbcache && PUB=HOME && head -c 300 $PUB/lines.json; echo; cat $PUB/inputs.json | tr -d '\n ' | cut -c1-400; echo; for f in in1 in3; do echo "== released lines with energies of $f"; timeout 250 python ../../frozen/v2/check_ceiling2.py $f.json --lines $PUB/lines.json 2>&1 | tail -n 12 | cut -c1-200; done
~~~~

### 2026-12-24T17:36:54Z output

~~~~
{"U": 8, "families": [[["1/4", "3/4", "650538233/100000000", [["-32747710969109442239492699/28823037615171174400000000", "27318546463597189219/9223372036854775808"], ["-70883457170638406090313523/57646075230342348800000000", "52165841449352385883/18446744073709551616"], ["-17873087681112824784394787
{"U":8,"e_upper":[["7/8","-0.708408785"],["1","-0.480266022"],["15/16","-0.588554295"],["13/16","-0.784791268"],["3/4","-0.868774470"],["1/2","-0.966147961"]],"e_lower":"-0.85250429","families":[{"ends":["cert/a_0.25.npz","cert/a_0.75.npz","cert/a_1.25.npz","cert/a_1.75.npz","cert/a_2.25.npz","cert/a_3.15.npz"],"middles":["cert/a_0.25_0.75.npz","cert/a_0.75_1.25.npz","cert/a_1.25_1.75.npz","cert/a

== released lines with energies of in1
window of chemical potentials [0.3029,2.9782]
mu in [0.3029,0.7500]: 3 families; A <= 0.23515 if all components have density 7/8, A <= 0.24262 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24655 if all components have density 7/8, A <= 0.24831 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24804 if all components have density 7/8, A <= 0.24861 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24618 if all components have density 7/8, A <= 0.24648 in general
mu in [2.2500,2.9782]: 3 families; A <= 0.21239 if all components have density 7/8, A <= 0.21239 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote HOME (--save), these energies give A <= 0.24862
== released lines with energies of in3
window of chemical potentials [0.3228,2.9186]
mu in [0.3228,0.7500]: 3 families; A <= 0.20225 if all components have density 7/8, A <= 0.21060 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.23697 if all components have density 7/8, A <= 0.23874 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.23846 if all components have density 7/8, A <= 0.23905 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.23660 if all components have density 7/8, A <= 0.23691 in general
mu in [2.2500,2.9186]: 3 families; A <= 0.21237 if all components have density 7/8, A <= 0.21237 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote HOME (--save), these energies give A <= 0.23906
~~~~

### 2026-12-24T17:37:30Z tool call: Bash (Add the tower test to the rerun script)

~~~~
cd HOME && sed -i 's|^echo done > logs/DONE|$PY t9_tower.py > logs/t9.log 2>\&1\necho done > logs/DONE|' runall.sh && tail -n 4 runall.sh && ls logs | tr '\n' ' '
~~~~

### 2026-12-24T17:37:30Z output

~~~~
$PY t7_identity_bcs.py > logs/t7.log 2>&1
$PY t8_lemmaP.py > logs/t8.log 2>&1
$PY t9_tower.py > logs/t9.log 2>&1
echo done > logs/DONE
DONE t1.log t2.log t3.log t3b.log t4.log t4_mu.log t5.log t6.log t6b.log t7.log t8.log t9.log
~~~~

### 2026-12-24T17:37:47Z tool call: SubagentHandback

~~~~
**Referee report on `one_state.md` (Lemma S′, tower states), read as an opponent.**
1. **Verdict:** Lemma S′ is correct; I found no wrong step. Items 1 to 4 are correct, item 5 is a gap in the program and the text, not in the mathematics. The lemma removes the mixture of densities and the need for families with other slopes.
2. **(1) Coverage: correct.** A mixed ground state has an eigenvector in the ground space with at least the same P_L, and nothing uses momentum, S_z or reality of ψ_L, so every ground state of every periodic torus at fixed N_L with N_L/L² → 7/8 is covered, i.e. the block's A.
3. **(2) Tower: correct.** I re-derived m_k² ≤ m_{k−1}(m_{k+1} + ‖[D,D†]‖m_k), hence m_{k+1}/m_k ≥ P − kb/L², the 13 neighbours, ⟨Φ,DΦ⟩ = K⁻¹Σ(m_{k+1}/m_k)^{1/2}, and the energy cost of at most C(K) in total, so zero per site. D lowers the electron number (N_L − 2k, mean N_L − K + 1), so the density is 7/8 only after L → ∞ at fixed K. The ergodic decomposition is replaced by nothing: only translation invariance, the minimiser property and φ(Δ_0) ≥ A/2 are used, and the certificate inequalities are linear in the state.
4. **(3) Ground state and symmetries: correct.** n = 7/8 and e = e(7/8) give equality in (3.1) of the released proof for every μ in ∂e(7/8), which lies in the window, so its Lemma 4 (stationarity, local stability) holds. φ itself has only translation invariance, evenness and a real pair field; SU(2), the point group and complex conjugation come from the average of Section 5 of the released proof. That average keeps n, e and φ(Δ_0) because Δ_0 is invariant and φ(Δ_0) is real, and no phase turn is needed.
5. **(4) Factor and phase: correct.** P_L → A²/4, φ(Δ_0) ≥ A/2, real and positive (built with D, not D†), then φ(Δ_0) = √2F and A ≤ 2√2F, the same constant as before. In the exactly solvable on-site-pair model the bound is sharp: ⟨Φ,DΦ⟩ tends to √P, the coherent-state value, from below.
6. **(5) `ceiling()`: gap.** The function returns `worst`, the mixed-density value. Under Lemma S′ the theorem-level number is the one it now prints as "if all components have density 7/8" (`at`: minimum over families and n′ of the largest of three Bernstein coefficients at δ = 0, maximum over the pieces of μ). That formula matches the third consequence on the page.
7. **Tests** (`review2_proof/t9_tower.py`, `logs/t9.log`). On-site pairs, exact: inequality (1) and the bound on ⟨Φ,DΦ⟩ hold for V up to 10⁶ and K up to 40; at V = 10⁴, K = 40 the density of Φ is 0.8711, which shows why L goes first. Exact diagonalisation, 3×3 torus, U = 8, 8 electrons: every step of the proof holds with the true norms (d₀ = 0.5, κ = 7.57, ‖[D,D†]‖ = 0.056 against the bound 0.5). On this small torus inequality (1) itself is vacuous, so only the steps are tested there, not the asymptotic statement.
8. **Must fix, program:** `ceiling()` must return and round up the δ = 0 value and the verdict must print it. A piece of μ with g(0) < 0 is now silently counted as 0; that is right (no μ of that piece is in ∂e(7/8)) but must be said. Slopes, the set D and the envelope become unused.
9. **Must fix, text:** state the order of limits (L → ∞ at fixed K, then K → ∞) and the reason: C(K) ≤ K·d₀^(K−1)·κ·(8/A²)^(K/2) grows exponentially, so a joint limit would need K = o(log L). Cite (2.2) and Lemma 2 of the released proof for E/L² → e(7/8) and for (3.1). Add the sentence on symmetries from point 4. Section 8 of `proof_waves.md` and must-fix 8 of my first report change accordingly.
10. **Should fix:** verify the two older references before citing, and credit the Lean notes as the source of the idea. d₀ = 1/2 exactly, so b = 6.5.
11. **Numbers for the decision** (floating point from saved lines, not a check). With the new energies and Lemma S′, the released certificates give 0.2385 (0.2391 with mixing) and S1cw gives 0.2569 (0.4644 with mixing). The Lean result in the rivals folder is 0.2345, so S1cw is weaker than the released families and neither beats it; a release needs the larger operator sets.
12. **Not checked:** the Lean file itself, and whether its "penalised Hamiltonian" step is needed for anything this page omits; I found no such need for the certificates used here.
~~~~

### 2026-12-24T17:37:48Z output

~~~~
{"success":true,"message":"Report delivered to your caller."}
~~~~

