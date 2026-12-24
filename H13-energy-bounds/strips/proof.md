# Upper bound: uniform strips joined by plaquette gates, and what the checking program proves

Square lattice, t = 1, U = 8, h the energy per site. The construction follows Chadha et al., arXiv:2611.03241, there for the Heisenberg and XXZ models: infinite strips of matrix product states joined by a circuit of orthogonal gates, with gates on 2x2 plaquettes across the seams; strip and gates optimised in turn; the bound k δ for the distance from a fixed point after k cells (Eq. A16 there), which makes long finite segments computable; and evaluation in double precision with explicit rounding bounds. The strips are those of the Foundation's Lean proof of e(7/8) <= -0.7213446 (two-site gates there): width 4, a cell of 4 columns with 7 + 7 electrons and labels (N_up, N_down), antiferromagnetic order with a change of sign along the middle of the strip, exchanged spin directions in every second strip. The text below is a complete proof for our program; its rounding analysis is our own.

## 1. One strip
Width W, open in the short direction, sites in column order, cell of n sites (W = 4: 4 columns, 16 sites) with Q = ν n electrons; ν = 7/8 for the main result. Tensors A_1..A_n: A_i^s maps bond space i to bond space i-1. Bond spaces carry labels (N, N_up - N_down), and bond n is bond 0 with N moved by Q. The spin symmetry SU(2) is not used; the state has antiferromagnetic order. With sum_s A_i^s+ A_i^s = 1:
- left to right, X -> sum A+ X A keeps the unit matrix;
- right to left, ρ -> sum A ρ A+ is completely positive and keeps the trace. T denotes this map over one cell.

Take K cells, the unit matrix as left boundary and a density matrix ρ_0, block diagonal in the labels, as right boundary. This defines an even, positive, normalised state w_K of the open strip of K cells. For an operator O on cells j, j+1 counted from the right, w_K(O) = tr(ρ_{j-1} L_O(1)) with ρ_j = T^j(ρ_0): everything to the left of O is the unit matrix.

**No spectral gap is needed** (argument of arXiv:2611.03241, Eqs. A13 to A16). T does not increase the trace norm. With η = ||T(ρ_0) - ρ_0||_1, therefore ||ρ_j - ρ_0||_1 <= j η, and all cells can be evaluated with ρ_0 at an error of at most K η times the norm of the terms of one cell. K is a free number, not a computation; the program takes the best of the eight values 10^4·2^k, k = 0..7.

## 2. The plane
Rows of strips. Each row consists of segments of K cells in the state w_K; segments and rows are in a product state. Row k+1 is displaced by `shift` columns.

**Exchange of the spins** (`flip` = 1). Let R be the product over all sites of the local map 0 -> 0, up <-> down, c+_up c+_down |0> -> c+_down c+_up |0> = -c+_up c+_down |0>. R is orthogonal, even on every site, keeps N, and commutes with H. In the strips with odd k the state w_K is replaced by w_K(R^-1 · R). The energy and the density of one strip do not change. With `flip` = 0 (used at density 1) no strip is exchanged, R is replaced by the unit matrix below, and all seams are equal by translation.

Then one real orthogonal matrix U_x per pair of columns (x, x+1), x even, acts on the plaquette made of the two top sites of a strip and the two bottom sites of the next. At the seams below strips with odd k the gates are R U_x R^-1. The global exchange of the spins maps these seams to those below even k, so all seams have the same energy, and the program computes the seam between a strip that is not exchanged (above) and one that is (below). On the 4x4 matrix units of a site R acts as a permutation with signs, so the exchange of a computed density matrix has no rounding error. The plaquettes are disjoint, and each U_x conserves N_up and N_down. The state is even, positive and normalised.

