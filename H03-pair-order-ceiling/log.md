# Log: ceiling on uniform d-wave pair order

What was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.

All reviews mentioned here were made by a separate AI agent with its own programs, not by a human expert.

1. **Exact diagonalisation with a d-wave pair field** (10-site torus, density 7/8): A = 0.10 at e = −0.699, 0.22 at −0.671, 0.36 at −0.539. The variational energy alone cannot give 0.25 with the certified upper bound: states with large pairing exist only 0.03 above the ground state.
2. **Sums of squares with the energy only**: ceilings 0.33 (at e_up = −0.683), 0.31 (at −0.72).
3. **Free relations**: stationarity ω([H−μN,A]) = 0 for neutral A only: small gain. With charged A (needs μ): main gain, 0.33 → 0.285 for the same operator set.
4. **Bug found**: relations whose moments occur in no block made the linear system singular, and the pseudo-inverse then dropped all relations. Fixed with a small proximal term. The affected runs were discarded.
5. **Local stability φ(X†[H−μN,X]) ≥ 0**: about −0.002 in A for c and nc within distance 2–3. No measurable gain from pair or hopping operators X.
6. **Operator families** (table below, floating point, μ = 1.7, λ = 2.5·2√2, all densities equal to 7/8).
7. **Dependence on μ** is weak between 1.25 and 2.25 and the ceiling falls outside.
8. **Interpolation in μ**: bounding the remainder t(1−t)(μ₂−μ₁)φ(C₂−C₁) term by term costs 0.043 in energy for Δμ = 0.5. A third certificate for the middle Bernstein coefficient reduces this to 0.004 at the coefficient and about 0.001 in the final energy.
9. **Average over components of different density**: one line in δ with a variance bound was poor (+0.02 in A). Three lines (slope from the fixed-density solution, one flatter, one steeper) leave +0.001 to +0.004. Badly placed side lines gave 0.546 for the first complete family. A further loss came from allowing densities where the bound on F is negative; such densities cannot occur and are now excluded.

| set | operators added | A at e_up = −0.6855 | −0.70 | −0.72 |
|---|---|---|---|---|
| b0 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2}  | 0.2848 | 0.2790 | 0.2710 |
| b13 | {'R1': 4, 'Ecs': ((0, 3), (1, 3)), 'R2': 2}  | 0.2775 | 0.2717 | 0.2637 |
| b05 | {'R1': 6, 'Ecs': ((0, 5), (1, 2)), 'R2': 2}  | 0.2826 | 0.2768 | 0.2688 |
| b22 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2)), 'R2': 2}  | 0.2692 | 0.2634 | 0.2554 |
| b14 | {'R1': 5, 'Ecs': ((0, 4), (1, 4)), 'R2': 2}  | 0.2752 | 0.2694 | 0.2614 |
| l | {'R1': 5, 'Ecs': ((0, 5), (1, 3), (2, 2)), 'R2': 3}  | 0.2630 | 0.2572 | 0.2492 |
| c12 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'cccs': ((1, 2),)}  | 0.2815 | 0.2757 | 0.2677 |
| c13 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'cccs': ((0, 3), (1, 3), (2, 1))}  | 0.2804 | 0.2746 | 0.2666 |
| T | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)}  | 0.2821 | 0.2763 | 0.2683 |
| T2 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEs': ((1, 2),), 'TEs': ((1, 2),), 'ED0s': ((1, 2),), 'ED1s': ((1, 2),)}  | 0.2821 | 0.2763 | 0.2683 |
| e5 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEcs': ((1, 2),)}  | 0.2844 | 0.2786 | 0.2706 |
| q | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'quarts': ((1, 3), (2, 2))}  | 0.2858 | 0.2800 | 0.2720 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2}  | 0.2630 | 0.2572 | 0.2492 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K | 0.2614 | 0.2556 | 0.2476 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K | 0.2610 | 0.2552 | 0.2472 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K | 0.2630 | 0.2572 | 0.2492 |
| b22b | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)}  | 0.2636 | 0.2588 | 0.2521 |
| b32 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2), (3, 2)), 'R2': 2}  | 0.2633 | 0.2575 | 0.2495 |
| b23 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 3)), 'R2': 2}  | 0.2589 | 0.2531 | 0.2451 |
| w32 | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2), (3, 2)), 'R2': 2}  | 0.2591 | 0.2533 | 0.2453 |

