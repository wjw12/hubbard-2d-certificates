# Certified two-sided bounds on the ground-state energy of the square-lattice Hubbard model at U = 8, density 7/8

**Result.** Let e(7/8) be the ground-state energy per site of the infinite square-lattice Hubbard model

H = −Σ_{⟨ij⟩σ} (c†_iσ c_jσ + h.c.) + 8 Σ_i n_i↑ n_i↓ (t = 1, U = 8, no next-nearest-neighbour hopping, no chemical potential),

at 7/8 electron per site, defined as the thermodynamic limit of fixed-number ground-state energies. Then

**−0.85250429 ≤ e(7/8) ≤ −0.708408785.**

The lower bound is checked with exact integer and rational arithmetic, the upper bound in double precision with a proved error bound. This is the strongest upper bound here, but not a strictly exact one. In exact integer arithmetic we have **e(7/8) ≤ −0.699347714**, so −0.85250429 ≤ e(7/8) ≤ −0.699347714 holds without any floating-point error estimate. The computation takes 3.7 core-hours; the exact bound −0.678631374 from a smaller cluster can be recomputed completely in 2 to 6 minutes. The trial state of the upper bound is a product of cluster states with orthogonal four-site gates on the cuts between the clusters. Two simpler states use the same cluster state: two-site rotations on the cuts give −0.699353774, and the product without gates gives −0.685484795. `proof.md` has the statements and proofs, and `proof_gates4.md` those for the four-site gates.

| Bound | Method | Certificate | Checker | Time (1 thread) |
|---|---|---|---|---|
| e ≤ −0.708408785 | product of matrix product states on open 32×4 strips with 112 electrons, four-site gates on the cuts between strips | `upper/x324_C600_1.4e-4.npz`, `upper/x324_C600_gates4.npz` | `upper/check_upper_gates4.py` | 5 to 20 min |
| e ≤ −0.699353774 | the same product with two-site rotations instead | `upper/x324_C600_1.4e-4.npz`, tan(φ/2) = 17/200 | `upper/check_upper_seam.py` | 1 to 3 min |
| e ≤ −0.685484795 | the same product without gates | `upper/x324_C600_1.4e-4.npz` | `upper/check_upper.py` | 1 min |
| e ≤ −0.699347714, exact arithmetic | product of open 32×4 strips with 112 electrons, integer matrices, with two-site rotations | `upper/x324_C600_int.npz`, tan(φ/2) = 17/200 | `upper/check_upper_exact_par.py` with `all` | 3.7 core-hours in total on free cores, any number of processes |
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

The bound was computed in one run of `all` with four processes; the output is in `check_output.txt`. The stored residues are from a run of a previous version of this program with the same arithmetic; the run of `all` gave the same residues. A separately written program recomputed 8 of the 158 primes and found the same residues. `upper/x324_C600_int_result.json` has the norm, the energy and the bounds as exact fractions.

`bounds.json` holds the numbers in machine-readable form. `bounds_density.json` has upper bounds at other densities, from open 16×4 strips.

## What is proved, certified and only numerical

- Proved in `proof.md` and `proof_gates4.md`: the tiling inequality with and without gates, the cluster inequality, the sum-of-squares inequality and the rounding bounds.
- Certified by a program: the numbers in the table. For −0.699347714 and −0.685478676 the certificate is the run of `all`; the stored residues alone certify nothing. The checkers do not import search code. They accept only integers of fixed type and range as input and compute the bound themselves.
- Tested, not proved: `test_reject.py` feeds the checkers 118 malformed files (for example coefficients that overflow 64-bit integers, fractional coordinates, NaN, repeated blocks, negative sizes), which were all rejected, and 19 well-formed files with altered content, which were rejected or gave a weaker bound. It also runs 51 cases with stored residues: damaged files were rejected, and files with consistently forged residues never led to ACCEPTED. In an earlier version they did: a review by a separate AI agent doubled the energy residue for every prime, and the program accepted −1.384826390. The stored residues here were not affected. `upper/test_gates4.py` does the same for the four-site checker with 17 malformed files. An earlier version of `check_sos.py` accepted a forged file with an overflowing coefficient; the review found this. The certificates here were not affected.
- Only numerical: the optimisation that produced the files, and the statements about other clusters and operator sets in `log.md`. No bound depends on them.

## Relation to earlier work

