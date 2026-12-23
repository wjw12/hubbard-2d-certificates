# Proof

## Setting

Sites are the points of the periodic 4x4 lattice, t = 1, U = 8, no diagonal hopping, no chemical potential:
H = K + U D, K = - sum over the 32 bonds and both spins of (c+_i c_j + h.c.), D = number of doubly occupied sites.
The sector has 7 up and 7 down electrons (14 electrons, S^z = 0), dimension 11440^2 = 130,873,600. E0 is the lowest eigenvalue of H there (total energy).

Write a state as a real 11440 x 11440 matrix psi(u, d), u and d running over the 7-element sets of sites, up operators to the left of down operators. Then H psi = K1 psi + psi K1 + U D(u,d) psi, with K1 the integer hopping matrix of one species.
Everything is real, so real vectors suffice.

S^z = 0 covers all states with 14 electrons: H commutes with total spin, and every spin multiplet with an even number of electrons has integer spin and therefore exactly one member with S^z = 0, at the same energy. So E0 is also the lowest energy among all states with 14 electrons.

Label the coordinates 0,1,2,3 by the two-bit Gray code 00,01,11,10. Two sites are neighbours exactly when their four-bit labels differ in one bit, so the lattice is the 4-cube. Its symmetry group G has 384 elements x -> s(x) xor b (s a permutation of the four bits, b a flip). G acts on psi by signed permutations, g psi = P_g psi P_g^T, and the exchange F: psi -> psi^T commutes with H and with G. The full group is G x {1, F}, order 768.

## L1. 32 blocks are enough

For a subgroup S of G x {1, F} and a character chi: S -> {+1, -1}, let V(S, chi) be the space of psi with g psi = chi(g) psi for all g in S. H maps V(S, chi) to itself.

**Claim.** Every nonzero H-invariant and group-invariant subspace E (in particular every eigenspace of H) contains a nonzero vector in one of these 32 spaces. All of them contain the 16 flips; "sign of flip i" means chi(x -> x xor e_i). Every one also contains F with chi(F) = +1 or -1.

- k = 0 (all flips +1) and k = 4 (all flips -1): four spaces each. With v1 = (01)(23), v2 = (02)(13): D4+: v1, v2, (01) -> +1. D4a: v1 -> +1, v2 -> -1, (01) -> +1. D4b: v1 -> +1, v2 -> -1, (01) -> -1. S4-: all transpositions -> -1.
- k = 1 (flip 0 is -1, the others +1): transposition (12) -> +1; or all transpositions of {1,2,3} -> -1. k = 3 likewise with {0,1,2} and flip 3 equal to +1.
- k = 2 (flips 0, 1 are -1, flips 2, 3 are +1): (01) -> +-1 and (23) -> +-1, four spaces.

**Proof.** F and the flips commute, so E contains a joint eigenvector, with chi(F) = +-1 and flip signs given by a subset of {0,1,2,3} with k elements. A bit permutation moves this subset to {0,...,k-1}. The subspace E' of E with these signs is nonzero and is mapped to itself by the permutations of {0..k-1} and of {k..3}.
k = 2: (01) and (23) commute, take a joint eigenvector.
k = 1, 3: if (1 + (ab))/2 does not vanish on E', its image is a nonzero space with (ab) = +1. Otherwise (ab) = -1 on all of E', and so are its conjugates, that is all transpositions.
k = 0, 4: the Klein group {1, v1, v2, v1 v2} is normal in S4. If it does not act trivially on E', some nonzero vector has one of its three nontrivial characters; conjugation by S4 permutes these three, so we may take v1 = +1, v2 = -1. The space of such vectors is mapped to itself by (01), because (01) commutes with v1 and maps v2 to v1 v2, whose sign is also -1. Take an eigenvector of (01): D4a or D4b. If the Klein group acts trivially on E', then either (01) has a +1 eigenvector, which lies in D4+, or (01) = -1 on E' and so are all transpositions: S4-. QED

So E0 is the minimum of the lowest eigenvalues over the 32 spaces. No multiplicity count is needed for this argument.
As an independent test the checker computes the dimensions of all spaces from integer character sums, combines them with the dimensions of the irreducible representations (1,3,2,3,1 for k = 0 and 4; 4,8,4 for k = 1 and 3; 6,6,6,6 for k = 2; two signs of F) and finds exactly 130,873,600.

**Remark (second verifier).** `verify.cpp` uses another choice. For k = 1, 3 it takes (ab) -> -1 or all transpositions -> +1. For k = 0, 4 it takes the Klein group trivial with (01) -> -1; v1 -> -1, v2 -> +1 with (02) -> +-1; and all transpositions -> +1. The proof is the same with the roles of +1 and -1 of the transpositions exchanged; (02) commutes with v2 and maps v1 to v1 v2.

