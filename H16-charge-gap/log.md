# Work log

The proof, the programs and this log were written by an AI agent. All reviews mentioned here were made by a separate AI agent with its own programs, not by a human expert.
The three reviews of Sections 2-4 below cover the part U >= 15.8 (Sections 1-5 of the proof), the fourth one (Section 7 below) covers Sections 6-9 of the proof and `cert_c.json`.
"Certified" means accepted by the exact checker of that stage; "floating point" marks numbers without error bounds.

## 1. From the published bound to U = 15.8

- Starting point: arXiv:2612.19847, bound sqrt((U/2-4)^2-32), which needs U > 19.31.
- Failed: a trace version of the identity of Section 1 with several windings. Chains with more than one line through imaginary time are counted wrongly.
  Replaced by the open form Qc e^{-beta H} = J_+^* e^{-beta L_+} J_+ - J_-^* e^{-beta L_-} J_-.
- Check of the starting point: a product of pair functions without exclusion of occupied sites, without the star bound and without the energy of a
  returned site gives back the published bound.
- With these three improvements the floating-point search for beta converged at U = 15.8. First certificate: U_0 = 15.8 with the rounded value 0.8 for D.
- Rejected on the way: tables with R0 = 20 and R0 = 30 (table too short, bound for the omitted part of the sums too crude, table and tail did not match).
  R0 = 40 with tail constant C = 1/2 was accepted.

## 2. First review, and the second version

The reviewer found the theorem correct, and a separate exact checker written by the reviewer accepted the same beta down to U = 15.7970. Points raised:

- The published theorem bounds E(V+q) - E(V) by a multiple of |q|; the first version had a bound independent of q.
  Fixed: the whole proof is done for H - nu Qc (Lemmas 1, 2, 3 and 5).
- For U > 21.31 the published bound was larger. Fixed: scaling step (Lemma 7) and a second certificate at U_0 = 19.3.
- Missing credit to arXiv:2612.19847 at Lemmas 1 and 3. Added.
- The checker used floating point with a rounding margin, and one constant was not a strict upper bound. Replaced by an exact checker (integers and fractions).
- Rejected on the way: U_0 = 19.3 with R0 = 40, because beta falls far below the power-law tail inside the table. R0 = 12 with C = 1/250 was accepted.

## 3. Second review, and the third version

No error in the theorem; 35 attempts to get a false certificate accepted all failed. Points raised:

- Acceptance did not certify the constants 3.2968 and 1.5544 of the theorem. Fixed: S_0 is part of the certificate and is tested.
- D(U) had two definitions for U >= 19.3. Now the maximum.
- The C program was cross-checked at three fixed points only. Now at (1,0) and five random points in each run.
- The end of the search near U = 15.7 had to be labelled as numerical, and the relation to U = 12 stated.

## 4. Third review, and the fourth version

No mathematical error and no false certificate accepted. Points raised: with a wrong file first and a correct one second the last output line was ACCEPT; a missing gcc was
reported as an invalid certificate; two functions had the same name; several terms were not defined. All fixed. The estimates in the proofs did not change.

## 5. Where the search for pair functions stops, and first attempts to get further (all floating point)

