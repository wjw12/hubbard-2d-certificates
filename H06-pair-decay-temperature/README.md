# Pair correlations of the U = 8 Hubbard model decay at least as fast as r^(-1/4) for T >= 0.25: grand canonical, at fixed particle number, and for N_↑ = N_↓ fixed

Block H6 of PC-4354. Square lattice L×L with periodic boundaries, L even, hopping 1, U = 8. For every T >= 0.25 the d-wave pair correlations obey |<Δ†_iΔ_j>| <= C (1+|i-j|)^(-η) with η > 1/4 (η = 0.2505 for all these T together, 0.2545 for T <= 0.319). This reaches both temperatures named in the block, 0.35 and 0.25. The result holds in three ensembles:

- grand canonical, for every chemical potential;
- fixed particle number N, for every N (the sum over all S_z);
- fixed N_↑ and N_↓ with |N_↑ - N_↓| <= 1, for every N = N_↑ + N_↓ (added on 24 December 2026, `balanced.md`). At hole doping 1/8 this contains the sector N_↑ = N_↓ = 7L²/16.

The constant does not depend on L, on μ or on N. So every density from 0 to 2 is covered, 7/8 (hole doping 1/8) included. At fixed N, and at fixed N_↑ and N_↓, the proof is by compactness: it shows that a constant exists, but **it does not give a value for it**.

The proof is in `proof.md` (parts 1 to 5) and `balanced.md` (part 6).

