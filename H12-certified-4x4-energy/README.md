# Certified ground-state energy of the 4x4 Hubbard lattice with two holes

Block H12 of the 2D Hubbard collection (problem PC-4354).

**Result.** For t = 1, U = 8, 7 up and 7 down electrons,

    -11.8688355695727605 <= E0 <= -11.8688355695639313        (total energy)
     -0.7418022230982976 <= E0/16 <= -0.7418022230977457      (per site, width 5.5e-13)

or, as exact fractions, -646026925757375493672/54430522857149192389 <= E0 <= -875765488833794792712/73786976296106104045.

The width is below all three targets of the block (0.02, 1e-4 and 1e-8 per site). Every symmetry sector is covered: 31 of the 32 symmetry blocks are shown to have no level below -759/64 = -11.859375, and the ground state lies in the remaining one.

**Status.** Proved by `proof.md` together with a complete run of `check.py`, all 32 blocks in one run (`check_output.txt`). An independent review (by a second AI agent with its own programs) confirmed the lemmas and the rounding constants, reproduced both bounds as identical fractions, and proved three blocks (k0:D4a:+, k2:+-:+, k0:S4-:+) again with separate code. All 32 blocks also passed in a second verifier, `verify.cpp` (C++, CPU only, no shared code). It gives -11.86883556956401608732 <= E0 <= -11.86883556956401454824 with its own trial vector, inside the interval above. The blocks were shared among several processes of the same program, so the record in `verify_output.txt` covers all blocks, but no single run of `verify.cpp` printed PROVED.

## Statement

H = - sum over nearest-neighbour bonds and spins (c+_i c_j + h.c.) + 8 sum_i n_i,up n_i,down on the periodic 4x4 lattice (16 sites, 32 bonds), t = 1, U = 8, no diagonal hopping, no chemical potential. E0 is the lowest eigenvalue (total energy) with 7 up and 7 down electrons. The sector has 130,873,600 states and all of them are covered. Since every spin multiplet with 14 electrons has a member with S^z = 0, E0 is also the lowest energy of all states with 14 electrons.

## Method (proof.md)

1. The lattice is the 4-cube with 384 symmetries. An elementary argument shows that 32 explicit symmetry blocks (no more than 2.05 million states each) meet every eigenspace, so no sector is left out.
2. All states with at least one doubly occupied site are eliminated at once. On them the interaction energy is at least 8, and the hopping energy is at least -18 outside 25,021 explicit free-electron states. A small matrix inequality for those states completes the proof of H >= -10.5 there.
3. What remains is a matrix on the 411,840 states without double occupancy, at most 6,586 rows per block. It is computed with an approximate inverse whose error is bounded from an exactly evaluated residual. Its positivity is checked with a factorization and a rounding bound.
4. Result: H > -759/64 = -11.859375 in 31 blocks, and at most one eigenvalue below -23/2 in the remaining block. Temple's inequality with one integer trial vector then gives the energy.

The 31 blocks are excluded by the certificate itself, not by a theorem about the ground state. Such a theorem (Lieb) exists only for half filling.

## Reproduce

Main checker (Python 3.12 with numpy, numba and cupy; one CPU core, an NVIDIA GPU with 6 GB free, 4 GB of memory):

    python check.py cert/certificate.json              35 minutes
    python check.py cert/certificate.json --quick      3 minutes, no claim of proof

The certificate holds the thresholds, the claimed interval, the name of one block and one integer vector. The program tests every assumption on them (table in `proof.md`) and rebuilds everything else from H. It prints PROVED and exits with status 0 only if all 32 blocks passed in that run. Any other outcome has a nonzero status: 1 refused or failed, 2 blocks not run, 3 blocks taken from a log. `--log file` lets an interrupted run continue, but a run that takes a block from a log never prints PROVED. `--cpu` runs without a GPU, several times slower. A block that is stopped by a program error, for example because another program has taken the GPU memory, is started again once from the beginning.

Second verifier (C++20, no libraries, no input files, 4 GB of memory). It shares no code or data with the first and uses other site labels, other symmetry blocks, another solver, another ordering of the states and its own trial vector:

    g++ -O3 -march=native -fopenmp -std=c++20 verify.cpp -o verify -lquadmath
    ./verify quick                                 8 minutes on one thread, no GPU, no claim of proof
    ./verify all                                   CPU only, about 21 hours on one thread, sum of the 32 block times
    ./verify -gpu "python propose.py" all          not run to the end

With `-gpu`, the helper program proposes approximate solutions of linear systems. Everything that enters a bound is computed by `verify.cpp` on the CPU: each proposal is rounded to integers and its residual is evaluated exactly, so a wrong proposal can only make the run fail. The meaning of the exit status is the same as for `check.py`.

The quick modes check in full: the dimension count over all sectors (130,873,600), the four smallest blocks, and the energy and residual of the trial vector.

