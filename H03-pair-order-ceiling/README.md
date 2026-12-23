# A certified ceiling on uniform d-wave pair order at U = 8, density 7/8

**Result.** In the square-lattice Hubbard model (t = 1, t' = 0, U = 8) at density 7/8 and zero temperature, for all ground states:

**A ≤ 0.24862.** Every number that enters this statement is checked in exact integer or rational arithmetic: the certificates, the lower and upper bounds on the energy, and the final evaluation.

| case | ceiling | arithmetic |
|---|---|---|
| (a) | **A ≤ 0.24862** | everything exact |
| (b) | A ≤ 0.24469 | certificates exact; upper bounds of the energies in double precision with a proved bound of the rounding error |
| (c) | A ≤ 0.24862 | as (b), with the trial state of (a) for e(7/8) |

(b) is the stronger number, but it is not an exact certificate in the strict sense.

A = 2 limsup_L (sup P_L)^{1/2} on L×L tori with N_L electrons, N_L/L² → 7/8. P_L = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩, Δ_x the nearest-neighbour d-wave singlet pair operator with the prefactor 1/(4√2). The supremum is over **all** ground states with N_L electrons: any spin, any momentum, any mixture. The density alone gives 0.573.

## What is certified, and what it rests on

- The certificates (integer matrices and integer multipliers) are checked in integer and rational arithmetic. They contain no energy bound.
- The ceiling is an explicit function of energy bounds of the infinite lattice. They fix the range of the chemical potential and limit the energy of the components:

| case | e(7/8) ≥ | e(7/8) ≤ | other densities, e(n) ≤ |
|---|---|---|---|
| (a) | −0.85250429 | −0.699347714 | n = 1: −0.480223122; n = 1/2: −0.966073221 |
| (b) | −0.85250429 | −0.708408785 | n = 1: −0.480266022; 15/16: −0.588554295; 13/16: −0.784791268; 3/4: −0.868774470; 1/2: −0.966147961 |
| (c) | −0.85250429 | −0.699353774 | as (b) |

- The lower bound and all numbers in line (a) come from exact arithmetic. The upper bounds in lines (b) and (c) come from double precision with a proved rounding bound, so (b) and (c) are not exact certificates in the strict sense. The energy inputs of (a) can be checked completely with the files in `energy/`; the energy inputs of (b) and (c) are not part of this package.
- `proof.md` proves the step from finite tori to the inequalities that the program checks. Section 10 lists every assumption with the program lines that test it.

## Limits

- An upper limit on A does not show that pairing exists. A = 0 is compatible with this result.
- The bound concerns uniform d-wave order of nearest-neighbour singlet pairs. It does not limit pair-density waves or other pair operators.
- It is far from tight. The variational energy is well above the best numerical estimates of the ground-state energy, and the operator set is finite. Per 0.01 by which e_up(7/8) is lowered, the ceiling falls by about 0.0043.
- It is stated for U = 8, t' = 0 and density 7/8 only.

## Method

1. P_L is at most the box average ⟨Δ_B†Δ_B⟩. For L → ∞ this gives a translation-invariant state of the infinite lattice; its ergodic components φ satisfy limsup P_L ≤ mean |φ(Δ)|².
2. All components minimise e − μn for the same μ, which lies in a window fixed by the energy bounds. So φ([H−μN,A]) = 0 and φ(X†[H−μN,X]) ≥ 0 for local A and X, including operators that change the electron number.
3. Sums of squares on the infinite lattice plus these relations give, for a given μ, an inequality e(φ) − λF(φ) ≥ c + ν(n(φ) − 7/8), with F = φ(c_{0↑}c_{(1,0)↓}) and A² ≤ 8 mean F².
4. e(φ) ≤ e_up(n') + μ(n(φ) − n'). Three such inequalities with different ν control the average over components of different density.
5. Between two values of μ the combination of two certificates is quadratic in the interpolation parameter. A third certificate bounds the middle Bernstein coefficient, so a few values of μ cover the window.

The certificates were found by semidefinite programming in floating point (`search/`). The search has no influence on validity.

## Relation to earlier work

The ingredients are known; we opened these papers for this comparison after the proof was written.

- Han, [arXiv:2006.06002](https://arxiv.org/abs/2006.06002): positivity conditions directly on the infinite lattice, combined with variational upper bounds on the energy, bound ground-state observables of the Hubbard model (double occupancy and staggered magnetisation at half filling, solver output).
- Wang et al., [Phys. Rev. X 14, 031006](https://doi.org/10.1103/PhysRevX.14.031006) ([arXiv:2310.05844](https://arxiv.org/abs/2310.05844)): the same combination for observables and order parameters of spin models.
- Issue [#5653](https://github.com/OpenRSI-Foundation/physics-commons/issues/5653) (X. Huang, posted on 2026-12-23, when this package was already complete): A ≤ 0.445 for the same quantity, from a five-site cluster with a pairing field and a certified Hartree-Fock energy. It was read for comparison only; nothing here uses it, and we did not check its proof.
- Fawzi, Fawzi and Scalet, [Nat. Commun. 15 (2024)](https://doi.org/10.1038/s41467-024-51592-3): the ground-state condition ω(a*[H,a]) ≥ 0 as a constraint in a convergent hierarchy, also for infinite systems.
- Koma and Tasaki, J. Stat. Phys. 76, 745 (1994), [arXiv:cond-mat/9708132](https://arxiv.org/abs/cond-mat/9708132), Definition 2.7 and the remarks at the end of Section 2: ergodic states and the decomposition into them, for spin systems, with references to the textbooks. Lemma 3 in `proof.md` proves what is needed here for the even fermion algebra, from the theorems of Choquet and von Neumann.

Added here: the conditions for operators that change the electron number, with a window for the chemical potential from energy bounds; a statement for all ground states at fixed density on finite tori; and certificates in exact arithmetic, including the energies. In a short search we found no earlier certified bound on superconducting order in this model. The values 0.573 (density alone) and 0.077 (numerical estimate) are quoted from the problem page.

## Files

| Path | Content |
|---|---|
| `proof.md` | statement, proof, table of assumptions |
| `check_ceiling.py` | exact checker; does not import the search code |
| `inputs.json`, `inputs_seam.json`, `inputs_exact.json` | energy bounds of the cases (b), (c), (a) and the list of certificates |
| `cert/` | certificates: `a_` main family, `l_` and `r_` side families with smaller and larger ν; one number in the name = end at this μ, two numbers = middle certificate of this interval |
| `lines.json` | the resulting inequalities as exact rationals, written by the checker |
| `tests/test_gauss.py` | the identity behind a certificate, evaluated independently on quasi-free paired states (Pfaffians of raw operator strings) |
| `tests/test_reject.py` | damaged and forged certificates must be rejected |
| `tests/test_final.py` | incomplete families, contradictory energies, forged line files, `python -O` must not give exit code 0 |
| `tests/test_average.py` | the average over densities as a linear program |
| `check_output.txt` | output of the checker and the tests |
| `energy/` | energy inputs of case (a) with their certificates, programs and proof: see the section on the energy inputs |
| `search/` | search code (floating point) |
| `log.md` | what was tried, including errors made and corrected |

## Reproduce

Python 3 with NumPy and Numba (SciPy for `test_average.py`). One core, 2 GB. A full check takes about 36 minutes.

```
python check_ceiling.py inputs_exact.json --save lines.json  # case (a).  Last line: VERDICT: ACCEPTED ..., exit code 0
python check_ceiling.py inputs.json                          # case (b)
python check_ceiling.py inputs_seam.json                     # case (c)
python tests/test_final.py
python tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz
python tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz
python tests/test_average.py inputs_exact.json lines.json
```

`python check_ceiling.py other.json --lines lines.json` re-evaluates the ceiling for other energies in a second. It reads no certificate, says so, and ends with exit code 2.

## Energy inputs of case (a)

Commands to be run in `energy/`, one core. The proof is in `energy/proof_energy_bounds.md` (Theorems 1 and 1b with Section 2.2 for the upper bounds, Theorem 3 for the lower bound). That text comes from a larger package: the programs lie directly in `energy/`, not in subfolders as named there, and it also describes bounds and files that are not used here.

| bound | command | time |
|---|---|---|
| e(7/8) ≥ −0.85250429 | `python check_sos.py sos_cert.npz` | 40 s |
| e(1) ≤ −0.480223122 | `python check_upper_exact.py n1.npz 9 100` | 24 min |
| e(1/2) ≤ −0.966073221 | `python check_upper_exact.py n1-2.npz 7 100` | 18 min |
| e(7/8) ≤ −0.699347714, complete | `python check_upper_exact_par.py x324_C600_int.npz 17 200 all 4` | 76 min measured with 4 processes on a busy machine |
| the same from stored residues, no certificate | `python check_upper_exact_par.py x324_C600_int.npz 17 200 combine x324_C600_int_residues.npz` | 10 s |
| comparison of k random primes with the stored residues | `python check_upper_exact_par.py x324_C600_int.npz 17 200 verify x324_C600_int_residues.npz 1 random:k` | about 90 s per prime |

- The two numbers after the file are p and q of the rotation angle, tan(φ/2) = p/q. The number after `all` or after the residue file in `verify` is the number of processes.
- `x324_C600_int.npz` is a matrix product state with integer entries on an open 32×4 cluster with 112 electrons. Its norm and energy are integers. They are computed modulo 158 primes and reconstructed.
- **Only `all` certifies the bound**: it computes every residue itself, prints ACCEPTED and ends with exit code 0. The complete run took 4536 s with 4 processes on a busy machine (5.0 core-hours). On a free core one prime takes about 84 s, so all 158 primes need about 3.7 core-hours.
- `combine` and `verify` print what the stored residues give, say that this is not certified by the run, and end with exit code 3 (1 if something is wrong). After the reconstruction the sizes of all integers are tested; this detects arbitrary errors in up to 11 primes, but not a file that was forged for all primes. `verify` recomputes primes of your choice, for example `4193869,4192607`, or `random:k`.
- `margins.py` prints the sizes that the exactness proof limits, `make_exact.py` made the integer states from states in floating point.

## Making a new certificate

`search/X1.pkl` and `search/W32.pkl` are Python pickles with operator weights in floating point. Only `search/production.py` reads them, to choose operators; no checking program does.

For example the main family at μ = 1.25 (about 4 GB and 10 minutes; the result must then pass the checker):

```
g++ -O3 -march=native -std=c++17 -o search/gen2 search/gen2.cpp
python search/production.py main a:1.25
```