- Search for beta: converges at U = 15.7, diverges at U = 15.6 (also in the reviewer's rerun).
- Hopping and singlets of one line bounded together on a small cluster (K = hopping, P_W = sum of singlet projectors near the charge with total weight W): largest
  eigenvalue about 4 + 0.40 W (3 x 3 sites) and 4 + 0.39 W (12 sites); the star bound gives 4 + 0.625 W. Not turned into a proof here.
- The same for the hops of an inserted pair with x fixed, 3 x 3 sites: no useful gain (0.700 instead of 0.707).
- Exact diagonalization of the chain operator on the 4 x 4 torus at U = 12 with at most one extra pair: lowest eigenvalue 1.94, against 0.03 from the scalar bounds
  used here. So the identity itself leaves room at U = 12; the loss is in the estimates. This is a finite, truncated calculation and proves nothing about U = 12.
- U = 12 was not reached.

## 6. From U = 15.8 to U = 15

- Idea 1: let the weight of a chain depend on the position of neighbouring pairs (link functions, Section 7 of the proof). With K_B = {|C|_inf <= 2} the search failed at U = 15.2. With K_B = {|C|_inf <= 3} and all pairs of contexts for
  |B|_inf <= 9 it converged at U = 15.1 with D = 0.50.
- Idea 2: hops against singlets. A first lemma treated one hop and the two stars at its ends (five to seven spins); it gave D = 0.48 at U = 15.0. The present Lemmas 8 and 9 treat the four directions of a hop together (four spins). They are simpler and give D = 0.71 at U = 15.0.
- Failed: a cluster of 12 or 20 sites around the charge for the singlets alone. The star bound is 6 to 9 percent above the exact value there; the gain was too small for the work.
- Worse in trial runs: a padding t = Q lambda without the factor m(B')/beta(B') (it costs too much when the hop shortens the pair vector); a range of Q for the four directions instead of one common Q; Q = 0.12 and Q = 0.18 instead of 0.14.
- Rejected certificates on the way: R0 = 24 and R0 = 40 (the table must reach the distance from which the tail C/|B|^4 alone satisfies the inequality; R0 = 64 is enough), a bound for the far region without the averaging over
  rotations (Section 8), unconverged tables with a few violated inequalities of size 1e-4.
- An error found in our own integer program and corrected before this version: one lower bound of sqrt2 was not a lower bound (too large by about 1e-15). Fixed; the bound is now passed separately.
- Convergence: near the smallest possible U the bound D behaves like the square root of the distance to it, and the iteration becomes slow. Found: D = 0.718, 0.585, 0.450 at U = 15, 14.96, 14.93 (Q = 0.14, K_B = {|C|_inf <= 3}); a run at U = 14.9 diverged.
  A straight line through D^2 reaches 0 near U = 14.89. U_1 = 15 was chosen because the bounds for |B|_inf > 200 are simple and lose about 1.2 of the slack, so D_1 of about 0.65 or more is needed.

Last commands of the search (floating point, one thread, about 10 to 15 s per step):

    ./search_links 7.5 1 64 90 10 start.bin  a.bin 0.5  2e-3 3e-4 0.14 6
    ./search_links 7.5 1 64 90 10 a.bin      b.bin 0.35 3e-3 3e-4 0.14 4
    python3 convert_links.py b.bin 15 7/10 1 cert_c.json 7/50

  start.bin is a table with R0 = 40 from the first lemma of idea 2 at the same U, made with an earlier version of the program and not kept in this package.

From the built-in start ("none") the program of this package reaches U = 15 in steps (63 iterations, about 15 minutes in all):

    ./search_links 9.5 1 64 90  3 none   s1.bin 0.35 2e-3 3e-4 0.14 1
    ./search_links 8.5 1 64 90 15 s1.bin s2.bin 0.35 2e-3 3e-4 0.14 3
    ./search_links 8.0 1 64 90 10 s2.bin s3.bin 0.35 2e-3 3e-4 0.14 3
    ./search_links 7.7 1 64 90 10 s3.bin s4.bin 0.35 2e-3 3e-4 0.14 4
    ./search_links 7.5 1 64 90 25 s4.bin s5.bin 0.35 3e-3 3e-4 0.14 4
    python3 convert_links.py s5.bin 15 7/10 1 cert_c.json 7/50

  The result is a different certificate for the same U_1 and D_1. check.py accepts it too (THEOREM 1 CERTIFIED; smallest relative slack 2.4e-3 in (C1) for |B|_inf <= 9).
  It is not included; `cert_c.json` in this package is the one from the first list of commands. Started directly at U = 15.6 the search diverged, so the steps in U are needed.

Tests of the new part (floating point, `test_delta.py` and `test_reduction.py`):

- Lemma 9 with Delta > 0: in 450 cases (stars, octahedron, K_{4,4}, tori L = 4 and 5; chains that touch themselves) the operator inequality of the proof holds; smallest slack 5.2e-7 relative to the diagonal.
  Without Delta it fails in 366 of them, and up to 97 percent of Delta is needed. The matrices are restricted to finite sets of chains and to states with all other sites singly occupied.
- Proposition 11 and Section 8: for 1596 random chains on tori L = 4, 5, 6, 7, 10 the directly computed cost is larger than the lower bound from the certificate, by at least 0.0063. For 40229 random pair vectors
  and contexts on Z^2 the reduced slack is never larger than the direct one. If the stars outside the window are left out on purpose, both comparisons fail.

## 7. Fourth review (U >= 15), and the present version

The reviewer derived Lemmas 8, 9 and 10, Proposition 11 and the reduction in Section 8 again and found no error in the theorem. A separate program of the reviewer recomputed the 3.9 million inequalities of the link certificate in
floating point: none is violated, and the minima are the same. About 7000 of them, among them the 2000 with the smallest slacks, were also recomputed exactly. Of 45 altered files none was certified. One of them, with D_1 = 71/100, is a valid
certificate for a slightly larger gap and was accepted as such; the exit status was still 1, because Theorem 1 requires the certificate with D_1 = 7/10. Points raised:

- A real error in `ctx.c`, which our certificate does not reach: four tests for overflow of 64-bit numbers were too weak (they allowed x < 2^64, but sqrt2 x must stay below 2^64), and one product had no test. With beta and C multiplied by 2.6
  the inequality (C2) for the empty context passed, although it is violated by about 5. The file as a whole was still rejected. Fixed.
- After this we went through all integer products of `ctx.c`, `conv.c` and `check.py`. We found the same error in one more place: with phi = -16, the largest size allowed, and G = 1 for one link, the term with phi in the
  inequality for |B|_inf > 200 lost 2^64 and the program computed the slack -0.035 instead of about -25. This file was rejected too.
  Now all inputs of `ctx.c` have a tested range, the tests before each product are strict, and in addition every rounded product reports a result that does not fit into 64 bits.
  `conv.c` and `check.py` did not need a change: the test 10 max(beta) sum(beta) < 2^128 in the scaled integers covers the sums of `conv.c`, and `check.py` uses integers of any size.
- Three new cases in `test_checker.py`: the two above, where the output line of the single inequality is tested and not only the verdict for the whole file, and one with numbers outside the range of `ctx.c`.
- The text did not say that the near part of the sums in Section 8 goes up to K = 64 (40 in Section 5), and Q denoted both the charge operator and a parameter. The charge operator is now called Qc.
- `test_links.py` has Delta > 0 for two chains only. `test_delta.py` was added for this, and `test_reduction.py` for Section 8, which had no test program.

The proof is the same as in the reviewed version, except for the name Qc, the remark on K and the last table in Section 10. The certificates and all numbers in the output of the checker are the same, except for the points B of the cross-check, which are random.
The reviewer also checked these changes and found no error; all 3,924,742 slacks agree bit by bit with those of the reviewed version.

## 8. Commands and results of this version

    python3 check.py cert_a.json cert_b.json cert_c.json      THEOREM 1 CERTIFIED, exit status 0, about 3 minutes
    python3 test_checker.py                                   28 wrong certificates and the wrong calls behave as required, about 45 minutes
    python3 test_lemmas.py                                    all inequalities hold on the small graphs, about 3 minutes
    python3 test_links.py                                     all inequalities hold, about 3 minutes
    python3 test_delta.py                                     inequality of Lemma 9 holds in all 450 cases, about 18 minutes
    python3 test_reduction.py                                 all comparisons hold, about 2 minutes
    python3 search_beta.py 79/5 4121/1250 1/2 40 66 3e-4 a.json
    python3 search_beta.py 193/10 1943/1250 1/250 12 40 1e-5 b.json
                                                  about 1 minute and a few seconds; both outputs are accepted with check.py --other

    U_0 = 15.8: S <= 3.296733588, D >= 0.819813112, smallest relative slack 2.853e-3 at B = (35,35)
    U_0 = 19.3: S <= 1.554364272, D >= 4.277982966, smallest relative slack 1.946e-4 at B = (11,11)
    U_1 = 15:   D_1 = 0.7, smallest relative slacks 8.2e-4 in (C1) for |B|_inf <= 9, 1.8e-2 in (C2), 4.1e-3 and 0.12 in inequality (2)

- 2026-12-23, after the proof, the certificates and the reviews were finished: issue #5421 (accepted the same day, U >= 15.2) was found in a last search for new submissions. README.md now compares with it. Nothing in the proof or the programs was changed.
