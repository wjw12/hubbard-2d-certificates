# Work log (23 December 2026)

All reviews mentioned here were made by a separate AI agent with its own programs, not by a human expert.

Floating-point values unless marked "certified". Energies per site, U = 8, density 7/8.

## Upper bound
- SU(2) DMRG (block2), open strips, one core. 8x4, 28 electrons: −0.63273, −0.65788, −0.66470 at 100, 200, 400 multiplets.
- 32x4, 112 electrons from a random start: −0.62166, −0.64285, −0.65841, −0.66624 at 60, 120, 240, 400. It is stuck in a poor charge pattern and hardly better than the short strip. Abandoned.
- Start from the product of short strips: 16x4 from two 8x4 states gives −0.67116 at 200 and −0.67758 at 400 multiplets; 32x4 from two 16x4 states gives −0.68387 at 400 multiplets. Much better at the same cost.
- First checker version failed (error bound grew by a factor 4 per site): entries rounded relative to their weight in the state destroy the left-canonical form. Fix: orthonormalise inside the checker before the state is declared fixed.
- Rounding the entries of the 8x4 state (400 multiplets) with step 1e-3, 3e-4, 1e-4, 1e-5 gives certified −0.654304, −0.662830, −0.664348, −0.664556 at 0.37, 0.55, 0.78, 1.31 MB.

- 32x4 at 600 multiplets: −0.68666 (2485 s in total on one core). Certified values against file size: 400 multiplets −0.682766 (2.9 MB), −0.683298 (3.3 MB); 600 multiplets −0.682366 (4.8 MB), −0.684430 (4.9 MB), −0.685485 (5.8 MB). Contraction 10 s and 40 s. Kept: 600 multiplets, 5.8 MB.
- Wider cluster for comparison, 8x6 with 42 electrons from a random start: −0.60145, −0.63334, −0.65738 at 100, 200, 400 multiplets. At equal size this is worse than width 4 (16x4: −0.67116 and −0.67758 at 200 and 400). 8x8 was not tried; the published −0.69928 needs far larger tensors than a file of a few MB can hold.
- Cutting a strip of length 32 into two of length 16 costs 0.81 (total energy, 400 multiplets). An infinitely long strip would therefore reach about −0.690 at 400 multiplets, before rounding.
- Two-site gates on the cuts between strips (proof.md, 2.1). Gain per site at tan(phi/2) = 0.07, 0.08, 0.09, 0.10: 0.01344, 0.01383, 0.01381, 0.01341. Two further rotations, into the odd combination |2,0> - |0,2> and the hop of a hole across the cut, give nothing; the hop of a doublon was not tested. Certified with tan(phi/2) = 17/200: −0.697250 instead of −0.683298 (400 multiplets) and −0.699354 instead of −0.685485 (600 multiplets) with the same files. The 8x4 state gives −0.678636 instead of −0.664348.

## Lower bound, cluster method
- Optimised weights (given): 2x3 −1.0859, 2x4 −1.0333, 3x3 −0.9668, 3x4 −0.92247. Certified: 2x3 −1.08620, 3x3 −0.96720.
- Other shapes, same terms: 10 sites (3x4 without two opposite corners) −0.9478, 11 sites (3x3 with two tips) −0.9380.
- 3x3 with more terms that cancel in the sum over translations: density terms at all distances −0.9658, all two-site terms (hopping, spin exchange, pair hopping, correlated hopping) −0.9465, all two-body terms on three sites −0.9385, all two-body terms −0.930. A 12-site cluster would then give about −0.89, still short of −0.867. The largest blocks at 12 sites have dimension about 78,000 after symmetry reduction and do not fit into 4 GB. Route dropped in favour of the next one.
- A 5-site star seemed to give −1.0226; this was an error (particle numbers 8 to 10 were not included in the minimum).

