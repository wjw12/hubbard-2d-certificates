# A volume-uniform charge gap of the half-filled Hubbard model on the square lattice for U >= 15

## 0. Statement and conventions

Lattice: torus T_L = (Z/L)^2 with L >= 4 (even or odd), nearest-neighbour edges, 4 distinct neighbours N(x) for each x. Lambda is
the set of its V = L^2 sites. A *lift* of a point z of T_L is a point of Z^2 that projects to z. The *square group* is the group of the
8 symmetries of Z^2 that fix 0 (rotations by 90 degrees and reflections). For an operator A on a finite-dimensional space,
Re(A) = (A + A^*)/2, and Re(A) >= c means that Re(A) - c is positive semidefinite.
Hopping amplitudes t_xy = conj(t_yx) with |t_xy| = 1 on every edge (uniform real
hopping t = 1 is the case of interest). u := U/2.

    H = - sum_{<xy>} T_xy + u sum_x (n_x - 1)^2,   T_xy = sum_s (t_xy c+_xs c_ys + h.c.),   Qc = sum_x (n_x - 1).

This is the Hubbard Hamiltonian at mu = U/2. E(N) is the lowest eigenvalue of H in the sector of N electrons. Since
U n_up n_dn = (U/2)(n-1)^2 + (U/2) n - U/2, the usual form H' = -T + U sum n_up n_dn has E'(N) = E(N) + (U/2)(N - V), so the second
differences of E(N) and E'(N) are equal.

The bound uses three certificates, that is, finite tables of numbers that satisfy a list of inequalities at one value of U. Two of them (Sections 4 and 5) give a pair (U_0, S_0):
U_0 is the interaction at which a function beta on Z^2 has been checked, and S_0 is
an upper bound of the sum sqrt2 sum_b beta(b)(n_b+1)/2 of Section 4 for this beta. (In Lemmas 1 and 2, beta >= 0 without an argument is an
imaginary time.) The third (Sections 6-9) gives a pair (U_1, D_1), D_1 being a lower bound of the gap at U_1. For such pairs put, with u_0 = U_0/2 and u_1 = U_1/2,

    G(u) = ( sqrt(kappa^2+16) - kappa )/2,  kappa = 2u + sqrt6,   f(u) = u + G(u),
    D(U; U_0, S_0) = f(U/2) - 4 - S_0 (2 f(u_0) - G(u_0)/4) / (2 f(U/2) - G(U/2)/4),
    D_link(U) = D_1 + f(U/2) - f(u_1),      U_1 = 15,  D_1 = 0.7.

All these functions are increasing in U (f is increasing, G is positive and decreasing).

**Scope.** This proves a charge gap, uniform in the volume, at smaller U than the published U > 19.31. It does not reach
U = 12, the value asked for in issue #5003 of the repository OpenRSI-Foundation/physics-commons; for that issue it is a partial result.

**Theorem 1.** Let L >= 4 and U >= 15. Then, uniformly in L,

    E(V+q) - E(V) >= D(U) |q|      for every integer q with 0 <= V+q <= 2V,

where D(U) is the largest of the numbers D_link(U), D(U; 15.8, 3.2968) (if U >= 15.8) and D(U; 19.3, 1.5544) (if U >= 19.3).
D(U) increases with U and D(15) = 0.7.
In particular E(V+1) + E(V-1) - 2E(V) >= 2 D(U), and the ground state of H - nu Qc has N = V for all |nu| < D(U): the
density stays at one electron per site on an interval of chemical potential of length at least 2 D(U).

| U (both rows rounded down) | 15 | 15.2 | 15.5 | 15.8 | 16 | 17 | 18 | 19.32 | 20 | 24 | 32 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D(U) | 0.700 | 0.797 | 0.943 | 1.090 | 1.188 | 1.677 | 2.285 | 4.289 | 4.675 | 6.893 | 11.168 | 15.334 |
| arXiv:2612.19847 | - | - | - | - | - | - | - | 0.188 | 2.000 | 5.656 | 10.583 | 14.966 |

**Comparison.** arXiv:2612.19847 proves E(V+q) - E(V) >= P(U)|q| with P(U) = sqrt((U/2-4)^2-32) for the square lattice, for
U > 8(1+sqrt2) = 19.31. For all these U the bound here is larger (end of Section 5). The published theorem covers any graph; the present
one covers the square torus only.

Sections 1-5 prove the bounds D(U; U_0, S_0): four analytic steps (Sections 1-4) and one finite computation (Section 5). Sections 6-9 prove D_link(U) with the same
Sections 1-3, a stronger Schur test (Section 6), more general weights (Section 7) and a longer finite computation (Sections 8 and 9). Section 10 lists the assumptions and
the program lines that test them.

Notation: a site is a doublon (d, charge q=+1), a holon (h, q=-1) or singly occupied (q=0). P^d_x, P^h_x are the
projectors. All charge patterns q: Lambda -> {0,1,-1}; Pi_q the projector on a pattern. P_s(ab) is the projector on
"a and b singly occupied and in the state |s_ab> which T_ab couples to charges" (for real hopping the spin singlet).
On a bond with two sites a,b, T_ab acts as follows (check on the 16 states):
 (T1) it maps (d,1) <-> (1,d) and (h,1) <-> (1,h); each of these four maps is an isometry on the spin of the
      single electron (norm 1);
 (T2) it maps (d,h) and (h,d) to sqrt2 |s_ab> (up to a phase), it annihilates triplets, and
      |s_ab> -> sqrt2 (phase |d,h> + phase |h,d>);
 (T3) it vanishes on (d,d), (h,h), and never leaves the charge pattern unchanged.
For complex t_ab, |s_ab> is still a singlet because t_ab does not depend on the spin.

## 1. An exact identity: one marked line

A *chain* of length 2m+1 is a sequence X = (x_1,...,x_{2m+1}) of distinct sites. In F_+ the odd places are doublons and
the even places are holons: P_X = P^d_{x1} P^h_{x2} P^d_{x3} ... P^d_{x_{2m+1}}. Let H_Fock be the full Fock space and

    F_+ = direct sum over all chains X of P_X H_Fock.

Fix a real nu and write H^nu = H - nu Qc; for R subset Lambda, H^nu_R is the same operator on the sites of R (edges inside R,
Qc_R = sum_{x in R}(n_x - 1)). Qc commutes with H and with every T_xy.
Define an operator L_+ = L_+^nu on F_+ by its blocks L_+(X',X): P_X H_Fock -> P_X' H_Fock:
 * X' = X:  P_X H^nu P_X  = u|X| - nu + H^nu_{Lambda\X}  (hops that touch a site of X change the pattern on X, by T3; a chain
   with m+1 doublons and m holons carries the charge +1);
 * hop: X' is X with one x_j replaced by a neighbour y not in X:  - P_X' T_{x_j y} P_X;
 * cap: x_{2i-1}, x_{2i} are neighbours and X' is X with these two consecutive entries (d then h) removed:
   - P_X' T P_X with T the bond {x_{2i-1}, x_{2i}};
 * cup: X' is X with two consecutive entries (b,a) inserted directly after an odd place x_{2i-1}, where a,b are
   neighbours, not in X (b becomes a holon, a a doublon):  - P_X' T_ab P_X;
 * all other blocks are 0.
Since the sites of a chain are distinct, X and X' determine the move. F_- and L_- are the same with d and h exchanged; the chains of F_-
carry the charge -1, so there the diagonal block is u|X| + nu + H^nu_{Lambda\X}.
J_+: H_Fock -> F_+ is J_+ Phi = sum_x P^d_x Phi, placed in the length-one chains; J_- uses P^h_x.

**Lemma 1.** For every n >= 0:  Qc (H^nu)^n = J_+^* L_+^n J_+ - J_-^* L_-^n J_-. Hence, for all beta >= 0,

    Qc e^{-beta H^nu} = J_+^* e^{-beta L_+} J_+  -  J_-^* e^{-beta L_-} J_- .                                  (1)

