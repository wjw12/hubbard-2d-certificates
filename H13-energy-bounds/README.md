# Certified bounds on the ground-state energy of the square-lattice Hubbard model at U = 8, density 7/8

**Result.** Let e(7/8) be the ground-state energy per site of the infinite square-lattice Hubbard model

H = −Σ_{⟨ij⟩σ} (c†_iσ c_jσ + h.c.) + 8 Σ_i n_i↑ n_i↓ (t = 1, U = 8, no next-nearest-neighbour hopping, no chemical potential),

at 7/8 electron per site, defined as the thermodynamic limit of fixed-number ground-state energies. Then

**e(7/8) ≤ −0.731144.**

A program computes this number from a file of 26 MB in double precision, with a proved bound on every rounding error. It is not checked in exact arithmetic or in Lean.

| Upper bound | Source | Arithmetic |
|---|---|---|
| −0.708408785 | first version of this folder (issue #5660) | double precision with a proved error bound |
| −0.7213446 | Lean proof of the OpenRSI Foundation [1] | exact, checked by Lean |
| **−0.731144** | this version, folder `strips/` | double precision with a proved error bound |

The best lower bound is not ours: the Foundation's Lean proof [2] gives e(7/8) ≥ −0.813065. Together: **−0.813065 ≤ e(7/8) ≤ −0.731144**, a window of width 0.0819 instead of 0.0917. Our own lower bound, −0.85250429 in exact arithmetic, stays in the folder as an independent check.

## The new upper bound

No part of the construction is new by itself.

*From the Foundation's Lean proof [1]:*
- strips of width 4 with antiferromagnetic order that changes its sign between the second and the third row, where the electron density is lower;
- a cell of 4 columns with 7 + 7 electrons, and matrix product states with the labels (N_up, N_down);
- the two spin directions exchanged in every second strip, so that the order continues across the seams;
- orthogonal gates across the seams that conserve both electron numbers. The proof uses gates on two sites; its notes report that gates on three or four sites gained less than 0.005.

*From Chadha et al., arXiv:2611.03241 [3], who use it for the Heisenberg and XXZ models:*
- infinitely long strips of matrix product states joined by a circuit of orthogonal gates, with gates on 2×2 plaquettes across the seam (they add a second layer of gates on 2×4 sites);
- strip and gates optimised in turn, the strip in the effective Hamiltonian that the gates and the neighbouring strips produce;
- the argument that replaces an exact fixed point: if one cell changes the boundary state σ by at most δ in the trace norm, k cells change it by at most kδ (Eq. A16), so long finite segments can be evaluated with one cell;
- evaluation in double precision with explicit bounds on the rounding errors.

*Ours:* the combination of these parts for block H13, 2000 states on a bond instead of 292, the error analysis of our program (`strips/proof.md`), and the number. The certified state consists of segments of 160000 cells. The Foundation's proof is exact, ours is not.

| Certificate in `strips/` | states | with two-site gates (estimate) | with plaquette gates (value) | certified | time, memory |
|---|---|---|---|---|---|
| `w4_m300.npz` | 300 | −0.721141 | −0.723220 | **≤ −0.723205** | 22 s, 0.2 GB |
| `w4_m2000.npz` | 2000 | −0.728617 | −0.731167 | **≤ −0.731144** | 4 min, 0.9 GB |

The strip of `w4_m300.npz` was optimised only in a staggered field on its two edge rows, not in the field of its neighbours. The Foundation's notes estimate −0.72149 at 292 states and −0.72371 at 394 states for two-site gates.

**Density 1.** Strips without the change of sign and without the exchange, 300 states, give **e(1) ≤ −0.517714** (`strips/w4_n1_m300.npz`, value −0.517730). The first version of this folder had −0.480266022; the Monte Carlo literature has about −0.525. The program `strips/check_strips_density.py` differs from `check_strips.py` in the density condition and in the printed text only; section 3 of `strips/proof.md` covers both.

## All certificates

| Bound | Method | Certificate | Checker | Time (1 thread) |
|---|---|---|---|---|
| e ≤ −0.731144 | strips of width 4 with antiferromagnetic order in segments of 160000 cells, 2000 states, plaquette gates | `strips/w4_m2000.npz` | `strips/check_strips.py` | 4 min |
| e ≤ −0.723205 | strips of width 4 with antiferromagnetic order in segments of 160000 cells, 300 states, plaquette gates | `strips/w4_m300.npz` | `strips/check_strips.py` | 22 s |
| e ≤ −0.708408785 | product of matrix product states on open 32×4 strips with 112 electrons, four-site gates on the cuts between strips | `upper/x324_C600_1.4e-4.npz`, `upper/x324_C600_gates4.npz` | `upper/check_upper_gates4.py` | 5 to 20 min |
| e ≤ −0.699353774 | the same product with two-site rotations instead | `upper/x324_C600_1.4e-4.npz`, tan(φ/2) = 17/200 | `upper/check_upper_seam.py` | 1 to 3 min |
| e ≤ −0.685484795 | the same product without gates | `upper/x324_C600_1.4e-4.npz` | `upper/check_upper.py` | 1 min |
| e ≤ −0.699347714, exact arithmetic | product of open 32×4 strips with 112 electrons, integer matrices, with two-site rotations | `upper/x324_C600_int.npz`, tan(φ/2) = 17/200 | `upper/check_upper_exact_par.py` with `all` | 3.7 to 4.7 core-hours in total, any number of processes |
| e ≤ −0.685478676, exact arithmetic | the same without rotations | `upper/x324_C600_int.npz` | the same run | |
| e ≤ −0.678631374, exact arithmetic | product of open 8×4 clusters with 28 electrons, integer matrices, with two-site rotations | `upper/m84_int.npz`, tan(φ/2) = 9/100 | `upper/check_upper_exact.py` | 2 to 6 min for the complete computation |
| e ≤ −0.664343162, exact arithmetic | the same without rotations | `upper/m84_int.npz` | `upper/check_upper_exact.py` | 1 to 3 min |
| e ≤ −0.662830274 | product of open 8×4 clusters with 28 electrons (small example) | `upper/m84_3e-4.npz` | `upper/check_upper.py` | 5 s |
| e ≥ −0.85250429 | sums of squares on the infinite lattice, 598 squares | `lower/sos_cert.npz` | `lower/check_sos.py` | 40 s |
| e ≥ −0.90935145 | the same, small set, 144 squares | `lower/sos_small_cert.npz` | `lower/check_sos.py` | 7 s |
| e ≥ −8113467/8388608 = −0.96720 | open 3×3 cluster with optimised weights | `lower/c33.json` | `lower/check_lower.py` | 90 s |

The residues of the computation are stored in `upper/x324_C600_int_residues.npz`. `check_upper_exact_par.py` has three modes:

- `all` computes every residue in one run and reads no stored one. Only this mode prints ACCEPTED and ends with exit code 0.
- `combine` puts the stored residues together in 8 seconds and tests the result. This is not a proof for a reader who does not trust the file. It prints COMBINED FROM STORED RESIDUES, NOT RECOMPUTED BY THIS RUN and ends with exit code 3.
- `verify` recomputes chosen or random primes, 80 to 140 seconds each, and compares them with the file. It says how many of the 158 primes it has recomputed. Exit code 3, or 1 if a residue differs.

The bound −0.699347714 was computed in one run of `all` with four processes; the output is in `check_output.txt`. The stored residues are from a run of a previous version of this program with the same arithmetic; the run of `all` gave the same residues. A separately written program recomputed 8 of the 158 primes and found the same residues. `upper/x324_C600_int_result.json` has the norm, the energy and the bounds as exact fractions.

`bounds.json` holds the numbers in machine-readable form. `bounds_density.json` has upper bounds at other densities, from open 16×4 strips.

## What is proved, certified and only numerical

- Proved in `proof.md`, `proof_gates4.md` and `strips/proof.md`: the tiling inequality with and without gates, the cluster inequality, the sum-of-squares inequality and the rounding bounds.
- Certified by a program: the numbers in the table. For −0.699347714 and −0.685478676 the certificate is the run of `all`; the stored residues alone certify nothing. The checkers do not import search code and compute the bound themselves. Those in `upper/` and `lower/` accept only integers of fixed type and range; the one in `strips/` also reads real numbers for the scales, the gates and the density matrix, and no bound depends on their being correct.
- Tested, not proved: `test_reject.py` feeds the checkers 118 malformed files (for example coefficients that overflow 64-bit integers, fractional coordinates, NaN, repeated blocks, negative sizes), which were all rejected, and 19 well-formed files with altered content, which were rejected or gave a weaker bound. It also runs 51 cases with stored residues: damaged files were rejected, and files with consistently forged residues never led to ACCEPTED. In an earlier version they did: a review by a separate AI agent doubled the energy residue for every prime, and the program accepted −1.384826390. The stored residues here were not affected. `upper/test_gates4.py` does the same for the four-site checker with 17 malformed files. An earlier version of `check_sos.py` accepted a forged file with an overflowing coefficient; the review found this. The certificates here were not affected.
- `strips/test_altered.py` changes a certificate of `strips/` in 47 ways: every file was rejected or gave a bound that is not better. `test_messages.py` tests that text in a file cannot imitate a verdict (see `log.md`, 24 December). A strip without order (file not included) gives the same energy in `check_strips.py` and in the SU(2) version of the same program, −0.704093503; the two versions share most of their code, so this tests the labels and not the method. The independent test is the contraction of the reviewing agent, see the next point.
- Review of `strips/`: a second AI agent read the proof and the program, computed the energies of the certificates with 300, 800, 1200 and 2000 states and at density 1 with its own contraction (−0.731167071441 for 2000 states, −0.517730220497 at density 1; the files with 800 and 1200 states are not in this folder), tested the exchange of the spins on an exact 12-site state, and tried to make the program accept wrong input. No human expert has reviewed this folder.
- Only numerical: the optimisation that produced the files, and the statements about other clusters and operator sets in `log.md`. No bound depends on them.

## Relation to earlier work

- *Cluster lower bound.* The method is usually credited to Anderson, Phys. Rev. 83, 1260 (1951), https://doi.org/10.1103/PhysRev.83.1260; that paper was not accessible to us and we did not read it. It was applied to the two-dimensional Hubbard model by Valenti, Stolze and Hirschfeld, Phys. Rev. B 43, 13743 (1991), at arbitrary filling, by Valenti, Hirschfeld and Anglès d'Auriac, Phys. Rev. B 44, 3995 (1991), and by Valenti, Gros, Hirschfeld and Stephan, Phys. Rev. B 44, 13203 (1991), who combine upper and lower bounds. The first paper also has a second type of bound, from a decomposition into the two spin species and results for the spinless Falicov–Kimball model. Only the abstracts of the three papers were available to us, so we did not compare numbers with their tables. Uniform weights on the 3×3 cluster give −1.0310. Neither the method nor nonuniform weights are new: the abstract of the last paper already proposes nonuniform clusters. We claim only the particular weights used here and the exact certificate.
- *Sum-of-squares lower bound.* Han, arXiv:2006.06002, introduced this approach for lattice models and reports −0.867 for this density and U from floating-point semidefinite programming (Table 2). We found no exactly checked certificate there. The use of [H,A] and of symmetries is his; full spin-rotation symmetry was used for the one-dimensional model by Scheer, Phys. Rev. Lett. 136, 246501 (2026). We claim the operator set used here (three-fermion operators with small internal spread but large displacement), the resulting value, and the exact certificate. Reduced-density-matrix calculations such as Anderson et al., arXiv:1207.4847, treat the 4×4 torus and do not bound the infinite lattice.
- *Earlier exact certificate.* The only one we found for this density and U is −1.1596 (K. Henry, Zenodo, doi:10.5281/zenodo.25526038, December 2026).
- *Upper bound with strips and gates.* See "The new upper bound" for what comes from [1] and from arXiv:2611.03241. The notes of [1] quote numerical estimates of e(7/8) between −0.755 and −0.77; they are not bounds.
- *Earlier upper bounds.* Liu et al., arXiv:2502.13454, Table II, give energies per site of open clusters at this density: −0.68537 for 16×4 from the density matrix renormalisation group, and −0.69928(3) for 8×8 from a projected entangled pair state, sampled by Monte Carlo with a statistical error. By the tiling argument these suggest upper bounds of this size, but they are not certified, and a sampled energy is not a bound. Rigorous upper bounds away from half filling exist in principle: any variational energy that is evaluated without sampling error gives one, and the abstract of Phys. Rev. B 44, 13203 announces variational upper bounds for the doped model. We could read only the abstracts of these papers. Before the Foundation's proof we did not find a published certified value at this density and U. Dressing a product state by local gates is a standard idea; we do not claim it as new.

## Limits

- The upper bound is 0.024 to 0.039 above the numerical estimates, the lower bound 0.04 to 0.06 below them. The window is too wide to decide between competing ordered states, whose energies differ by 0.01 or less. That the trial state has antiferromagnetic order says nothing about the order of the ground state.
- We did not reach the limit of many states for strips of width 4, and we have no certified result for wider strips that is better.
- The sum-of-squares bound holds for any state with the symmetries and the eigenstate property used. It says nothing about the order of the ground state.
- The best upper bound is not checked in exact arithmetic. Our best exact one is −0.699347714; the Foundation's, −0.7213446, is better. The upper bounds without the mark "exact arithmetic" use a rounding theorem that assumes IEEE 754 double precision.
- All checkers assume conventional (not Strassen-type) matrix multiplication in the linear algebra library. The exact checkers need it too: they multiply integer matrices in double precision, and the proof that all numbers stay below 2⁵³ counts the partial sums of the conventional algorithm. OpenBLAS and MKL use the conventional algorithm.
- The lower-bound checkers and the exact upper-bound checkers rely on the correctness of Python, NumPy and Numba integer arithmetic, and on exact double-precision arithmetic for integers below 2⁵³.

## Reproduce

Python 3.12 with numpy, scipy, numba and sympy. Set `OMP_NUM_THREADS=1`. Run from this directory; `check_output.txt` has the output of all commands. The two commands with stored residues end with exit code 3 by design, all others with 0.

```
python strips/check_strips.py strips/w4_m300.npz
python strips/check_strips.py strips/w4_m2000.npz
python strips/test_altered.py strips/w4_m300.npz                                 # altered and malformed files
python strips/check_strips_density.py strips/w4_n1_m300.npz
python test_messages.py                                               # text in a file cannot imitate a verdict
python upper/check_upper.py upper/x324_C600_1.4e-4.npz
python upper/check_upper_seam.py upper/x324_C600_1.4e-4.npz 17 200
python upper/check_upper_gates4.py upper/x324_C600_1.4e-4.npz upper/x324_C600_gates4.npz
python upper/check_upper.py upper/m84_3e-4.npz
python upper/check_upper_exact.py upper/m84_int.npz
python upper/check_upper_exact.py upper/m84_int.npz 9 100
python upper/check_upper_exact_par.py upper/x324_C600_int.npz 17 200 combine upper/x324_C600_int_residues.npz             # 8 s, exit code 3
python upper/check_upper_exact_par.py upper/x324_C600_int.npz 17 200 verify upper/x324_C600_int_residues.npz 1 random:1   # 80 to 140 s, exit code 3
python lower/check_sos.py lower/sos_cert.npz
python lower/check_sos.py lower/sos_small_cert.npz
python lower/check_lower.py lower/c33.json
python lower/test_sos_algebra.py lower/sos_small_cert.npz 300 full    # operator algebra against a separate evaluation in a quasi-free state
python lower/check_sos.py lower/sos_free_cert.npz                     # U = 0: bound -1.63581, exact value -1.60777
python upper/test_upper.py upper/m42.npz                              # contraction against explicit matrices
python upper/test_seam.py upper/m23.npz 9 100                         # rotations against an explicit 12-site vector
python upper/test_exact.py                                            # exact checker against integer vectors of 8 sites, and 12 sites with rotations
python upper/test_gates4.py                                           # four-site gates against explicit vectors, and malformed files
python test_reject.py                                                 # malformed and altered files
python density/make_table.py                                          # bounds at other densities, rewrites bounds_density.json
```

The complete computation of the exact bound −0.699347714, here with 4 processes (3.7 to 4.7 core-hours, about 1 GB of memory per process):

```
python upper/check_upper_exact_par.py upper/x324_C600_int.npz 17 200 all 4
```

To recompute particular primes, give them in place of `random:1`, for example `4194301,4193869`; the number before it is the number of processes.

The search codes are `dmrg.py`, `upper/tile_init.py`, `upper/export_mps.py` (need block2), `upper/make_exact.py`, `lower/make_cert.py`, and `sdp/` (`gen.cpp`, `build.py`, `comm.py`, `solve.py`, `t1.py` to `t5.py`, `final.py`). The programs that optimised the strips of `strips/` (with TeNPy) are not in this folder; section 7 of `strips/proof.md` describes the method. None of these programs is needed for the checks. The failures are in `log.md`.

[1] https://github.com/OpenRSI-Foundation/hubbard-2d-lean, folder `H13-energy-upper`. [2] The same, folder `H13-energy-lower`. [3] N. Chadha, T. Wang, P. A. Nosov et al., "Establishing Néel order in the square-lattice antiferromagnetic Heisenberg model: a bootstrap proof", https://arxiv.org/abs/2611.03241.