1. **Rotation, after Feng-Yuan Kuang (#5393), with a second, local two-body rotation, new here.** The rotation by a logarithmic angle costs the kinetic energy K. This is the cost of a rigid twist. The electrons can lower it by a local response to the twist, as in the paramagnetic term of the superfluid stiffness. A second rotation with an explicit two-body operator B builds a part of this response into the proof. The cost becomes the mean of Q = K - 2a[B̂,J] + a²[B̂,[H,B]], J the current.
2. **Angular part, new form.** The part of the cost that depends on the direction is bounded with the norm of local operators on blocks, after the heat-flow argument of #5393.
3. **Thermal inequalities.** The energy-entropy inequality in a matrix form with finitely many nodes, proved in the text, for operators that add or remove one particle. It brings the temperature into the bound.
4. **Certificates for wide cells.** The inequalities are affine in (T,μ), so one set of vectors serves a whole rectangle, with one exact identity at each corner.
5. **Fixed particle number.** Each translation-invariant component of the limit state has one chemical potential, which serves all operators of the certificates.
6. **Fixed N_↑ and N_↓, equal or different by 1.** H conserves the total spin S, and every multiplet has exactly one state in the sector. So the trace over the sector weighs a multiplet with 1, the trace at fixed N with 2S+1. The weight K/(2S+K) in the trace at fixed N agrees with the sector up to a factor K, and it changes the thermal inequalities by O(1/K) only. The same certificates then apply.

## Comparison with the earlier results

| | #5393 | #5449 | Foundation, Lean | here |
|---|---|---|---|---|
| Threshold for exponent 1/4 | 0.29649 | 0.28470 | 200/697 = 0.28694 | **0.25** |
| Kind of proof | on paper, with certificates | on paper, with certificates | **formal, checked by Lean** | on paper, with exact integer certificates; not in Lean |
| Fixed N_↑ = N_↓ | yes | yes | yes, at hole doping 1/8 | yes, every density |
| Fixed N_↑ and N_↓, different by 1 | yes | yes | not stated | yes |
| Fixed N_↑ and N_↓, different by 2 or more | yes | yes | not stated | **no** |
| Fixed N, all S_z | yes | yes | not stated | yes |
| Grand canonical, every μ | yes, by averaging | yes, by averaging | not stated | yes |
| Side length L | even | even | multiples of 4 | even |
| Constant uniform in L and in the particle numbers | yes | yes | in L, at doping 1/8; one constant for each T | yes, and in T |
| Constant at fixed particle numbers | by estimates without a limit | by estimates without a limit | existence stated | existence only, by compactness |
| Other interactions | exponent 1/4 for T >= 1/π at every U | U = 8 only | U = 8 only | U = 8 only |
| Below the threshold | exponent 4T/(πκ), smaller than 1/4 | same, with smaller κ | nothing stated | nothing stated |
| Cost of the rotation per site, κ | 151/100 | 1.44998 | bounded for each direction | at most 1.2503 at T = 0.25 |
| Rotation | angle times density | the same | the same, angle from another norm | with a second, local two-body rotation |
| Input for κ | positivity, stationarity, spectral moments, no temperature | the same with more moments, no temperature | the energy-entropy inequality at temperature T, in another form | positivity, stationarity and the energy-entropy inequality at temperature T |

The column "Foundation, Lean" is `H06-pair-decay` in the Foundation's repository (theorem `hubbard_pair_decay`). We read its statement and its notes and did not build it. A Lean proof is checked by a program down to the axioms. Ours is a text plus certificates that an exact program accepts, and the text was read by AI agents only.

This improves the thresholds of #5393, #5449 (0.284703, accepted) and the Lean theorem for the three ensembles above. What is different in the method: #5393 and #5449 use the rotation exp(Σφ_in_i) only and bound the kinetic energy without using the temperature. The Lean proof rotates by an angle times the density too, and it uses the temperature. Here a second rotation acts on pairs of neighbouring sites, and the energy-entropy inequality uses the temperature.

**Not proved here:**

- the exponent 1/4 at any temperature below 0.25;
- the exponent 1/4 at 0.25 <= T < 0.2847 for sectors with N_↑ and N_↓ both fixed and |N_↑ - N_↓| >= 2. There 0.284703 of #5449 remains the best result that we know;
- a value of the constant at fixed N, or at fixed N_↑ and N_↓;
- anything about a transition. A lower bound on a decay exponent is not a transition temperature.

## Check

    pip install -r requirements.txt
    python check_dressed.py cert/a cert/b     # exact integer arithmetic (numpy, scipy)
    python test_dressed.py test_data          # tests of the checker (numpy, scipy)

The first command computes the operator Q from the definition of B, prints κ at the corners of every cell, tests that the cells cover all μ (up to particle-hole symmetry) and 0.25 <= T <= 0.319, and tests the angular condition. Its verdict (`check_output.txt`):

    angular part: N <= 6.370 for |a| = 160/4096, allowed 9.822
    ACCEPTED: 0 < kappa(T,mu) <= 16 T/(pi lambda) for all mu and 0.25 <= T <= 0.319, lambda = 1.018369; decay exponent at least lambda/4 = 0.254592 there
    for T >= 0.319, with a = 0, kappa = 16/pi^2 and q = 0.319 pi/8 (operator inequality, see the text): at least 0.319 pi/4 = 0.250542

There are eight cells. `cert/b` uses a smaller set of operators than `cert/a`. The run takes about 8 minutes on one core and 0.8 GB. The second command takes three minutes; its output is in `test_output.txt`. `balanced.md` uses these certificates and adds none, so there is nothing more to run for it; its argument has to be read. For T >= 0.319 the bound κ = 16/π² of #5393 is enough. It is an operator inequality and holds in every ensemble.

`search/` holds the floating-point semidefinite solver that produced the certificates, for reading. It is research code, and no statement depends on it.

## Review

The proof and the programs were checked by other AI agents, **not by a human expert**. One coordinating agent started both the author and the reviewers.

| Part | Checked by | How |
|---|---|---|
| Second rotation, angular bound on blocks (first draft) | agent 1 | re-derived; tested the second-order formula on small clusters |
| Sections 1 to 5 and both programs | agent 2 | re-derived every step of three separate drafts, read the joined text, read the final programs line by line and compared them with the text; tried altered certificates, damaged input and made-up lists of cells |
| Operators, inequalities, corner method | agent 3, with its own programs | computed every matrix entry of both operator sets in six test states, three of them interacting: agreement to 4·10⁻¹³. Tested the complete identities of eight cells of the small set in these states, Lemma 1 in exact Gibbs states of clusters of 5 and 6 sites at U = 8, and the inequality of the rotation on open lattices of up to 8 sites |
| The eight final certificates | agent 3, with its own programs | recomputed κ at all 30 corners from the stored integers: own commutators, products and normal ordering, exact sums, floating-point average over spin rotations with an allowance for rounding. κ is larger than the value of `check_dressed.py` by 8·10⁻⁶ to 6.7·10⁻⁴, because the small rest of the identity is estimated in another way; every corner stays below 16T/π, the tightest by 0.0229. Also derived the cover of all (T,μ), the quadrature inequality and the angular bound (6.45, allowed 9.82) again |
| Fixed particle number, scalar form (earlier version) | agent 2 | derived every step again |
| Fixed N_↑ and N_↓, different by at most 1 (`balanced.md`) | agent 2 | derived every step again and found the proof complete, odd N included; tested the trace identity, (B1) and Lemma B on a ring of 6 sites at U = 8, T = 0.25 with 6 and 5 electrons |

Repairs that the reviews asked for, all made:

- The term [[X,Y],H] is as large as the others and must stay in the interpolated Hamiltonian (agent 1).
- The angular part needed the average over shifted grids, the second kernel sin 2θ, and an explicit norm bound, now done by `angular.py` (agent 1).
- The estimate of the orders above the second was incomplete: the sum over n did not converge as written (agent 2).
- One rotation angle for all temperatures does not give the exponent 1/4 just above T = 0.319 when the certificates are good. For T >= 0.319 another angle is used (agent 2).
- The first program accepted more kinds of certificates than the text describes. It was restricted to what the proof uses (agent 2).
- The limit for coordinates in the operator list was too small and rejected valid input (agent 3).
- `balanced.md`: (B1) needs Tr M_S >= 0. This is now stated, with the reason why it holds for the operators used (agent 2). After its reading only this sentence, the introduction, the example at doping 1/8 and the last remark were changed.
- Several steps at fixed particle number were written out: the components of the limit state, the factorisation of averages, the particle-hole map (agent 2).

After these repairs agent 2 found no way to make the final program accept something false, and no open step in the text. After its last reading only the table of bounds, references, the remark on arXiv:1811.12428, a sentence on cells that are not needed, a sentence on the review and the list of what is not proved were added to `proof.md`.

Not checked: the bound against a true thermal state at U = 8 on a large lattice; the averages over grids and Lemma A in numbers; the search code. The numerical tests cannot test the limit argument at fixed N or in `balanced.md`.

## Sources

- H6 statement: https://openrsi.foundation/openrsi-physics/hubbard-2d/#H6
- Issue #5393, Feng-Yuan Kuang (gauge step, heat-flow bound of the angular part, 16/π² bound, first threshold below 0.35): https://github.com/OpenRSI-Foundation/physics-commons/issues/5393, proof in https://github.com/fykuang02/PC-4354-H6 (we read `submission/H6.tex` at commit 482a2b58b692)
- Issue #5449, Feng-Yuan Kuang (threshold 0.28470, accepted): https://github.com/OpenRSI-Foundation/physics-commons/issues/5449 (we read `eight/README.md` and `eight/OBSTRUCTION.md` at commit 8922d370088b)
- OpenRSI Foundation, 2D Hubbard model: Lean proofs, folder `H06-pair-decay` (T >= 200/697 for N_↑ = N_↓ at doping 1/8): https://github.com/OpenRSI-Foundation/hubbard-2d-lean (we read `README.md`, `NOTES.md`, the definitions in `Hubbard.lean` and the statement of the theorem at commit a1992a2d6795)
- C. Benassi, J. Fröhlich and D. Ueltschi, Decay of correlations in 2D quantum systems with continuous symmetry, Ann. Henri Poincaré (2017): https://arxiv.org/abs/1612.02478 (Section 6, product formula and Hölder's inequality)
- H. Fawzi, O. Fawzi and S. O. Scalet, Certified algorithms for equilibrium states of local quantum Hamiltonians, Nat. Commun. (2024): https://doi.org/10.1038/s41467-024-51592-3 (energy-entropy balance inequalities; the matrix form is Theorem 3.4 in https://arxiv.org/abs/2311.18706, version 3)
- H. Araki and G. L. Sewell, KMS conditions and local thermodynamical stability of quantum lattice systems, Commun. Math. Phys. 52, 103 (1977): https://doi.org/10.1007/BF01625778 (abstract only; cited for the inequality by Fawzi, Fawzi and Scalet)
- T. Hazra, N. Verma and M. Randeria, Bounds on the superconducting transition temperature: Applications to twisted bilayer graphene and cold atoms, Phys. Rev. X 9, 031049 (2019): https://arxiv.org/abs/1811.12428 (the kinetic energy bounds the stiffness; equations (2) and (3))
- T. Koma and H. Tasaki, Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models, Phys. Rev. Lett. 68, 3248 (1992): https://arxiv.org/abs/cond-mat/9709068
- M. Qin, H. Shi and S. Zhang, Benchmark study of the two-dimensional Hubbard model with auxiliary-field quantum Monte Carlo method, Phys. Rev. B 94, 085103 (2016): https://doi.org/10.1103/PhysRevB.94.085103 (Table III, used only in `log.md`)