**Coordinates.** A vector in V(S, chi) is fixed by its values a_i on one representative (u_i, d_i) of each orbit of S; orbits on which a stabilizer element acts with the sign -chi carry the value 0. With orbit sizes w_i the inner product is sum_i w_i a_i b_i. The value of H psi at representative i is sum_j M_ij a_j with M an integer matrix: 8 D_i on the diagonal plus one term +-1 for each hop. The checker builds M this way from H, so M is H restricted to the block, by construction. D is constant on orbits.

## L2. Splitting

Fix a block V. Let V0 and V1 be its vectors supported on D = 0 and on D >= 1. In this splitting H = [[H00, B^T], [B, H11]]. Let z be a number and suppose H11 - z >= mu > 0. Completing the square, H - z has the same number of negative eigenvalues as the Schur complement S = H00 - z - B^T (H11 - z)^-1 B on V0, and H - z > 0 if S > 0.

## L3. H11 >= e1 = -21/2

The one-particle eigenfunctions of the hopping are w_k(x) = (-1)^(k.x), k in {0,1}^4, with energy -(4 - 2|k|). The products s of an up and a down Slater determinant of 7 such functions are an orthogonal eigenbasis of K, with even integer eigenvalues from -24. Let Low be the span of the 25,021 products with K <= -20.

The cut must be an even integer: all one-particle levels are even integers, so the levels of K are even, and every product outside Low has K >= cut + 2 = -18. With an odd or fractional cut this step would be false; both programs refuse such input.

If psi in V1 is orthogonal to Low, then <K> >= -18 and <D> >= 1, so <H> >= -18 + 8 = -10 (per unit norm). **(a)**

Let P be the projector onto the block and f_1, ..., f_p the vectors P s, one for each group orbit of the products in Low with nonzero projection, restricted to V1 and scaled. For psi in V1, orthogonality to f_1..f_p is the same as orthogonality to Low, since <psi, s> = <psi, P s>.

Let F = (f_1..f_p), A1 = H11 - e1, let W be any matrix with columns in V1, and R1 = F - A1 W. By (a), A1 >= g = -10 - e1 = 1/2 on the complement of the f's in V1. For psi = W a + q with F^T q = 0,

<psi, A1 psi> = a^T W^T (F - R1) a - 2 a^T R1^T q + <q, A1 q> >= a^T [ sym(F^T W) ] a - |W| |R1| |a|^2 - |R1|^2 |a|^2 / g + g (|q| - |R1 a| / g)^2,

where sym is the symmetric part and |.| on matrices is the Frobenius norm. If the smallest eigenvalue of sym(F^T W) exceeds |W||R1| + |R1|^2/g, then F^T W is invertible, so every psi in V1 has the form W a + q, and the right side is >= 0. Hence H11 >= e1 on V1. The checker takes W = an approximate solution of A1 W = F, rounded to multiples of 2^-40, and evaluates R1 exactly.

(The true minimum on D >= 1 is about -7.7. The bound only has to separate it from z.)

## L4. Schur complement with an approximate inverse

Let mu = e1 - z > 0, A = H11 - z >= mu, X any matrix, R = B - A X. Then A^-1 B = X + A^-1 R and

S = T - B^T A^-1 R, T = H00 - z - B^T X.

B is a block of K, so |B| <= |K| <= 24 in operator norm (the seven lowest one-particle levels add up to -12, the seven highest to 12). So for every vector a: a^T S a >= a^T sym(T) a - delta |a|^2 with delta = 24 |R|_F / mu. X is an approximate solution rounded to multiples of 2^-34; T and R are then exact integers times 2^-34/denominator(z).

## L5. Positive definiteness in floating point

Let G* be symmetric, G its computed version, err a bound for the norm of G* - G (largest absolute row sum), and tau > 0. Run the Cholesky factorization of G - tau with inner products in binary64. If it completes with the factor L, then G - tau + E = L L^T with |E| <= gamma_(n+2) |L||L|^T entrywise, gamma_k = k u/(1 - k u), u = 2^-53 (Higham, Accuracy and Stability of Numerical Algorithms, 2nd ed., Theorem 10.3). The theorem holds for every order of the sums and also with fused multiply-add. Forming the diagonal G_ii - tau adds at most u(|L|_F^2 + tau) per entry up to higher order. Hence

lambda_min(G*) >= tau - gamma_(n+4) (|L|_F^2 + n tau) - err,