This is an operator form, at fixed imaginary time and with open ends, of the identity that writes Qc as the sum of the winding
numbers of the doublon-holon curves in arXiv:2612.19847 (Eqs. 4-5 there). New here: the curve is turned into a semigroup on the
space F_+ of chains, so that Hilbert-space estimates (weights, operator bounds on the spins next to the curve) can be used.

*Proof.* Write H^nu = D - sum_e T_e with D = u sum (n-1)^2 - nu sum (n-1) diagonal in the pattern, and insert
sum_q Pi_q = 1 between the factors of (H^nu)^n. By T3 every T_e changes the pattern, on the two sites of e only. So (H^nu)^n is the sum over *histories*
q_0, q_1, ..., q_n, where at each step either q_k = q_{k-1} (factor Pi D Pi) or q_k, q_{k-1} differ exactly on one bond
e (factor -Pi_{q_k} T_e Pi_{q_{k-1}}).
Fix a history. Take as vertices all (x,k) with q_k(x) != 0. At step k link (x,k-1) with (x,k) if x is not on the hopping
bond; if the bond is {x,y}: (+-1,0) -> (0,+-1) links (x,k-1) with (y,k); (+,-) -> (0,0) links (x,k-1) with (y,k-1);
(0,0) -> (+,-) links (x,k) with (y,k). By T1-T3 there are no other cases. So each vertex has exactly one link to its step
k -> k+1 (if k < n) and exactly one to its step k-1 -> k (if k > 0). The graph is a disjoint union of cycles and
of paths, and the path ends are exactly the vertices with k = 0 or k = n. Orient links so that one leaves a + vertex
upwards (step k->k+1) and a - vertex downwards; the three rules are consistent with this. A path then starts at a
+ vertex with k = 0 or a - vertex with k = n, and ends at a + vertex with k = n or a - vertex with k = 0. Let N_up be the
number of paths from level 0 to level n and N_dn from level n to level 0. Counting the starts minus the ends at level 0
gives  sum_x q_0(x) = N_up - N_dn. As Qc commutes with H^nu, Qc (H^nu)^n = sum over histories of (N_up - N_dn) (operator
product), i.e. the sum over pairs (history, up-path g) minus the sum over pairs (history, down-path g).

Pairs with an up-path g: list the vertices of g on level k in the order of g. The first is a + (g comes from level
0, i.e. from below); after a + vertex the path is above level k, or turns by a horizontal link at level k, until its next visit of
level k, which is therefore a - vertex; after a - vertex the path is below, or turns horizontally, until the next visit, a
+ vertex; the last visit is a + vertex. So the list is a chain X_k as above, |X_0| = |X_n| = 1, and from X_{k} to X_{k+1}
nothing changes (step not touching g), or one entry hops, or two consecutive entries (d,h) joined by a
horizontal link disappear (cap), or two consecutive entries (h,d) appear; the latter stand directly after an odd
place because signs alternate (cup). The operator of the history has the matching factors, and summing over all
histories with the given (X_k) gives the product of the blocks L_+(X_{k+1},X_k).
Conversely, let X_0,...,X_n with |X_0|=|X_n|=1 be linked by moves, and take any history contributing to the product of the
blocks. Claim: for each k, in the part of the graph on levels <= k, the marked vertices (the entries of the X_j)
form components such that x_1 of X_k is joined to the entry of X_0, x_{2i} is joined to x_{2i+1} for each i, and there are no cycles. This
holds for k=0 and is preserved by a step without touching, by a hop, by a cap (it joins the component ending in x_{2i-1}
to the different component starting at x_{2i}, so x_{2i-2} is now joined to x_{2i+1}, or the entry of X_0 to x_{2i+1} if i=1), and by a cup (new component
{x_{2i},x_{2i+1}}). At k = n one component is left: the marked vertices are exactly one up-path g. By the
same claim read from the top (levels >= k: x_{2i-1} is joined to x_{2i}, and the last entry to X_n), g visits level k in the order x_1,x_2,...: the
two constructions are inverse to each other. So the sum over pairs (history, up-path) is J_+^* L_+^n J_+. Down-paths
become up-paths for the exchanged roles of d and h if the path is read backwards. All spaces are finite dimensional, so
(1) follows by summing the exponential series. QED

(Checked numerically to 1e-12 for complex hopping on the dimer, the 3-site path, the triangle, the 4-ring and K_4.)

**Lemma 2 (comparison principle).** Let D > 0 and suppose that for every nu with |nu| < D there are positive functions
w_+, w_- on chains such that

    Re( w_+ L_+^nu w_+^{-1} ) >= E_nu + D - nu,     Re( w_- L_-^nu w_-^{-1} ) >= E_nu + D + nu,
    E_nu := min spec H^nu = min_N [ E(N) - nu (N - V) ].

Then E(V+q) - E(V) >= D |q| for every integer q with 0 <= V+q <= 2V.

*Proof.* ||e^{-beta A}|| <= e^{-beta min spec Re A}, so ||e^{-beta L_+-}|| <= C_L e^{-beta(E_nu + D - |nu|)} with C_L = max w/min w (the space is
finite dimensional). Let psi be a normalized ground state of H in the sector Qc = q != 0. By (1),
|q| e^{-beta(E(V+q) - nu q)} = |<psi, Qc e^{-beta H^nu} psi>| <= 2 V C_L e^{-beta(E_nu + D - |nu|)} for all beta, hence

    E(V+q) - nu q >= E_nu + D - |nu| > E_nu      for all q != 0.

So the minimum that defines E_nu is attained at q = 0 only: E_nu = E(V) for every |nu| < D, and
E(V+q) - E(V) >= nu q + D - |nu|. Let nu -> D sign(q): E(V+q) - E(V) >= D |q|. QED

The estimates below do not distinguish d from h, so only L_+ is discussed.

## 2. Removing sites costs energy

For S subset Lambda let e(S) be the number of edges inside S, and E_nu(R) = min spec H^nu_R (over all particle numbers), so
E_nu(Lambda) = E_nu.

**Lemma 3.** For every real nu: E_nu(Lambda\S) >= E_nu + g (4|S| - e(S)),  g = Gamma(4)/4 = G(u)/4,  Gamma(n) = ( sqrt(kappa^2+4n) - kappa )/2,
kappa = 2u + sqrt6.

With g = 0 this is the zero-temperature form of the step Z_{Lambda\S} <= Z of arXiv:2612.19847 (Peierls inequality). New here is
the energy gained by the hopping between the returned site and its neighbours.

*Proof.* Put the sites of S back one by one. Let R be the present set, x not in R, n the number of neighbours of x in R. We
show E_nu(R) - E_nu(R+x) >= Gamma(n). Gamma is concave with Gamma(0) = 0, so Gamma(n) >= n Gamma(4)/4 = n g for n <= 4, and the sum of all n is the
number of edges that touch S, 4|S| - e(S).
Let phi be a normalized ground state of H^nu_R with definite particle number, E = E_nu(R), Phi_s = c+_xs phi (s = up, down), and
T = sum_{y in R, y~x} T_xy. In Phi_s the site x is singly occupied: it contributes 0 to u(n_x-1)^2 and 0 to -nu Qc, so
H^nu_{R+x} Phi_s = E Phi_s - T Phi_s. T changes n_x by one, so <Phi_s, T Phi_s> = 0 and, as n_x is 0 or 2 in T Phi_s, <T Phi_s, T T Phi_s> = 0.
Absorb the phases of t_xy into the c_y, y ~ x (this changes the phases of the other hoppings only) and put
A_s = sum_{y in R, y~x} c_ys. T Phi_s has a component with x doubly occupied, of norm ||A_{-s} phi||, and one with x
empty, of norm ||A+_s phi||. Averaging over s (denoted avg) and using {A_s,A+_s} = n:  avg ||T Phi_s||^2 = n.
Energy of T Phi_s. Write H^nu_{R+x} = H_R + u(n_x-1)^2 - nu Qc_{R+x} - T. The charge Qc_{R+x} commutes with T, so T Phi_s has the
same charge as Phi_s, and the nu-term has the same value as in E. (In components: with x doubly occupied, -nu(n_x-1) = -nu, and
[-nu Qc_R, A_s] = +nu A_s; with x empty +nu, and [-nu Qc_R, A+_s] = -nu A+_s; they cancel in both cases.) So nu drops out:

    avg <T Phi_s,(H^nu_{R+x} - E) T Phi_s> = u n + 1/2 sum_s ( <A+_s [H_R,A_s]> + <A_s [H_R,A+_s]> ),   H_R at nu = 0,