| File | Content |
|---|---|
| `proof.md` | proof, with the lemmas the checkers refer to |
| `check.py`, `verify.cpp` | the two verifiers |
| `cert/certificate.json`, `cert/ground_vector.npy` | constants, claimed interval, integer trial vector (512,590 integers) |
| `check_output.txt` | output of the full run, with the numbers for every block |
| `propose.py` | optional GPU helper of `verify.cpp` (not trusted) |
| `verify_output.txt` | record and output of the second verifier, block by block |
| `tests_output.txt`, `reject_output.txt`, `verify_reject.txt` | outputs of the tests |
| `cert_3up3down/` | certificate for 3+3 electrons, a complete test case that runs in minutes |
| `search.py` | floating-point search that produced the certificate (not trusted) |
| `tests.py`, `dense_n2.py`, `tests_reject.py`, `tests_retry.py`, `crosscheck.py` | tests, see below |
| `log.md` | what was tried, including what failed |

## What is trusted

- **Exact integers.** The Hamiltonian in each block, the residuals of the approximate inverse, the matrix T of proof.md L4, the free-electron determinants and the dimension count. In check.py these are integers held in binary64 with every partial sum below 2^53 (checked at run time), in verify.cpp 64-bit integers, so rounding, summation order and fused operations play no role. The Rayleigh quotient and the residual of the trial vector are exact fractions (check.py) or 128-bit integers with a final quadruple-precision division (verify.cpp).
- **Rounded binary64 with a proved bound.** Sums of squares of residuals, the inner products in L3, the scaling of T, and the Cholesky factorization of L5. The long inner products and the factorization are explicit loops, on the GPU in our own kernels. Some shorter sums (partial sums of the residuals, the squared norm of the factor, row sums) and the scaling of T use numpy sums and elementwise operations. The bounds hold for every summation order and with fused multiply-add. No BLAS or LAPACK result and no Strassen-type product enters a bound.
- **Not trusted.** Single-precision solves, eigenvalue estimates, eigenvectors. They only supply guesses, which are then checked.
- **Trusted without proof.** That the processor and the GPU follow IEEE 754; that the compilers (numba/LLVM, the CUDA run-time compiler, g++) translate the loops correctly; and that the elementwise operations, conversions, copies and sums of numpy and cupy are the ordinary binary64 and integer operations. The second verifier removes the GPU, CUDA and Python from this list: it does every trusted operation in compiled C++ on the CPU.

## Tests

- **2+2 electrons** (`tests.py`, output in `tests_output.txt`): the 32 blocks together reproduce the full spectrum of a separately written dense 14,400 x 14,400 matrix, with multiplicities, to 5e-14. 402 certificates with z on both sides of levels: no wrong one accepted, no true one refused. The output is from the CPU; the GPU path was tested in this way only with an earlier version of the program that has the same arithmetic.
- **3+3 electrons** (`python tests_reject.py small cert_3up3down/certificate.json`): a complete chain in minutes. The correct certificate passes and is labelled as a test case. Refused, each for the expected reason: z above a level of another block, nu above the second level, wrong ground block, one block omitted, damaged or malformed vectors, a claimed interval that is too narrow, one hop with the wrong sign, a cut that is not an even integer, shifts that are negative or not finite, a handwritten log, and `python -O`. The lower bound for D >= 1 was also compared with dense diagonalization in every block of 2+2 electrons for U = 1, 2, 4 and seven cuts: 630 claims, 207 accepted, 0 of them wrong.
- **Restart of a block** (`python tests_retry.py cert_3up3down/certificate.json`, output in `reject_output.txt`): with injected errors only a complete second attempt counts, two errors in one block give NOT PROVED, and a refused block is not started again.
- **7+7 electrons** (`python tests_reject.py large cert/certificate.json`, output in `reject_output.txt`): the same tests of the input. Two tests that need a solve of the ground-state block were made with `verify.cpp` (`verify_reject.txt`): the true ground-state block fails at z = -11.867, which lies above E0, and it fails for nu = -11.375, which lies above its second level.
- `verify.cpp` refuses the corresponding wrong inputs for 3+3 and 2+2 electrons (`verify_reject.txt`) and gives the same energies.
- **Trial vector** (`crosscheck.py`): in the full space of 130,873,600 states, with a separately written Hamiltonian in torus coordinates, <H> = -11.8688355695640 and squared residual 3.26e-12.

## Limits

- Numerical remark, not part of the statement: a separate Lanczos calculation over all momentum sectors gives E0 = -11.8688355695640 and finds the ground state at least threefold degenerate.
- The certificate is small (2 MB), but checking it means repeating the elimination for all 32 blocks. There is no short proof object that a proof assistant could check.
- One finite lattice (4x4 torus, 7 up and 7 down electrons, U = 8, no diagonal hopping). Nothing is claimed about pairing, other dopings or larger lattices.
- No formal (Lean) proof of the lemmas in proof.md.

## Credit

The precedent for this type of result is the certified half-filled 4x4 energy (U = 1 to 16, width below 1e-24) of B. W. Daugherty, S. Ryan and G. Ward, doi:10.5281/zenodo.23381094 (October 2026), which combines the 384-element symmetry group, a verified Cholesky factorization and Temple's inequality. At half filling Lieb's theorem places the ground state in one block. They list a doped 4x4 sector, with certified exclusion of the competing blocks, as an open step. New here are that exclusion for two holes and the elimination of all states with double occupancy that makes it affordable. None of their code or text was used.
Earlier floating-point value: -11.868, O. Juillet and R. Fresard, Phys. Rev. B 87, 115136 (2013), arXiv:1208.6277.
