# H15: one pair operator on cylinders and on tori (U = 8, t' = -0.2, doping 1/8, zero temperature)

A table of one connected d-wave pair correlator, with one normalisation, for our own DMRG states on cylinders of width 4 and 6, the exact 4x4 torus (on which we also test our extrapolation), and published wave functions on tori of side 12 to 32. All values are in units of 10^-5 unless stated otherwise.

## First result: at width 4 the state depends on the boundary around the ring

**At total spin 0 the boundary around the ring changes the state that DMRG finds: S(8) is zero within 1.1 on the periodic ring and 9.1 at the largest size on the antiperiodic one (extrapolated 10.0 ± 3.4, an estimated error).** 16x4 cylinder, same operator, same code, same sizes; S(8) is the correlator at distance 8.

**The value on the antiperiodic ring is fragile.** It belongs to the lowest state found with total spin 0.

- The lowest state found with total spin 1 lies 0.13 higher at 2000 multiplets and 0.14 higher at 4000 (three starts at 2000: 0.13, 0.13 and 0.16; one at 4000; at small sizes the order depends on the start), but which spin the ground state has is undecided by our rule. See "Total spin and other starts".
- In the spin 1 state S(8) is smaller: 1.3 and 4.3 from the two ends at 4000 multiplets, against 8.4 and 8.5 for spin 0. The spin 1 state is not converged in the number of states: it is neither mirror-symmetric nor symmetric around the ring (change of rho 5e-02).
- The error ± 3.4 is an estimate, not a bound. The same rule fails on the antiperiodic 4x4 cylinder, in two of the four windows inside the limit of weights that we had set for it. See "The extrapolation rule against exact cases".

<!-- contrast -->
| multiplets | periodic: S(8) | other channel, pi(8) | discarded weight | antiperiodic: S(8) | other channel, pi(8) | discarded weight |
|---|---|---|---|---|---|---|
| 165 | 0.0 | 5.1 | 3.1e-04 | 0.0 | 0.0 | 7.7e-04 |
| 250 | 0.0 | 8.2 | 2.2e-04 | 0.0 | 0.0 | 6.0e-04 |
| 400 | 0.0 | 11.3 | 1.3e-04 | -0.1 | 0.0 | 4.9e-04 |
| 630 | 0.0 | 14.6 | 6.9e-05 | -0.1 | 0.0 | 3.8e-04 |
| 1000 | -0.1 | 16.9 | 3.8e-05 | 2.4 | 0.0 | 3.0e-04 |
| 2000 | -0.1 | 18.8 | 1.4e-05 | 6.3 | 0.0 | 1.6e-04 |
| 4000 | - | - | - | 8.4 | -0.2 | 6.5e-05 |
| 6000 | - | - | - | 9.1 | -0.3 | 3.8e-05 |
<!-- end contrast -->

Both rings at the same size, for all geometries (raw values at the largest converged size that both have):

<!-- rings -->
| geometry | d | multiplets | periodic: S(d) | discarded weight | antiperiodic: S(d) | discarded weight |
|---|---|---|---|---|---|---|
| 8x4 | 4 | 2000 | 0.5 | 7.8e-06 | 84.9 | 1.5e-04 |
| 16x4 | 8 | 2000 | -0.1 | 1.4e-05 | 6.3 | 1.6e-04 |
| 24x4 | 8 | 2000 | 0.0 | 1.5e-05 | 3.8 | 1.3e-04 |
| 24x4 | 12 | 2000 | 0.0 | 1.5e-05 | 0.3 | 1.3e-04 |
| 16x6 | 4 | 4000 | 4.3 | 1.6e-04 | 2.5 | 7.3e-05 |
| 16x6 | 8 | 4000 | 0.1 | 1.6e-04 | 0.0 | 7.3e-05 |
<!-- end rings -->

- **Periodic ring:** S(8) is zero within 1.1. Pair correlations exist, but in the channel that changes sign around the ring, which this operator does not see.
- **Antiperiodic ring:** S(8) grows with every size from 1000 multiplets on, where the state changes from three regions of holes to two; the other channel is zero. The sizes 4000 and 6000 were added because the value still grew at 2000, and in order to reach a label, which needs more large sizes. The rule below gives S(8) = 10.0 ± 3.4 for total spin 0: not zero by this rule, with an estimated error. Earlier versions called this "resolved". We withdraw the word (§ in the tables), because the spin of the ground state is not decided.
- **This value is S(d), not the order parameter.** Q(r_c), the quantity of the torus fits, is the mean of the correlator over all pairs of sites at least r_c apart, where r_c is half the largest distance between two sites; it includes sites near the open ends. The same rule gives 8.4 ± 5.5 for it on 16x4, which is only a bound: at most 11.2.
- **24x4, antiperiodic:** unresolved. The raw S(8) grows to 6.7 at 4000, S(12) to 0.7, and the hole pattern still changes within the fitted sizes. A second start (three stripes instead of an even spread) ends in the same pattern: at 4000 the energies differ by 0.0008 and S(d) for d ≥ 4 by at most 0.5; at 2000 S(5) still differs by 1.8, more than the limit of 1.5 set before for "one state".

Q(r_c) with the same rule (labels as for Table 1; r_c = 3.6, 7.6, 11.5 and 7.6 for 8x4, 16x4, 24x4 and 16x6):

<!-- cylQ -->
| geometry | ring | run | largest size | Q(r_c), raw | Q(r_c), value | upper limit | label |
|---|---|---|---|---|---|---|---|
| 8x4 | P | 1 | 2000 | 0.8 | 0.9 ± 1.2 | 1.9 | zero |
| 8x4 | A | 1 | 4000 | 54.9 | 56.4 ± 7.8 | 60.1 | unresolved |
| 16x4 | P | 1 | 2000 | 0.0 | 0.0 ± 1.0 | 1.0 | unresolved |
| 16x4 | P | 2 | 2000 | 0.0 | 0.0 ± 1.0 | 1.0 | zero |
| 24x4 | P | 1 | 2000 | 0.0 | 0.0 ± 1.0 | 1.0 | zero |
| 24x4 | P | 2 | 1000 | 0.0 | 0.0 ± 1.0 | 1.0 | zero |
| 16x4 | A | 1 | 6000 | 6.6 | 8.4 ± 5.5 | 11.2 | bound § |
| 16x4 | A | 2 | 2000 | 3.4 | 43.1 ± 100.1 | 83.7 | unresolved † |
| 16x4 | A | 3 | 1000 | 1.8 | 20.1 ± 46.6 | 39.3 | unresolved |
| 24x4 | A | 1 | 4000 | 1.2 | 2.7 ± 4.7 | 5.1 | unresolved † |
| 24x4 | A | 2 | 4000 | 1.2 | 2.4 ± 3.9 | 4.5 | unresolved † |
| 16x6 | P | 1 | 4000 | 0.1 | 0.2 ± 1.3 | 1.3 | unresolved |
| 16x6 | P | 2 | 4000 | 0.1 | 0.2 ± 1.3 | 1.3 | unresolved |
| 16x6 | A | 1 | 2000 | 0.0 | 0.0 ± 1.0 | 1.0 | unresolved |
| 16x6 | A | 2 | 4000 | 0.0 | 0.0 ± 1.0 | 1.0 | unresolved |
<!-- end cylQ -->

- **What it means:** at fixed width and total spin 0, the uniform d-wave pair correlation depends on the boundary around the ring. A cylinder value quoted for one boundary is not a property of the width.
- **What it does not mean:** nothing about the infinite plane, and nothing about long-range order on a cylinder, where power-law order is the most that is possible. The two rings are different finite systems with different hole patterns, and the DMRG states are the lowest found, not proved ground states.

## Total spin and other starts

All runs of this package outside this section keep the total spin at 0. This is a restriction, not a result. On two small clusters with an antiperiodic ring of four sites the exact ground state has total spin 1. They are at other dopings: 1/4 (2x4, 6 electrons) and 1/6 (3x4, 10 electrons). At doping 1/8, on the antiperiodic 4x4 cylinder with 14 electrons, the exact ground state has total spin 0 (E = -10.7846; the lowest level with odd total spin is -10.7784).

The small clusters:

<!-- small_spin -->
| cluster | electrons | ring | total spin | exact energy | DMRG | lowest | pair elements compared | largest difference | largest difference in rho |
|---|---|---|---|---|---|---|---|---|---|
| 4x2 | 6 | P | 0 | -5.561823 | -5.561823 | yes | 108 | 3.7e-13 | 8.0e-13 |
| 4x2 | 6 | P | 1 | -5.371314 | -5.371314 |  | 108 | 1.7e-08 | 1.7e-07 |
| 4x2 | 6 | P | 2 | -5.154463 | -5.154463 |  | 108 | 1.3e-12 | 1.4e-11 |
| 4x2 | 6 | A | 0 | -5.888715 | -5.888715 | yes | 108 | 1.8e-12 | 7.7e-12 |
| 4x2 | 6 | A | 1 | -5.838142 | -5.838142 |  | 108 | 1.4e-13 | 9.3e-13 |
| 4x2 | 6 | A | 2 | -5.227645 | -5.227645 |  | 108 | 1.3e-12 | 1.6e-11 |
| 2x4 | 6 | P | 0 | -6.409296 | -6.409296 | yes | 48 | 4.4e-13 | 1.6e-12 |
| 2x4 | 6 | P | 1 | -6.191498 | -6.191498 |  | 48 | 8.6e-13 | 2.5e-12 |
| 2x4 | 6 | P | 2 | -5.571623 | -5.571623 |  | 48 | 2.2e-11 | 8.8e-11 |
| 2x4 | 6 | A | 0 | -6.009971 | -6.009971 |  | - | - | - |
| 2x4 | 6 | A | 1 | -6.154866 | -6.154866 | yes | 48 | 3.0e-13 | 2.0e-12 |
| 2x4 | 6 | A | 2 | -5.752084 | -5.752084 |  | 48 | 1.2e-10 | 6.5e-10 |
| 3x4 | 10 | P | 0 | -8.997025 | -8.997025 | yes | - | - | - |
| 3x4 | 10 | P | 1 | -8.733410 | -8.733409 |  | - | - | - |
| 3x4 | 10 | A | 0 | -8.421665 | -8.421665 |  | - | - | - |
| 3x4 | 10 | A | 1 | -8.484223 | -8.484223 | yes | - | - | - |
<!-- end small_spin -->

`code/spin_test.py` computes this table: exact levels, and the DMRG program with fixed total spin 0, 1 and 2. On 8 sites all pair elements and rho are compared as well, wherever the lowest state of a sector is the wanted one.