expectations in phi; u n is the term u(n_x-1)^2.
 (i) Interaction. [u(n_y-1)^2, c_ys] = u sigma_ys c_ys and [u(n_y-1)^2, c+_ys] = -u sigma_ys c+_ys with sigma_ys = 1 - 2 n_{y,-s} = +-1.
 For fixed s,
   A+_s sum_y sigma_ys c_ys - A_s sum_y sigma_ys c+_ys = sum_{y',y} c+_y's c_ys (sigma_ys + sigma_y's) - sum_y sigma_ys
 (use c_y' c+_y = delta - c+_y c_y' and relabel). The sigma_ys commute with all operators of spin s; for fixed values the matrix
 sigma_y + sigma_y' has the eigenvalues (sum sigma) +- n and zero (trace 2 sum sigma, trace of the square
 2(sum sigma)^2 + 2 n^2, rank at most two). As |sum sigma| <= n, at most one eigenvalue is positive, so the first term is <= sum sigma + n and the
 whole is <= n. The contribution is <= 1/2 sum_s u n = u n.
 (ii) Hopping. [-sum T, c_ys] = sum_{z~y, z in R} (phase) c_zs. With B_s = sum_{y ~ x, y in R} sum_{z ~ y, z in R} (phase) c_zs the
 contribution is 1/2 sum_s < A+_s B_s - A_s B+_s > = 1/2 sum_s <A+_s B_s + B+_s A_s>, because {A_s,B+_s} = 0: a site z = y' would
 be a common neighbour of x and y, and the torus with L >= 4 has no triangles. The coefficient vectors a, b of A_s, B_s are
 orthogonal, |a|^2 = n, |b|^2 <= sum_z m_z^2 with m_z = number of common neighbours of x and z in R, m_z <= 2 and sum_z m_z <= 3n, so
 |b|^2 <= 6n. The one-body operator A+B + B+A has eigenvalues +-|a||b|, so its many-body maximum is |a||b| <= sqrt6 n.
Together avg <T Phi_s,(H^nu_{R+x} - E) T Phi_s> <= 2u n + sqrt6 n = kappa n.
For Psi_s = Phi_s + eta T Phi_s (eta > 0): avg <Psi_s,(H^nu_{R+x}-E)Psi_s> <= n(-2 eta + eta^2 kappa), avg ||Psi_s||^2 = 1 + eta^2 n. For one s
the Rayleigh quotient is at most the ratio of the averages; the minimum over eta is (kappa - sqrt(kappa^2+4n))/2 = -Gamma(n). QED

## 3. Two operator bounds

**Lemma 4 (stars).** For a site b and weights w_a >= 0 on some of its neighbours a,
sum_a w_a P_s(ab) <= ( sum_a w_a + max_a w_a )/2.
*Proof.* For k spins 1/2 coupled to a central one, sum_a P_s(ab) = k/4 - S_b.S_tot <= k/4 + (k/2+1)/2 = (k+1)/2; if some of the sites carry charge the
bound with a smaller k applies. (For complex hopping use |s_ab>, still the spin singlet.) Order w_1 >= w_2 >= ... >= w_k >= w_{k+1} = 0 and write
sum w_a P_a = sum_j (w_j - w_{j+1})(P_1+...+P_j) <= sum_j (w_j - w_{j+1})(j+1)/2 = (sum w + w_1)/2. QED

**Lemma 5 (Schur test).** Let r(X) > 0 be a function on chains and l(X) = r(X^rev), X^rev the reversed chain. Take
w = sqrt(l/r). For Psi in F_+ with components Psi_X, define the *cost* of X for the unit vector Psi_X/|Psi_X|

    cost(X) = u|X| + g(4|X| - e(X)) - sum_{hops X'} r(X')/r(X)
              - sqrt2 sum_{X' = X minus an adjacent consecutive pair (x_{2i},x_{2i+1})} r(X')/r(X)
              - sqrt2 sum_{X' = X plus a consecutive pair (a,b), a ~ b, inserted directly before an odd place} p_ab(X) r(X')/r(X),

with p_ab(X) = <P_s(ab)> in Psi_X/|Psi_X|. If cost(X) >= D for all X and all possible p_ab, then Re(w L_+^nu w^{-1}) >= E_nu + D - nu, and
Re(w L_-^nu w^{-1}) >= E_nu + D + nu.

*Proof.* By Lemma 3 the diagonal block of L_+^nu is >= u|X| - nu + E_nu + g(4|X| - e(X)); for L_-^nu replace -nu by +nu. A block X -> X' of w L_+ w^{-1} is -(w(X')/w(X)) P_X' T P_X, and with
rho = sqrt(l(X')r(X')/(l(X)r(X))) we have (w(X')/w(X)) rho = l(X')/l(X) and (w(X')/w(X))/rho = r(X)/r(X').
 Hop (norm 1 by T1):  (w'/w)|<Psi_X',T Psi_X>| <= 1/2 ( |Psi_X|^2 l(X')/l(X) + |Psi_X'|^2 r(X)/r(X') ).
 Cup (T = P_X' T P_s, norm sqrt2 by T2):  <= (sqrt2/2) ( |P_s(ab)Psi_X|^2 l(X')/l(X) + |Psi_X'|^2 r(X)/r(X') ).
 Cap (T = P_s T P_X):  <= (sqrt2/2) ( |Psi_X|^2 l(X')/l(X) + |P_s Psi_X'|^2 r(X)/r(X') ).
Collect for a fixed chain Y the terms with |Psi_Y|^2: those with r come from moves X -> Y (hops; cups that create a consecutive pair (x_{2i},x_{2i+1}) of Y;
caps from Y plus a pair (a,b) at places (2i-1,2i)), which is half the sum in cost(Y). Those with l come from moves Y -> X' and are the
same expression for the chain Y^rev with r, i.e. half the sum in cost(Y^rev) (reversal maps odd places to odd places and exchanges cups and caps).
So <Psi, w L_+^nu w^{-1} Psi> has real part >= sum_Y [ E_nu - nu + (cost(Y)+cost(Y^rev))/2 ] |Psi_Y|^2. QED

The cost function does not contain nu.

With g = 0, p_ab = 1 and without the exclusion of occupied sites, the choice r(X) = prod_i beta(x_{2i+1} - x_{2i}), where beta >= 0 is the smallest solution of
2u beta(B) = 2 sum_e beta(B+e) + sqrt2 1(|B|=1) + sqrt2 sum_{a~b} beta(a) beta(B-b) for all B in Z^2 (including B = 0), reproduces the bound sqrt((U/2-4)^2-32) of
arXiv:2612.19847 on the square lattice. What is new and lowers the threshold: the sites of a chain are distinct, p_ab is limited by Lemma 4 (one spin
cannot form singlets with several neighbours), and g > 0 in Lemma 3.

## 4. Product functions and reduction to Z^2

Let beta be a positive summable function on Z^2\{0}, invariant under the square group; beta(0) := 0. On the torus put
beta_L(z) = sum of beta over all lifts of z, z != 0, and

    r(X) = prod_{i=1}^m beta_L(x_{2i+1} - x_{2i}).

**Proposition 6.** Assume, for all B in Z^2\{0} and |.| the Euclidean norm,
 (P) [2(u+4g) - g 1(|B|=1)] beta(B) >= 2 sum_{e: B+e != 0} beta(B+e) + sqrt2 1(|B|=1) + sqrt2 I(B),
 (S) u + 4g - 4 - sqrt2 sum_{b != 0} beta(b) (n_b+1)/2 >= D,   n_b = 3 if |b| = 1, n_b = 4 otherwise,
 (R) beta(B+e) >= (g/2) beta(B) whenever B + e != 0,
where I(B) = sum_{c != 0,B} { beta(c) S1(c) + beta(B-c) S2(c) },
 S1(c) = 1/2[sum+max] of beta(B-b) over b in N(c)\{0,B} with |c| <= |B-b|,
 S2(c) = 1/2[sum+max] of beta(a) over a in N(c)\{0,B} with |a| > |B-c|.
Then cost(X) >= D for all chains on T_L, L >= 4.

*Proof.* First the lattice Z^2 instead of the torus. Let |X| = 2m+1. Split the costs: x_1 has the diagonal u+4g, its hops
(ratio 1, at most 4) and the insertions before x_1; these have r(X')/r(X) = beta(x_1-b), and Lemma 4 for the star with centre b and
the n <= n_b available neighbours a gives the sum in (S). So this part is >= D. For i = 1..m the pair y = x_{2i}, z = x_{2i+1}, B = z - y, has the
diagonal 2(u+4g), the hops of y and z with ratios beta(B+-e)/beta(B), the removal of the pair with ratio 1/beta(B) if |B|=1, and the insertions
of (a,b) between y and z with ratio beta(a-y)beta(z-b)/beta(B). The directed neighbour pairs (a,b) are divided in two
classes, |a-y| <= |z-b| and |a-y| > |z-b|; in the first class Lemma 4 is applied to the stars with centre a (c = a - y), in the second
with centre b (c = b - y); fewer available sites only lower the bounds. This gives sqrt2 I(B)/beta(B). The blocked hop of y to z and of z to y is
expressed by B+e != 0. Finally -g e(X): an edge between y and z of the same pair is the term g 1(|B|=1) in (P). For any other
edge {x,x'} inside X the hop of x to x' and the hop of x' to x are blocked but were counted above, with ratio 1 (for x_1) or
beta(B+e)/beta(B) >= g/2, B+e != 0. So the overcounting is >= g and pays for the edge.
Torus: multiply the pair condition by beta_L(B). Every hop, neighbour pair (a,b) and removal on the torus lifts, for each lift of B (and
for each lift of the inserted sites), to one on Z^2; sites excluded on the torus include all those excluded on Z^2; 1/2[sum+max] is
subadditive and increasing. In detail, for each pair of distinct sites y, z of the torus and each lift B~ of z-y the condition (P) for B~
is used, and in the terms with a star centred at a = y + c~ the leaf weights beta(z~ - b) are those of the same lift; the class (centre a or b) of a directed pair is chosen for each lift
separately. If |z-y| = 1 on the torus, the term g beta(B~) is also needed for the lifts with |B~| > 1; there the hop B~ -> B~ - e' to a nonzero
multiple of L is blocked for y and for z, which gives back 2 beta(B~-e') >= g beta(B~) by (R). (R) passes to beta_L because it holds for each lift. For x_1 the sum in (S)
over torus sites b != x_1 is at most the sum over lifts b~ != x~_1. QED

**Lemma 7 (larger U).** Let beta satisfy (P) and (R) at u_0, and let S_0 >= sqrt2 sum_{b != 0} beta(b)(n_b+1)/2. For u >= u_0 put
s = (2f(u_0) - g(u_0))/(2f(u) - g(u)), where g(u) = G(u)/4. Then s <= 1 and s beta satisfies (P) and (R) at u, and (S) with
D = f(u) - 4 - s S_0 = D(U; U_0, S_0).

*Proof.* dG/dkappa > -1/2, so f' > 0; G decreases, so 2f - g increases and s <= 1. (R) does not change when beta is multiplied by a constant, and
g(u) <= g(u_0). (P) for |B| = 1: (2f(u)-g(u)) s beta(B) = (2f(u_0)-g(u_0)) beta(B) >= 2 sum beta(B+e) + sqrt2 + sqrt2 I(B)
>= 2 sum s beta(B+e) + sqrt2 + sqrt2 s^2 I(B), and I is quadratic in beta. (P) for |B| > 1:
2f(u) s beta(B) >= s 2f(u_0) beta(B) >= 2 sum s beta(B+e) + s sqrt2 I(B) >= 2 sum s beta(B+e) + sqrt2 s^2 I(B).
(S) at u: the sum for s beta is at most s S_0. QED

Lemma 2, Lemma 5, Proposition 6 and Lemma 7 reduce the bounds D(U; U_0, S_0) of Theorem 1 to (P), (R) and S_0 >= sqrt2 sum beta(b)(n_b+1)/2 at the two values of U_0.

## 5. The two pair certificates

`cert_a.json` (U_0 = 15.8, S_0 = 3.2968) and `cert_b.json` (U_0 = 19.3, S_0 = 1.5544) contain beta(B) for 0 < |B|_inf <= R0 as integers over a
common denominator (one value per orbit of the square group), beta(B) = C/|B|^4 for |B|_inf > R0, and the number S_0. `check.py` verifies
(P), (R) and sqrt2 sum beta(b)(n_b+1)/2 <= S_0 in integer and rational arithmetic, so acceptance of both files gives the two bounds with the stated
constants. It then prints the table of D(U), computed with rational bounds. `conv.c` computes the long sums with 64- and 128-bit integers;
`check.py` recomputes them in Python at randomly chosen points B. sqrt2, sqrt6 and G are replaced by rational
bounds in the safe direction, and beta by integers rounded up to multiples of 2^-62 in the sums on the right-hand side.

Region 1, |B|_inf <= N = 125: the sums over the star centres c are cut at |c|_inf <= c0 = M/2 = 180. For |c|_inf > c0 the leaves b with
|B-b| >= |c| have beta(B-b) <= C/c0^4, and the leaves a next to c have |a|_inf >= c0, beta(a) <= C/c0^4, while the centre weights are
beta(c) and beta(B-c) with |B-c|_inf >= c0+1-N. So the omitted part of I(B) is at most
(5/2)(C/c0^4)( t(c0+1) + t(c0+1-N) ), t(k) = 8C(k^-3 + k^-2/2) >= sum_{|z|_inf >= k} C/|z|^4 (there are 8k points with |z|_inf = k).

Region 2, |B|_inf > N, rho = |B| >= N+1. Here B and its neighbours are in the tail region.
 * Hops: beta(B+e)/beta(B) = (1+x_e)^-2 with x_e = (2 e.B + 1)/rho^2, |x_e| <= x = (2rho+1)/rho^2, sum x_e = 4/rho^2,
   sum x_e^2 = (8rho^2+4)/rho^4; Taylor: sum_e beta(B+e)/beta(B) <= 4 - 8/rho^2 + 3(8rho^2+4)/(rho^4 (1-x)^4)
   = 4 + [ (24+12/rho^2)(1-x)^-4 - 8 ]/rho^2, a decreasing function of rho.
 * I(B): with w = c in the first kind of star and w = B - c in the second, both kinds are at most
   sum_w beta(w) (1/2)[sum+max]_e beta(B-w+e), restricted to |B-w+e| >= |w|.
   Part |w| > rho/2: beta(B-w+e) <= 16 beta(B), so at most 40 beta(B) sum_{|w| > rho/2} beta(w) <= 40 t(k0) beta(B) with
   k0 = floor(rho/sqrt8) (decreasing in rho).
   Part |w| <= rho/2: combine w with -w. For v = w - e, q = |v|/rho < 1,
   (1/2)[ |B-v|^-4 + |B+v|^-4 ] rho^4 = (a^2+b^2)/(a^2-b^2)^2 <= Gs(q) := ((1+q^2)^2+4q^2)/(1-q^2)^4  (a = 1+q^2, |b| <= 2q),
   and |v| <= |w|+1, so the sum over e gives 2 Gs((|w|+1)/rho). For the maximum use |B-w+e| >= |B-w| - 1 and |B-w| >= rho-|w|:
   (1/2) Gs(|w|/rho) (1 - 1/(rho-|w|))^-4. These bounds decrease in rho. They are summed with beta(w) for |w|_inf <= K = 40, and
   for the other w replaced by their values at |w| = rho/2 times t(K+1).
   All points B -+ v used here lie in the tail region, because rho/2 - 1 > sqrt2 R0 at rho = N+1.
 * So the slack of (P) divided by beta(B) is bounded below by its value at rho = N+1, which is computed.
(R) is checked for |B|_inf <= N+1; beyond, the ratio is at least (1+1/rho)^-4.

Output of the checker (`check_output.txt`): both certificates are accepted; the smallest slack in region 1 relative to beta(B) is
2.8e-3 and 1.9e-4. Certificates with one wrong table value, a too small U, or a too small S_0 are rejected.

**Comparison with arXiv:2612.19847.** For u > 4(1+sqrt2), u - 4 - P(U) = 32/(u-4+P(U)) > 16/(u-4) > 16/u. For the second certificate, U >= 19.3,
S_0 (2f(u_0)-g(u_0))/(2f(u)-g(u)) <= S_0 (2f(u_0)-g(u_0))/(2u) <= 30.6/(2u) < 16/u, because 2f(u)-g(u) >= 2u. So D(U) > P(U) for all
U >= 19.3, which includes the whole range U > 19.31 of the published bound.

**Limit of product functions (numerical observation, not a theorem).** The iterative search for beta converges at U = 15.7 and diverges at
U = 15.6. The next sections go below this value.

## 6. Hops and singlets bounded together

Lemma 5 uses "norm 1" for each hop and Lemma 4 for each star. Both cannot be saturated together. A hop of a charge from x to a neighbour x' carries the spin of x' to x. After the
hop this spin can form singlets with the three other neighbours of x. For the four directions of the hop these are four conditions on the same four spins, and they contradict each other.

Fix a number Q with 0 < Q <= 1/2 (not to be confused with the charge operator Qc of Sections 0-3) and put a = Q/(1+2Q), b = Q/(2(1-Q)), h(y) = y/(1+2y). For lambda_1,...,lambda_4 >= 0 let s be their sum, c_1 = |lambda_1+lambda_2-lambda_3-lambda_4|,
c_2 = |lambda_1+lambda_3-lambda_2-lambda_4|, c_3 = |lambda_1+lambda_4-lambda_2-lambda_3| and

    Delta(lambda) = max{ 0, ((a+b)/3)(s + c_1 + c_2 + c_3 - min c_i) - a s }.

For the weights w = (w_i) >= 0 of the k <= 3 leaves of a star and t >= 0 let

    v_t(w) = (1/2)[ sum_i max(w_i,t) + max( max_i w_i - t, 0 ) ]  if k = 3,        v_t(w) = (1/2)[ sum_i w_i + max_i w_i ]  if k <= 2.

**Lemma 8 (four spins).** For k <= 4 spins 1/2 let P_ef be the singlet projector of e and f and R_e = sum_{f != e} P_ef. If k <= 3, then 3/2 - R_e >= 0. If k = 4 and
0 <= Q' <= Q, then the operators y_e = Q'(3/2 - R_e) are >= -Q'/2 and

    sum_e lambda_e h(y_e) >= - Delta(lambda).

*Proof.* k <= 3: Lemma 4 with at most two weights 1. Let k = 4 and S the total spin. P_ef = 1/4 - S_e.S_f and S_e.S_e = 3/4 give 3/2 - R_e = S_e.S. It commutes with S.S, and with the
total spin j of the three other spins S_e.S = ( S(S+1) + 3/4 - j(j+1) )/2. This is 0 for S = 0 and 3/2 for S = 2 (j = 3/2); for S = 1 it is 1 if j = 1/2 and -1/2 if j = 3/2.
So sum_e lambda_e h(y_e) >= 0 for S = 0 and S = 2, and for S = 1 it is a' s - (a'+b') sum_e lambda_e Pi_e, where Pi_e is the projector on j = 3/2 and a' = h(Q'), b' = -h(-Q'/2) are the values of a, b for Q'.
By rotation invariance it is enough to consider the states with S = S^z = 1. They are the vectors sum_f c_f |f> with sum_f c_f = 0, where |f> has spin f down and the others up. j = 3/2 means that c_f is
the same for the three f != e. So there Pi_e projects on the unit vector v_e with the entries 3/sqrt12 at e and -1/sqrt12 elsewhere. In the orthonormal basis (1,1,-1,-1)/2, (1,-1,1,-1)/2, (1,-1,-1,1)/2 the vector
v_e has the components +-1/sqrt3 with the signs of the basis vectors at e, so sum_e lambda_e v_e v_e^T has the diagonal entries s/3 and the off-diagonal entries +-c_1/3, +-c_2/3, +-c_3/3, one for each pair. Its largest eigenvalue
is at most the largest row sum of absolute values, M := (s + c_1 + c_2 + c_3 - min c_i)/3. Hence sum_e lambda_e h(y_e) >= -( (a'+b')M - a' s ) = -( b' M - a'(s - M) ). Since c_i <= s, M <= s. As a function of Q' the bracket is convex
(b' is convex and a' is concave) and 0 at Q' = 0, so its positive part is largest at Q' = Q. QED

**Modified cost.** Let r > 0 be a function on chains. In cost(X) of Lemma 5 the pairs (a,b) are inserted directly before an odd place, that is between y = x_{2i} and z = x_{2i+1} or before x_1. The weight
w(a,b) = sqrt2 r(X'')/r(X) of each pair is given to a star with centre a or to a star with centre b (or divided between them). For each site x of X and each neighbour x' of x that is not in X there is the *hop star* (x,x') with
centre x'; its leaves are the neighbours of x' that are not in X. So it has at most three leaves; it may receive pairs with a = x' or b = x', and a leaf without a pair has the weight 0. The other stars are as in Lemma 4.
The distribution is free and may be different for each X. Further choose for each chain X and each x in X a number Q(X,x) in [0,Q]. With X' the chain after the hop x -> x' put lambda(x,x') = r(X')/r(X), t(x,x') = Q(X',x') lambda(x,x') and

    cost(X) = u|X| + g(4|X| - e(X)) - sqrt2 sum_{removals X'} r(X')/r(X) - sum_{(x,x')} { lambda(x,x') + v_{t(x,x')}( w of (x,x') ) }
              - sum_{x in X without neighbour in X} Delta( lambda(x,.) )  - sum_{other stars} (1/2)[ sum w + max w ].

**Lemma 9 (Schur test with hop stars).** If this cost(X) is >= D for all chains X, then the conclusion of Lemma 5 holds.

*Proof.* Let l(X) = r(X^rev), omega = sqrt(l/r) (this is the operator weight w of Lemma 5; here w are the weights of stars), and T_e the hopping of the edge {x,x_e}. As in Lemma 5 the cups and caps leave for each chain Y the singlet terms (1/2) sqrt2 (r(Y'')/r(Y)) |P_s(ab)Psi_Y|^2 for the insertions before odd places (r-terms), and
(1/2) sqrt2 (l(Y'')/l(Y)) |P_s(ab)Psi_Y|^2 for the insertions after odd places, which are the insertions before odd places for Y^rev and r (l-terms). A hop X -> X' has the coefficient omega(X')/omega(X) = sqrt(lam rho) with lam = l(X')/l(X), rho = r(X)/r(X'), and

    - sqrt(lam rho) Re<Psi_X',T Psi_X>  >=  - (1/2) lam |Psi_X|^2 - (1/2) rho |Psi_X'|^2 + E(X -> X'),    E(X -> X') = (1/2)| sqrt(lam) P_X' T Psi_X - sqrt(rho) Psi_X' |^2.

In Lemma 5 the term E was dropped. Here half of it is used with the r-terms of X' and the other half with the l-terms of X.

(r) Fix a chain X and x in X. Let x_e, e = 1..4, be the neighbours of x and X_e the chain after the hop x -> x_e (if x_e is not in X); lam_e = l(X_e)/l(X), rho_e = r(X)/r(X_e). The r-terms of X_e in the hop star (x_e,x), with centre x, are -(1/2) sum_c w_c |P_s(xc)Psi_{X_e}|^2.
If this star has at most two leaves, they are bounded by Lemma 4. It has three leaves if and only if no neighbour of x is in X. Then t := t(x_e,x) = Q(X,x) rho_e, and with R = sum_c P_s(xc), Lemma 4 for the weights max(w_c,t) - t gives

    sum_c w_c P_s(xc) <= (1/2)[ sum_c max(w_c,t) - 3t + max(max w,t) - t ] + t R  =  v_t(w) - t (3/2 - R).

So besides the term -(1/2) v_t(w)|Psi_{X_e}|^2, which belongs to cost(X_e), there remains the sum over the four directions

    Z = sum_e { (1/4)| sqrt(lam_e) P_{X_e} T_e Psi_X - sqrt(rho_e) Psi_{X_e} |^2 + (1/2) Q(X,x) rho_e <Psi_{X_e},(3/2 - R)Psi_{X_e}> }.

Claim: Z >= -(1/2) Delta(lam_1,...,lam_4)|Psi_X|^2. Decompose Psi_X according to the set S of the singly occupied neighbours of x. On the component S, P_{X_e} T_e P_X vanishes if e is not in S. If e is in S, it is an isometry that moves the spin of x_e to x (T1); its image has x and S\{e} singly
occupied and the other neighbours not. These images are orthogonal for different S and R does not mix them. In the rest of P_{X_e} H_Fock the site x is not singly occupied, so there R = 0 and the second term of Z is >= 0. So this rest may be dropped, and the components S can be treated separately. Move the
part of Psi_{X_e} in the image back by the inverse of the isometry and call the result chi_e. Then R becomes R_e = sum_{f in S, f != e} P_ef, where P_ef is the projector on the spin singlet of x_e and x_f. For y = Q(X,x)(3/2 - R_e) > -1/2,

    (1/2)|phi - chi|^2 + <chi, y chi> >= <phi, h(y) phi>      (minimum over chi at chi = (1+2y)^{-1} phi).

With phi = sqrt(lam_e) Psi_X^S and chi = sqrt(rho_e) chi_e this gives Z^S >= (1/2) <Psi_X^S, sum_{e in S} lam_e h(y_e) Psi_X^S>. By Lemma 8 this is >= 0 for |S| <= 3 and >= -(1/2) Delta(lam)|Psi_X^S|^2 for |S| = 4. This proves the claim.

(l) The other half of E(X_e -> X), for the hops into the fixed chain X, and the l-terms of X_e in the star with centre x are treated in the same way: these terms are the r-terms of X_e^rev in its hop star (x_e,x), and t = Q(X^rev,x) l(X)/l(X_e). The result is
-(1/2) Delta( r(X_1)/r(X),...,r(X_4)/r(X) )|Psi_X|^2.

Each hop star of each chain Y is used exactly once in (r) and once in (l), for the chain X obtained from Y by its hop. Collecting all terms with |Psi_Y|^2 gives (cost(Y) + cost(Y^rev))/2 as in Lemma 5. QED

**Lemma 10 (monotonicity).** (i) Let q <= Q. The function sum_e lambda_e + Delta(lambda) + sum_e v_{q lambda_e}(w^e) is nondecreasing in every lambda_e and every weight. (ii) If a leaf is added to a star with two leaves w_1, w_2, then v_t(w_1,w_2,w_3) >= v_t(w_1,w_2).
(iii) Delta and, for fixed k, v_t(w) as a function of (t,w), are convex and homogeneous of degree 1, so their value at a sum is at most the sum of the values.
*Proof.* (iii) They are maxima of linear functions. (i) Q <= 1/2 gives a <= 1/4 and b <= 1/2, so the derivative of Delta is >= -(a+b)/3 - a >= -1/2, and that of v_{q lambda} is >= -q/2 >= -1/4. The weights: clear. (ii) 2 v_t(w_1,w_2,w_3) >= w_1 + w_2 + t + max(w_1,w_2,w_3) - t. QED
In particular a hop that is blocked may be counted as possible: in the sum over the moves of x this adds at least lambda(x,x') to the subtracted terms.

## 7. Weights that depend on neighbouring pairs

Fix an integer RB >= 1. Put K_B = {C in Z^2: C != 0, |C|_inf <= RB} and K_A = {A in Z^2: |A|_inf = 1}. For C in Z^2\{0} let [C] = C if C is in K_B and [C] = far otherwise. The data are

 - beta > 0 on Z^2\{0}, summable, invariant under the square group; beta(0) := 0;
 - a *link function* G(P,A,P') in (0,1] for A in K_A and P, P' in K_B + {far}, with G(P,A,P') = G(P',A,P) and G(sP,sA,sP') = G(P,A,P') for s in the square group (s far = far); G(P,A,P') := 1 for A not in K_A;
 - a real *potential* phi(P,A,P') with the same invariance under the square group and phi(P,A,P') = -phi(P',A,P); phi := 0 for A not in K_A.

(G with three arguments is the link function, G(u) with one argument is the number of Section 0.) For a chain X = (x_1,...,x_{2m+1}) call B_i = x_{2i+1} - x_{2i} the pair vectors and A_i = x_{2i} - x_{2i-1} the link vectors (i = 1..m), and put [B_0] := far. On Z^2

    r(X) = prod_{i=1}^m beta(B_i) G([B_{i-1}], A_i, [B_i]).

On the torus T_L, L >= 4, let A_i be the representative in K_A of x_{2i} - x_{2i-1} if there is one (it is unique), and "not in K_A" otherwise; r(X) is the sum of the product above over all lifts of the m pair vectors.
For B != 0 let m(B) = min beta over B and those neighbours of B that are not 0. The numbers Q(X,x) are: Q(X,x_1) = Q, and for x = x_{2i} or x_{2i+1}: Q(X,x) = Q r(X)^{-1} times the sum over the lifts of (product above) m(B_i)/beta(B_i).

**Contexts.** Consider the pair i with y = x_{2i}, z = x_{2i+1}, B = z - y. Its *left context* is (A,P) = (A_i,[B_{i-1}]), its *right context* (A',P') = (A_{i+1},[B_{i+1}]). A context is *empty* if the link vector is not in K_A (or, on the right, if i = m). In a nonempty left context the site
y - A = x_{2i-1} is *visible*, and also y - A - P = x_{2i-2} if P != far; in a nonempty right context z + A' = x_{2i+2} is visible, and also z + A' + P' = x_{2i+3} if P' != far. Contexts for which two of the sites y, z and the visible sites coincide do not occur. The *first strand* x_1 has only the
right context (A_1,[B_1]). nb(x) is the number of neighbours of x that are visible or the other site of the pair; a neighbour that is neither is called *free*. The link functions and potentials of an empty context are 1 and 0, also after a move.

(C1) *Pairs.* For every B != 0 and every pair of contexts, with rho(B;..) = beta(B) G(P,A,[B]) G([B],A',P') (the factor of r that contains the pair),

    [ 2f - (g/2)( nb(y) + nb(z) ) + phi([B],A,P) + phi([B],A',P') ] rho  >=  Hop + Rem + Ins.

 - Hop is the sum of lambda over the hops y -> y+e, lambda = beta(B-e) G(P,A+e,[B-e]) G([B-e],A',P'), and z -> z+e, lambda = beta(B+e) G(P,A,[B+e]) G([B+e],A'-e,P'), to free neighbours; plus Delta(the four lambda of y) if y has four free neighbours, and the same for z.
 - Rem = sqrt2 G(P,A+B+A',P') if |B| = 1 (sqrt2 if one of the contexts is empty), Rem = 0 if |B| > 1.
 - Ins is a sum over stars with the weights
       w(a,b) = sqrt2 beta(a-y) beta(z-b) G(P,A,[a-y]) G([a-y],b-a,[z-b]) G([z-b],A',P'),    (a,b) directed neighbour pairs, a, b neither visible nor in the pair.
   The pair (a,b) belongs to the star with centre a if |a-y| <= |z-b| and to the star with centre b otherwise (or by the mirror rule: centre b if |z-b| <= |a-y|, centre a otherwise; one of the two rules is chosen for each B and pair of contexts).
   A star contributes (1/2)[sum + max], except the stars with centre a = y+e and those with centre b = z+e, y+e and z+e free. Those contribute v_t(w), where the leaves are the neighbours of the centre that are neither visible nor in the pair, a leaf whose pair belongs to another star has the weight 0, and
   t = (Q m(B')/beta(B')) lambda with lambda of the hop to the centre and B' = B-e or B+e the pair vector after this hop.

(C2) *First strand.* For every right context (A',P') of x = x_1, with G_1 = G(far,A',P') (1 if the context is empty):

    [ f - (g/2) nb(x) + phi(far,A',P') - D ] G_1  >=  sum_{e: x+e free} lambda_e + Delta(lambda) [only if x has four free neighbours] + sum_b (1/2)[sum+max]_{a ~ b} w(a,b),
    lambda_e = G(far,A'-e,P'),   w(a,b) = sqrt2 beta(x-b) G(far,b-a,[x-b]) G([x-b],A',P'),   a, b not visible and != x;  for b = x+e the term is v_t(w) with t = Q lambda_e.

(C3) *Hop ratios.* In (C1) lambda >= (g/2) rho, and in (C2) lambda_e >= (g/2) G_1.

**Proposition 11.** If (C1)-(C3) hold, then cost(X) of Lemma 9 is >= D for all chains on T_L, L >= 4.

*Proof.* First Z^2. The moves of X are: hops of x_1 and insertions before x_1, which change only the factor of the first link; and for each i the hops of y and z, the removal of the pair i and the insertions between y and z. They change only the factors written in (C1). So r(X')/r(X) is the
ratio of these factors after and before the move, with two exceptions, in which it is smaller: if a link vector is not in K_A before the move and in K_A after it, the true ratio contains a link function <= 1 that is 1 in (C1), (C2); the same holds for the new link A+B+A' after a removal if a context is empty.
The stars with centre y+e and z+e are the hop stars (y,y+e) and (z,z+e), and t = Q(X',x') lambda with Q(X',x') = Q m(B')/beta(B') <= Q (Q for x_1), as in the modified cost. By Lemma 10 (i), larger lambda and w only make (C1) and (C2) stronger.

Diagonal. u|X| + 4g|X| = f|X| gives f for the first strand and 2f for each pair. The term -g e(X) is divided into -g/2 for each end of each edge inside X. Consider the end x of an edge {x,x'}. If x' is visible from the pair (or first strand) of x, or
is the other site of the pair, the end is counted in nb(x), and the hop x -> x' does not appear in (C1), (C2). Otherwise the hop x -> x' is counted there although it is blocked. In cost(X) the hop, its star and the Delta of x are absent and other hop stars may have fewer leaves; by Lemma 10 the terms in (C1), (C2) are larger
by at least lambda(x,x'), and by (C3) this pays for the end. Other sites of X that are not visible may block an insertion, which only increases the cost.

Potentials. Add phi([B_{i-1}],A_i,[B_i]) to the first strand (i = 1) or to the pair i-1 (i >= 2), and phi([B_i],A_i,[B_{i-1}]) to the pair i; the two add up to 0. (A pair sees each of its contexts in the order own vector, link, other vector.)
The sum of (C2) and of (C1) for i = 1..m, each divided by its factor, is cost(X) >= D.

Torus. Multiply cost(X) by r(X). All ratios, weights and numbers t become sums over the lifts B~ = (B~_1,...,B~_m) of the pair vectors, and by Lemma 10 (iii) and the same property of (1/2)[sum+max] the subtracted terms are at most the sums over the lifts of the terms with one lift. (The pair (a,b) may be given to different stars for different lifts.) For a fixed lift
and a pair i place y, z~ = y + B~_i, and the visible sites y - A_i, y - A_i - B~_{i-1}, z~ + A_{i+1}, z~ + A_{i+1} + B~_{i+1} in Z^2. Their projections are different sites of X, so no two of them
coincide: these are contexts of (C1). A leaf or a neighbour that is visible for one lift is occupied, so a star has at least as many leaves in (C1) as on the torus (Lemma 10 (ii)). For every move X -> X' the lifts of X' come from lifts of X and moves on Z^2:
 - hop y -> y+e: B~_i -> B~_i - e, A_i -> A_i + e. If A_i is in K_A, then |A_i+e|_inf <= 2; for L >= 4 this vector is in K_A and is the representative, or its class has no representative in K_A, or it is 0 and the hop is blocked.
   If A_i is not in K_A, the new link function is <= 1. The same for z and x_1.
 - removal: only if y and z are neighbours on the torus. Then exactly one lift B~_i has length 1 (L >= 4); the sum over the lifts of the other pair vectors is assigned to it. The vector A_i + B~_i + A_{i+1} is in K_A, and then it is the representative, or
   the link function of (C1) is 1.
 - insertion of (a,b): the lifts of a-y and z-b give, with the unit vector b-a, a lift of B_i and a directed neighbour pair of Z^2. Points of Z^2 that coincide with y, z~ or a visible site project to occupied sites and do not occur.
 Edges: let x' = x+e be in X. If in the lift x+e is not a visible site and not the other site of the pair, the hop is counted in (C1) for this lift, although it is blocked, and pays for the end of the edge by (C3). QED

**Larger U.** For u >= u_1 use the same beta, G, phi, Q. f increases and g decreases, so the left side of (C1) increases, (C3) stays true, and the left side of (C2), divided by G_1, increases by at least f(u) - f(u_1). So (C1)-(C3) hold at u with
D = D_1 + f(u) - f(u_1) = D_link(2u). Lemma 9, Proposition 11 and Lemma 2 prove the part of Theorem 1 with D_link.

## 8. Reduction to finitely many inequalities

Fix integers W >= RB with (W+1)^2 > 2 RB^2 and BM >= RB+1 with BM^2 > 8 RB^2. The certificate has RB = 3, W = 4, BM = 9; N = 200.

*Stars outside the window.* For a star with centre a put c = a - y, for a star with centre b put c = z - b. Let |c|_inf > W. The other vector (z-b or a-y) is at least as long as c, so its maximum norm is >= (W+1)/sqrt2 > RB. Both new pair vectors are far, and
w(a,b) <= sqrt2 beta(a-y) beta(z-b) G(P,A,far) G(far,A',P'). So these stars contribute at most G(P,A,far) G(far,A',P') sqrt2 I_out(B), where I_out(B) is the sum I(B) of Proposition 6 minus its finite part |c|_inf <= W. In (C2) the stars with |x-b|_inf > W
contribute at most G_1 sqrt2 sum_{|b|_inf > W} (5/2) beta(b).

*|B|_inf <= BM.* (C1) is checked for B in one point per orbit of the square group and all pairs of contexts. The map p -> y + z - p together with the reversal of the order exchanges the two contexts and the two rules for the stars; so it is enough to check
one order of the two contexts, with the first rule.

*|B|_inf > BM.* Here [B] = far, also after a hop. For a star with centre a, |z-b| >= (|B|-1)/2 > sqrt2 RB, so [z-b] = far and G([z-b],A',P') = G(far,A',P'); a star with centre b is in the same way independent of the left context. A visible site may be treated as free:
by Lemma 10 and (C3) this makes (C1) stronger. So treat the left sites as free for z and for the stars with centre b, and the right ones for y and the stars with centre a. Then (C1)/rho separates. Put y = 0 and

    T(B) = 2f beta(B) - 2 sum_e beta(B+e) - sqrt2 I(B),          I(B) as in Proposition 6,
    lambda_e = beta(B-e) G(P,A+e,far)/G(P,A,far),                t_e = Q m(B-e) G(P,A+e,far)/G(P,A,far),
    w0(c,b) = sqrt2 beta(c) beta(B-b),                           w(c,b) = w0(c,b) G(P,A,[c]) G([c],b-c,far)/G(P,A,far),
    X_k(A,P) = beta(B)[ phi(far,A,P) - (g/2) nb(0) ] + sum_e beta(B-e) - sum_{e free} lambda_e - Delta(lambda) [only if all four e are free]
               + sum_{0 < |c|_inf <= W} { (1/2)[sum+max]_b w0(c,b) - (star term of the weights w(c,b)) } .

b runs over the neighbours of c with |c| <= |B-b| for k = 1 and |c| < |B-b| for k = 0; in the star term c and b are not visible and != 0, and the star term is v_{t_e}(w) if c = e and (1/2)[sum + max] otherwise. (C1) follows from

    T(B) + min X_1 + min X_0 >= 0        (minima over the contexts, including the empty one).        (2)

The stars outside the window contribute a nonnegative amount, which is dropped. For BM < |B|_inf <= N, (2) is checked for each B, one per orbit.

*|B|_inf > N.* Let rho = |B| >= N+1. T(B)/beta(B) is bounded below as in Section 5, Region 2, with three changes.
 * The part of the sum over w that is evaluated term by term is |w|_inf <= K with K = max(40, R0) = 64 here, not 40.
 * The sum of beta(w) over |w| > rho/2 is bounded by 4C/(rho/2-1/2)^2: |x|^-4 is subharmonic, so |w|^-4 is at most its mean over the disc of radius 1/2 around w; these discs are disjoint, and the integral of |x|^-4 over |x| > R is pi/R^2.
 * For |w| <= rho/2 the sum over w and e does not change if w and e are rotated together by 90 degrees. With s = cos^2 of the angle between v = w - e and B, q = |v|/rho, (1/2)[ |B-v|^-4 + |B+v|^-4 ] rho^4 = F(s) := (A^2+4q^2 s)/(A^2-4q^2 s)^2, A = 1+q^2, is convex in s, and the rotation replaces s by 1-s.
   So the mean over the two is at most (F(0)+F(1))/2 = H(q) := (1/2)[ (1+q^2)^-2 + Gs(q) ]. H increases with q. So Gs may be replaced by H.
In X_k(A,P)/beta(B) all ratios beta(B-v)/beta(B) with |v| <= sqrt2 W + 1 lie in [(1+(sqrt2 W+1)/rho)^-4, (1-(sqrt2 W+1)/rho)^-4] =: [r_-,r_+], and for |v| = 1 in [(1+1/rho)^-4, (1-1/rho)^-4]. A difference r h_1 - r h_2 with a common ratio r is bounded below with the end of the interval that fits its sign. Delta is convex,
so its maximum over a box is at a corner. For the maxima in a star, with weights r_b h_b and h = max h_b, max_b r_b - max_b r_b h_b >= (max_b r_b)(1-h). In a star with c = e and three leaves, w0 - max(w,t) = min(w0 - w, w0 - t) and max w0 - max(max w - t, 0) = min(max w0 - max w + t, max w0). The bounds improve when rho increases,
so the evaluation at rho = N+1 covers all |B|_inf > N. (C3) is checked in the same way.

## 9. The link certificate

`cert_c.json` contains U_1 = 15, D_1 = 0.7, Q = 7/50, the table of beta for |B|_inf <= R0 = 64 (beta(B) = C/|B|^4 outside, C = 1), and one entry [2^24 G, 2^24 phi] per orbit of link functions under the square group and the reversal (1194 entries; G = 1, phi = 0 otherwise).
`check_links.py` computes rational bounds of f, g, sqrt2, S and the tails, and the long sums I(B) with `conv.c` (|c|_inf <= M/2 = 284 and the bound of Section 5 for the rest). It passes them to `ctx.c` as integers in units of 2^-60 (beta, ratios), 2^-58 (f, g, D) and 2^-24 (G, phi).
`ctx.c` evaluates (C1), (C2), (2) and (C3) with 64- and 128-bit integers. Every product is rounded, up for quantities on the right-hand side and down for those on the left-hand side. In v_t(w) the padding uses the upper bound of t and the subtraction the lower bound. An upper bound of Delta is computed from upper bounds of the lambda, which are at
most 4 units too large; the derivatives of Delta are at most 1 in absolute value, so 16 units cover this error, and 32 units are added.

Output of the checker (`check_output.txt`): 3904110 inequalities (C1) with |B|_inf <= 9, 385 inequalities (C2), 20246 inequalities (2) with |B|_inf <= 200 and one for all larger B hold; the smallest slack relative to rho is 8.2e-4.

**Limit of this method (numerical observation, not a theorem).** The search for a link certificate converges at U = 14.93 with D = 0.45; a run at U = 14.9 diverged. The values of D^2 at U = 15, 14.96 and 14.93 lie close to a straight line that reaches 0 near U = 14.89. The certificate uses U_1 = 15, because the simple bounds for |B|_inf > N need D_1 of about 0.65 or more. U = 12 is not reached.

## 10. Assumptions and where they are tested

| Statement used in the proof | Tested by |
|---|---|
| **Constants**: rational bounds of sqrt2, sqrt6, G(u) | check.py lines 70, 72, 103 |
| **Pair certificates (Sections 4, 5)**: U_0, S_0 are the numbers of Theorem 1 | check.py lines 41, 189 |
| beta > 0, one value per orbit, table complete | check.py lines 65, 67 |
| S_0 >= sqrt2 sum beta(b)(n_b+1)/2 | check.py line 123 |
| (P) for \|B\|_inf <= N = 125 | check.py line 137 |
| (P) for \|B\|_inf > N; B and its neighbours are in the tail region | check.py lines 142, 150, 152 |
| (R) | check.py line 155 |
| I(B): cut of the sums, ranges of the integer types, second computation in Python | check.py lines 116, 119, 125, 130; check_links.py lines 68, 70, 72, 76 |
| **Link certificate (Sections 6-9)**: U_1, D_1 are the numbers of Theorem 1 | check.py lines 41, 189 |
| 0 < Q <= 1/2 (Lemmas 8 and 10) | check_links.py line 34 |
| beta > 0, one value per orbit, table complete | check_links.py lines 36, 37 |
| 0 < G <= 1; G and phi invariant under the square group; G symmetric, phi antisymmetric under reversal | check_links.py lines 50, 59; ctx.c line 143 |
| W >= RB, (W+1)^2 > 2 RB^2, BM >= RB+1, BM^2 > 8 RB^2 | check_links.py lines 33, 35; ctx.c line 138 |
| (C1) for \|B\|_inf <= BM, all pairs of contexts | ctx.c line 78 (function pairs) |
| (C2), all contexts | ctx.c line 91 (function strand) |
| (C1) for BM < \|B\|_inf <= N = 200, by (2) | ctx.c line 149 (functions side, main) |
| (C1) for \|B\|_inf > N, by (2); all points used are in the tail region | ctx.c line 150 (function sidefar); check_links.py lines 78, 85, 86 |
| (C3) | ctx.c line 40 (function hop, called for every hop in pairs, strand, side, sidefar) |
| Delta, v_t(w), m(B): upper bounds | ctx.c lines 27, 43, 46 |
| No overflow in ctx.c: ranges of the inputs; ranges of the arguments; every rounded product fits into 64 bits | check_links.py lines 70, 94; ctx.c lines 17, 18, 74, 77, 89, 90, 112, 113, 129, 130, 134, 135 |
| All parts of the check were run (every count > 0) and no inequality is violated | check_links.py lines 102, 103 |
| **Proved by hand; only tested in examples, in floating point**: Lemmas 1, 3, 5 | test_lemmas.py |
| Lemma 8, Proposition 11 | test_links.py |
| Lemma 9 | test_links.py; test_delta.py (cases with Delta > 0) |
| Proposition 11 on the torus and the reduction in Section 8 | test_reduction.py |
| Lemmas 2, 4, 7, 10, Proposition 6, larger U | no program |
