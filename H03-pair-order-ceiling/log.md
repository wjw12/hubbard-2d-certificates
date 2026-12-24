# Log

What was tried for this update, including what failed. Numbers marked "solver" are floating-point values before the closing; "accepted" means accepted by `check_ceiling2.py`.

**Where the ceiling is set**
- Between two ends of a family the middle certificate gives the bound. With ends at 3/4, 3/2 and 47/20 the largest value lies between 4/5 and 3/2. That family gives A ≤ 0.22264 with the energies used here (accepted, complete check). An additional end at 13/10 and a better certificate at 3/2 lower it to the value in the README.
- Between 1/2 and 3/4 the small set (44 odd types) gave 0.21969, independent of the energy at 7/8. It is replaced there by 100 odd types of spread 1 with five-fermion operators.
- The bound of the energy at density 1 (exact −0.480223122, or −0.517714 in double precision) makes no difference to the ceiling, so the exact one is used. The same holds for the lower bound at 7/8 (−0.85250429 or −0.845086).

**Operators and method**
- Method rule: all conditions are those of H − μN without a field; the pair order enters only as the observable in e − λF. A variant with a pair field inside the conditions was worse (solver, small set, λ/√8 = 1.5: −1.190 at μ = 1.5 and −1.175 at μ = 1.9, against −1.114).
- Accepted at μ = 3/2, λ/√8 = 1.5: 44 odd types of spread 1: −1.11524; 288 odd types of spread 2: −1.06180.
- Which operators raise the constant at λ/√8 = 1.5? Tested on a small base set (solver, gain): spin-3/2 triples 0; density times pair 0.0007; products of two bond operators 0.0010; pairs at distance 3: 0.0004; charge-3 five-fermion operators 0.0017; three annihilators at spread 2: 0.0049; five-fermion operators of charge 1: 0.018. No class acts on the pairing alone.
- Five-fermion operators of spread 2 instead of three-fermion operators of spread 3: solver −1.0587/−1.0549 against −1.0514/−1.0472 (primal/dual). Dropped.
- Relations from combinations of operators whose commutators leave the set only one by one: none were found beyond the single ones.

**From the solver to the certificate**
- Between the momenta of the solver's grid (20 × 20) the matrices dip to −10⁻³. The first repair, on the grid of the certificate (160 × 160), cost about 0.005 in the constant, the margin only 0.0002. An earlier note of ours blamed the margin; that was wrong. A smaller margin (3·10⁻⁵), a repair on 80 × 80 at the momenta that need it, and a second solve before the repair reduce the cost to 0.0024 (accepted at μ = 3/2: −1.05803 instead of −1.06180).
- A finer solver grid (28 × 28) was begun and not finished.
- 648 odd types of spread 3: the solver reached −1.0480/−1.0459 at μ = 3/2, λ/√8 = 1.5, but the repair did not converge (−1.0600 and falling after three rounds). No certificate from this set is used. This does not show that the set cannot do better.
- At the ends of the window of μ the small set is enough. There λ/√8 = 1.5 is better than 2.3 (at μ = 12/5: 0.212 against 0.227).

**Errors made and corrected**
- The first version bounded only a mixture of components of different density. Without extra certificates for other densities this gave 0.46 to 0.51 instead of 0.26 for the small set. Lemma S (one state of density 7/8) removes this.
- An earlier proof of the rounding bound for the positivity test assumed a property of the library's Cholesky routine. The program now forms the residual itself and assumes nothing about the routine (Lemma P).
- Text from an input file could imitate a line of the output: in the energy programs of #5902 through names inside a file, in an earlier version of this checker through line breaks and terminal control sequences in a file name. This does not concern the numbers for the files in this folder. All programs now replace everything except plain characters; `test_output.py` tries 65 such inputs. The numerical part of the programs was not changed for this; the matrices are bitwise the same.
- A first version of `test_output.py` reported two failures that were errors of the test (a file name longer than the system allows; a wrong expected exit code for an unknown name inside a certificate, which is ignored and not printed).
- A draft of this update claimed that all numbers rest on exact integers. The energy bound at 7/8 is computed in double precision with a proved bound of the rounding errors; the text and a second number (exact energies only) now say so.
- One certificate was refused by the checker because its constant had been set from the solver's copy of a matrix, which differed by 10⁻⁷ from the exported one.

**Reviews by other agents**
- The proof (Lemma S, plane waves, linked products, rounding bound) was re-derived by one agent and its formulas were tested on paired states.
- The program was read by a second agent, who tried altered certificates and forged text. The forged text in file names led to the corrections of the output above.
- The same agent recomputed all certificates of both families with his own program in exact integers and located the largest value of the ceiling himself. First family: 0.222628, 0.229161 and 0.243611 for the three energies, against 0.22264, 0.22917 and 0.24366 here. Refined family: 0.219318, 0.225851 and 0.239846.