**Periodic ring: higher by our rule, from a single start with the higher spin.** Spin 1 lies higher on 8x4 and on 16x4. On 16x4 its S(8) and Q(r_c) are zero as well, so the zero does not come from the restriction to spin 0.

**Antiperiodic 16x4 ring: undecided.** At 2000 multiplets spin 1 lies 0.132 higher, but the extrapolated difference is 0.30 ± 0.35. At 4000 it lies 0.140 higher, extrapolated 0.17 ± 0.09. By the energies alone this would be "higher". The spin 1 state, however, goes from 3 regions of holes at 2000 to 2 at 4000, and our condition for a valid extrapolation asks for one pattern in the window. In the window up to 2000 it is the spin 0 state that changes, from 3 regions to 2. The run at 4000 was an exception: it was decided after the outcome at 2000 was known, and against our own condition for further computing time (a difference of at most 0.1313; it was 0.1324). It was agreed beforehand that its outcome stands.

**The pair correlator differs between the two spins.** At 4000 multiplets S(8) is 1.3 and 4.3 from the two ends for spin 1, against 8.4 and 8.5 for spin 0. The spin 1 state is not mirror-symmetric, and its S(8) still grows with size, so we give no limit for it. At d = 4 the result depends on the end: 20.7 and 8.6 for spin 1, 20.9 and 21.5 for spin 0.

**8x4, antiperiodic ring: undecided too,** because the number of hole regions changes within the window. Spin 1 lies 0.080 higher at 4000. There both spins have one region of holes and nearly the same density, but S(4) is 8.8 and 20.3 from the two ends for spin 1, against 81.2 and 81.2 for spin 0.

**Spin 2** was computed on the antiperiodic rings only, up to 2000 multiplets, because the rule asks for it when spin 1 is not decided. It lies 0.225 higher on 16x4 (extrapolated 0.42 ± 0.34: undecided) and 0.270 higher on 8x4 (extrapolated 0.22 ± 0.29: undecided). On 16x4 the energies alone would say "higher", and version 4 of this file said so. But within the window the spin 0 state goes from 3 regions of holes to 2. The written condition asked for one pattern in the state with spin and was silent on the spin 0 state; we now ask it of both, which can only weaken an outcome. Against the spin 0 fit through 2000/4000/6000, which our rule does not allow because the sizes differ, the difference would be 0.27 ± 0.09.

<!-- spin_energy -->
| geometry | ring | total spin | start | multiplets | energy above spin 0 | sizes of the fit | energy above spin 0, extrapolated | one pattern, falling weights: this state / spin 0 | outcome |
|---|---|---|---|---|---|---|---|---|---|
| 16x4 | A | 1 | even | 2000 | 0.1324 ± 0.0090 | 630/1000/2000 | 0.295 ± 0.350 | yes / no | undecided |
| 16x4 | A | 1 | even | 4000 | 0.1399 ± 0.0090 | 1000/2000/4000 | 0.174 ± 0.087 | no / yes | undecided |
| 16x4 | A | 1 | 2 stripes, unpaired electrons in the middle, by the reviewing agent | 2000 | 0.1269 ± 0.0090 | 630/1000/2000 | 0.181 ± 0.398 | yes / no | undecided |
| 16x4 | A | 1 | even, unpaired electrons in the middle, by the reviewing agent | 2000 | 0.1627 ± 0.0090 | 630/1000/2000 | 0.179 ± 4.138 | no / no | undecided |
| 16x4 | P | 1 | even | 2000 | 0.0923 ± 0.0090 | 630/1000/2000 | 0.064 ± 0.047 | yes / yes | higher |
| 8x4 | A | 1 | even | 2000 | 0.0936 ± 0.0045 | 630/1000/2000 | 0.824 ± 5.812 | no / yes | undecided |
| 8x4 | A | 1 | even | 4000 | 0.0803 ± 0.0045 | 1000/2000/4000 | 0.094 ± 1.048 | no / yes | undecided |
| 8x4 | P | 1 | even | 2000 | 0.1239 ± 0.0045 | 630/1000/2000 | 0.117 ± 0.010 | yes / yes | higher |
| 16x4 | A | 2 | even | 2000 | 0.2247 ± 0.0090 | 630/1000/2000 | 0.416 ± 0.342 | yes / no | undecided |
| 8x4 | A | 2 | even | 2000 | 0.2695 ± 0.0045 | 630/1000/2000 | 0.222 ± 0.288 | no / yes | undecided |
<!-- end spin_energy -->

<!-- spin -->
| geometry | ring | total spin | start | multiplets | S(4) | S(6) | S(8) | label at the largest d | Q(r_c) | label of Q | regions of holes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 16x4 | P | 0 | 2 stripes | 2000 | 2.1 ± 1.7 | -0.5 ± 1.1 | -0.1 ± 1.1 | zero | 0.0 ± 1.0 | zero | 4 |
| 16x4 | P | 1 | even | 2000 | 1.9 ± 1.4 | -0.5 ± 1.1 | -0.1 ± 1.1 | zero | 0.0 ± 1.0 | zero | 4 |
| 16x4 | A | 0 | even | 6000 | 21.0 ± 4.4 | 10.6 ± 3.0 | 10.0 ± 3.4 | withdrawn § | 8.4 ± 5.5 | bound § | 2 |
| 16x4 | A | 1 | even | 4000 | 24.1 ± 21.3 | 10.8 ± 7.8 | 1.6 ± 1.7 | unresolved † | 2.2 ± 2.6 | unresolved † | 2 |
| 16x4 | A | 1 | 2 stripes, unpaired electrons in the middle, by the reviewing agent | 2000 | 26.3 ± 21.3 | 12.4 ± 13.9 | 1.3 ± 2.4 | zero ‡ | 2.6 ± 5.4 | bound ‡ | 3 |
| 16x4 | A | 1 | even, unpaired electrons in the middle, by the reviewing agent | 2000 | 596.2 ± 1418.5 | -22.0 ± 54.9 | 13.4 ± 31.3 | unresolved, weight rises | 11.8 ± 27.8 | unresolved, weight rises | 3 |
| 16x4 | A | 2 | even | 2000 | 38.8 ± 22.2 | 16.2 ± 17.2 | 1.8 ± 3.0 | zero ‡ | 2.0 ± 3.0 | zero ‡ | 3 |
| 8x4 | P | 0 | even | 2000 | 0.7 ± 1.6 | - | - | zero | 0.9 ± 1.2 | zero | 2 |
| 8x4 | P | 1 | even | 2000 | 0.2 ± 2.1 | - | - | zero | 0.6 ± 1.3 | zero | 2 |
| 8x4 | A | 0 | even | 4000 | 81.6 ± 10.6 | - | - | unresolved | 56.4 ± 7.8 | unresolved | 1 |
| 8x4 | A | 1 | even | 4000 | 13.5 ± 12.6 | - | - | unresolved † | 28.8 ± 47.7 | unresolved † | 1 |
| 8x4 | A | 2 | even | 2000 | -31.3 ± 71.9 | - | - | unresolved † | -17.9 ± 38.8 | unresolved † | 1 |
<!-- end spin -->

The rule was written before the first run with spin 1 on 16x4: *lower* or *higher* only if the energy difference exceeds the error both at the largest common size (error 0.009 on 16x4 and 0.0045 on 8x4, from the convergence limits of the two runs) and after the extrapolation (both energy errors added in squares); otherwise *undecided*. The condition on the pattern and the weights was added after the values of spin 1 at 2000 were known and before the run at 4000 started. That it applies to both states was added after all values were known, when a reviewing agent had found the gap.

**Three starts with total spin 1 on the antiperiodic 16x4 ring.** Our start couples the two unpaired electrons at the end of the path. The reviewing agent ran two more, with the unpaired electrons in the middle (in `code/prod.py`: `--start stripes2_mid` and `uniform_mid`). At 400 multiplets the first of them lies 0.032 below our listed state with spin 0, at 2000 0.127 above it. Entries: energy above the listed spin 0 state at the same size; regions of holes; S(8) from the two ends; change of rho around the ring.

<!-- starts -->
| multiplets | even | 2 stripes, unpaired electrons in the middle, by the reviewing agent | even, unpaired electrons in the middle, by the reviewing agent |
|---|---|---|---|
| 165 | +0.120; 4; 0.0 and -0.1; 1.1e-01 | +0.235; 2; 0.0 and 0.0; 1.0e-01 | +0.037; 4; 0.0 and 0.0; 1.1e-01 |
| 250 | +0.111; 3; 0.0 and -0.2; 9.1e-02 | +0.154; 2; 0.0 and 0.0; 7.5e-02 | +0.042; 4; 0.0 and 0.0; 1.1e-01 |
| 400 | +0.102; 3; -0.1 and -0.2; 7.3e-02 | -0.032; 3; 0.1 and 0.1; 7.6e-02 | +0.073; 4; 0.0 and 0.0; 9.7e-02 |
| 630 | +0.032; 3; 0.0 and 0.3; 7.8e-02 | +0.005; 3; 0.2 and 0.4; 7.3e-02 | +0.140; 3; 0.0 and 0.0; 6.8e-02 |
| 1000 | +0.097; 3; 0.2 and 0.7; 7.4e-02 | +0.081; 3; 0.5 and 1.1; 6.8e-02 | +0.150; 3; 0.2 and 0.1; 2.2e-02 |
| 2000 | +0.132; 3; 1.0 and 2.9; 6.3e-02 | +0.127; 3; 0.8 and 2.7; 5.8e-02 | +0.163; 3; 1.3 and 1.2; 2.7e-02 |
| 4000 | +0.140; 2; 1.3 and 4.3; 4.7e-02 | - | - |
<!-- end starts -->

The three starts have not reached one state: the numbers of states are too small for total spin 1. In the third column the discarded weight rises from 630 to 1000 multiplets, so this run gets no label.

The second table uses the reference rung Lx/4, like Table 1. The states with spin 1 and 2 on the antiperiodic 16x4 ring are not mirror-symmetric: from the other end the raw S(8) is 4.3 and 3.2, larger than the 1.3 and 1.0 from this end. The reviewing agent's first start with spin 1 gives 2.7 there against 0.8. The label "zero" for spin 2 and for this start therefore holds for one end only. For spin above 0, rho is the mean over up and down, that is over the whole multiplet; for a single spin-polarised state the subtracted part would differ.

**Exchanged starts.** The final state of one ring at 2000 multiplets is the start on the other ring:

