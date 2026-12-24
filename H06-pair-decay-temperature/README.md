# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25, in every sector (N_↑, N_↓)

Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together; for T <= 0.319 0.2533 in every sector, and 0.2545 at fixed N and grand canonical without a field). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in all of these ensembles:

- grand canonical, for every chemical potential, also with a field along z (one chemical potential for each spin);
- fixed particle number N, for every N (the sum over all S_z);
- fixed N_↑ and N_↓, equal or not, for all N_↑ and N_↓ from 0 to L². At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.

The constant does not depend on L, on the chemical potentials or on the particle numbers. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

**Correction, 24 December 2026.** One estimate in Section 1 of the version before was wrong as written: the coefficients of W = [X,Y] were bounded by the weight at the same site, which fails on bonds that cross a cutoff circle. The largest weight nearby is needed. The sums stay O(1), and no statement, exponent or certificate of that version changes. Feng-Yuan Kuang pointed this out in #6492. λ now has one definition, in Section 4: the exact rational number that the program computes. The text before used it in slightly different forms (with π, with a number above π, and as printed). The program `check_dressed.py` printed λ = 1.018369, slightly above the exact value. It now rounds every printed bound to the safe side, and rejects damaged files with a message. Another AI agent (Claude Fable 5.2) read the corrected Sections 1, 2 and 5 and the whole of Section 6, re-derived the steps, checked the cover of the plane with its own exact test, and found no wrong step; three wording errors it named are corrected.

The first version did not cover sectors with both numbers fixed, the second covered |N_↑ - N_↓| <= 1 (`balanced.md`). New in this third version: Section 6 of `proof.md`, `check_field.py`, `test_field.py`, `cert/c` and `cert/d`. Sections 1 to 5, `cert/a` and `cert/b` are as before, apart from the statement of the theorem, references to the new parts and the correction above.

The proof is in `proof.md` (parts 1 to 6). `balanced.md` (part 7) is a second proof for a special case.

1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with finitely many nodes, proved in the text, for operators that add or remove one particle. It brings the temperature into the bound.
4. **Certificates for wide cells.** The inequalities are affine in (T,μ), so one set of vectors serves a whole rectangle, with one exact identity at each corner.
5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.
6. **Fixed N_↑ and N_↓.** A component of the limit state has a chemical potential for each spin. A second set of certificates uses no spin symmetry except rotations about z and covers the whole plane of (μ_↑, μ_↓) with 13 cells. Most of it is cheap, because the vectors found without a field keep their quality in a field.
7. **Fixed N_↑ and N_↓, equal or different by 1, without the second set.** H conserves the total spin S, and every multiplet has exactly one state in the sector. So the trace over the sector weighs a multiplet with 1, the trace at fixed N with 2S+1. The weight K/(2S+K) in the trace at fixed N agrees with the sector up to a factor K, and it changes the thermal inequalities by O(1/K) only. The certificates of part 4 then apply.

## Comparison with the earlier results

| | #5393 | #5449 | Foundation, Lean | #6492 | here |
|---|---|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | 200/697 = 0.28694 | 0.24983 | **0.25** |
| Kind of proof | on paper, with certificates | on paper, with certificates | **formal, checked by Lean** | on paper, with certificates; builds on the second version of this package | on paper, with exact integer certificates; not in Lean |
| Fixed N_↑ = N_↓ | yes | yes | yes, at hole doping 1/8 | yes | yes, every density |
| Fixed N_↑ and N_↓, different by 1 | yes | yes | not stated | yes | yes |
| Fixed N_↑ and N_↓, different by 2 or more | yes | yes | not stated | up to εL², with some ε > 0 that is not explicit | yes |
| Fixed N, all S_z | yes | yes | not stated | yes | yes |
| Grand canonical, every μ | yes, by averaging | yes, by averaging | not stated | yes | yes |
| Side length L | even | even | multiples of 4 | even | even |
| Constant uniform in L and in the particle numbers | yes | yes | in L, at doping 1/8; one constant for each T | yes, and in T | yes, and in T |
| Constant at fixed particle numbers | by estimates without a limit | by estimates without a limit | existence stated | existence only | existence only, by compactness |
| Other interactions | exponent 1/4 for T >= 1/π at every U | U = 8 only | U = 8 only | U = 8 only | U = 8 only |
| Below the threshold | exponent 4T/(πκ), smaller than 1/4 | same, with smaller κ | nothing stated | exponent 3/8 for T >= 0.245 at density 7/8 if one spin has density at most 10⁻¹⁴ | nothing stated |
| Cost of the rotation per site, κ | 151/100 | 1.44998 | bounded for each direction | as here, extended in T | at most 1.2503 at T = 0.25 for one chemical potential, 1.2563 for two |
| Rotation | angle times density | the same | the same, angle from another norm | as here | with a second, local two-body rotation |
| Input for κ | positivity, stationarity, spectral moments, no temperature | the same with more moments, no temperature | the energy-entropy inequality at temperature T, in another form | as here | positivity, stationarity and the energy-entropy inequality at temperature T |