and the checker adds a further 1 percent to the subtracted terms. No library routine is used for this step; the factorization is an explicit loop.

Here G is s_a (w_a T_ab + w_b T_ba) s_b with s_a = 1/sqrt(2 w_a) up to a power of two, where w_a T_ab / sqrt(w_a w_b) is T in orthonormal coordinates. Each entry carries at most 8 roundings, so err = 12 u times the largest row sum of |w_a T_ab| s_a s_b + |w_b T_ba| s_a s_b is enough.

In all blocks except one, lambda_min(sym T) > delta gives S > 0, so H > z there.
In the remaining block the same test is applied to sym(T) + c y y^T, c > 0. If this is > delta, S is positive on the hyperplane orthogonal to y, so H - nu has at most one negative eigenvalue in that block.

## L6. Temple's inequality

If H restricted to a block has at most one eigenvalue below nu, and x is a vector of the block with Rayleigh quotient rho = <x,Hx>/<x,x> < nu and eps^2 = <Hx,Hx>/<x,x> - rho^2, then the lowest eigenvalue E of the block satisfies rho - eps^2/(nu - rho) <= E <= rho.
Proof: (H - E)(H - nu) >= 0 on the block, since every other eigenvalue is >= nu. Take the expectation in x: eps^2 + (rho - E)(rho - nu) >= 0. QED
The checker evaluates rho and eps^2 as exact fractions from an integer vector x.

Combining: E0 <= rho, and E0 >= min(z, rho - eps^2/(nu - rho)).

## Assumptions on the input and where they are tested

Nothing in the certificate is trusted. Each assumption of the lemmas is tested by the line given here. (Numbers are line numbers.) After a failed test nothing is printed as proved and the exit status is not 0. A test that fails inside a block makes that block fail; the other blocks are still run, and the program ends with NOT PROVED. A test that fails before the blocks ends the run at once. Input that cannot be read (damaged JSON, a malformed fraction, a missing vector file) ends `check.py` with a Python error message and exit status 1. If a block of `check.py` is stopped by a program error, for example no free GPU memory, it is started again once from the beginning, with all its tests; nothing of the first attempt is used, and after a second error the block has failed.

| Assumption | Used in | check.py | verify.cpp |
|---|---|---|---|
| the lattice is the 4-cube with 32 bonds; site permutations preserve the bonds | Setting | 56 | 75, 102 |
| the hopping matrix is symmetric | Setting | 88 | 87 |
| the signs of each block are a character of its subgroup | L1 | 147, 612 | 152 |
| there are 32 different blocks and all of them passed in this run | L1 | 812, 865, 868, 872 | 864, 913 |
| dimensions of all sectors add up to the full dimension (extra test) | L1 | 185, 849 | 190, 235 |
| one-particle levels are even integers, functions orthogonal | L3 | 59, 60 | 537, 541, 543 |
| \|K\| <= 24: the seven lowest levels of one spin add up to -12, the seven highest to 12 | L4 | 59 (table LEVEL) | 537, 541 |
| the cut is an even integer | L3 | 517, 627, 772 | 564, 858 |
| g = U + cut + 2 - e1 > 0, U > 0 | L3 | 627, 771, 777 | 564 |
| the Slater determinants are exact, orthogonal eigenvectors with integer amplitudes | L3 | 536, 537, 634 | follows from the one-particle test; 610 |
| the low set is mapped to itself with the stated signs | L3 | 548, 567, 585 | 577, 582 |
| smallest eigenvalue of sym(F^T W) > \|W\|\|R1\| + \|R1\|^2/g | L3 | 657 | 654 |
| z < e1 and nu < e1 (mu > 0) | L4 | 665, 777 | 662 |
| thresholds are fractions with denominator 2^k, so integer arithmetic is exact | L4 | 776 | 859 |
| residuals and T are computed without overflow or rounding | L4 | 469, 640, 691 | 469, 623 |
| 0 < tau, finite; the factorization completes with finite entries | L5 | 505, 508, 778 | 511, 738 |
| certified lower bound of the Schur complement > delta | L5 | 727 | 739 |
| the named ground block is one of the 32; a wrong name makes the true ground block fail at z | L5 | 779 | 884 |
| trial vector: integers below 2^50, not zero, length of the block | L6 | 734, 735 | computed by the program; 816 |
| rho < nu | L6 | 745 | 910 |
| the claimed interval contains the proved one | result | 782, 820 | no claim is read |
| the theorem is stated only for 7 + 7 electrons and U = 8 | result | 877 | 917 |
| the tests are active (no python -O, no -ffast-math) | result | 24 | 40 |