10. **Larger set (Y)**: operators c†cc with all three sites within distance 3 and spread ≤ 2, or within distance 2 and spread ≤ 3, plus ccc, plus hopping-dressed pair and hopping operators; pruned by their weight in a preliminary dual solution (1858 of about 3000 symmetry-adapted operators, 106,000 independent moments). Unpruned, the set needs more than 4 GB.
11. **Two technical limits**: the exact checker stores at most six creation and six annihilation operators per monomial. Relations [H,A] with A = c†c†c†c†c†c† are left out for this reason. Terms without contraction cancel in commutators and are not generated.
12. **Solver**: the dense projector on the relations (106,000 × 926) was replaced by one sparse factorisation of the combined system; same result, less memory and time.
13. **Export error, found in review.** The first large certificates (mu = 1.25, 1.75) were reported from the solver log with c = −1.267487 at μ = 1.75, i.e. A = 0.2431 with e_up = −0.7084. The exact checker gave c = −1.333630 for the same file (A = 0.272), with a residual cost of 0.067.
   - Cause: small operator weights had been pruned, and after that one symmetry sector (B2, odd operators) no longer contained operators of the lowest charge. The character of a sector is stored for a reference charge. The search took the lowest charge in the sector, the export the lowest charge of the whole channel. The file therefore described another sector than the one that was solved. The checker was right to charge the residual.
   - The forecast made from the solver log (0.245 to 0.251) was not supported by the files at that time.
   - With the character of this one block rewritten, the same matrices give c = −1.267572, residual cost 0.0013, A = 0.24311 at density 7/8.
14. **Repeated sector, found in the same review.** The rewritten files were valid, but the solved problem itself contained the odd sector (1,−1,−1,1,1,−1,−1,1) twice and the sector (1,−1,−1,1,−1,1,1,−1) not at all: the same reference charge problem inside the search. Fixed by one explicit reference charge per channel, used by the search and by the export.

   | certificate | with the repeated sector | corrected |
   |---|---|---|
   | main family, μ = 1.75, exact c | −1.267572 | −1.265558 |
   | A at density 7/8, e_up = −0.708408785 | 0.24311 | 0.24224 |
   | main family, μ = 1.25, exact A | 0.24251 | 0.24251 |
   | main family, [1.25, 1.75], middle coefficient, exact A | 0.24595 | 0.24582 |

   Part of the gain at μ = 1.75 comes from the longer solver run. A repeated or missing sector never affects validity, only the size of the bound. In the released family the side certificates l_1.25 and l_1.75 are still from the run with the repeated sector.
15. Since item 13 only values of the exact checker are used for statements.
16. **Checker**: `--lines` used to print an accepted result for any file of lines, also a hand-written one, and a μ window of zero width gave a tiny ceiling instead of an error. Both are closed; the program now ends with one verdict line and exit code 0 only for a complete family.
17. **Storage**: dropping low bits of the matrices saves space but costs too much (9 bits: +0.0024 in A, 11 bits: +0.0101). The files are stored at full precision, 30 bits after the point, with lossless compression.
18. **Final evaluation**: the division of every μ interval into 8 parts cost 0.0004 in A compared with an independent linear program (0.24456). With 32 parts the ceiling is 0.24469 instead of 0.24503. The certificates are unchanged.
19. **Exact energies**: the upper bounds at densities 1 and 1/2 were converted to integer states and evaluated with the exact program: −0.480223122 and −0.966073221. With e(7/8) ≤ −0.678631374, the only exact value at that time, the fully exact ceiling was 0.25761.
20. **Exact energy at density 7/8**: the 32×4 state behind −0.699353774 was rounded to 12-bit integers and evaluated modulo 158 primes: −0.699347714 with rotations, −0.685478676 without. One prime takes 84 s on a free core (3.7 hours for all); our run with several processes took 4.9 core-hours on a busy machine. This lowers the fully exact ceiling to 0.24862, with the energies at densities 7/8, 1 and 1/2 only. The bounds at 15/16, 13/16 and 3/4 do not change it, because the maximum over μ lies near 1.5, where they are weaker.
    - During this run two worker processes were stopped to free their cores. Each prime is reserved by a lock file. The stopped workers left the primes 4193869 and 4192607 reserved but not computed; the locks were removed and a later worker computed both. After the first stop the lock of 4193807 was removed by mistake, while another worker was still computing it; that worker finished it. A residue file is written only when it is complete, and the combining step stops if a prime is missing or a file does not belong to the state and angle.
    - The residues of 4193869, 4192607, 4193807, 4194301 and 4191857 were computed a second time with the functions of the original program: equal. For a check with independent code these primes are a good start.
21. **Gap in the combination of stored residues** (found in review): the first version of the parallel program printed ACCEPTED also for a forged residue file. With all energy residues doubled it gave −1.3848. The number −0.699347714 was not affected: its residues had been computed by the program, and 8 primes were recomputed with separate code, all 3278 residues each. The revised program tests the sizes of the reconstructed integers, and it accepts only a run that computes every residue itself (mode `all`). The combination of stored residues now says that it is not a certificate and ends with exit code 3. The complete run with the revised program (all 158 primes, no stored residue read, 4536 s with 4 processes) was accepted and gives the same number.
22. **Not done**: a larger operator set. With the present set and energies the ceiling is limited near μ = 1.5. A lower ceiling needs a better upper bound on e(7/8) (0.0043 in A per 0.01 in energy) or more operators.

2026-12-23, after completion: issue #5653 (A ≤ 0.445) appeared; README.md names it for comparison. The certificates and the programs are unchanged. In the proof of Lemma 3, a reference to a textbook that we had not opened was replaced by a short proof of the same standard fact (ergodic decomposition and vanishing fluctuations); the reviewing agent read it and found no error.
