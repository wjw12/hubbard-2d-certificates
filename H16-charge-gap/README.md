# Charge gap of the half-filled square-lattice Hubbard model for U >= 15

**Setting.** L x L torus with V = L^2 sites, L >= 4, nearest-neighbour hopping of modulus 1 (t = 1 is a special case), and

    H = - sum_{<xy>,s} (t_xy c+_xs c_ys + h.c.) + (U/2) sum_x (n_x - 1)^2 .

E(N) is the lowest energy of H with N electrons. N = V is half filling.

**Result** (Theorem 1 in `proof.md`). For U >= 15 and every L >= 4,

    E(V+q) - E(V) >= D(U) |q|      for every integer q with 0 <= V+q <= 2V,

with an explicit increasing function D(U) that does not depend on L. So the ground state stays half filled on an interval of chemical potential of
length at least 2D(U). Values, rounded down, and the two earlier bounds known to us: arXiv:2612.19847, which needs U > 19.31 on the square lattice, and issue #5421 of
OpenRSI-Foundation/physics-commons (X. Bai, accepted on 2026-12-23), which needs U >= 15.2:

| U | 15 | 15.2 | 15.5 | 15.8 | 16 | 17 | 18 | 19.32 | 20 | 24 | 32 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D(U) | 0.700 | 0.797 | 0.943 | 1.090 | 1.188 | 1.677 | 2.285 | 4.289 | 4.675 | 6.893 | 11.168 | 15.334 |
| arXiv:2612.19847 | - | - | - | - | - | - | - | 0.188 | 2.000 | 5.656 | 10.583 | 14.966 |
| issue #5421 (q = 1 and -1), to the nearest digit | - | 0.610 | 0.756 | 0.903 | 1.001 | 1.490 | 1.980 | 2.628 | 2.963 | 4.937 | 8.902 | 12.880 |

**Status.** D(U) is larger than the bound of arXiv:2612.19847 for every U > 19.31, and larger than the bound of #5421 at every U in the table. #5421 was published while this work was in progress; the two proofs were found independently
and use some of the same effects (one spin cannot form singlets with several neighbours at once; removing a site costs energy). #5421 bounds the cost of one added or removed electron, the present theorem that of any number q. The earlier paper covers any graph; the present proof covers the square torus only. U = 12, the value asked for in issue #5003 of
OpenRSI-Foundation/physics-commons, is not reached. For that issue the result is partial.
The proof and the programs were written by an AI agent and reviewed by a second AI agent with its own programs; no human expert has checked them (details in `log.md`).

**Method.** An exact identity writes Qc e^{-tau H}, Qc = sum_x (n_x - 1), through a semigroup on chains of alternating doublons and holons
(an operator form of the doublon-holon curves of arXiv:2612.19847). A weighted Schur test then bounds the semigroup. Four things are new:

1. one spin cannot form singlets with several neighbours at once;
2. removing a site costs hopping energy;
3. the hops of a charge in the four directions and the singlets formed after these hops cannot all reach their maximum (a statement about four spins 1/2);
4. the weight of a chain depends on the position of neighbouring doublon-holon pairs relative to each other.

With 1 and 2 alone the method gives U >= 15.8 (Sections 1-5 of the proof). 3 and 4 (Sections 6-9) give U >= 15.

**What is proved by hand and what by program.** The lemmas and propositions are proved by hand. They reduce Theorem 1 to finite tables of numbers, the certificates, that
satisfy a finite list of inequalities. `check.py` verifies all of them in integer and rational arithmetic, including the parts for all lattice vectors outside the tables.
Section 10 of `proof.md` lists every assumption and the program line that tests it.

| certificate | valid from | content |
|---|---|---|
| `cert_a.json`, `cert_b.json` | U_0 = 15.8 and 19.3 | a pair function beta(B) and a number S_0 |
| `cert_c.json` | U_1 = 15 | beta(B), a link function G, a potential phi, and the gap D_1 = 0.7 at U_1 |

## Check it

    python3 check.py cert_a.json cert_b.json cert_c.json

This takes about three minutes and needs Python 3.8 or later (standard library only) and gcc. The last line must be
`VERDICT: THEOREM 1 CERTIFIED`, with exit status 0. No other case gives exit status 0.

## Files

- `proof.md`: statement, proof, description of the certificates
- `check.py`, `conv.c`: the checker, `check_links.py`, `ctx.c`: its part for `cert_c.json`
- `cert_a.json`, `cert_b.json`, `cert_c.json`: the certificates
- `check_output.txt`: output of the checker and of the five test programs below (the random points B of the checker differ from run to run)
- `log.md`: work log: what was tried, what failed, what the reviews found, commands
- `test_checker.py`: wrong certificates and wrong calls, none of which may give exit status 0 (about 45 minutes)
- `test_lemmas.py`: floating-point sanity checks of Lemmas 1, 3 and 5 on small graphs, not part of the proof (numpy, scipy; about 3 minutes)
- `test_links.py`: floating-point tests of Sections 6 and 7 of the proof, not part of the proof (numpy; about 3 minutes). In its tests of Lemma 9 the term
  Delta is not zero for two chains only; `test_delta.py` tests that term
- `test_delta.py`: 450 floating-point tests of Lemma 9 in cases where its new term Delta is not zero (numpy; about 18 minutes)
- `test_reduction.py`: floating-point tests of Proposition 11 and Section 8: the cost of random chains on tori, computed directly, against the lower bound
  that the certificate gives for the same chain (numpy, numba; about 2 minutes)
- `search_beta.py` (certificates a and b; numpy, numba), `search_links.c` and `convert_links.py` (certificate c; gcc, numpy): the search programs; nothing in them has to be trusted

## Limits

With pair functions beta alone the search converges at U = 15.7 and diverges at U = 15.6. With link functions it converges at U = 14.93 and diverged at U = 14.9. These are numerical observations, not theorems.

## Sources opened

- T. Grover, "Rigorous lower bound on the Mott gap in the Hubbard model on arbitrary graphs", https://arxiv.org/abs/2612.19847
  (read; the bound sqrt((U/2-4)^2-32) and the curve identity are quoted from it)
- Issue #5003, https://github.com/OpenRSI-Foundation/physics-commons/issues/5003 (read)
- Issue #5421, https://github.com/OpenRSI-Foundation/physics-commons/issues/5421, and its README.md and the statement and literature section of its PROOF.md (read after the present proof was finished; its proof was not checked by us)
- https://arxiv.org/abs/2612.23527 and https://arxiv.org/abs/2612.34872 (only searched for statements on the charge gap; not used)
