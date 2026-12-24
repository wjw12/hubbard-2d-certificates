# Search code

Floating-point search for the certificates. It is research code, given for reading. **No statement depends on it**: `check_dressed.py` tests the files it writes with integers.

- `cellrun5.py`: the driver. It solves the relaxation at the centre of a cell in rounds, adds tangents of the energy-entropy inequality at the present state after each round, then completes one identity at each corner and writes `k_*.npz`.
- `solve2.py`, `solve.py`: splitting method for the semidefinite programs. `fastblock.py`: dense assembly, needs more memory; the production ran with `SPARSE=1`.
- `mt.py`: matrix form of the energy-entropy inequality and its tangents. `dr.py`, `dr3.py`, `dq.py`: operators and the dressed density. `kms.py`, `build.py`, `comm.py`, `t1.py` to `t5.py`, `gen.cpp`: moments, symmetries, commutators.
- `field/`: the same for two chemical potentials (`cert/c`, `cert/d`). `pmodel.py`: moments even and odd under spin flip; `wcert.py`: takes the vectors of a released cell and completes the identity at vertices with a field; `quad.py`: search for the cells `q1` to `q5`; `gen2.cpp` must be compiled to `gen2` first.
- `conf_B.json`: operator set of `cert/a`; `conf_test.json`: small set, used for `cert/b` and `test_data`.

Example (small set, minutes on one core; `gen.cpp` must be compiled to `gen` first):

    python cellrun5.py conf_test.json out -144 ".25,.275,1,2,.25,1.5" 2 300

The large set needs about 3 GB and between 32 and 74 minutes per cell on one core. The cells were started from the state of a neighbouring cell. A new run gives other numbers in the last digits.