<!-- exchanged -->
| ring | multiplets | energy | energy of the listed state | difference | regions of holes | regions, listed state | S(4) | S(6) | S(8) | S(8), listed state | outcome |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 2000 | -46.3006 | -46.2981 | -0.0025 | 2 | 2 | 20.5 | 7.6 | 6.2 | 6.3 | one state |
| P | 2000 | -48.1058 | -48.1057 | -0.0001 | 4 | 4 | 1.9 | -0.5 | -0.1 | -0.1 | one state |
<!-- end exchanged -->

Rule, written before the runs: *one state* if the energies differ by at most 0.0064, the number of hole regions is the same and S(4) to S(8) agree within 1.5. Both rings pass. The two-region state put on the periodic ring returns to four regions, and the four-region state put on the antiperiodic ring returns to two. So with total spin 0 the difference between the rings does not come from these starts. We had expected that the four regions might survive on the antiperiodic ring; they did not.

## The extrapolation rule against exact cases

On the 4x4 torus the rule passes where the weights are small; on the antiperiodic 4x4 cylinder it fails in two of four such windows, for the correlator and for the energy. So its errors are estimates, not bounds, on the 16x4 ring too.

### 4x4 torus

Every label rests on an extrapolation in the discarded weight. On the 4x4 torus the exact ground state is known, so the rule can be tested. Our DMRG states of eight sizes were written out as full vectors, and their pair correlator was computed at every distance with the code of the exact calculation. C(a,b) is the mean over the displacements (a,b) and their mirror images. The entries are |extrapolated - exact| divided by the stated error, for each window of three successive sizes; above 1 (bold) the rule misses. The size 400 did not converge and is left out, as everywhere.

<!-- test -->
| window | discarded weights | C(0,1) | C(1,1) | C(0,2) | C(1,2) | C(2,2) | S(1) | S(2) | energy | energy, narrow error |
|---|---|---|---|---|---|---|---|---|---|---|
| 165/250/630 | 1.4e-03 to 5.3e-04 | 0.40 | 0.40 | 0.00 | 0.00 | 0.05 | 0.41 | 0.05 | 0.79 | 0.79 |
| 250/630/1000 | 1.3e-03 to 1.8e-04 | 0.29 | 0.29 | 0.18 | 0.13 | 0.27 | 0.36 | 0.38 | 0.72 | 0.72 |
| 630/1000/1400 | 5.3e-04 to 7.0e-05 | 0.32 | 0.02 | 0.28 | 0.43 | 0.28 | **1.55** | 0.99 | 0.29 | **1.44** |
| 1000/1400/2000 | 1.8e-04 to 3.1e-05 | 0.09 | 0.39 | 0.14 | 0.17 | 0.22 | 0.56 | 0.35 | 0.18 | 0.18 |
| 1400/2000/3000 | 7.0e-05 to 1.2e-05 | 0.01 | 0.20 | 0.02 | 0.01 | 0.02 | 0.43 | 0.06 | 0.64 | **3.20** |
| 2000/3000/4000 | 3.1e-05 to 5.0e-06 | 0.18 | 0.13 | 0.03 | 0.04 | 0.04 | 0.27 | 0.02 | 0.83 | **1.26** |
<!-- end test -->

- **Correlators: the rule holds on this torus where the weights are small, but not on every cluster (next section).** Fixed before the comparison: the windows with all weights up to 1.7e-04 decide. There 14 of 14 values lie within their errors, the worst at 0.43. These are not independent: the windows share two sizes, and S(1) and S(2) are sums of the same correlators. C(a,b) averages over directions and hides the largest error of C(0,1): at 2000 multiplets it is -8.5 to one side along the length, 88.4 to the other and 41.2 around the ring; the mean, 40.6, equals the exact 40.6. The window 1.8e-04 to 3.1e-05, the closest to that of the antiperiodic 16x4 ring (1.6e-04 to 3.8e-05), passes too, the worst value at 0.56. With a first weight of 5.3e-04 one value fails: S(1), by 1.55 errors. The windows behind "resolved" and "withdrawn" in Table 1 start at 1.6e-04 or less. A label from a window that starts above 1.8e-04 is marked ‡: this test does not support it.
- **What the failure looks like.** From 630 multiplets on, S(1) drifts one way with every size, and faster per weight as the weight falls, so the extrapolation stops short of the exact value. S(8) on the antiperiodic 16x4 ring also drifts one way (table above). If the rule misses there in the same manner, the value is larger than 10.0 ± 3.4. On the 4x4 cylinder below the miss has the other sign: the rule gives far too much. So we cannot say in which direction S(8) on the 16x4 ring would be wrong.
- **Energy: our first error was too small.** It was the largest of three distances: to the quadratic fit, to the line through the last two sizes, and a fifth of the distance to the raw value. It misses in 3 of the 6 windows of the table, by up to 3.2 errors. A second 4x4 run with other sizes (250, 500 and 1000 multiplets, not in the table) missed by 4.0 errors. The error now used is at least the full distance between the raw and the extrapolated value. It was chosen after this test and covers these seven windows. On the antiperiodic 4x4 cylinder it misses in 2 of 6 windows, by 2.4 and 6.5 errors.
- **What the test does not cover.** The distances are at most 2.8, and the two operators share sites at all of them except (1,2) and (2,2). The values are 4 to 33 times larger than S(8) on the antiperiodic 16x4 ring. None of them is near zero, so the label "zero" is not tested. And the exact state has a uniform density, so no pattern of holes can change between the sizes. A discarded weight on 16 sites is not the same measure of quality as on 64.

Values behind the table (energies are those of the full vectors):

<!-- test_raw -->
| multiplets | discarded weight | energy | C(0,1) | C(1,1) | C(0,2) | C(1,2) | C(2,2) | S(1) | S(2) |
|---|---|---|---|---|---|---|---|---|---|
| 165 | 1.4e-03 | -11.6563 | 1038.6 | 31.6 | 311.3 | 115.5 | 82.5 | 139.4 | 120.2 |
| 250 | 1.3e-03 | -11.7625 | 1108.5 | 74.1 | 321.7 | 150.4 | 140.6 | 225.7 | 166.8 |
| 630 | 5.3e-04 | -12.0585 | 49.7 | -334.4 | 307.6 | 121.9 | 161.3 | -161.6 | 179.6 |
| 1000 | 1.8e-04 | -12.0840 | 46.3 | -333.2 | 305.8 | 123.2 | 162.3 | -159.0 | 179.8 |
| 1400 | 7.0e-05 | -12.0920 | 43.1 | -333.6 | 304.9 | 123.5 | 163.2 | -152.4 | 179.7 |
| 2000 | 3.1e-05 | -12.0960 | 40.6 | -334.4 | 304.4 | 123.2 | 163.2 | -142.5 | 179.1 |
| 3000 | 1.2e-05 | -12.0978 | 40.4 | -334.3 | 303.9 | 123.1 | 163.1 | -135.2 | 178.5 |
| 4000 | 5.0e-06 | -12.0983 | 40.4 | -334.2 | 303.8 | 123.0 | 163.1 | -130.6 | 178.3 |
| exact | - | -12.0985 | 40.6 | -334.0 | 303.8 | 123.0 | 163.1 | -126.1 | 178.2 |
<!-- end test_raw -->

### Antiperiodic 4x4 cylinder: the rule fails

A reviewing agent found this case (14 electrons, total spin 0, open along the length). We repeated its run with the same program and start; the two agree in every digit, so this is no independent check. The exact states are. S(3) is the mean over the pairs between the two end rungs, the only distance at which the two operators share no site.

The exact ground state has ring momentum ±π/2 and is twofold degenerate (E = -10.78456; lowest levels with even total spin and momentum 0 and π: -10.77242 and -10.71700). A DMRG run can converge to any combination of the two states. This need not be symmetric around the ring, and S(3) depends a little on the combination. The table gives the exact mean over both states and the range over their real combinations; a miss is counted from the nearest end of this range. Only the product part of C changes with the combination: the ring mean of <Delta†_x Delta_y> between the end rungs is the same in all of them, by the symmetry around the ring and along the length.

<!-- cyl44 -->
| multiplets | discarded weight | energy | regions of holes | change of rho around the ring | S(3) |
|---|---|---|---|---|---|
| 165 | 4.9e-04 | -10.71759 | 1 | 8.5e-02 | 72.6 |
| 250 | 2.7e-04 | -10.75493 | 1 | 9.6e-02 | 74.6 |
| 400 | 1.1e-04 | -10.77279 | 1 | 9.7e-02 | 68.3 |
| 630 | 3.8e-05 | -10.77962 | 1 | 8.9e-02 | 55.3 |
| 1000 | 6.7e-06 | -10.78220 | 1 | 7.6e-02 | 40.1 |
| 1500 | 1.1e-06 | -10.78419 | 1 | 4.2e-02 | 9.4 |
| 2000 | 2.8e-07 | -10.78436 | 1 | 4.1e-02 | 7.3 |
| 3000 | 3.3e-08 | -10.78445 | 1 | 4.0e-02 | 5.9 |
| exact, mean of both states | - | -10.78456 | 1 | - | 3.6 |
| exact, smallest | - | -10.78456 | 1 | - | 3.6 |
| exact, largest | - | -10.78456 | 1 | - | 3.9 |
<!-- end cyl44 -->

<!-- cyl44win -->
| window | discarded weights | S(3), value | miss in errors | energy, value | miss in errors |
|---|---|---|---|---|---|
| 165/250/400 | 4.9e-04 to 1.1e-04 | 68.9 ± 23.1 | **2.81** | -10.79116 ± 0.01837 | 0.36 |
| 250/400/630 | 2.7e-04 to 3.8e-05 | 55.5 ± 24.1 | **2.14** | -10.78398 ± 0.00435 | 0.14 |
| 400/630/1000 | 1.1e-04 to 6.7e-06 | 41.5 ± 14.6 | **2.58** | -10.78290 ± 0.00070 | **2.38** |
| 630/1000/1500 | 3.8e-05 to 1.1e-06 | 19.8 ± 44.7 | 0.36 | -10.78368 ± 0.00096 | 0.92 |
| 1000/1500/2000 | 6.7e-06 to 2.8e-07 | 6.7 ± 7.2 | 0.38 | -10.78451 ± 0.00015 | 0.35 |
| 1500/2000/3000 | 1.1e-06 to 3.3e-08 | 6.1 ± 1.8 | **1.19** | -10.78444 ± 0.00002 | **6.52** |
<!-- end cyl44win -->