- *Cluster lower bound.* The method is usually credited to Anderson, Phys. Rev. 83, 1260 (1951), https://doi.org/10.1103/PhysRev.83.1260; that paper was not accessible to us and we did not read it. It was applied to the two-dimensional Hubbard model by Valenti, Stolze and Hirschfeld, Phys. Rev. B 43, 13743 (1991), at arbitrary filling, by Valenti, Hirschfeld and Anglès d'Auriac, Phys. Rev. B 44, 3995 (1991), and by Valenti, Gros, Hirschfeld and Stephan, Phys. Rev. B 44, 13203 (1991), who combine upper and lower bounds. The first paper also has a second type of bound, from a decomposition into the two spin species and results for the spinless Falicov–Kimball model. Only the abstracts of the three papers were available to us, so we did not compare numbers with their tables. Uniform weights on the 3×3 cluster give −1.0310. Neither the method nor nonuniform weights are new: the abstract of the last paper already proposes nonuniform clusters. We claim only the particular weights used here and the exact certificate.
- *Sum-of-squares lower bound.* Han, arXiv:2006.06002, introduced this approach for lattice models and reports −0.867 for this density and U from floating-point semidefinite programming (Table 2). We found no exactly checked certificate there. The use of [H,A] and of symmetries is his; full spin-rotation symmetry was used for the one-dimensional model by Scheer, Phys. Rev. Lett. 136, 246501 (2026). We claim the operator set used here (three-fermion operators with small internal spread but large displacement), the resulting value, and the exact certificate. Reduced-density-matrix calculations such as Anderson et al., arXiv:1207.4847, treat the 4×4 torus and do not bound the infinite lattice.
- *Earlier exact certificate.* The only one we found for this density and U is −1.1596 (K. Henry, Zenodo, doi:10.5281/zenodo.25526038, December 2026).
- *Upper bound.* Liu et al., arXiv:2502.13454, Table II, give energies per site of open clusters at this density: −0.68537 for 16×4 from the density matrix renormalisation group, and −0.69928(3) for 8×8 from a projected entangled pair state, sampled by Monte Carlo with a statistical error. By the tiling argument these suggest upper bounds of this size, but they are not certified, and a sampled energy is not a bound. Rigorous upper bounds away from half filling exist in principle: any variational energy that is evaluated without sampling error gives one, and the abstract of Phys. Rev. B 44, 13203 announces variational upper bounds for the doped model. We could read only the abstracts of these papers. We did not find a published certified value at this density and U. Dressing a product state by local gates is a standard idea; we do not claim it as new.

## Limits

- The gap between the bounds is 0.144 (0.153 between the bounds in exact arithmetic). It is too wide to decide between competing ordered states, whose energies differ by 0.01 or less.
- The upper bound contains the energy cost of cutting the lattice into strips of width 4. Two-site rotations recover about 0.014 per site of it, four-site gates about 0.023. Longer strips and larger bond dimensions would lower the bound further; we did not converge either.
- The sum-of-squares bound holds for any state with the symmetries and the eigenstate property used. It says nothing about the order of the ground state.
- The best upper bound is not checked in exact arithmetic; it is lower than the best exact one by 0.009. The upper bounds without the mark "exact arithmetic" use a rounding theorem that assumes IEEE 754 double precision.
- All checkers assume conventional (not Strassen-type) matrix multiplication in the linear algebra library. The exact checkers need it too: they multiply integer matrices in double precision, and the proof that all numbers stay below 2⁵³ counts the partial sums of the conventional algorithm. OpenBLAS and MKL use the conventional algorithm.
- The lower-bound checkers and the exact upper-bound checkers rely on the correctness of Python, NumPy and Numba integer arithmetic, and on exact double-precision arithmetic for integers below 2⁵³.

## Reproduce

Python 3.12 with numpy, scipy, numba and sympy. Set `OMP_NUM_THREADS=1`. Run from this directory; `check_output.txt` has the output of all commands. The two commands with stored residues end with exit code 3 by design, all others with 0.

```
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

The complete computation of the exact bound −0.699347714, here with 4 processes (3.7 core-hours on free cores, 5.0 in our run on a busy machine, about 1 GB of memory per process):

```
python upper/check_upper_exact_par.py upper/x324_C600_int.npz 17 200 all 4
```

To recompute particular primes, give them in place of `random:1`, for example `4194301,4193869`; the number before it is the number of processes.

The search codes are `dmrg.py`, `upper/tile_init.py`, `upper/export_mps.py` (need block2), `upper/make_exact.py`, `lower/make_cert.py`, and `sdp/` (`gen.cpp`, `build.py`, `comm.py`, `solve.py`, `t1.py` to `t5.py`, `final.py`). They are not needed for the checks. The failures are in `log.md`.