## Lower bound, sums of squares on the infinite lattice
- Moment problem with operators c, c†cc and conjugates (total spin 1/2), 1 and c†c (spin 0, 1), cc and c†c† (spin 0, 1); solved with a boundary-point (ADMM) method written for this purpose, on one core.
- First run gave −4.2: the sign of the double occupancy was wrong (c†_u c†_d c_u c_d = −n_u n_d). Fixed.
- Strings with length + spread ≤ 6 (Han's measure): −0.923. Operators c†cc with small internal spread but shifted from the origin are much more efficient: 241 of them (spread ≤ 1, within distance 3) give −0.9136, 1332 (spread ≤ 0, 1, 2 within distance 5, 4, 3) about −0.864.
- Identities ω([H,A]) = 0 for four-operator monomials A improve the 241-operator set from −0.9136 to −0.9083.
- Changes from other families, added to the 241-operator set: c†c†ccc +0.0013 to 0.0017, c†ccc-type pairs +0.0018, spin-0 and spin-1 c†c†cc +0.0009, ccc +0.0011, spin 3/2 c†cc about +0.001.
- The dual point of the solver has a residual that costs (7/16) times its 1-norm. Lowering the penalty parameter by 20 to 30 for the last iterations shrinks this cost from about 4e-3 to 1e-4.
- First version of the exact checker disagreed with the search code: terms with a repeated annihilation operator (zero by the Pauli principle) were not removed before the contraction step. Fixed in the checker, which now skips them.
- Full operator set (2,259 operators: 1957 c†cc with spread ≤ 0, 1, 2, 3 within distance 5, 4, 3, 2, plus small sets of the other families; 70,036 moments, 369 stationarity identities). First run on one core: 1000 iterations in 931 s, value −0.8524 but residual still costly (bound −0.882). Repeated with the large eigenvalue problems on the GPU: 1000 iterations in 451 s, then 400 iterations with the penalty lowered in three steps (about 300 s). Bound −0.85247 in floating point, −0.85250429 certified. Memory about 2 GB.
- Operator families added to a middle-sized set (Ec with spread ≤ 0, 1, 2 within distance 5, 3, 2; bound −0.87287): larger c†c†ccc set +0.0006, longer c†c products no gain (−0.0002, within solver error). The remaining tests of this kind were not run because the target was already passed.
- The dual value of the last run without the cost of the residual is −0.8521. We estimate from this that further iterations with the same operators would gain at most about 0.0004. A better bound needs more operators.

- Larger set (3,267 operators: 2965 c†cc with spread ≤ 0, 1, 2, 3 within distance 6, 5, 4, 2, the other families unchanged; 375 stationarity identities): after 1100 iterations (1126 s) the dual value was −0.84811 and still rising, against −0.8524 for the smaller set at the same stage. Memory reached the 4 GB limit. The run was then stopped because the target was already met; there is no certificate. We expect about −0.8485 from this set.

## Checks of the checkers
- `lower/test_sos_algebra.py`: 2000 random products of the final certificate evaluated in a quasi-free state with Wick's theorem directly and through the monomials of the checker agree to 1e-16. For the small certificate the whole identity (energy = squares + commutators + residual) holds in that state to 1e-15.
- Known cases: U = 0, density 7/8, bound −1.6358 (exact −1.60777); half filling, U = 8, bound −0.5953 and U = 4, bound −0.9445 (Monte Carlo literature about −0.525 and −0.860).
- `upper/test_upper.py`: state on 4x2 sites expanded to a vector and evaluated with explicit Jordan-Wigner matrices; agrees to 1e-9, the rounding of the printed bound.
- `upper/test_seam.py`: two stacked 2x3 clusters as an explicit 12-site vector, rotations and energy with fermion operators written separately; the energy change agrees with `check_upper_seam.py` to 4e-9 (rounding of the printed bound) for two angles.
- `test_reject.py`: 118 malformed and 19 altered files for the five checkers, and 51 cases with stored residues for `check_upper_exact_par.py`.
- Review of the four-site bound: a separately written program gives −0.708409811304 per site for the same state and gates, before the rounding radius; `check_upper_gates4.py` gives −0.708409811 with a radius of 1.0e-6.
- The review found that the first version of `check_sos.py` multiplied operator coefficients in 64-bit integers before testing the range: a file with a coefficient c, c² = −7 mod 2⁶⁴, was accepted with the false bound e ≥ 29.7. It also truncated fractional coordinates. The first version of `check_upper.py` truncated non-integer cluster sizes and electron numbers, and all checkers used assertions that `python -O` removes. All checkers now test type and range of every number before use. The values of the certificates did not change.
- `upper/test_exact.py`: the 4x2 integer state expanded to a vector of integers gives the same norm and energy as `check_upper_exact.py`, in all digits; the energy change by rotations agrees with an explicit 12-site vector for two angles.
- The second round of the review found two weaknesses that did not lead to a false bound. `check_sos.py` did not end when one pair of operators overfilled a small hash table; the table is now tested at every insertion. `check_upper.py` and `check_upper_seam.py` replaced a file with the zero state by another state in the orthonormalisation; such files are now rejected. Both cases are in `test_reject.py`.

## Four-site gates
- General orthogonal gates on two sites on each side of a cut, one per column (`proof_gates4.md`), optimised with the state held fixed. Floating-point energies per site: 32x4 (600 multiplets) −0.70798, −0.70832, −0.70838, −0.70840, −0.70841, −0.70841, −0.70841 after passes 1 to 7 of at most 20 quasi-Newton steps; 8x4 about −0.688 (not certified). Certified for 32x4: −0.708408785.
- First version of the checker used the largest radius of a density matrix for all its elements: error 4.6e-3 per cluster, bound −0.708373531. With a separate radius for each element the error is 1.3e-4.
- `upper/test_gates4.py`: random states and random gates on 1x4 and 2x4 clusters as explicit vectors of up to 3.4 million amplitudes; the three groups of terms agree with the checker to 5e-15. 17 malformed files rejected.
- Not tried: optimising the state for the energy with gates, gates that act on more than one column, a second layer of gates.

## Upper bound in exact arithmetic
- The 8x4 state (400 multiplets) with matrix elements rounded to integers over 2¹², evaluated modulo 39 primes below 2²² (norm 769 bits, proved bound 841 bits): e ≤ −0.664343162, and −0.678631374 with tan(phi/2) = 9/100. The double-precision checker gives −0.664348 and −0.678636 for the state in its own rounding.
- The 32x4 strip (600 multiplets) in the same way: the matrices of `x324_C600_1.4e-4.npz` rounded to integers over 2¹², largest entry 6270, 158 primes, 84 s per prime on a free core, 3.7 core-hours (4.9 on the busy machine where it ran). e ≤ −0.685478676, and −0.699347714 with tan(phi/2) = 17/200. The double-precision checkers give −0.685484795 and −0.699353774 for the state in its own rounding.
- The primes were computed in several processes and stored, one file per prime. The first version of the combining program had two weaknesses, both found by the review. A single altered energy residue was not recognised if the energy stayed plausible: on a small test state the program accepted −0.776017509 instead of −0.775976803. And a file set in which the energy residue was doubled for every prime was accepted with e ≤ −1.384826390. Now the reconstructed integers are tested against proved bounds, small states use additional primes, and a run that reads stored residues never reports a certified bound. The stored residues did not change; they were converted into one file, and the label with the version of the arithmetic was added in this step, because the first version did not write one. The functions that compute the residues are the same, character by character, in both versions.
- A separately written program recomputed 8 of the 158 primes and the reconstruction, with equal results. All 158 primes in one run of the new program with four processes: ACCEPTED, −0.699347714, equal to the combination of the stored residues.

## Other densities
- Open 16x4 strips with 64, 60, 52, 48, 32 electrons, each started from two 8x4 states (200 multiplets) and optimised at 200 and 400 multiplets; 2 to 12 minutes each on another machine. Certified values with and without rotations are in `bounds_density.json`. They are good, not best, values: at density 7/8 the same procedure gives −0.67758 before rounding, against −0.68666 for the 32x4 strip with 600 multiplets.

# 24 December 2026: strips with antiferromagnetic order (`strips/`)

Values without "certified" are floating-point estimates. All reviews were made by a separate AI agent.

## Before the Foundation's proof
- Infinite strips without order, SU(2) multiplets, plaquette gates: certified −0.704082 (width 4, 400 multiplets), −0.711717 (width 5, 500), −0.721646 (width 5, 1680; file of several hundred MB). Width 6 with 2000 multiplets: strip energy −0.708833, short of the limit −0.709 that we had fixed for going on; stopped. None of these files is included.
- A larger exact certificate of the lower bound gives −0.845086. It is weaker than the Foundation's −0.813065 and is not included.

## The new state
- Strips from the Foundation's Lean proof (−0.7213446); plaquette gates, optimisation in turn and the fixed-point argument from arXiv:2611.03241. Optimisation of infinite strips, cell of 4 columns with 14 electrons, conserved N_up and N_down, two-site gates and plaquette gates.
- Field on the edge rows h = 0.1, 0.3, 0.5 at 300 states: two-site gates −0.718405, −0.721600, −0.721141; plaquette gates −0.721441, −0.723726, −0.723220. The last state is `w4_m300.npz`, certified −0.723205.
- Strip in the field of its neighbours, computed from the gates: −0.724014 after one round, −0.724057 after two, both at 300 states.
- Other patterns at 200 states: a sign change that starts after the first row moves back to the middle and gives the same energy within 0.0001. No sign change and no exchange: −0.703427.
- More states, then new gates. The field at 800 states comes from the gates after the first round at 300 states, the field at 1200 to 2000 from the gates at 800. Of these files only the last one is included.

| states | strip alone | two-site gates | plaquette gates | certified | sweeps, time |
|---|---|---|---|---|---|
| 300 | −0.674023 | −0.721694 | −0.724057 | | |
| 800 | −0.681532 | −0.726853 | −0.729311 | −0.729293 | 4 at 500, 6 at 800; 16 min, 2 cores |
| 1200 | −0.683405 | −0.727831 | −0.730363 | −0.730343 | 3; 12 min, 4 cores |
| 1600 | −0.684238 | −0.728327 | −0.730871 | −0.730849 | 2; 21 min, 4 cores |
| 2000 | −0.684739 | −0.728617 | −0.731167 | **−0.731144** (`w4_m2000.npz`) | 3; 32 min, 4 cores |

- The gain from 1600 to 2000 states is 0.0003. The limit of many states is not reached.
- Density 1 (16 electrons per cell, no change of sign, no exchange), 300 states: −0.517674, −0.517736, −0.517730 after 0, 1, 2 rounds in the field of the neighbours; certified −0.517714 (`w4_n1_m300.npz`).
- Strips of width 6 (cell of 8 columns, 42 electrons, change of sign after the third row), 300 states, field h = 0.3 on the edge rows: −0.717703 with plaquette gates. Width 4 gives −0.723726 with the same number of states in the same field, so width 6 is 0.006 behind there. A comparison at 800 states was planned; it was stopped for lack of time and is not decided.

## Errors of this day
- **Order of the basis in the self-consistent runs.** TeNPy, the library for the matrix product states, sorts the basis of a site by charge and permutes dense operators that are added to it. Our operators were already in the sorted order, so the strip felt a wrong field, and the energies came out worse than without it. Found because the energy of the field did not agree with the value from the density matrices of the edges; after the correction they agree to 1e-12. The wrong runs were deleted. No certificate came from them.
- **Fixed point in single precision.** The density matrix at the end of a strip was stored in single precision; the error bound of the fixed point was needlessly large. Now double precision.
- **Text in the output of the first version of this folder.** The seven checking programs (`lower/check_lower.py`, `lower/check_sos.py`, `upper/check_upper.py`, `check_upper_seam.py`, `check_upper_gates4.py`, `check_upper_exact.py`, `check_upper_exact_par.py`) printed error messages with text from the certificate unchanged. A line break in this text could therefore produce a line "ACCEPTED: ..." in the output of a rejected file. This was possible in all seven: through an entry in the two lower-bound programs, through the type string of an array in all but `check_lower.py`, which reads no arrays. The exit code was 1 and the first line said REJECTED, so whoever tests the exit code was not misled. No bound changes.
- **The first correction of this was not enough.** It removed line breaks but let control characters of a terminal through; with them a terminal shows a clean ACCEPTED line. Found by the reviewing agent. Now everything outside printable ASCII is written as an escape sequence. New test: `test_messages.py`, 34 cases; the old programs fail in all of them.
- **NaN in `upper/check_upper_gates4.py`.** The test of the orthogonality of the gates took a maximum that drops a NaN. With three matrix kernels of the library, forged gates whose entries grow to about 1e160 in the five Newton steps passed this test. *Could the first version have accepted a wrong certificate in this way? No:*
  1. The gate a is tested to be finite before. The norm f = |a| is computed from squares, which are not negative, so f is a number or infinite, but not a NaN. Hence a NaN in the test comes from an element of aᵀa.
  2. An element of aᵀa with finite a is a NaN only if a partial sum of its products overflows. On the diagonal all products are positive, which gives infinity and no NaN. For columns i ≠ j the products have total size Σ_k |a_ki a_kj| ≤ ½ Σ_k (a_ki² + a_kj²) ≤ ½ |a|². An overflow therefore needs |a|² of almost twice the largest double number or more, and then the computed f is infinite.
  3. The error bound of the first group of terms contains f² with a positive factor and is added in every column, so the total error is infinite or a NaN and stays so.
  4. The last test before the verdict requires finite numbers: REJECTED, exit code 1. Four forged files ended there.

  So no wrong certificate could be accepted, and −0.708408785 stands. The protection was an accident of the error formula, not the test meant for it. Each gate is now tested on its own.
- **Drafts of `check_strips.py`.** The reviewing agent made an early version accept a forged gate with entries of 1e160, for the same reason. Repaired before any number was published: every maximum keeps a NaN, entries of a gate are limited to 1.01, all final numbers must be finite.
- **A test that tested nothing.** One case of `strips/test_altered.py` set a label to the value that it already had; the program rightly accepted the unchanged file. Corrected.
- **Credit.** Drafts of the texts gave plaquette gates and the optimisation in the field of the neighbours as our own additions. Both are in arXiv:2611.03241, and so are the fixed-point argument and the rounding analysis in double precision. Found by the reviewing agent; the texts now say so. The same drafts called the SU(2) version of our program an independent program and gave a wrong old bound at density 1 (−0.480223122, from an exact certificate in another folder; this folder had −0.480266022).
- **A test program that could not fail.** In the test of altered files for the larger lower-bound certificate (−0.845086, not in this folder) the statement that counts the unexpected cases stood behind a comment sign, so the program always ended with "all as expected". Found by the reviewing agent. The results printed case by case were right, and the corrected program gives no unexpected case. After this the four test programs that judge verdicts (`test_reject.py`, `test_messages.py`, `strips/test_altered.py` and the corrected one) were run against false checkers that accept everything: all four fail with exit code 1, as they should.
- The checking program of the same larger certificate ended with an error message of Python instead of REJECTED for some broken headers (exit code 1 in both cases). Corrected.
- The programs of `upper/` and `lower/` were run again after the corrections; `check_output.txt` has the output of the corrected versions.

## Review of this day
All by one separate AI agent with its own programs.

| Object | What was done | Result |
|---|---|---|
| `strips/check_strips.py`, `strips/proof.md` | proof read; own contraction of `w4_m300.npz` and of the certificates with 800, 1200 and 2000 states; exchange of the spins on an exact 12-site state; forged files | accepted after the corrections above; own values −0.729310617228 (800 states), −0.730362611196 (1200) and −0.731167071441 (2000) |
| the same at density 1 (`strips/check_strips_density.py`) | own contraction of `w4_n1_m300.npz`; small states at densities 8/16, 14/16 and 16/16, rejection of 6/16 and 17/16; the constant for the density error for general density, max(1.63/ν, 9.63/(2 − ν)) ≤ 9.63, is the reviewer's derivation | accepted; own value −0.517730220497 |
| the seven programs of the first version | forged text in entries and type strings, read line by line and as a terminal shows it | two rounds of corrections, then no finding; the argument on the NaN was reached independently and tested with forged files |
| test programs | read and run | the test that could not fail |