- **The miss.** The window 400/630/1000, inside the limit of 1.7e-04, gives S(3) = 41.5 ± 14.6, while the same run reaches 5.9 at 3000 and the exact value lies between 3.6 and 3.9: a miss of 2.6 errors. S(3) misses in 4 of the 6 windows, the energy in 2. Of the 4 windows inside the limit 2 miss, 400/630/1000 and 1500/2000/3000: S(3) by 2.6 and 1.2 errors, the energy by 2.4 and 6.5. So on this cluster small weights do not protect against a miss.
- **What our conditions do not see.** The number of hole regions is the same at every size, the sweeps are converged and the weights fall. Still S(3) drops between 1000 and 1500, and the state at 3000 still lies 0.00012 above it.
- **What it is.** Around the ring rho changes by 8e-02 to 1e-01 here, against 5e-04 for the 16x4 state at 6000. For real combinations of the two exact ground states this change lies between 0.017 and 0.036. The states at 400 to 1000, which lie 0.002 to 0.012 above the exact energy, are therefore no such combination: they still contain a part outside the ground level, and S(3) is sensitive to it, more than ten times the exact value. The size at which this part disappears cannot be read off from the smaller sizes.
- **What follows for 16x4.** That state is symmetric around the ring, so this sign of trouble is absent there. This is a difference between the two cases, not a proof that the rule holds on 16x4: ± 3.4 stays an estimate. We added no condition after seeing these values.

## What the table decides

1. **The published torus values differ by far more than their definitions explain, but not all use the same operator.** Chen et al. and Shang and Yang use the operator below. Rende et al. (Eqs. 7 and 11) and Loehr and Clark (Eq. 21) keep one of the four spin components. That gives Q plus a triplet part, which is not printed and vanishes only at long distance and only if the pairs there are singlets. The points of Rende et al. are read from their figure by Chen et al. Among the states with the same operator the values at L = 32 still go from -0.1 ± 0.5 to 24.0 ± 1.3.
2. **At equal size the published states fall into three groups, far apart.**
   - No pair order resolved: the states of Loehr and Clark (periodic boundary and mean over boundary twists) and of Shang and Yang, at L = 32 1.1 ± 0.9 and -0.1 ± 0.5, against 21.5 ± 1.5 for the Pfaffian state, 24.0 ± 1.3 for NN-GPEPS and 13.6 ± 0.8 for NN-fPEPS, all with stripes. On 8x8 Loehr and Clark do find a positive value, 10.9 ± 1.3 (periodic) and 6.0 ± 1.3 (twist mean). The authors call the Shang-Yang series exploratory.
   - Striped with positive Q: Pfaffian and NN-GPEPS agree at L = 24 and 32 (1.0 and 1.3 combined errors), but not at L = 16 (4.6), and NN-fPEPS is lower than both by a factor of 1.5 to 1.9.
   - Weakly modulated: BCS backflow (one spin component) and the second, weakly modulated NN-GPEPS branch of Chen et al. ("NN-GPEPS 6n" in the tables) agree at L = 24 (1.3) and lie 3.0 to 3.7 times above the striped ones.
   - The energy hardly separates the first two groups: at L = 32 the Loehr-Clark state lies 0.0003 per site above the Pfaffian state (-0.74543(4) against -0.74569(1)), and its network was trained on 8x8 only. The energies of Shang and Yang have errors of 0.004 per site.
3. **The infinite-size value from the tori depends on the fit form and on the smallest size.** Pfaffian, window r_c: -4.1 ± 7.7 (1/L), 12.4 ± 2.2 (1/L²); without L = 16: 10.3 ± 6.6 and 16.7 ± 3.6. The first is consistent with no order, the last is not, so this ansatz leaves the question open. The states of Loehr and Clark and of Shang and Yang extrapolate to zero within 1.7 errors in every fit. The clear difference at equal size does not survive every fit: with 1/L and all sizes the Pfaffian and the Loehr-Clark state agree (0.9 combined errors), with 1/L² they do not (4.0). NN-GPEPS gives 12.6 ± 5.7 to 25.9 ± 7.1, positive in every fit, but the 1/L fit through all sizes by 2.2 errors only.
4. **Which published infinite-size numbers agree.** In units of the order parameter, Rende et al. give 0.022(1) from their plot of the order parameter against 1/L. The 1/L fit of Q through the same points, as read by Chen et al., gives 0.019(4). The fits 0.011(3) (NN-GPEPS, striped) and 0.019(4) (BCS backflow) agree within 1.6 combined errors (distances computed in Q), only because the second error is large. 0.011(3) and 0.021(2) (NN-GPEPS, weakly modulated) do not agree (3.4). CP-AFQMC, 0.017(3), agrees with every NN-GPEPS fit of the striped branch and with the 1/L fits of the weakly modulated states; it is 2.6 combined errors above the 1/L fit of the Pfaffian state.
5. **At width 4 the state depends on the boundary around the ring** (first result above). Periodic ring: S(d) is zero within 1 to 2 for d ≥ 5, on 16x4 and 24x4. Antiperiodic ring, total spin 0: raw values larger at every length. On 16x4 S(d) is not zero at d = 5 to 8, while Q(r_c) is only bounded. With total spin 1 S(8) is smaller there, and the spin of the ground state is undecided. So this ring gives no answer on pair order.
6. **Width 6 is unresolved.** S(4) still grows with the number of states on both rings. S(8) is at most 0.1 so far. For orientation only, the formula for upper limits gives 7.7 / 3.5 / 1.9 / 1.3 at d = 5 to 8 on the periodic ring and 3.7 / 1.2 / 1.1 / 1.1 on the antiperiodic one. Our rule asks for 8000 multiplets before such a limit counts. In energy the two rings differ by 0.027 per site at width 4 and by 0.003 at width 6 (raw, largest sizes), so the boundary matters less there.

**What it does not decide:** whether the infinite plane superconducts. At fixed width a cylinder has at most power-law pair order; two widths with different hole patterns are not a series in the width. The torus states are variational. At L = 24 the striped NN-GPEPS state has the lowest energy (-0.74658 per site); the Pfaffian state lies 0.0007, the second NN-GPEPS branch 0.0016 and the BCS backflow state 0.0026 above it.

## The quantity