**Energy per cell** = (energy of the strip without gates) + F(U) - F(1). F collects the terms that touch a plaquette: per plaquette 4 bonds inside, 4 bonds to the second rows, 2 bonds to the next plaquette, 4 sites. It is linear in products of one density matrix of the upper edge and one of the lower edge: 2x2 sites (`up`, `low`) and 4x1 sites (`topE`, `botE`).

## 3. From this state to e(ν)
Let ν = Q/n be the density of the cell; the statement needed for block H13 is ν = 7/8 (n = 16, Q = 14), and the same proof serves every ν with 1/2 <= ν <= 1. E_L(N) is the lowest energy of N electrons on the open L x L box, and e(ν) = lim E_L(ν L^2)/L^2 over the sides L that are multiples of a fixed l_0 with ν l_0^2 an integer (l_0 = 4 for n = 16; tori give the same limit: 2L more bonds of norm 2). In every box below ν l^2 is an integer.
1. *Density.* Let the state have density ν + d and energy E per site. Every state has E >= -16/π^2 > -1.63 (filled band, U >= 0). For d > 0 mix in the empty lattice (energy 0) with weight t = d/(ν + d) <= d/ν: cost at most 1.63 t. For d < 0 mix in the full lattice (energy 8 per site) with weight t = |d|/(2 - ν + |d|) <= |d|/(2 - ν): cost at most 9.63 t. So the cost per unit of |d| is at most max(1.63/ν, 9.63/(2 - ν)) <= 9.63 for 1/2 <= ν <= 1, and the program adds 10 δ for |d| <= δ. Only linearity in the state is used.
2. *Restriction.* Average over the translations of one period. This gives ω with density ν and ω(h) = E. Take a box of side l, l_0 | l, and p_N = ω(P_N), P_N the projector on N electrons in the box; sum_N p_N N = ν l^2. The box Hamiltonian commutes with N, so sum_N p_N E_l(N) <= ω(H_box) <= l^2 ω(h) + 4l.
3. *Tiling.* Fill a box of side ml with m^2 boxes of side l, each in a ground state with a fixed electron number. The bonds between boxes have expectation 0. Give N electrons to floor(p_N m^2) boxes. The number r of boxes left over is at most 2l^2 + 1. The electrons left over are an integer, sum_N (p_N m^2 - floor(p_N m^2)) N = ν (ml)^2 - (electrons placed), between 0 and 2l^2 r, so they fit into the r boxes; each of these has energy at most 8l^2. Hence E_ml(ν (ml)^2) <= m^2 sum_N p_N E_l(N) + (2l^2 + 1)(8 + 4)l^2, where 4l^2 per box covers the rounding down of terms with negative energy: E_l(N) >= -1.63 l^2 >= -4 l^2, because copies of this box side by side are a state of the plane with E_l(N)/l^2 per site. Divide by (ml)^2, let m go to infinity, then l: **e(ν) <= ω(h)**. ∎

The limit in the definition exists by the same argument with p_N = 1 at N = ν l^2: a strip of width below l is filled with l_0 x l_0 boxes of ν l_0^2 electrons (4 x 4 boxes of 14 electrons at ν = 7/8, of 16 at ν = 1) and costs O(1/m). So the limit is the infimum over l. No property of e as a function of the density is used, in particular no convexity. (The constant for general ν is due to the reviewing agent.)

## 4. Arithmetic
**Assumptions.** IEEE 754 double precision, rounding to nearest. Underflow and the last few additions: 1e-12 is added to the bound. Overflow cannot pass: all inputs are finite, tensors must be within 1e-4 of isometric ones, gate entries below 1.01 in size, and every comparison rejects a NaN. Every entry of a matrix product is computed as a sum of products, in any order, with or without fused operations; no Strassen-type method. Sums may be taken in any order. QR results are not trusted, the program measures the defect.

The program orthonormalises the tensors itself. The state is defined by the resulting numbers in memory, so nothing in the file has to be isometric or a fixed point; bad input only gives a worse bound or a rejection.