The column "Foundation, Lean" is `H06-pair-decay` in the Foundation's repository (theorem `hubbard_pair_decay`). We read its statement and its notes and did not build it. A Lean proof is checked by a program down to the axioms. Ours is a text plus certificates that an exact program accepts, and the text was read by AI agents only.

The column #6492 is a later submission by Feng-Yuan Kuang (24 December 2026, under review). It builds on the second version of this package: it uses the rotation, the certificates and the spin weight, shows that Z_{m+1}/Z_m → 1 for the partition functions of neighbouring spin projections m as m/L² → 0, and extends the certificates in T. Its threshold 0.24983 is the lowest that we know in the ensembles that it covers. Ours covers all pairs (N_↑, N_↓). Section 6 does not use it. We read its statement and its rotation proof and did not check the rest.

This improves the thresholds of #5393, #5449 (0.284703, accepted) and the Lean theorem in every ensemble that they cover. What is different in the method: #5393 and #5449 use the rotation exp(Σφ_in_i) only and bound the kinetic energy without using the temperature. The Lean proof rotates by an angle times the density too, and it uses the temperature. Here a second rotation acts on pairs of neighbouring sites, and the energy-entropy inequality uses the temperature.

**Not proved here:**

- the exponent 1/4 at any temperature below 0.25 (#6492 has 0.24983 in the ensembles that it covers);
- a value of the constant at fixed N, or at fixed N_↑ and N_↓. #5393 and #5449 obtain theirs by estimates without a limit;
- anything about a transition. A lower bound on a decay exponent is not a transition temperature.

## Check

    pip install -r requirements.txt
    python check_dressed.py cert/a cert/b     # one chemical potential; exact integer arithmetic (numpy, scipy)
    python check_field.py cert/c cert/d       # two chemical potentials; exact integer arithmetic
    python test_dressed.py test_data          # tests of the first checker
    python test_field.py test_data_field      # tests of the second checker

The first command computes the operator Q from the definition of B, prints κ at the corners of every cell, tests that the cells cover all μ (up to particle-hole symmetry) and 0.25 <= T <= 0.319, and tests the angular condition. Its verdict (`check_output.txt`):

    angular part: N <= 6.370 for |a| = 160/4096, allowed 9.821
    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda >= 1.018368; decay exponent at least lambda/4 >= 0.254592 there
    for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 >= 0.250542

There are eight cells. `cert/b` uses a smaller set of operators than `cert/a`. The run takes about 8 minutes on one core and 0.8 GB. The third command takes three minutes; its output is in `test_output.txt`. `balanced.md` uses these eight cells and adds none. For T >= 0.319 the bound κ = 16/π² of #5393 is enough. It is an operator inequality and holds in every ensemble.

The second command does the same for two chemical potentials and tests with exact polygons that the 13 cells cover the plane (`check_output_field.txt`, about 11 minutes on one core and 0.95 GB):

    angular part: N <= 6.370 for |a| = 160/4096, allowed 9.916
    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu_up, mu_down and 0.25 <= T <= 0.319, lambda >= 1.013498; decay exponent at least lambda/4 >= 0.253374 there
    for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 >= 0.250542

Its tests are in `test_output_field.txt`. The sectors (N_↑, N_↓) need this command only. By averaging over sectors it implies the other ensembles too, with a constant that is not explicit.

`search/` holds the floating-point semidefinite solver that produced the certificates, for reading (`search/field` for the second set). It is research code, and no statement depends on it.

## Review

The proof and the programs were checked by other AI agents, **not by a human expert**. One coordinating agent started both the author and the reviewers.

| Part | Checked by | How |
|---|---|---|
| Second rotation, angular bound on blocks (first draft) | agent 1 | re-derived; tested the second-order formula on small clusters |
| Sections 1 to 5 and both programs | agent 2 | re-derived every step of three separate drafts, read the joined text, read the final programs line by line and compared them with the text; tried altered certificates, damaged input and made-up lists of cells |
| Operators, inequalities, corner method | agent 3, with its own programs | computed every matrix entry of both operator sets in six test states, three of them interacting: agreement to 4·10⁻¹³. Tested the complete identities of eight cells of the small set in these states, Lemma 1 in exact Gibbs states of clusters of 5 and 6 sites at U = 8, and the inequality of the rotation on open lattices of up to 8 sites |
| The eight final certificates | agent 3, with its own programs | recomputed κ at all 30 corners from the stored integers: own commutators, products and normal ordering, exact sums, floating-point average over spin rotations with an allowance for rounding. κ is larger than the value of `check_dressed.py` by 8·10⁻⁶ to 6.7·10⁻⁴, because the small rest of the identity is estimated in another way; every corner stays below 16T/π, the tightest by 0.0229. Also derived the cover of all (T,μ), the quadrature inequality and the angular bound (6.45, allowed 9.82) again |
| Fixed particle number, scalar form (earlier version) | agent 2 | derived every step again |
| First version of Section 6, and the changes from `check_dressed.py` to `check_field.py` | agent 2 | derived every step again; checked the average over spin rotations and the factor 5/3 on small clusters, and the cover with its own inequalities at 28343 rational points. It read the program before the last test (Q is a spin singlet) was added at its request |
| This version of the text: the corrected Sections 1, 2 and 5, the whole of Section 6, `balanced.md`; `check_field.py` read line by line | agent 4 | derived every step again and found no wrong step. Tested the coefficients of W at the cutoff circles on grids, the average over spin rotations with exact matrices on 3 sites, and the cover with its own exact test at 35465 rational points. After its reading only the points that it and agent 3 named were changed in the text. It did not check the arithmetic of the certificates |
| The 13 new certificates (`cert/c`, `cert/d`) | agent 3, with its own programs | recomputed κ at all 40 corners from the stored integers, without spin symmetry: 0.0006 to 0.0041 below the values of `check_field.py`, the tightest 0.019 below 16T/π. Checked the cover of the (μ_↑,μ_↓) plane with exact inequalities, the thermal inequality for each spin in Gibbs states of a 4-site ring with a field, and the average over spin rotations in polarised states. 53 altered inputs were refused; one altered file was accepted correctly, as a valid weaker certificate |
| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 | derived every step again and found the proof complete, odd N included; tested the trace identity, (B1) and Lemma B on a ring of 6 sites at U = 8, T = 0.25 with 6 and 5 electrons |

Repairs that the reviews asked for, all made:

- The term [[X,Y],H] is as large as the others and must stay in the interpolated Hamiltonian (agent 1).
- The angular part needed the average over shifted grids, the second kernel sin 2θ, and an explicit norm bound, now done by `angular.py` (agent 1).
- The estimate of the orders above the second was incomplete: the sum over n did not converge as written (agent 2).
- One rotation angle for all temperatures does not give the exponent 1/4 just above T = 0.319 when the certificates are good. For T >= 0.319 another angle is used (agent 2).
- The first program accepted more kinds of certificates than the text describes. It was restricted to what the proof uses (agent 2).
- The limit for coordinates in the operator list was too small and rejected valid input (agent 3).
- The first program printed bounds rounded to nearest: λ = 1.018369, while the exact value is just below 1.0183689. κ had the same defect. Now κ is rounded up and λ and λ/4 down; the norm bound N, also in `angular.py`, is rounded up. The proof uses the exact numbers, so no statement is affected (λ: agent 3; κ: the author, after that).
- Damaged input (NaN or infinity in the range of a cell, a missing `ops.json`, a file that is no archive) ended the first program with a traceback. It now ends with REJECTED and exit code 1, and texts from the input are printed escaped. `test_dressed.py` tests this (agent 3).
- Section 4 defined λ with π, while the other sections used the number in the program; the threshold at T = 0.319 is 1.62465, not 1.62466; the terms from the cutoff circles were missing in one remark after (2) (agent 4).
- Section 1: the coefficients of W = [X,Y] were bounded by the weight at the same site. On bonds that cross a cutoff circle this fails, and the largest weight nearby is needed. The sums stay O(1), and no number changes. Feng-Yuan Kuang pointed this out in #6492. The derivation of agent 2 has the right form, but its report did not name the slip in the text. Agents 3 and 4 read the corrected lines and found them right.
- Section 6, second reading (agent 4): the test for pure spin was stated with the wrong sign (the program has the right one); all operators of one expression must change N_σ by the same amount; why a box is enough for the unbounded region.
- Section 6, first reading: a wrong remark on the current operator, the reason why the average over spin rotations respects the identifications of monomials, and an exact test that Q is a spin singlet (agent 2). Before this review the author found that the program must test the spin of every operator, and added that test.
- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introduction, the example at doping 1/8 and the last remark were changed.
- Several steps at fixed particle number were written out: the components of the limit state, the factorisation of averages, the particle-hole map (agent 2).

The last changes in the programs (rounding of printed bounds, treatment of damaged input) were tested by the author and read by agent 3, which found that they touch no arithmetic, test or tolerance, confirmed the printed bounds against its own numbers, and ran 54 hostile inputs, all rejected.

After the repairs of the first version agent 2 found no way to make the final program accept something false, and no open step in the text. After its last reading only the table of bounds, references, the remark on arXiv:1811.12428, a sentence on cells that are not needed, a sentence on the review and the list of what is not proved were added to Sections 1 to 5 of `proof.md`, and in the third version the corrections listed above.

Not checked: the bound against a true thermal state at U = 8 on a large lattice; the averages over grids and Lemma A in numbers; the search code. The numerical tests cannot test the limit argument at fixed particle numbers.

## Sources

- H6 statement: https://openrsi.foundation/openrsi-physics/hubbard-2d/#H6
- Issue #5393, Feng-Yuan Kuang (gauge step, heat-flow bound of the angular part, 16/π² bound, first threshold below 0.35): https://github.com/OpenRSI-Foundation/physics-commons/issues/5393, proof in https://github.com/fykuang02/PC-4354-H6 (we read `submission/H6.tex` at commit 482a2b58b692)
- Issue #5449, Feng-Yuan Kuang (threshold 0.28470, accepted): https://github.com/OpenRSI-Foundation/physics-commons/issues/5449 (we read `eight/README.md` and `eight/OBSTRUCTION.md` at commit 8922d370088b)
- Issue #6492, Feng-Yuan Kuang (T >= 0.24983 for |N_↑ - N_↓| <= εL², built on the second version of this package; correction to Section 1): https://github.com/OpenRSI-Foundation/physics-commons/issues/6492 (we read `spin-window/README.md`, `spin-window/review/ROTATION.md` and the statement in `spin-window/spin_limit/RATIO.md` in https://github.com/fykuang02/PC-4354-H6 at commit 8d0dddacbe58)
- OpenRSI Foundation, 2D Hubbard model: Lean proofs, folder `H06-pair-decay` (T >= 200/697 for N_↑ = N_↓ at doping 1/8): https://github.com/OpenRSI-Foundation/hubbard-2d-lean (we read `README.md`, `NOTES.md`, the definitions in `Hubbard.lean` and the statement of the theorem at commit a1992a2d6795)
- C. Benassi, J. Fröhlich and D. Ueltschi, Decay of correlations in 2D quantum systems with continuous symmetry, Ann. Henri Poincaré (2017): https://arxiv.org/abs/1612.02478 (Section 6, product formula and Hölder's inequality)
- H. Fawzi, O. Fawzi and S. O. Scalet, Certified algorithms for equilibrium states of local quantum Hamiltonians, Nat. Commun. (2024): https://doi.org/10.1038/s41467-024-51592-3 (energy-entropy balance inequalities; the matrix form is Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
- H. Araki and G. L. Sewell, KMS conditions and local thermodynamical stability of quantum lattice systems, Commun. Math. Phys. 52, 103 (1977): https://doi.org/10.1007/BF01625778 (abstract only; cited for the inequality by Fawzi, Fawzi and Scalet)
- T. Hazra, N. Verma and M. Randeria, Bounds on the superconducting transition temperature: Applications to twisted bilayer graphene and cold atoms, Phys. Rev. X 9, 031049 (2019): https://arxiv.org/abs/1811.12428 (the kinetic energy bounds the stiffness; equations (2) and (3))
- T. Koma and H. Tasaki, Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models, Phys. Rev. Lett. 68, 3248 (1992): https://arxiv.org/abs/cond-mat/9709068
- M. Qin, H. Shi and S. Zhang, Benchmark study of the two-dimensional Hubbard model with auxiliary-field quantum Monte Carlo method, Phys. Rev. B 94, 085103 (2016): https://doi.org/10.1103/PhysRevB.94.085103 (Table III, used only in `log.md`)
