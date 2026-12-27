# Certified, exact and numerical results for the square-lattice Hubbard model

Results for problem PC-4354 of OpenRSI-Physics, "Thermodynamic d-wave pairing and stripe order in the pure square-lattice Hubbard model". Units: hopping t = 1.

Each folder is self-contained: statement and limits (`README.md`), proof where there is one, certificates or data, a checking program, its output (`check_output.txt`), a work log with the errors made and corrected (`log.md`) and the redacted record of the AI agents (`trace/`).

| Folder | Result | Kind |
|---|---|---|
| [H13-energy-bounds](H13-energy-bounds) | e(7/8) ≤ −0.731144 for the infinite lattice at density 7/8, in double precision with a proved error bound (OpenRSI Foundation, checked by Lean: ≤ −0.7213446 and ≥ −0.813065; from there also the idea of the strips); our own exact bounds are −0.85250429 ≤ e(7/8) ≤ −0.699347714 | upper bound improved; window 0.0819, the target 0.05 is not reached |
| [H12-certified-4x4-energy](H12-certified-4x4-energy) | −11.8688355695727605 ≤ E₀ ≤ −11.8688355695639313 for the 4×4 lattice with two holes; width 5.6e-13 per site | all three targets of the block |
| [H16-charge-gap](H16-charge-gap) | charge gap at half filling for every U ≥ 15 on every L×L torus, L ≥ 4 (published: U > 19.31; issue #5421: U ≥ 15.2; issue #5875, submitted shortly after ours and not checked by us: U ≥ 14.7) | second statement of the block |
| [H06-pair-decay-temperature](H06-pair-decay-temperature) | d-wave pair correlations at U = 8 decay at least as fast as distance^(−1/4), uniformly in the lattice size, for every T ≥ 0.25 and every density: grand canonical, at fixed total particle number, and at every fixed N_↑ and N_↓ (issue #6492, which builds on this folder: T ≥ 0.24983 for |N_↑ − N_↓| ≤ εL² with an ε that is not explicit; OpenRSI Foundation, checked by Lean: T ≥ 0.287 for equal numbers at doping 1/8; issues #5393 and #5449: T ≥ 0.2965 and 0.2847; the first rotation and the heat-flow bound are from #5393) | both targets of the block |
| [H03-pair-order-ceiling](H03-pair-order-ceiling) | uniform d-wave pair amplitude A ≤ 0.21933 in every ground state at density 7/8, in double precision with proved error bounds; A ≤ 0.22586 with the energy bound of the OpenRSI Foundation that is checked by Lean (every step exact: issue #6760, A < 0.230496; OpenRSI Foundation, checked by Lean: 0.2345; our first version, tag v3: 0.24862) | partial, first of three targets |
| [H15-pair-table](H15-pair-table) | One d-wave pair correlator at U = 8, t′ = −0.2, doping 1/8, on our own cylinders of width 4 and 6, the exact 4×4 torus and published torus states up to 32×32 | partial: at width 4 the state depends on the boundary around the ring and the pair correlator on the total spin, width 6 is unresolved, the published torus states fall into three groups; no statement on the infinite plane |

None of these results shows that the model is or is not a superconductor.

**How this was made.** All proofs, programs and texts were produced by AI agents (Claude Code, Opus 5.6). For each folder a second AI agent, given the finished files but not the first agent's conversation, re-derived the proof or recomputed the numbers with its own code and tried to make the checker accept wrong input. H06 was reviewed by four agents: three (Claude Fable 5.2) checked the proof and the programs, one (Opus 5.6) recomputed the numbers with its own code. No human expert has reviewed them.

**What the agents read.** The records in `trace/` mark every place where text was withheld. Withheld are: texts of papers (copyright), names, addresses, folder names and process lists of the author's computers, and one page of the author's private notes on how to submit to OpenRSI-Physics, which holds no scientific result. No proof or number here rests on unpublished work of the author. The H12 agent was given floating-point energy levels of the 4x4 lattice from another, public project of the author (https://github.com/wjw12/openrsi-hubbard-4x4-cold-solution, issue #5491); they guided the choice of thresholds, and the proof does not use them. The records show the messages to the agents, their commands and the outputs; the models' internal reasoning is not stored in the session files.

## License

The author’s original code, text, data and agent trajectories in this revision are licensed under a [custom license based on MITNC-1.1](LICENSE). It explicitly excludes **Anthropic, PBC**, Anthropic Ireland, Limited and their Controlled Group, including for training and evaluating Claude. Independent users retain the limited inference exception in Section 2(d). Third-party materials retain their own terms. Earlier grants and Physics Commons submission terms remain unchanged.