**Rounding rule.** u = 2^-53, γ_k = k u/(1 - k u) <= 1.01 k u. If a result is a sum of products of the inputs and every input passes at most k roundings on its way, the error is at most γ_k times the same expression with absolute values. For matrices, || |A||B||C| ||_F <= || |A| ||_2 ||B||_F || |C| ||_2, and || |A| ||_2^2 <= (largest row sum)(largest column sum). Counts used by the program:

| Place | Roundings on the longest path | k |
|---|---|---|
| Products in all transfers (below): the bracket A1 B2 + A2 B | inner dimension n, one addition | n + 1 (n + 3 used); 1 for the sum R |
| T terms added into one block | T - 1 | T (T + 1 used) |
| Closing with the right environment | N products and additions in a block of N entries; B blocks: at most B | N + B |
| Contraction of left and right parts, B blocks | bracket as above; sum over the blocks B - 1 | n + 3; B + 1 |
| Energy of the strip | weights 8 and 2 and signs, exact; at most 9n terms added, sum of their absolute values at most 8n + 16n | 9n |
| Electron number | 3n terms with weights 1 and 2 (exact), partial sums at most 2n | 3n |
| Gates, g^T g - 1 | 256 + 1 | 257 (300 used) |
| F(U), F(1) | below | 3000 |

*Exact part.* For |A| <= 2^e and s = 2^(e+τ+1), H = (A + s) - s is a multiple of 2^(e+τ-52), |H| <= 2^e, and A - H is exact. So an entry of H has at most 52 - τ bits, with τ = ceil((53 + log2 N)/2) and N larger than the inner dimension n. A sum of n products of two such entries needs at most 104 - 2τ + log2 n <= 51 bits, so A1 B1 is exact in any order.

*One site of a transfer.* The site carries an operator O with entries 0, 1, -1. Left to right the map is X -> V^T (X ⊗ O) V with V^T V <= 1 + ε, so its norm for the Frobenius norm is at most (1 + ε) ||O||_F = (1 + ε)(number of entries)^(1/2): 1 for a matrix unit |p><q|, sqrt 2 for c_up or c_down, 2 for a closed site with or without the sign of the string. The map from right to left is the transpose and has the same norm. The rounding of one block product x^T M y: m' = M y + E1, ||E1||_F <= em; v' = x^T m' + E2, ||E2||_F <= ev; so ||v' - x^T M y||_F <= ev + (1 + ε) em, because ||x||_2^2 <= 1 + ε. The additions into one block add γ_{T+1} sum ||v'||_F. Errors of different blocks are orthogonal.

*Accurate product.* R = A1 B1 + (A1 B2 + A2 B), A1 B1 exact. ||R - AB||_F <= u ||R||_F + γ_{n+3}(||A1||_F ||B2||_F + ||A2||_F ||B||_F).

*Contraction of left and right parts.* For each charge the left parts are the rows of a matrix A, the right parts the columns of B, one pair per block of the bond. The error of element (i,j) is at most u |R_ij| + γ_{n+3}(|A1_i| |B2_j| + |A2_i| |B_j|) with the 2-norms of rows and columns, plus γ_{B+1} sum |R_ij| for the sum over the blocks, plus the errors of the two parts times the norms of the other part. Half of the elements are computed; the matrix is symmetric (next paragraph). Elements whose charges do not add to zero vanish exactly.

*Error of the right end.* The computed matrix on the bond to the right of the last open site has a known distance δ to the exact one in the trace norm. After every site the program replaces the computed matrix R by (R + R^T)/2. The exact matrix is symmetric, so the distance does not grow; this costs one rounding more. The density matrix that belongs to a symmetric right matrix is symmetric, so computing half of its elements is enough. The exact map from it to the density matrix of four sites is completely positive and keeps the trace up to (1 + ε)^n, so it does not increase δ (factor 1 + 1e-6 used). δ is added once: `derr` = 16 ||E||_F + δ bounds the trace norm.

