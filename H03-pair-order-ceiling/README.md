# A lower ceiling on uniform d-wave pair order at U = 8, density 7/8: A ≤ 0.21933

**Result.** In the square-lattice Hubbard model (t = 1, t' = 0, U = 8) at density 7/8 and zero temperature, for all ground states:

**A ≤ 0.21933.** The main energy input is e(7/8) ≤ −0.731144, computed in double precision with a proved bound of the rounding errors; the other energy bounds are exact.

The same certificates with exact energies only (the positivity of the matrices stays in double precision with a proved error bound, as for the first number):
- **A ≤ 0.22586** with e(7/8) ≤ −0.7213446, which the OpenRSI Foundation proved in Lean;
- **A ≤ 0.23985** with our own exact bound e(7/8) ≤ −0.699347714.

So none of the three is formally verified, and none is exact in every step.

This is an update of issue #5902 (A ≤ 0.24862 exact, 0.24469 with energies in double precision). This folder replaces that version, which stays available under the tag v3.

A = 2 limsup_L (sup P_L)^{1/2} on L×L tori with N_L electrons, N_L/L² → 7/8. P_L = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩, Δ_x the nearest-neighbour d-wave singlet pair operator with the prefactor 1/(4√2). The supremum is over **all** ground states with N_L electrons: any spin, any momentum, any mixture. The same number bounds 2|φ(Δ_0)| for every translation-invariant ground state φ of the infinite lattice at this density.

| bound for the same quantity | value | method |
|---|---|---|
| density alone (problem page) | 0.573 | |
| #5902 | 0.24862, 0.24469 | local sums of squares, relations with the Hamiltonian |
| OpenRSI Foundation, Lean proof (hubbard-2d-lean, H03), the listed bound before #6760 | 0.2345 | formal proof in Lean, state built from D^kψ |
| #6760 (fykuang02), accepted, the listed bound so far | 0.230496 | integer and rational arithmetic; the Foundation's reduction and energy, strip data of #5660, 24 local operators at 11 values of μ |
| **this work** | **0.21933** | all translates of local operators, one matrix per momentum |
| numerical estimate (problem page) | 0.077 | |

## What is new
1. **Plane waves instead of local operators.** Every operator enters with all its translates, with kernels that are positive at every momentum. A window in real space turns positivity on a finite grid of momenta into a theorem for the infinite lattice. Operators of charge −3 to +3 share one matrix, because a paired state mixes them (`proof.md`, Sections 3 to 6).
2. **Products linked at long distance.** The kernels of an operator and its particle-hole partner may have equal long tails, which cancel exactly. The sign of this cancellation depends on the charge; Section 6 proves it for a paired state.
3. **One state.** The ground states of the tori give one translation-invariant state with density exactly 7/8, energy e(7/8) and the full pair order (Section 1). So no average over components with different densities is needed.
4. **Better energies** at densities 7/8 and 3/4 (next section).

Compared with #5902 the operators reach further: 44 odd operator types of spread 1 near the ends of the window of μ, 100 of spread 1 with five-fermion operators for 1/2 ≤ μ ≤ 4/5, 288 of spread 2 for 3/4 ≤ μ ≤ 47/20, among them products of three annihilators and of five fermion operators.

## What it rests on

The ceiling is an explicit function of energy bounds of the infinite lattice. A family of certificates gives λF ≤ e_up(n') − μ(n' − 7/8) − c(μ) for every μ in the window; the certificates contain no energy.

The certificate of the bound at 7/8 used for 0.21933 is not copied here. It belongs to issue [#7031](https://github.com/OpenRSI-Foundation/physics-commons/issues/7031) and is in the folder [`H13-energy-bounds`](https://github.com/wjw12/hubbard-2d-certificates/tree/v7/H13-energy-bounds) of this repository; its command runs there. All other commands of the table run in `energy/`.

| bound | proof: file, command | where |
|---|---|---|
| e(7/8) ≤ −0.731144, used for 0.21933 | `python strips/check_strips.py strips/w4_m2000.npz` prints `PROVED: energy per site at density 7/8 <= -0.731144`; double precision with a proved error bound | #7031, [`H13-energy-bounds/strips`](https://github.com/wjw12/hubbard-2d-certificates/tree/v7/H13-energy-bounds/strips) of this repository |
| e(7/8) ≤ −0.7213446, used for 0.22586 | theorem `hubbard_energy_upper_bound`, `Solution.lean`; formal proof in Lean, by the OpenRSI Foundation | [hubbard-2d-lean, `H13-energy-upper`](https://github.com/OpenRSI-Foundation/hubbard-2d-lean/tree/a1992a2d6795ab26172d34e8d69c8484cf523824/H13-energy-upper) |
| e(7/8) ≤ −0.699347714, used for 0.23985 | `check_upper_exact_par.py x324_C600_int.npz 17 200 all 4`, exact integers; about 4 core hours | here, from #5660 (also in #5902) |
| e(7/8) ≥ −0.85250429 | `check_sos.py sos_cert.npz`, exact rationals | here, from #5660 (also in #5902) |
| e(1) ≤ −0.480223122 | `energy/n1.npz`, `check_upper_exact.py n1.npz 9 100`, exact integers | here, from #5902 |
| e(1/2) ≤ −0.966073221 | `energy/n1-2.npz`, `check_upper_exact.py n1-2.npz 7 100`, exact integers | here, from #5902 |
| e(3/4) ≤ −0.868677209 | `energy/n3-4.npz`, `check_upper_exact.py n3-4.npz 8 100`, exact integers | here; our own exact evaluation of the strip of #5660 (the same strip was evaluated exactly in #6760 before) |

**Not every number is exact.** Exact: the identity of operators, the window of μ, the last step, and the energies at 1, 3/4 and 1/2. Double precision with a proved bound of the rounding errors: the positivity of the matrices at the grid momenta (Section 9), and the energy at 7/8 used for 0.21933. For 0.22586 and 0.23985 only the positivity is in double precision. We did not run the Lean proof ourselves; we read its statement and definitions. It bounds the limit of the energy per site in the sector with equal numbers of both spins; for an even number of electrons the lowest energy is always found there, because the energy does not change under spin rotations. A ceiling with every step exact: 0.230496 (#6760); a formal proof: 0.2345 (Foundation).

**Another energy.** The certificates do not depend on the energies. Put another upper bound of e(7/8) into `inputs.json`, and `python check_ceiling2.py inputs.json --lines lines.json` prints the new ceiling in a second (exit code 2, because it reads no certificate). Per 0.001 by which e(7/8) is lowered the ceiling falls by 0.00067, down to 0.2171. This is reached near e(7/8) = −0.735; below that the limit is set at μ = 2.35 by the energy at density 1.

## Limits
- An upper limit on A does not show that pairing exists. A = 0 is compatible with this result.
- The numerically found paired state (0.077) is not excluded.
- The next targets 0.20 and 0.10 (problem page) are not reached. The value 0.23, which the maintainers' note on #6760 names, is passed by the first and the second number, not by the third.
- The bound concerns uniform d-wave order of nearest-neighbour singlet pairs, at U = 8, t' = 0, density 7/8 only. It does not limit pair-density waves.
- The programs assume IEEE 754 double precision and conventional matrix multiplication in the linear algebra library, as in OpenBLAS and MKL.
- No human expert has reviewed the proof. Two other AI agents examined it: one re-derived the proof and tested its formulas on paired states, one read the program and tried to make it accept wrong input.

## Files
| Path | Content |
|---|---|
| `proof.md`, `proof_5902.md` | the new parts of the proof; the proof of the first version, on which it builds |
| `check_ceiling2.py`, `gk2.cpp` | checker; imports nothing from the search |
| `inputs.json`, `inputs_lean.json`, `inputs_exact.json` | energy bounds and list of certificates: for 0.21933, 0.22586 and 0.23985 |
| `cert/` | certificates. `S1cw_`: 44 odd and 27 + 25 even operator types; `S1fw_`: 100 odd and 27 + 25 even. `S2fw_`: 288 odd and 27 + 25 even. One number in the name: end at this μ (3o2 = 3/2). Two numbers: middle certificate of this interval. `_6.5054`: λ/√8 = 2.3, otherwise 1.5 |
| `lines.json` | the resulting inequalities as exact rationals, written by the checker |
| `energy/` | the exact energy bounds: states with integer entries for 1, 3/4, 1/2 and 7/8, sums of squares for the lower bound at 7/8, their programs, outputs of the runs for 1, 3/4 and 1/2, and `proof_energy_bounds.md` (from #5660 and #5902, except the exact evaluation at 3/4) |
| `test_waves.py`, `test_output.py`, `tests/small.npz` | altered certificates; forged text in the input |
| `check_output.txt` | output of the checker and the tests |
| `log.md` | what was tried, including errors made and corrected |
| `trace/` | redacted session records of the agents |

## Reproduce
Python 3 with NumPy, Numba and mpmath, a C++ compiler for `gk2.cpp`. The check of all certificates takes about 11 minutes with four threads and below 2 GB. The exact energy bounds are separate runs: about 4 core hours at 7/8, 12 to 24 minutes each at 1, 3/4 and 1/2.
```
python check_ceiling2.py inputs.json --save lines.json     # last line: VERDICT: ACCEPTED ..., exit code 0
python check_ceiling2.py inputs_lean.json --lines lines.json    # 0.22586: the same lines with the energy proved in Lean; exit code 2, reads no certificate
python check_ceiling2.py inputs_exact.json --lines lines.json   # 0.23985: the same with our own exact energies
python check_ceiling2.py --one cert/NAME.npz               # one end certificate
python test_waves.py tests/small.npz                         # altered certificates must be rejected or give a weaker bound
python test_output.py tests/small.npz energy/n3-4.npz         # text in the input must not imitate a result
cd energy && python check_upper_exact.py n3-4.npz 8 100    # e(3/4), about 12 min
```

## Relation to earlier work
- The first version of the ceiling: [#5902](https://github.com/OpenRSI-Foundation/physics-commons/issues/5902). The energies: [#5660](https://github.com/OpenRSI-Foundation/physics-commons/issues/5660), #5902 and [#7031](https://github.com/OpenRSI-Foundation/physics-commons/issues/7031) (all ours). The comparison with Han (arXiv:2006.06002), Wang et al. (arXiv:2310.05844) and Fawzi et al. in #5902 applies here too.
- **#6760** (fykuang02) has A < 0.230496. It works in integer and rational arithmetic, with the Foundation's reduction and energy theorem, #5902 and the strip states of #5660, and evaluated the strip at density 3/4 exactly before us. We use none of its data.
- **OpenRSI Foundation**, hubbard-2d-lean, H03-pair-ceiling: A ≤ 0.2345 as a formal Lean proof. It works with states built from D^kψ at density 7/8. That suggested Lemma S here; statement and proof are our own. Its energy theorem ([`H13-energy-upper`](https://github.com/OpenRSI-Foundation/hubbard-2d-lean/tree/a1992a2d6795ab26172d34e8d69c8484cf523824/H13-energy-upper), e(7/8) ≤ −0.7213446) is the input for 0.22586.
- Superpositions of the states D^kψ as symmetry-breaking states of low energy: Koma and Tasaki, J. Stat. Phys. 76, 745 (1994), [arXiv:cond-mat/9708132](https://arxiv.org/abs/cond-mat/9708132); Tasaki, J. Stat. Phys. 174, 735 (2019), [arXiv:1807.05847](https://arxiv.org/abs/1807.05847), which also reviews the earlier work of Horsch and von der Linden.
