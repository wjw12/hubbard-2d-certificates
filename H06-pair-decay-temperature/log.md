# Work log (23 December 2026)

## History

- First version: T >= 0.35 for every chemical potential, with our own gauge function and certified upper bounds on the pressure of a cluster. On the same day issue #5393 by Feng-Yuan Kuang was accepted, with a better gauge step and threshold 0.29649, and issue #5449 followed with 0.28470. The first version was overtaken and was not submitted.
- Second version: the gauge step of #5393 with thermal bounds on the kinetic energy, T >= 0.28 and then T >= 0.275, 35 certificates, grand canonical and at fixed particle number. It was finished and reviewed, and is replaced by the present one.
- Present version, T >= 0.25: a second, local two-body rotation, the energy-entropy inequality in matrix form, certificates on wide cells, and a new form of the angular bound.

## What was tried (floating point unless stated)

Needed for exponent 1/4: κ(T,μ) < 16T/π, that is 1.4006 at T = 0.275 and 1.2732 at 0.25. Free fermions give 16/π² = 1.6211. Published ground-state values of the kinetic energy at U = 8 are 1.17 to 1.22 at densities 0.5 to 0.75 (M. Qin, H. Shi and S. Zhang, https://doi.org/10.1103/PhysRevB.94.085103, Table III).

- **Without the second rotation.** Positivity, stationarity and the scalar energy-entropy inequality with 617 three-fermion operators: κ about 1.36 to 1.42 at T = 0.28, 1.388 at T = 0.27, μ = 4. Far from 1.2732. Bounds from entropy and pressure of clusters: 1.55 to 1.57.
- **Second rotation.** B = Σ_σ(c†_0σc_1σ + h.c.)(n_{1,-σ} - n_{0,-σ}) with the amplitude a = -160/4096. One amplitude for all μ is needed at fixed particle number, because the chemical potential of a limit component is not known in advance. Estimated loss against the best a for each μ, for a near -0.035: below 0.001 for μ <= 2, about 0.002 at μ = 4.
- **Matrix form of the energy-entropy inequality.** Tangents of the matrix form are added in rounds. Small set, T = 0.25, μ = 1.5, a = -144/4096, primal/dual: 1.3723/1.3470 before the first round, then 1.3310/1.3233 and 1.3153/1.3112.
- **Operators.** 18 two-site operators with up to five fermions lowered κ at μ = 1.5 from 1.3201/1.3100 to 1.3060/1.2953 before the first round. The large set of `cert/a`, same μ: 1.2592/1.2517 at a = -144/4096 after three rounds, and 1.2449/1.2394 at a = -160/4096 after three more. Charged operators with one more site of spread gave no gain.
- **Squares and commutators only, no temperature** (small set): 1.4737/1.4709 at a = 0, and larger with the second rotation. So the energy-entropy inequality does most of the work, and the second rotation helps only together with it.
- **Cells.** One identity for a whole cell costs about 0.046 in κ per unit of μ. With one identity per corner the loss is of second order: cells of width 0.5 to 1.25 in μ, and one temperature range from 0.25 to 0.319.
- **Acceptance rule**, fixed before the runs: κ below 16T/π by at least 0.015 at the T = 0.25 corners for the four cells between μ = 0.25 and 2.25, by 0.005 for the others.
- **Failures on the way.** Several runs were stopped by the memory limit; a faster assembly passed the test on the small set and needed too much memory on the large one, so the production used the older one. The first version of the checker allowed coordinates up to 8 and rejected one neutral operator of the large set. The first text used one rotation angle for all temperatures; a reviewer showed that this does not give the exponent 1/4 just above T = 0.319 for good certificates. The text now uses the angle of the earlier version there.
- **Fixed N_↑ and N_↓.** The argument at fixed N gives two chemical potentials there. That needs certificates without spin rotation symmetry. Not done.
- **T below 0.25.** Not tried. The smallest margin at T = 0.25 is 0.023 in κ.

## Addition, 24 December 2026: N_↑ and N_↓ both fixed, different by at most 1

- The Foundation has published a Lean proof of the exponent 1/4 for T >= 200/697 = 0.28694 at doping 1/8 with N_↑ = N_↓ fixed. Our first version did not cover these sectors (see the point on fixed N_↑ and N_↓ above).
- `balanced.md` covers them for T >= 0.25. The idea: the limit argument needs a state in which operators may change S_z, because the certificates use spin rotations. The trace over one sector is not of this kind. The trace at fixed N with the weight K/(2S+K) on the total spin S is, and it agrees with the sector up to a factor K. The weight adds T[ln g_K, B] to the inequalities, which is O(1/K) for local B.
- No new certificates and no new numbers. `proof.md`, the programs, the certificates and their outputs are unchanged.
- The argument does not extend to |N_↑ - N_↓| >= 2: for a difference of order L² the weight has an edge that acts like a magnetic field.
- Review by a second agent: every step derived again, no error. It asked for one sentence, on the condition Tr M_S >= 0 in (B1), which was added.