*Trace norm.* The rounding error of an l x l block has trace norm at most sqrt(l) times its Frobenius norm. l is the number of rows of x, also when x has fewer columns.

**Rounding of F.** Per pair of columns, g is the gate, all inputs are bounded as follows: ||g||_F <= 16.01, density matrices ||.||_F <= 1.01, site operators have || |c| ||_2 = 1, and || |H_p| ||_2 <= 8·4 + 8 = 40. A partial trace over 16 states multiplies the norm of the absolute values by at most sqrt 16 = 4. With absolute values everywhere:
- plaquette: || |g|^T |H_p| |g| ||_F · ||tr|·| x tr|·| ||_F <= (16·40·16)(4·4) = 163840;
- 8 terms to the second rows (4 sites, 2 spins), each 2·(16·16)(4·4) = 8192: together 65536;
- 4 terms to the next plaquette (2 bonds, 2 spins): L and R have norm 16·16, L is cut into 4 disjoint pieces and R appears in full 4 times, so sum ||L_yz|| ||R_yz|| <= 2 ||L|| ||R||: each 2·2·256·256 = 262144, together 1048576.

Sum 1277952; with the factors 1.01 and 16.01 below 1.35e6; F(1) adds less than 2e4, because there || |g| ||_2 = 1. All below 16^3·400 = 1638400. Longest path: dressed operators (three products with inner dimension 256) 768 for L and 512 for R, signs 6, two products with the density matrices 512, product 1, sum over rows and then over the row sums 512, additions of the at most 25 terms per pair of columns, 400 for up to 16 pairs (the program rejects more): 2711 <= 3000. Hence the error of F(U) - F(1) is at most (pairs) γ_3000 · 1638400, about 6e-8 per site at width 4.

The other two parts of `ferr`: (i) a density matrix has error derr in the trace norm; two factors, and F(U) and F(1), each with terms of norm 52 per pair: 2·52·2·derr. (ii) g is within udef (Frobenius) of an orthogonal matrix; at most four factors g in a term: 4 udef · 52, times 3 as reserve.

## 5. Error budget
All numbers are computed by the program.

| Source | Bound |
|---|---|
| Rounding in transfers with operators | recursion for the Frobenius norm, see "One site of a transfer" |
| Rounding in the n transfers of the density matrix | products split so that the leading part is exact; errors add in the trace norm |
| Left boundary of the K cells | unit matrix up to K n ε, ε the isometry defect; normalisation the same again |
| Fixed point | cell j sees T^j(ρ_0), distance at most j η |
| Ends of the segments | at most W + 2 bonds per end, 4 each |
| Orthogonality of the gates | distance to an orthogonal matrix |
| Density | computed electron number, cost at most 10 per unit |

*File.* Tensors are stored as 16-bit integers with one positive scale per block, or as real numbers. The state is defined after the orthonormalisation in memory, so the rounding of the file needs no error term. `PROCS=k` in the environment uses k processes for the same operations; only sums over sites have another order, which the counts allow.

## 6. Certified values
| Certificate | states | value without error terms | certified upper bound |
|---|---|---|---|
| `w4_m300.npz` | 300 | −0.723220 | **−0.723205** |
| `w4_m2000.npz` | 2000 | −0.731167 | **−0.731144** |
| `w4_n1_m300.npz`, density 1 | 300 | −0.517730 | **−0.517714** |

## 7. How the files were found (no bound depends on this)
Infinite-system density matrix renormalisation (TeNPy) with conserved N_up and N_down gives the strip. The first runs have a staggered field on the two edge rows. Then, for given gates, the derivative of the seam energy by the density matrices of both edges is an operator on the edges of one strip. Its best fit by operators on one and two neighbouring sites is added to the Hamiltonian of the strip, the strip is optimised again, and the gates are fitted again. The added operators serve only the search; the program evaluates the Hubbard Hamiltonian in the final state.