- Operator: Delta_x = 1/4 sum_e s_e S(x, x+e) over the four neighbours, S(x,y) = (c_x↑ c_y↓ - c_x↓ c_y↑)/√2, s = +1 along the length and -1 around the ring. On an antiperiodic ring the bonds across the seam also carry the sign of the hopping there.
- Correlator: C(x,y) = <Delta†_x Delta_y> - 1/16 sum s s' [rho(x,y) rho(x',y') + rho(x,y') rho(x',y)], with rho = <c†_σ c_σ> per spin. This is C_p of Chen et al. (arXiv:2610.30321, Eq. 2).
- **S(d)**: mean of C over both heights, x on rung Lx/4 and y on rung Lx/4 + d. On a torus: the mean over a row at distance d, along x and along y. Other reference rungs are in a table below.
- **Q(r_c)**: mean of C over all pairs with |x-y| ≥ r_c, r_c = half the largest distance. This is the squared order parameter of Chen et al.; the order parameter is √Q.
- **pi(d)**: connected correlator of the vertical bonds alone, with the sign (-1)^y around the ring. It is not part of the operator above and is listed to show where the pairs of the periodic width-4 ring are.

## Table 1: cylinders, own DMRG

Length open, ring periodic (P) or antiperiodic (A), all runs with total spin 0. "Largest size" counts SU(2) multiplets (about 2.6 U(1) states each). Every run starts from its own product state unless the data file says otherwise.

<!-- cyl -->
| geometry | ring | run | largest size | S(4) | S(6) | S(8) | S(12) | label at d = 4 / 6 / 8 / 12 |
|---|---|---|---|---|---|---|---|---|
| 8x4 | P | 1 | 2000 | 0.5; 0.7 ± 1.6 | - | - | - | zero |
| 8x4 | A | 1 | 4000 | 81.2; 81.6 ± 10.6 | - | - | - | unres. |
| 16x4 | P | 1 | 2000 | 1.9; 2.1 ± 1.6 | -0.5; -0.5 ± 1.1 | -0.1; -0.1 ± 1.1 | - | unres. / unres. / unres. |
| 16x4 | P | 2 | 2000 | 1.9; 2.1 ± 1.7 | -0.5; -0.5 ± 1.1 | -0.1; -0.1 ± 1.1 | - | resolved / zero / zero |
| 24x4 | P | 1 | 2000 | 0.5; 0.9 ± 2.1 | -0.1; -0.2 ± 1.1 | 0.0; 0.0 ± 1.0 | 0.0; 0.0 ± 1.0 | zero / zero / zero / zero |
| 24x4 | P | 2 | 1000 | -0.1; 0.9 ± 3.4 | -0.1; -0.2 ± 1.2 | 0.0; 0.1 ± 1.1 | 0.0; 0.0 ± 1.0 | zero / zero / zero / zero |
| 16x4 | A | 1 | 6000 | 20.5; 21.0 ± 4.4 | 9.8; 10.6 ± 3.0 | 9.1; 10.0 ± 3.4 | - | unres. / withdrawn § / withdrawn § |
| 16x4 | A | 2 | 2000 | 20.3; 42.7 ± 57.0 | 8.7; 16.9 ± 21.4 | 6.1; 71.3 ± 164.1 | - | unres. † / unres. † / unres. † |
| 16x4 | A | 3 | 1000 | 34.7; 54.9 ± 51.6 | 6.8; 53.5 ± 117.7 | 3.1; 38.1 ± 88.5 | - | unres. / unres. / unres. |
| 24x4 | A | 1 | 4000 | 10.3; 9.5 ± 46.6 | 11.3; 15.7 ± 19.6 | 6.7; 10.2 ± 9.8 | 0.7; 1.1 ± 2.0 | unres. † / unres. † / unres. † / unres. † |
| 24x4 | A | 2 | 4000 | 9.9; 8.9 ± 45.8 | 11.0; 16.0 ± 27.9 | 6.6; 10.3 ± 10.2 | 0.7; 1.1 ± 2.0 | unres. † / unres. † / unres. † / unres. † |
| 16x6 | P | 1 | 4000 | 4.3; 7.3 ± 8.6 | 0.7; 1.6 ± 3.3 | 0.1; 0.2 ± 1.2 | - | unres. / unres. / unres. |
| 16x6 | P | 2 | 4000 | 4.3; 7.1 ± 8.0 | 0.7; 1.6 ± 3.2 | 0.1; 0.2 ± 1.2 | - | unres. / unres. / unres. |
| 16x6 | A | 1 | 2000 | 1.3; 3.1 ± 5.5 | 0.0; 0.0 ± 1.1 | 0.0; 0.0 ± 1.0 | - | unres. / unres. / unres. |
| 16x6 | A | 2 | 4000 | 2.5; 4.7 ± 6.6 | 0.0; 0.1 ± 1.2 | 0.0; 0.0 ± 1.1 | - | unres. / unres. / unres. |
<!-- end cyl -->

**Value and error.** Linear and quadratic fit in the discarded weight through the last three sizes; the value is the fit with the larger modulus, the error is 2.5 times the spread of the raw value and both fits, plus 1. The factor was chosen with the 16x4 values known, after a rule without it had missed S(4) by up to 6.4 errors. It was then tested on the periodic 24x4 ring, small sizes against larger ones: 0 of 18 values outside. Nine of them are S(d), all zero; the other nine are pi(d), the closest at 0.9989 of its error.
**Labels**, for runs with at least four converged sizes: "zero" or "resolved" if the error is at most 4, "bound" if the upper limit is at most 12, else "unresolved". Upper limit: the largest modulus of the raw value and the two fits, plus their spread, plus 1. Width 6 needs a size of 8000 or more for a label; the largest here is 4000.

**"Unresolved" is a statement on the size of the error, not on zero.** On the antiperiodic 8x4 ring S(4) = 81.6 ± 10.6, clearly not zero, but the error is above the limit of 4 and the value above the limit of 12.

**When the rules were fixed.** The limits 4 and 12 and the four sizes: on 23 December. Known then were the periodic 16x4 ring and a short antiperiodic 8x4 run to 500, too unconverged to use. The limit 12 was the smallest S(d) of the three striped torus states, the only torus maps we had; it is not the smallest published torus value. The size of 8000, and that each distance has its own label: after the periodic width-6 values up to 4000 were known. Three conditions came later. After the antiperiodic 24x4 values were seen: a run gets no label if the number of hole regions changes within the three fitted sizes (†), because the fit then joins different states. After the test on the 4x4 torus: the mark ‡ for a label from a window that starts above a weight of 1.8e-04, outside the range in which that test passes. After the reviewing agent's runs: a run gets no label if the discarded weight rises within the three sizes; this concerns one of these runs only. All three only weaken labels. Run 1 of the periodic 16x4 ring has no label because only three of its sizes were run; run 2 ends in the same state.

**"Converged"** is a statement on the sweeps at one size, not on the state: the last full sweep changed the energy by less than 1e-04 per site, and S(d) and pi(d) by less than a third of the spread of their fits (at least 0.4, and 1.3 for the first three sizes).

### S(d) from other reference rungs

<!-- inner -->
| geometry | ring | run | d | rungs | raw, smallest to largest | mean, raw | mean, value | label |
|---|---|---|---|---|---|---|---|---|
| 16x4 | P | 2 | 4 | 6 | 0.5 to 2.2 | 1.5 | 1.8 ± 1.8 | resolved |
| 16x4 | P | 2 | 5 | 5 | 0.2 to 1.3 | 0.6 | 0.7 ± 1.3 | zero |
| 16x4 | P | 2 | 6 | 4 | -0.5 to -0.1 | -0.3 | -0.3 ± 1.1 | zero |
| 16x4 | P | 2 | 7 | 3 | 0.1 to 0.3 | 0.2 | 0.2 ± 1.1 | zero |
| 16x4 | P | 2 | 8 | 2 | -0.1 to -0.1 | -0.1 | -0.1 ± 1.1 | zero |
| 16x4 | A | 1 | 4 | 6 | 10.5 to 41.2 | 24.1 | 23.5 ± 6.1 | unresolved |
| 16x4 | A | 1 | 5 | 5 | 7.8 to 24.5 | 16.2 | 16.8 ± 2.3 | withdrawn § |
| 16x4 | A | 1 | 6 | 4 | 9.8 to 12.7 | 11.2 | 12.3 ± 3.6 | withdrawn § |
| 16x4 | A | 1 | 7 | 3 | 9.5 to 9.5 | 9.5 | 10.4 ± 3.2 | withdrawn § |
| 16x4 | A | 1 | 8 | 2 | 9.1 to 9.1 | 9.1 | 10.0 ± 3.3 | withdrawn § |
| 24x4 | A | 1 | 4 | 10 | 9.8 to 59.9 | 28.3 | 35.5 ± 53.2 | unresolved † |
| 24x4 | A | 1 | 5 | 9 | 8.2 to 56.4 | 24.9 | 33.1 ± 44.5 | unresolved † |
| 24x4 | A | 1 | 6 | 8 | 9.1 to 34.0 | 17.9 | 25.2 ± 26.0 | unresolved † |
| 24x4 | A | 1 | 7 | 7 | 8.7 to 18.6 | 11.3 | 16.8 ± 14.5 | unresolved † |
| 24x4 | A | 1 | 8 | 6 | 6.6 to 7.6 | 7.1 | 10.9 ± 10.3 | unresolved † |
| 24x4 | A | 1 | 12 | 2 | 0.6 to 0.7 | 0.7 | 1.1 ± 2.0 | unresolved † |
| 16x6 | P | 1 | 4 | 6 | 1.2 to 6.2 | 3.9 | 6.5 ± 7.3 | unresolved |
| 16x6 | P | 1 | 5 | 5 | 1.0 to 3.1 | 2.0 | 3.8 ± 5.6 | unresolved |
| 16x6 | P | 1 | 6 | 4 | 0.6 to 0.7 | 0.7 | 1.5 ± 3.1 | unresolved |
| 16x6 | P | 1 | 7 | 3 | 0.2 to 0.2 | 0.2 | 0.5 ± 1.7 | unresolved |
| 16x6 | P | 1 | 8 | 2 | 0.1 to 0.1 | 0.1 | 0.2 ± 1.2 | unresolved |
| 16x6 | A | 2 | 4 | 6 | 0.2 to 2.5 | 1.1 | 2.8 ± 5.4 | unresolved |
| 16x6 | A | 2 | 5 | 5 | 0.6 to 0.9 | 0.7 | 1.8 ± 3.6 | unresolved |
| 16x6 | A | 2 | 6 | 4 | 0.0 to 0.4 | 0.2 | 0.6 ± 1.9 | unresolved |
| 16x6 | A | 2 | 7 | 3 | 0.0 to 0.0 | 0.0 | 0.0 ± 1.0 | unresolved |
| 16x6 | A | 2 | 8 | 2 | 0.0 to 0.0 | 0.0 | 0.0 ± 1.1 | unresolved |
<!-- end inner -->

Both rungs lie at least Lx/4 - 1 rungs from the ends. The averages were defined after the values of S(d) were known. For d ≤ 5 the value depends strongly on the reference rung, on the antiperiodic 24x4 ring by a factor of 6 at d = 4, so S(4) and S(5) in Table 1 are values at one place, not of the bulk. At d = 7 on 16x4 two independent reference rungs agree within 0.1; at d = 8 the two rungs are mirror images and give one value.

### Symmetry around the ring

The exact ground state of a ring, if it is not degenerate, does not change when all sites are shifted by one around the ring (with the sign of the seam). A DMRG state of finite size may. "Change of rho" is the largest change of an entry of the one-particle matrix under this shift, at the largest converged size.

<!-- ringsym -->
| geometry | ring | run | multiplets | change of rho | spread of the density on a rung | d | C averaged over y, smallest to largest over x |
|---|---|---|---|---|---|---|---|
| 8x4 | P | 1 | 2000 | 1.0e-04 | 1.6e-05 | 4 | 0.4 to 0.5 |
| 8x4 | A | 1 | 4000 | 7.5e-04 | 1.9e-04 | 4 | 80.7 to 81.6 |
| 16x4 | P | 1 | 2000 | 1.5e-04 | 1.9e-05 | 8 | -0.1 to -0.1 |
| 16x4 | P | 2 | 2000 | 1.5e-04 | 1.9e-05 | 8 | -0.1 to -0.1 |
| 24x4 | P | 1 | 2000 | 1.6e-04 | 1.9e-05 | 12 | 0.0 to 0.0 |
| 24x4 | P | 2 | 1000 | 4.1e-04 | 5.9e-05 | 12 | 0.0 to 0.0 |
| 16x4 | A | 1 | 6000 | 5.0e-04 | 1.2e-04 | 8 | 9.0 to 9.1 |
| 16x4 | A | 2 | 2000 | 1.6e-02 | 1.8e-02 | 8 | 5.7 to 6.4 |
| 16x4 | A | 3 | 1000 | 3.8e-02 | 6.1e-02 | 8 | 2.2 to 4.1 |
| 24x4 | A | 1 | 4000 | 8.9e-03 | 9.0e-03 | 12 | 0.6 to 0.7 |
| 24x4 | A | 2 | 4000 | 7.9e-03 | 8.1e-03 | 12 | 0.6 to 0.7 |
| 16x6 | P | 1 | 4000 | 2.7e-03 | 1.2e-03 | 8 | 0.1 to 0.1 |
| 16x6 | P | 2 | 4000 | 2.7e-03 | 1.3e-03 | 8 | 0.1 to 0.1 |
| 16x6 | P | block2 | 1000 | 7.9e-03 | 4.9e-03 | 8 | 0.0 to 0.0 |
| 16x6 | A | 1 | 2000 | 2.0e-03 | 9.4e-04 | 8 | 0.0 to 0.0 |
| 16x6 | A | 2 | 4000 | 1.4e-03 | 3.1e-04 | 8 | 0.0 to 0.0 |
| 16x4 | A | spin 1 | 4000 | 4.7e-02 | 3.4e-02 | 8 | 1.3 to 1.3 |
| 16x4 | A | spin 1, review 1 | 2000 | 5.8e-02 | 4.3e-02 | 8 | 0.5 to 1.0 |
| 16x4 | A | spin 1, review 2 | 2000 | 2.7e-02 | 2.8e-02 | 8 | 0.6 to 2.0 |
| 16x4 | P | spin 1 | 2000 | 4.1e-04 | 6.4e-05 | 8 | -0.1 to -0.1 |
| 8x4 | A | spin 1 | 4000 | 1.1e-03 | 5.0e-04 | 4 | 8.1 to 9.3 |
| 8x4 | P | spin 1 | 2000 | 2.6e-04 | 5.0e-05 | 4 | -0.4 to -0.2 |
| 16x4 | A | spin 2 | 2000 | 6.0e-02 | 5.9e-02 | 8 | 0.7 to 1.3 |
| 8x4 | A | spin 2 | 2000 | 7.1e-02 | 7.0e-02 | 4 | -3.5 to -2.3 |
| 16x4 | A | exchanged start | 2000 | 3.9e-03 | 4.7e-03 | 8 | 6.0 to 6.3 |
| 16x4 | P | exchanged start | 2000 | 1.5e-04 | 1.9e-05 | 8 | -0.1 to -0.1 |
<!-- end ringsym -->

On the antiperiodic 16x4 ring the change falls to 5e-04 at 6000. The other two starts stop at 2000 and 1000 and still change by 1.6e-02 and 3.8e-02: their sweeps are converged, their number of states is not.

### Energies

<!-- energy -->
| geometry | ring | run | largest size | discarded weight | energy | extrapolated | per site | regions of holes |
|---|---|---|---|---|---|---|---|---|
| 8x4 | P | 1 | 2000 | 7.8e-06 | -23.5814 | -23.5842 ± 0.0028 | -0.7370 | 2 |
| 8x4 | A | 1 | 4000 | 5.2e-05 | -22.7398 | -22.7624 ± 0.0225 | -0.7113 | 1 |
| 16x4 | P | 1 | 2000 | 1.4e-05 | -48.1057 | -48.1206 ± 0.0148 | -0.7519 | 4 |
| 16x4 | P | 2 | 2000 | 1.4e-05 | -48.1057 | -48.1212 ± 0.0155 | -0.7519 | 4 |
| 24x4 | P | 1 | 2000 | 1.5e-05 | -72.6352 | -72.6654 ± 0.0302 | -0.7569 | 6 |
| 24x4 | P | 2 | 1000 | 3.9e-05 | -72.5909 | -72.6649 ± 0.0740 | -0.7569 | 6 |
| 16x4 | A | 1 | 6000 | 3.8e-05 | -46.3995 | -46.4294 ± 0.0299 | -0.7255 | 2 |
| 16x4 | A | 2 | 2000 | 1.5e-04 | -46.2928 | -46.8299 ± 1.0494 | -0.7317 | 2 |
| 16x4 | A | 3 | 1000 | 2.8e-04 | -46.1257 | -46.5704 ± 1.3881 | -0.7277 | 2 |
| 24x4 | A | 1 | 4000 | 7.0e-05 | -70.0020 | -70.2349 ± 0.2376 | -0.7316 | 3 |
| 24x4 | A | 2 | 4000 | 7.0e-05 | -70.0028 | -70.2383 ± 0.3459 | -0.7316 | 3 |
| 16x6 | P | 1 | 4000 | 1.6e-04 | -70.2865 | -70.6821 ± 0.3955 | -0.7363 | 3 |
| 16x6 | P | 2 | 4000 | 1.6e-04 | -70.2863 | -70.6930 ± 0.4068 | -0.7364 | 3 |
| 16x6 | A | 1 | 2000 | 1.3e-04 | -70.3778 | -70.8196 ± 0.4418 | -0.7377 | 6 |
| 16x6 | A | 2 | 4000 | 7.3e-05 | -70.5492 | -70.7803 ± 0.2311 | -0.7373 | 6 |
| 16x4 | A | spin 1 | 4000 | 6.0e-05 | -46.2361 | -46.2781 ± 0.0420 | -0.7231 | 2 |
| 16x4 | A | spin 1, review 1 | 2000 | 1.1e-04 | -46.1712 | -46.3914 ± 0.2202 | -0.7249 | 3 |
| 16x4 | A | spin 1, review 2 | 2000 | 2.1e-04 | -46.1354 | -46.3938 ± 4.1251 | -0.7249 | 3 |
| 16x4 | P | spin 1 | 2000 | 3.9e-05 | -48.0134 | -48.0574 ± 0.0440 | -0.7509 | 4 |
| 8x4 | A | spin 1 | 4000 | 1.0e-04 | -22.6595 | -22.6682 ± 1.0480 | -0.7084 | 1 |
| 8x4 | P | spin 1 | 2000 | 2.5e-05 | -23.4576 | -23.4672 ± 0.0097 | -0.7334 | 2 |
| 16x4 | A | spin 2 | 2000 | 1.1e-04 | -46.0734 | -46.1568 ± 0.0833 | -0.7212 | 3 |
| 8x4 | A | spin 2 | 2000 | 1.3e-04 | -22.4465 | -22.5929 ± 0.1464 | -0.7060 | 1 |
| 4x4 | A | 1 | 3000 | 3.3e-08 | -10.7844 | -10.7844 ± 0.0000 | -0.6740 | 1 |
| 8x4 torus | P | 1 | 2000 | 2.1e-04 | -24.4685 | -24.5844 ± 0.1159 | -0.7683 | 3 |
| 8x4 torus | P | 2 | 1000 | 4.0e-04 | -24.3776 | -24.6620 ± 0.2844 | -0.7707 | 3 |
| 4x4 torus | P | 1 | 4000 | 5.0e-06 | -12.0984 | -12.0988 ± 0.0004 | -0.7562 | 1 |
| 4x4 torus | P | 2 | 1000 | 2.0e-04 | -12.0866 | -12.1435 ± 0.0569 | -0.7590 | 2 |
<!-- end energy -->

Extrapolation: linear in the discarded weight through the last three converged sizes. Error: the largest of the distance to the raw value, to the quadratic fit, and to the line through the last two sizes. A region of holes is a connected group of rungs with more holes than the mean.

At width 6, on the antiperiodic 24x4 ring and on the 8x4 torus the last weights are near or above 1e-04. The extrapolated energies there are orientation, not bounds.

### Fit window and fit form in the discarded weight

<!-- cylfit -->
| run | d | raw | linear, last 3 | quadratic, last 3 | linear, last 4 | quadratic, last 4 |
|---|---|---|---|---|---|---|
| 8x4_P_1 | 4 | 0.47 | 0.60 | 0.72 | 0.43 | 0.69 |
| 8x4_A_1 | 4 | 81.19 | 81.62 | 77.77 | 87.80 | 69.01 |
| 16x4_P_1 | 4 | 1.88 | 1.89 | 2.13 | - | - |
| 16x4_P_1 | 8 | -0.10 | -0.11 | -0.14 | - | - |
| 16x4_P_2 | 4 | 1.88 | 1.98 | 2.14 | 1.92 | 2.13 |
| 16x4_P_2 | 8 | -0.10 | -0.12 | -0.14 | -0.11 | -0.14 |
| 24x4_P_1 | 4 | 0.49 | 0.75 | 0.93 | 0.68 | 0.92 |
| 24x4_P_1 | 8 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |
| 24x4_P_2 | 4 | -0.07 | 0.46 | 0.91 | 0.24 | 0.77 |
| 24x4_P_2 | 8 | 0.03 | 0.04 | 0.06 | 0.04 | 0.05 |
| 16x4_A_1 | 4 | 20.55 | 21.04 | 19.67 | 22.26 | 20.06 |
| 16x4_A_1 | 8 | 9.07 | 9.88 | 10.02 | 10.14 | 9.70 |
| 16x4_A_2 | 4 | 20.31 | 36.56 | 42.70 | 28.18 | 51.30 |
| 16x4_A_2 | 8 | 6.06 | 16.00 | 71.30 | 8.05 | 32.27 |
| 16x4_A_3 | 4 | 34.65 | 54.90 | 41.59 | 51.04 | 61.41 |
| 16x4_A_3 | 8 | 3.10 | 6.14 | 38.11 | 3.62 | 11.98 |
| 24x4_A_1 | 4 | 10.28 | 9.46 | -7.95 | 12.89 | -0.82 |
| 24x4_A_1 | 8 | 6.70 | 10.24 | 8.98 | 9.20 | 11.78 |
| 24x4_A_2 | 4 | 9.95 | 8.90 | -7.97 | 13.08 | -1.98 |
| 24x4_A_2 | 8 | 6.64 | 10.30 | 6.63 | 9.38 | 11.22 |
| 16x6_P_1 | 4 | 4.26 | 5.27 | 7.28 | - | - |
| 16x6_P_1 | 8 | 0.06 | 0.07 | 0.16 | - | - |
| 16x6_P_2 | 4 | 4.31 | 5.28 | 7.11 | - | - |
| 16x6_P_2 | 8 | 0.06 | 0.07 | 0.15 | - | - |
| 16x6_A_1 | 4 | 1.34 | 1.88 | 3.14 | 1.22 | 2.37 |
| 16x6_A_1 | 8 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 16x6_A_2 | 4 | 2.46 | 3.22 | 4.72 | 2.63 | 3.99 |
| 16x6_A_2 | 8 | 0.01 | 0.01 | 0.03 | 0.00 | 0.01 |
| torus_8x4_1 | 4 | 3.77 | 4.55 | 5.29 | 4.38 | 4.82 |
| torus_8x4_2 | 4 | 2.74 | 4.13 | 3.99 | - | - |
<!-- end cylfit -->

"Last 4" against "last 3" is the fit with and without the smallest size.

### The channel that changes sign around the ring, pi(d): raw value, then extrapolated value

<!-- cylpi -->
| geometry | ring | run | pi(4) | pi(6) | pi(8) | pi(12) |
|---|---|---|---|---|---|---|
| 8x4 | P | 1 | 46.7, 47.5 ± 3.1 | - | - | - |
| 8x4 | A | 1 | -6.8, -8.4 ± 5.1 | - | - | - |
| 16x4 | P | 1 | 35.8, 34.4 ± 4.7 | 42.4, 42.8 ± 5.2 | 18.8, 20.0 ± 4.0 | - |
| 16x4 | P | 2 | 35.9, 34.6 ± 5.1 | 42.4, 42.2 ± 4.2 | 18.8, 20.0 ± 3.9 | - |
| 24x4 | P | 1 | 47.2, 45.5 ± 7.6 | 21.1, 21.8 ± 2.9 | 19.1, 20.2 ± 3.9 | 9.6, 12.2 ± 7.4 |
| 24x4 | P | 2 | 50.8, 47.8 ± 22.5 | 19.9, 21.8 ± 5.9 | 17.6, 20.8 ± 8.9 | 6.5, 11.1 ± 12.4 |
| 16x4 | A | 1 | -1.6, -2.2 ± 2.5 | -0.4, -0.4 ± 1.1 | -0.3, -0.4 ± 1.3 | - |
| 16x4 | A | 2 | -0.6, -21.8 ± 53.9 | -0.6, 1.8 ± 7.8 | 0.0, -1.6 ± 5.2 | - |
| 16x4 | A | 3 | -0.2, -2.6 ± 6.9 | -0.1, -1.8 ± 5.4 | -0.0, -0.7 ± 2.6 | - |
| 24x4 | A | 1 | 0.7, 1.1 ± 3.1 | -0.3, -0.4 ± 1.2 | -0.2, -0.6 ± 1.9 | -0.0, 0.0 ± 1.0 |
| 24x4 | A | 2 | 0.8, 1.3 ± 5.6 | -0.3, -0.4 ± 1.5 | -0.2, -0.6 ± 1.9 | -0.0, 0.0 ± 1.0 |
| 16x6 | P | 1 | -3.5, -5.6 ± 6.1 | 0.5, 0.9 ± 2.1 | 0.0, 0.0 ± 1.1 | - |
| 16x6 | P | 2 | -3.7, -5.5 ± 5.5 | 0.5, 0.9 ± 2.0 | 0.0, 0.0 ± 1.1 | - |
| 16x6 | A | 1 | 9.0, 11.3 ± 6.7 | 4.1, 6.6 ± 7.1 | 1.6, 3.3 ± 5.3 | - |
| 16x6 | A | 2 | 9.6, 10.7 ± 3.8 | 5.2, 7.0 ± 5.5 | 2.6, 4.5 ± 5.8 | - |
<!-- end cylpi -->

On the periodic width-4 ring, pairs on vertical bonds at the same height correlate positively and pairs shifted by one site negatively, with equal strength. The operator averages over the heights and cancels them. This pairing on four-site rings is known from Chung et al. 2020 (t' = -0.25), who also show that it is special to width 4. Xu et al. 2024 leave width 4 out of their extrapolation because its pairing symmetry can differ.

## Table 2: tori

Our own small tori (both directions periodic; S along the length from one rung):

<!-- small -->
| torus | method | energy per site | S |
|---|---|---|---|
| 4x4 | exact | -0.75616 | S(2) = 178; corner C(2,2) = 163 |
| 8x4 | DMRG, run 1, 2000 multiplets | -0.7646 | S(3) = -0.1, S(4) = 3.8 (raw, 2.1e-04 discarded) |
| 8x4 | DMRG, run 2, 1000 multiplets | -0.7618 | S(3) = -0.9, S(4) = 2.7 (raw, 4.0e-04 discarded) |
<!-- end small -->

Both are too small for the size fits: on 4x4 the bonds of the two operators touch at every distance along the length, and the 8x4 state still discards a weight of 2e-04 at 2000 multiplets, where S(4) has grown from 2.7 to 3.8.

Published wave functions, S(d) recomputed here from the authors' correlation maps. In brackets the error of the last digits: the independent errors of the map times the ratio of the error that the authors publish for the long-distance value to the independent one (2.4 to 5.2).

<!-- tori -->
| state | L | S(4), x / y | S(8), x / y | S(12), x / y | S(16), x / y |
|---|---|---|---|---|---|
| NN-GPEPS | 16 | 37(4) / 31(8) | 30(5) / 34(5) | - | - |
| NN-GPEPS | 24 | 28(8) / 33(20) | 27(7) / 24(6) | 28(9) / 21(7) | - |
| NN-GPEPS | 32 | 30(9) / 29(5) | 25(4) / 26(5) | 24(8) / 19(7) | 24(4) / 20(5) |
| NN-fPEPS | 16 | 17(14) / 26(6) | 23(4) / 19(11) | - | - |
| NN-fPEPS | 32 | 16(3) / 15(3) | 14(4) / 16(3) | 15(4) / 12(3) | 10(4) / 16(4) |
| Pfaffian | 16 | 50(4) / 45(6) | 37(8) / 46(4) | - | - |
| Pfaffian | 24 | 26(6) / 29(6) | 26(3) / 26(4) | 20(3) / 25(3) | - |
| Pfaffian | 32 | 30(6) / 24(6) | 21(4) / 23(5) | 19(8) / 23(6) | 21(6) / 18(5) |
<!-- end tori -->

Q in the window r_c:

<!-- Q -->
| pattern | state | L = 12 | L = 16 | L = 20 | L = 24 | L = 32 |
|---|---|---|---|---|---|---|
| stripes | NN-GPEPS | - | 33.8 ± 1.4 | - | 23.3 ± 1.7 | 24.0 ± 1.3 |
| stripes | NN-fPEPS | - | 22.6 ± 2.5 | - | - | 13.6 ± 0.8 |
| stripes | Pfaffian | - | 43.8 ± 1.6 | - | 25.2 ± 1.0 | 21.5 ± 1.5 |
| weak | BCS backflow | 127.2 ± 7.1 | 104.7 ± 7.8 | 88.0 ± 6.5 | 86.4 ± 8.8 | - |
| weak | NN-GPEPS 6n | 107.5 ± 5.1 | - | - | 75.0 ± 2.3 | - |
<!-- end Q -->

The striped rows and "NN-GPEPS 6n" are from Chen et al., with the operator of this file. The BCS backflow values are those of Rende et al. (arXiv:2608.12465), one spin component, read from their figure and converted by Chen et al. "Weak" stands for a weak modulation without a sharp peak, as Chen et al. describe both states.

Two more papers treat the same case, up to L = 32, in the same window r_c. Their maps are not public, so other windows are not possible. The last two columns give the distance in combined errors.

<!-- other -->
| state | L | Q | energy per site | operator | Pfaffian is higher by | NN-GPEPS (striped) is higher by |
|---|---|---|---|---|---|---|
| Loehr-Clark network | 16 | -1.2 ± 1.3 | -0.74455(4) | one spin component | 21.7 | 18.4 |
| Loehr-Clark network | 24 | -2.4 ± 2.0 | -0.74544(4) | one spin component | 12.5 | 9.9 |
| Loehr-Clark network | 32 | 1.1 ± 0.9 | -0.74543(4) | one spin component | 11.7 | 14.7 |
| Loehr-Clark network, twist average | 16 | -0.3 ± 1.4 | - | one spin component | 20.2 | 16.8 |
| Loehr-Clark network, twist average | 24 | 1.3 ± 1.1 | - | one spin component | 15.9 | 10.9 |
| Loehr-Clark network, twist average | 32 | 1.0 ± 1.4 | - | one spin component | 10.0 | 12.1 |
| Shang-Yang, series | 16 | -0.2 ± 3.3 | - | same operator | 12.0 | 9.5 |
| Shang-Yang, series | 24 | -0.2 ± 1.5 | - | same operator | 14.5 | 10.6 |
| Shang-Yang, series | 32 | -0.8 ± 2.5 | -0.736(6) | same operator | 7.7 | 8.9 |
| Shang-Yang, best state | 16 | -17.4 ± 11.4 | -0.7466(38) | same operator | 5.3 | 4.5 |
| Shang-Yang, best state | 32 | -0.1 ± 0.5 | -0.7476(37) | same operator | 13.8 | 17.8 |
<!-- end other -->

"One spin component" (Loehr and Clark, Eq. 21): normalised to the same value at long distance, but at finite distance it also contains a triplet part, which we cannot remove from the printed numbers. Their states are not projected on symmetries; on 8x8 projection raises their Q, and larger sizes were not projected. The Shang-Yang values are read from the drawing of their Fig. 5C; the same reading gives the Pfaffian, NN-fPEPS and BCS backflow points of that figure within 0.1 of the values above. Their series uses parameters transferred from L = 16. Viteritti et al. (arXiv:2604.21978) give 8x8 only.

Their fits in the size, in the published window (`*` and the errors as in the table of fits below):

<!-- otherfits -->
| state | 1/L, all | 1/L, without the smallest | 1/L², all | 1/L², without the smallest |
|---|---|---|---|---|
| Loehr-Clark network | 3.0 ± 2.8 | 11.3 ± 7.0 * | 1.4 ± 1.7 | 5.4 ± 3.3 * |
| Loehr-Clark network, twist average | 2.8 ± 2.9 | 0.1 ± 6.6 * | 1.8 ± 1.6 | 0.6 ± 3.5 * |
| Shang-Yang, series | -1.1 ± 5.7 | -2.6 ± 10.9 * | -0.6 ± 2.8 | -1.6 ± 6.0 * |
| Shang-Yang, best state | 17.2 ± 11.4 * | - | 5.7 ± 3.9 * | - |
<!-- end otherfits -->

### Pairwise at equal size

<!-- equal -->
| L | state 1 | state 2 | pattern | ratio | difference in combined errors |
|---|---|---|---|---|---|
| 12 | BCS backflow | NN-GPEPS 6n | same | 1.18 | 2.2 |
| 16 | BCS backflow | NN-GPEPS | different | 3.10 | 9.0 |
| 16 | BCS backflow | NN-fPEPS | different | 4.63 | 10.1 |
| 16 | BCS backflow | Pfaffian | different | 2.39 | 7.7 |
| 16 | NN-GPEPS | NN-fPEPS | same | 1.49 | 3.9 |
| 16 | NN-GPEPS | Pfaffian | same | 0.77 | 4.6 |
| 16 | NN-fPEPS | Pfaffian | same | 0.52 | 7.1 |
| 24 | BCS backflow | NN-GPEPS | different | 3.71 | 7.0 |
| 24 | BCS backflow | NN-GPEPS 6n | same | 1.15 | 1.3 |
| 24 | BCS backflow | Pfaffian | different | 3.43 | 6.9 |
| 24 | NN-GPEPS | NN-GPEPS 6n | different | 0.31 | 18.4 |
| 24 | NN-GPEPS | Pfaffian | same | 0.93 | 1.0 |
| 24 | NN-GPEPS 6n | Pfaffian | different | 2.98 | 20.2 |
| 32 | NN-GPEPS | NN-fPEPS | same | 1.76 | 7.0 |
| 32 | NN-GPEPS | Pfaffian | same | 1.12 | 1.3 |
| 32 | NN-fPEPS | Pfaffian | same | 0.63 | 4.7 |
<!-- end equal -->

### Fits in the size: window, form, with and without the smallest size

<!-- fits -->
| state | window | 1/L, all | 1/L, without the smallest | 1/L², all | 1/L², without the smallest |
|---|---|---|---|---|---|
| NN-GPEPS | 0.75 r_c | 12.8 ± 5.8 | 26.1 ± 6.2 * | 19.8 ± 2.6 | 25.1 ± 3.1 * |
| NN-GPEPS | 1 r_c | 12.6 ± 5.7 | 25.9 ± 7.1 * | 19.5 ± 2.6 | 24.8 ± 3.6 * |
| NN-GPEPS | 1.25 r_c | 15.0 ± 4.8 | 26.9 ± 8.7 * | 20.6 ± 2.3 | 25.4 ± 4.3 * |
| NN-GPEPS | 1.5 r_c | 13.6 ± 7.1 | 30.1 ± 14.0 * | 20.0 ± 3.5 | 27.1 ± 7.3 * |
| NN-fPEPS | 0.75 r_c | 4.3 ± 2.8 * | - | 10.6 ± 1.2 * | - |
| NN-fPEPS | 1 r_c | 4.6 ± 2.9 * | - | 10.6 ± 1.3 * | - |
| NN-fPEPS | 1.25 r_c | 4.7 ± 3.7 * | - | 10.5 ± 1.6 * | - |
| NN-fPEPS | 1.5 r_c | 2.2 ± 5.0 * | - | 9.0 ± 2.3 * | - |
| Pfaffian | 0.75 r_c | -3.8 ± 6.1 | 8.1 ± 5.9 * | 13.1 ± 1.5 | 16.0 ± 3.2 * |
| Pfaffian | 1 r_c | -4.1 ± 7.7 | 10.3 ± 6.6 * | 12.4 ± 2.2 | 16.7 ± 3.6 * |
| Pfaffian | 1.25 r_c | -4.0 ± 7.4 | 9.6 ± 8.4 * | 12.0 ± 2.0 | 16.0 ± 4.6 * |
| Pfaffian | 1.5 r_c | -3.3 ± 8.0 | 11.9 ± 14.6 * | 12.2 ± 3.4 | 17.2 ± 8.1 * |
| BCS backflow | 1 r_c | 37.7 ± 14.9 | 43.3 ± 28.9 | 69.7 ± 8.1 | 67.4 ± 15.0 |
| NN-GPEPS 6n | 1 r_c | 42.5 ± 6.8 * | - | 64.2 ± 3.5 * | - |
<!-- end fits -->

`*` as many parameters as sizes: the fit is exact and its quality cannot be tested. Errors are widened by the square root of chi² per degree of freedom where that is above 1. NN-fPEPS has two sizes only. Fits by a constant and all chi² are in `tables/tori_fits.csv`.

### Against CP-AFQMC (Xu et al. 2024: order parameter 0.017(3), Q = 28.9 ± 10.2)

<!-- afqmc -->
| state | fit | Q at infinite size | distance from CP-AFQMC, in combined errors |
|---|---|---|---|
| NN-GPEPS | 1/L, all | 12.6 ± 5.7 | 1.4 |
| NN-GPEPS | 1/L^2, all | 19.5 ± 2.6 | 0.9 |
| NN-GPEPS | 1/L, without the smallest | 25.9 ± 7.1 | 0.2 |
| NN-GPEPS | 1/L^2, without the smallest | 24.8 ± 3.6 | 0.4 |
| NN-fPEPS | 1/L, all | 4.6 ± 2.9 | 2.3 |
| NN-fPEPS | 1/L^2, all | 10.6 ± 1.3 | 1.8 |
| Pfaffian | 1/L, all | -4.1 ± 7.7 | 2.6 |
| Pfaffian | 1/L^2, all | 12.4 ± 2.2 | 1.6 |
| Pfaffian | 1/L, without the smallest | 10.3 ± 6.6 | 1.5 |
| Pfaffian | 1/L^2, without the smallest | 16.7 ± 3.6 | 1.1 |
| BCS backflow | 1/L, all | 37.7 ± 14.9 | 0.5 |
| BCS backflow | 1/L^2, all | 69.7 ± 8.1 | 3.1 |
| BCS backflow | 1/L, without the smallest | 43.3 ± 28.9 | 0.5 |
| BCS backflow | 1/L^2, without the smallest | 67.4 ± 15.0 | 2.1 |
| NN-GPEPS 6n | 1/L, all | 42.5 ± 6.8 | 1.1 |
| NN-GPEPS 6n | 1/L^2, all | 64.2 ± 3.5 | 3.3 |
<!-- end afqmc -->

That number is the response to a small pairing field extrapolated in size and field, not a correlator; the comparison assumes that both give the same order parameter in the infinite system.

## Cylinders against tori

- **Periodic width 4:** S(8) is at most 1.2, against 14 to 46 for the three striped states with public maps. Q(r_c) is zero within 1.0 to 1.2, like that of the states without resolved pair order.
- **Antiperiodic width 4:** S(8) = 10.0 ± 3.4 on 16x4 lies between the two groups; the smallest S(8) of the striped states is 14 (NN-fPEPS at L = 32). Q(r_c) is at most 11.2, against 13.6 to 24.0 for the striped states at L = 32 and about zero for the others.
- **Width 6** falls faster with d than both and is not converged: nothing can be read from the comparison yet.
- The boundary changes the state, not only the correlator. At width 4 the periodic ring is lower by 1.7 in energy (-48.1 against -46.4, 64 sites) and has regions of holes four rungs apart, the antiperiodic one eight rungs apart. At width 6 the extrapolated energies of the two rings do not differ within their errors (table of energies), but the hole patterns do: three regions of holes on the periodic ring and six on the antiperiodic one (a period of about three rungs).
- So these cylinders neither confirm nor exclude the torus values. A test needs width 6 or 8 converged on both rings.

## Published cylinder values

None could be converted to this operator, so none is in the table.

| paper | content | why not |
|---|---|---|
| Xu et al. 2024, arXiv:2303.08376 | order parameter in a pairing field | not a correlator at zero field; width 4 left out |
| Jiang, Devereaux 2019; Jiang et al. 2020, Phys. Rev. Research 2, 033073 | width 4, t' = -0.25 | vertical bonds at equal height only, which do not fix the average over heights |
| Chung et al. 2020, Phys. Rev. B 102, 041106 | width 4, t' = -0.25 | components in figures only, other t' |
| Jiang et al. 2024, Phys. Rev. B 109, 085121 | width 6, mainly U = 12 | other U and doping |
| Jiang et al. 2026, arXiv:2511.18644 | width 8, t' = -0.25, U = 12 | decay lengths of vertical bonds only: 1.1 (antiperiodic) and 1.5 (periodic) at doping 1/8 on 32x8, so short-ranged on both rings |

## Limits

- The states are the lowest found from the listed starts, not proved ground states. The spin of the ground state is not decided on the antiperiodic rings of width 4. On 24x4 and 16x6 only total spin 0 was computed. On 16x6 two starts per ring end in one state each; a third periodic start ended 0.42 higher at 2000 and is not used. On the antiperiodic 16x4 ring three starts have different patterns of holes at small sizes and the same one, two regions, at their largest. Only one of them goes beyond 2000 multiplets.
- Width 4 with a periodic ring is special (see above). Width 6 has at most 4000 multiplets.
- Distances are measured from rung Lx/4, so the last one lies Lx/4 rungs from the open end.
- The torus data are not ours: the states are variational, and the errors do not include their distance from the ground state.

## Files and how to check

- `python check.py` recomputes all tables from `data/` with separate code, tests the raw data (particle number, occupations, boundary signs, energies; on the 4x4 torus also C(1,2) and C(2,2) from the full vector against the solver's own pair matrix) and compares every table in this file. `python check.py --selftest` alters the package in 38 ways; each must be rejected. The checker shows that tables and numbers follow from the raw matrices. It cannot show that these matrices are those of the runs: a changed density matrix that is still symmetric, with the same particle number, passes once the tables are rebuilt. It does not read the words. The discarded weights are taken from `data/runs.json`: they cannot be recomputed from the matrices, and the checker accepts them scaled by a common factor (tested with 1.02) once the tables are rebuilt and the two sentences that quote weights are changed. `python check.py --exact` also repeats the exact 4x4 torus with `code/ed44.py`; we did this once on a second machine, and it agrees. Both together take about three minutes on one core; the output is in `check_output.txt`. Needs Python 3 with NumPy.
- `log.md`: when each rule was fixed, what failed, what was corrected, which runs were stopped or repeated.
- `trace/`: redacted session records of the agents.
- `python tables.py` rebuilds `tables/*.csv` and the tables above.
- `data/cylinders/*.npz`: one-particle matrix, pair matrix and bond list of every state; `data/runs.json`: energies, discarded weights, convergence, starts.
- `data/tori_maps.npz`, `data/tori_published.csv`: from the repository of Chen et al. (github.com/ChenAo-Phys/NeuralHubbard, MIT licence in `data/LICENSE_tori`).
- `code/prod.py` (with `dm.py`, `measure.py`, PyTorch) repeats a cylinder run, for example
  `python code/prod.py out --lx 24 --ly 4 --nel 84 --start uniform --chis 165,250,400,530,630,1000,2000` (about 2 h on one core).
- `code/ed44.py` repeats the exact 4x4 torus (about an hour, 8 GB), `code/ring_states.py` the exact levels and states of the antiperiodic 4x4 cylinder (`data/cylinder_4x4_A_exact.json`; we ran it with the sparse product on several threads); `code/test_ed44.py` tests `ed44.py` against a separate construction. `code/state_vector.py` turns a DMRG state of the 4x4 torus into a full vector and computes its correlator; the results are in `data/torus_4x4_dmrg.json`.
- **Code checks.** One 16x6 state evaluated by this code and by block2 gives the same energy to 10 digits. Independent sweeps of block2 at 1000 multiplets agree with ours at 16x6 within 0.0044 in energy and 0.11 in S(d) and its components. Limits fixed before the run: 0.40 to 1.26 for the correlators; 0.0434 for the energy after a correction for the discarded weights, of which 0.0425 was used.

## Who computed what

All work was done by AI agents (Claude Opus 5.6 in Claude Code), with no review by a human expert.

- **Computed for this package, by one agent session with its own programs:** every DMRG run on cylinders and tori except two, the exact 4x4 torus and 4x4 cylinder, the averages and fits of the published maps, the reading of the Shang-Yang points. block2 was used for one comparison run.
- **By the reviewing agent, with our program and two more start states:** the runs `spin1_16x4_A_review1` and `_review2`.
- **Not ours:** the maps and long-distance values of the torus states (Chen et al.) and the printed numbers of the other papers.
- **An earlier version.** Another agent session wrote a first version for this block, with exact 4x4 clusters and a list of published values; this session first corrected a cleaned copy of it and then replaced it. No number here is taken from it. The record of its author is not published, because that session read files of an unrelated blind test.
- **Checks against that version:** its exact 4x4 torus, from a different program, agrees with ours within 2e-13 in the energy and 5e-10 in the pair matrix, and its reading of the Shang-Yang points agrees within the last digit shown.
- What was tried, what failed and what was corrected is in `log.md`; the output of the checker is in `check_output.txt`.

## Credit

Torus wave functions and maps: Chen et al. 2026. BCS backflow: Rende et al. 2026. States without resolved pair order: Loehr and Clark 2026, Shang and Yang 2026. CP-AFQMC and the role of both ring boundaries: Xu et al. 2024. Ring pairing at width 4: Chung et al. 2020. block2: Zhai et al.
