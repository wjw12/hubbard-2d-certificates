# Block H3: record of the author agent

Autonomous AI run in Claude Code (Opus 5.6), exported from the session file and redacted by a program. Times are UTC. Order and wording are unchanged apart from the redactions.

Left out or changed: names, e-mail and network addresses, private paths and private repository names; harness prompts and messages that are not about this block; outputs that show files of private repositories or texts of papers (14 withheld); long inputs above 20000 and outputs above 4000 characters (40 shortened, marked); lines with other private text (331 removed, marked); lines that name or quote files of our other blocks, which are not published (16 removed, marked). The model's internal reasoning is not in the session file, so it is not shown. "PKG", "WORK" and "SCRATCH" stand for folders.

### 2026-12-23T08:06:06Z message from the lead agent

~~~~
Read SCRATCH/brief/COMMON.md first and follow it. Your block: H3, a rigorous ceiling on d-wave pair order: an upper bound on A = 2 limsup sqrt(P_L) over all ground states at U=8, density 7/8, t'=0 (definitions at the top of SCRATCH/orsi/hubbard.txt). Targets: below 0.25, then 0.20, then 0.10; density alone gives 0.573. Solver output without an exact certificate does not count, nor does a bound for one trial state. Unit folder: WORK/h3. Allotment: 1 core (2 if free), 4 GiB RAM, GPU up to 4 GB if useful and free (another agent has priority). The working window ends about 11:30 today; aim for the lowest target you can certify.

What exists (unreviewed, by another agent; read-only for you): WORK/h13 has certified bounds -0.85250429 <= e(7/8) <= -0.682765673 (bounds.json, proof.md), a sum-of-squares solver for the infinite lattice (sdp/), and an exact integer checker (lower/check_sos.py). Copy what you need into your folder and extend it.

Lead's sketch, unreviewed:
1. P_L is at most the block average for any box (operator convexity), so limsup P_L <= the zero-momentum pair weight of a translation-invariant limit state omega at density 7/8 with energy e(7/8). Decompose omega into ergodic translation-invariant states omega_i; then the pair weight is the average of |omega_i(Delta)|^2, and densities and energies average too. Handle the averaging correctly: components may have different densities and different |omega_i(Delta)|; use an inequality that is linear in the state for energy and density and quadratic (convex) in the order, e.g. e(omega_i) - mu n(omega_i) >= c + kappa |omega_i(Delta)|^2 for all translation-invariant states, derived from a family of linear certificates or directly.
2. For one component, rotate the phase so omega_i(Delta) is real. A linear certificate: e - mu n - lambda Re omega(d-wave bond pair) >= E(lambda, mu) for all translation-invariant states, now without particle-number symmetry (spin rotation and parity may be kept; pair moments of charge +-2 enter, or use the particle-hole transformed picture). With A = |sum over the two bonds per site of eta <b>|, b = (c_iu c_jd - c_id c_ju)/sqrt2, the ceiling is A <= (e_upper - e_lower(lambda))/lambda, minimised over lambda. My 3x3 cluster version gave only 0.46-0.51 for energies between -0.65 and -0.70 (feas/h3.py, h3_33.log), and one-body (kinetic) constraints alone cannot reach 0.25; the sum of squares with two-body and longer strings is much stronger.
3. Extra true constraints on the components: they minimise e - mu n among translation-invariant states, so they are ground states of H - mu N: omega_i([H - mu N, X]) = 0 and omega_i(X*[H - mu N, X]) >= 0 for local X, also charged X. Prove this carefully before using it, including which mu, and that the components satisfy it although only the torus states are given. The gap condition with charged X (single-particle and pair) ties the pair order to the energy scale and may be what gets below 0.2.
4. First find out what is possible at all: estimate the true minimum energy at given A (small tori or clusters with a pair field by exact diagonalisation or DMRG, projected BCS literature values). If states with A = 0.25 exist with energy below the certified upper bound -0.6828, energy alone cannot give the target, and a better upper bound or the ground-state conditions of point 3 are necessary. Tell me early what upper bound on the energy you would need.

Produce an exact certificate and a separate checker, as in h13. Verify with states where A is known: BCS quasi-free states, small clusters with pair fields. Send me a short interim message when a first certified ceiling below 0.573 exists, and again at each target.
~~~~

### 2026-12-23T08:06:09Z tool call: Bash (Read common brief and list workspace)

~~~~
date; S=SCRATCH/; cat $S/brief/COMMON.md; echo ------; head -c 9000 $S/orsi/hubbard.txt; ls -la $S/hub $S/hub/h13 $S/hub/h13/* $S/hub/h3 $S/feas
~~~~

### 2026-12-23T08:06:09Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T08:06:12Z tool call: Bash (Read rest of common brief and problem text)

~~~~
S=SCRATCH/; sed -n 15,200p $S/brief/COMMON.md; echo ------; head -c 6000 $S/orsi/hubbard.txt; ls -la $S/hub $S/hub/h13 $S/hub/h3 $S/feas
~~~~

### 2026-12-23T08:06:12Z tool call: Bash (Read h13 proof and file list)

~~~~
S=WORK/h13; cat $S/proof.md; cat $S/bounds.json | head -c 3000; find $S -type f | xargs ls -la
~~~~

### 2026-12-23T08:06:12Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T08:06:12Z output

~~~~
<persisted-output>
Output too large (35KB). Full output saved to: HOME

Preview (first 2KB):
# Certified bounds on e(7/8) of the square-lattice Hubbard model at U = 8: statements and proofs

## 1. Conventions

- H_Λ = −Σ_{⟨ij⟩⊂Λ,σ} (c†_iσ c_jσ + h.c.) + U Σ_{i∈Λ} n_i↑ n_i↓, nearest-neighbour bonds of the square lattice, t = 1, U = 8. No chemical potential and no shift are included in H.
- E(Λ,N) is the lowest eigenvalue of H_Λ on states with N electrons (all S_z).
- e(n) = lim E(Λ_k,N_k)/|Λ_k| over open rectangles Λ_k whose sides tend to infinity, with N_k/|Λ_k| → n. Order of limits: ground state at fixed N first, then volume.

**Lemma 0.** The limit exists. It equals inf E(Λ,N)/|Λ| over open rectangles with N = n|Λ|. It is unchanged if Λ_k is a torus (periodic boundary conditions).

*Proof.* (a) *Subadditivity.* Let Λ be a disjoint union of open rectangles Λ_a, and let φ_a be a state on Λ_a with N_a electrons. Write φ_a = Φ_a†|0⟩ with Φ_a† a polynomial of degree N_a in the creation operators of Λ_a, and Ψ = Φ_1†Φ_2†…|0⟩. The norm factorises, ⟨Ψ|Ψ⟩ = Π⟨φ_a|φ_a⟩: order the creation operators of Fock space rectangle by rectangle; then Ψ is the tensor product of the φ_a in the occupation basis. An operator inside Λ_a that contains an even number of fermion operators acts only on that factor, because its Jordan–Wigner strings outside Λ_a cancel. A bond term c†_iσ c_jσ with i ∈ Λ_a, j ∈ Λ_b, a ≠ b, changes N_a by one. Ψ has fixed N_a, so the expectation value of the bond term is zero. The interaction has no terms between different rectangles. Hence ⟨H_Λ⟩_Ψ = Σ_a ⟨H_{Λ_a}⟩_{φ_a} and E(Λ,ΣN_a) ≤ Σ_a E(Λ_a,N_a). (1)

...
</persisted-output>
~~~~

### 2026-12-23T08:06:15Z tool call: Bash (Read rest of h13 proof, log)

~~~~
S=WORK/h13; sed -n 20,200p $S/proof.md; cat $S/bounds.json; cat $S/log.md; ls -la $S/sdp $S/lower $S/upper $S/run $S/ref
~~~~

### 2026-12-23T08:06:16Z tool call: Bash (Read h13 README, h3 scripts, machine status)

~~~~
S=SCRATCH/; cat $S/hub/h13/README.md; cat $S/feas/h3.py $S/feas/h3_*.log; grep -n -i "\[#H3\]\|\[#H4\]\|0.077\|0.573" $S/orsi/hubbard.txt; free -m; cat /proc/pressure/memory; /usr/lib/wsl/lib/nvidia-smi | tail -20
~~~~

### 2026-12-23T08:06:16Z output

~~~~
## 2. Upper bound

**Theorem 1.** Let ψ be any state of an open L_x × L_y rectangle with N = (7/8) L_x L_y electrons. Then e(7/8) ≤ ⟨ψ|H|ψ⟩ / (⟨ψ|ψ⟩ L_x L_y).

This is Lemma 0. The state need not be a ground state or converged.

**Certificate and rounding.** `upper/check_upper.py` reads a matrix product state. The double-precision arrays A_i[s] (left bond × right bond, s = one of the four states of site i) that it holds after its preprocessing step define ψ. Every double-precision number is a dyadic rational, so ψ is an exactly specified vector with definite (N_↑,N_↓) = (N/2,N/2), and errors of the preprocessing (Clebsch–Gordan factors, orthonormalisation) only change which ψ is used.

The program contracts from left to right the matrices X on the bonds: I (norm), H (energy terms completed so far), O_{jσ} (the operator c†_jσ waiting for its partner, with the Jordan–Wigner string). Sites are ordered i = x L_y + y; for j < i, c†_jσ c_iσ = (a†_jσ P_j) P_{j+1} … P_{i−1} a_iσ with P = (−1)^n and local matrices a.

- *One step.* X ↦ Φ(X) = Σ_{s's} o_{s's} A_{s'}^T X A_s = V^T (X ⊗ o) V, where V stacks the A_s and V^T V = G = Σ_s A_s^T A_s. So ‖Φ(Δ)‖₂ ≤ ‖o‖ ‖G‖ ‖Δ‖₂. All local operators o used (1, a, a†P, P) have norm 1; n_↑n_↓ carries the factor U.
- *Bound on G.* ‖G‖₂ ≤ 1 + ‖G − 1‖₂, and the second term is bounded per charge sector by the Frobenius norm of the computed G − 1 plus its rounding error (different sectors are orthogonal blocks, so the maximum over sectors is taken).
- *Rounding.* With u = 2⁻⁵³ and γ_k = ku/(1−ku), a computed product of an a×k and a k×b matrix satisfies |fl(PQ) − PQ| ≤ γ_k |P||Q| elementwise, for any order of the k additions and with or without fused multiply–add (Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., §3.1, §3.5). Hence ‖fl(PQ) − PQ‖_F ≤ γ_k ‖P‖_F ‖Q‖_F. The program uses γ_{k+2}. This holds for conventional matrix multiplication, which OpenBLAS and MKL use, and not for Strassen-type algorithms. No overflow or underflow occurs at these magnitudes; entries below 10⁻³⁰⁰ would add at most 10⁻²⁹⁰.
- *Accumulation.* For X = I, H, O_{jσ} the program keeps r_X with ‖X_computed − X_exact‖₂ ≤ r_X: r_new = ‖G‖ Σ (norm of o)·r_old + (rounding of this step). Each block row and block column of Φ(X) contains one block, so the operator norm of the error is at most the root of the sum of the squared Frobenius bounds of the blocks. The bounds are evaluated in double precision and multiplied by 1.001; the relative rounding error of these short evaluations is below 10⁻⁹.
- *Result.* At the end the bond has dimension 1, and e(7/8) ≤ (h + r_H)/((ν + r_I) L_x L_y) for h + r_H < 0, evaluated
[... 19476 characters omitted ...]
2:29 tU4h_cert.npz
-rw-rw-r-- 1 USER USER   41077 Dec 23 02:28 tU8h.in
-rw-rw-r-- 1 USER USER  102594 Dec 23 02:28 tU8h.mon
-rw-rw-r-- 1 USER USER   77208 Dec 23 02:28 tU8h.rel
-rw-rw-r-- 1 USER USER   32989 Dec 23 02:28 tU8h_cert.npz
-rw-rw-r-- 1 USER USER     696 Dec 23 02:28 tests.py

WORK/h13/upper:
total 16996
drwxrwxr-x 2 USER USER     360 Dec 23 03:06 .
drwxrwxr-x 7 USER USER     660 Dec 23 02:58 ..
-rw-rw-r-- 1 USER USER    7861 Dec 23 01:44 check_upper.py
-rw-rw-r-- 1 USER USER    2982 Dec 23 02:44 export_mps.py
-rw-rw-r-- 1 USER USER 3266989 Dec 23 02:43 m324_C400_2e-4.npz
-rw-rw-r-- 1 USER USER 4829975 Dec 23 02:43 m324_C600_3e-4.npz
-rw-rw-r-- 1 USER USER    2245 Dec 23 02:30 m42.npz
-rw-rw-r-- 1 USER USER  365739 Dec 23 01:43 m84.npz
-rw-rw-r-- 1 USER USER  775300 Dec 23 01:44 m84_1e-4.npz
-rw-rw-r-- 1 USER USER 1309543 Dec 23 01:44 m84_1e-5.npz
-rw-rw-r-- 1 USER USER  548880 Dec 23 01:44 m84_3e-4.npz
-rw-rw-r-- 1 USER USER    2456 Dec 23 02:30 test_upper.py
-rw-rw-r-- 1 USER USER    2740 Dec 23 01:53 tile_init.py
-rw-rw-r-- 1 USER USER     856 Dec 23 03:06 up.log
-rw-rw-r-- 1 USER USER     550 Dec 23 02:44 up.sh
-rw-rw-r-- 1 USER USER 3313444 Dec 23 03:06 x324_C400_1.4e-4.npz
-rw-rw-r-- 1 USER USER 2918473 Dec 23 03:05 x324_C400_2e-4.npz
-rw-rw-r-- 1 USER USER   20600 Dec 23 03:06 x324_C600_2e-4.npz
~~~~

### 2026-12-23T08:06:17Z output

~~~~
# Certified two-sided bounds on the ground-state energy of the square-lattice Hubbard model at U = 8, density 7/8

**Result.** Let e(7/8) be the ground-state energy per site of the infinite square-lattice Hubbard model

H = −Σ_{⟨ij⟩σ} (c†_iσ c_jσ + h.c.) + 8 Σ_i n_i↑ n_i↓ (t = 1, U = 8, no next-nearest-neighbour hopping, no chemical potential),

at 7/8 electron per site, defined as the thermodynamic limit of fixed-number ground-state energies. Then

**−0.85250429 ≤ e(7/8) ≤ @UP@.**

Both numbers are checked by programs with exact integer arithmetic (lower bound) or double precision with a proved error bound (upper bound). `proof.md` has the statements and proofs.

| Bound | Method | Certificate | Check time (1 thread) |
|---|---|---|---|
| e ≤ @UP@ | product of matrix product states on open 32×4 strips with 112 electrons | `upper/@UPF@` | @UPT@ |
| e ≤ −0.66283027 | the same on open 8×4 clusters with 28 electrons | `upper/m84_3e-4.npz` | a few s |
| e ≥ −0.85250429 | sums of squares on the infinite lattice, 598 squares | `lower/sos_cert.npz` | 40 s |
| e ≥ −0.90935145 | the same, small set, 144 squares | `lower/sos_small_cert.npz` | 7 s |
| e ≥ −8113467/8388608 = −0.96720 | open 3×3 cluster with optimised weights | `lower/c33.json` | 90 s |

`bounds.json` holds the numbers in machine-readable form.

## What is proved, certified and only numerical

- Proved in `proof.md`: the tiling inequality, the cluster inequality, the sum-of-squares inequality and the rounding bounds.
- Certified by a program: the numbers in the table. The checkers do not import search code and do not trust any property of the files. A damaged file gives a rejection or a weaker bound (`lower/test_reject.py`).
- Only numerical: the optimisation that produced the files, and the statements about other clusters and operator sets in `log.md`. No bound depends on them.

## Relation to earlier work

- *Cluster lower bound.* The method is due to Anderson (1951). Valenti, Stolze and Hirschfeld, Phys. Rev. B 43, 13743 (1991), applied it to this model at arbitrary filling. Uniform weights on the 3×3 cluster give −1.0310. New here are the optimised weights and the exact certificate, not the method. Only the abstract of the 1991 paper was available to us, so we did not compare numbers with its tables.
- *Sum-of-squares lower bound.* Han, arXiv:2006.06002, introduced this approach for lattice models and reports −0.867 for this density and U from floating-point semidefinite programming (Table 2), without a rounded certificate. We use a different operator set (three-fermion operators with small internal spread but large displacement), spin-rotation identities and s
[... 8532 characters omitted ...]
                     |               MIG M. |
|=========================================+========================+======================|
[row withheld: process or commit list]
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
[row withheld: process or commit list]
|        ID   ID                                                               Usage      |
|=========================================================================================|
[row withheld: process or commit list]
+-----------------------------------------------------------------------------------------+
~~~~

### 2026-12-23T08:06:19Z tool call: Bash (Read SOS generator and builder)

~~~~
S=WORK/h13/sdp; cd $S; cat gen.cpp; echo =====BUILD; cat build.py; echo ====COMM; cat comm.py
~~~~

### 2026-12-23T08:06:20Z tool call: Bash (Read SDP solver and drivers)

~~~~
S=WORK/h13/sdp; cd $S; cat solve.py; for f in t4 t5 t6 final fam_test conv2 tests; do echo =====$f; cat $f.py; done; cat fin.sh ft.sh; cat F1.log ft.log Ag.log
~~~~

### 2026-12-23T08:06:21Z tool call: Bash (Read exact checker)

~~~~
S=WORK/h13/lower; cd $S; cat check_sos.py; echo; cat sos_cert.log; cat ../upper/up.log
~~~~

### 2026-12-23T08:06:21Z output

~~~~
// Moment matrices of operators on the infinite square lattice.
// stdin:  nblocks; per block: nchar g-list (indices of D4 elements with character), nops; per op: nterms; per term: coef k then k ops (type spin x y)
// Entry (i,j) = sum_g chi(g) omega(O_i^dagger g(O_j)), i<=j.  Output binary triplets block,i,j,id,coef (int32) and the monomial list.
#include <cstdio>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <cstdint>
#include <cstring>
#include <string>
#include <map>
using namespace std;
struct Op{int8_t t,s,x,y;};              // t=0 creation, 1 annihilation; s=0 up, 1 down
typedef vector<Op> Mon; struct Term{int c;Mon m;}; typedef vector<Term> Poly;
static inline int key(const Op&o){return (o.t<<20)|((o.x+64)<<12)|((o.y+64)<<4)|o.s;}   // creations first, then annihilations, each by site then spin
static const int G[8][4]={{1,0,0,1},{-1,0,0,1},{1,0,0,-1},{-1,0,0,-1},{0,1,1,0},{0,-1,1,0},{0,1,-1,0},{0,-1,-1,0}};
static Op act(int g,Op o){int x=o.x,y=o.y;o.x=G[g][0]*x+G[g][1]*y;o.y=G[g][2]*x+G[g][3]*y;return o;}
struct K{uint64_t w[7];bool operator==(const K&o)const{return !memcmp(w,o.w,sizeof w);}};
struct HK{size_t operator()(const K&k)const{uint64_t h=1469598103934665603ull;for(int i=0;i<7;i++){h^=k.w[i];h*=1099511628211ull;h^=h>>29;}return h;}};
static K pack(const Mon&m){K k;memset(&k,0,sizeof k);uint8_t b[56]={0};int n=m.size();b[0]=n;for(int i=0;i<n;i++){b[1+3*i]=(m[i].t<<1|m[i].s)+1;b[2+3*i]=m[i].x+64;b[3+3*i]=m[i].y+64;}memcpy(k.w,b,56);return k;}
static int sortm(Mon&m){int s=1;for(size_t i=1;i<m.size();i++)for(size_t j=i;j>0&&key(m[j])<key(m[j-1]);j--){swap(m[j],m[j-1]);s=-s;}
  for(size_t i=1;i<m.size();i++)if(key(m[i])==key(m[i-1]))return 0;return s;}
static void shift(Mon&m){int a=99,b=99;for(auto&o:m){a=min<int>(a,o.x);b=min<int>(b,o.y);}for(auto&o:m){o.x-=a;o.y-=b;}}
unordered_map<K,pair<int,int>,HK> cache; unordered_map<K,int,HK> ids; vector<Mon> mons;
static pair<int,int> canon(Mon m){       // m sorted; returns (id,sign), sign 0 if the expectation vanishes by symmetry
  shift(m); K k0=pack(m); auto it=cache.find(k0); if(it!=cache.end())return it->second;
  Mon best;int bs=0;bool zero=false;vector<int> kb;
  for(int hc=0;hc<2;hc++)for(int g=0;g<8;g++)for(int f=0;f<2;f++){
    Mon q=m; if(hc){reverse(q.begin(),q.end());for(auto&o:q)o.t^=1;} for(auto&o:q){o=act(g,o);o.s^=f;} shift(q);int s=sortm(q);
    vector<int> kk;for(auto&o:q)kk.push_back(key(o));
    if(best.empty()||kk<kb){best=q;bs=s;kb=kk;zero=false;}else if(kk==kb&&s!=bs)zero=true;}
  pair<int,int> r; if(m.empty()){best=m;bs=1;}
  if(zero)r={-1,0};else{K kq=pack(best);auto f=ids.find(kq);int id;if(f==ids.end()){i
[... 8815 characters omitted ...]
while j>0 and key(l[j])<key(l[j-1]): l[j],l[j-1]=l[j-1],l[j]; s=-s; j-=1
  if any(l[i]==l[i-1] for i in range(1,len(l))): return
  out[tuple(l)]=out.get(tuple(l),0)+c*s
def commH(m,U=8):
  """[H,m] for a normal ordered monomial, only terms of H touching it"""
  out={}; S={o[2:] for o in m}
  for s in(0,1):
    for x in S:
      for d in NB:
        y=(x[0]+d[0],x[1]+d[1])
        for a,b in((x,y),(y,x)) if y not in S else ((x,y),):
          h=((0,s,*a),(1,s,*b)); norder(h+m,-1,out); norder(m+h,1,out)
  for x in S:
    h=((0,0,*x),(1,0,*x),(0,1,*x),(1,1,*x)); norder(h+m,U,out); norder(m+h,-U,out)
  return {k:v for k,v in out.items() if v}
def relations(P,maxlen=4,U=8,maxspread=99):
  mid(P,()); cache={}; R=[]; n0=0; P['relmon']=[]
  def cid(m):
    if m not in cache:
      try: cache[m]=mid(P,m)
      except KeyError: cache[m]=None
    return cache[m]
  for k,m in enumerate(P['mons']):
    if len(m)>maxlen or len(m)<2 or spread([o[2:] for o in m])>maxspread: continue
    r={}; ok=True
    for q,v in commH(m,U).items():
      i=cid(q)
      if i is None: ok=False; break
      r[i[0]]=r.get(i[0],0)+v*i[1]
    if not ok: n0+=1; continue
    r={a:b for a,b in r.items() if b}
    if r: R.append(r); P['relmon'].append(m)
  print('stationarity relations',len(R),'skipped (outside the moment set)',n0,flush=True); return R
~~~~

### 2026-12-23T08:06:21Z output

~~~~
import numpy as np,scipy.sparse as sp,time
from build import *
def assemble(P,U=8.,n=7/8):
  """M_b(z)=F0+sum z_k F_k for scaled symmetric blocks; z = independent moments except 1 and density; objective c.z"""
  full,free=P['full'],P['free']; i1=mid(P,())[0]; ro=mid(P,((0,0,0,0),(1,0,0,0)))[0]; fixed={i1:1.,ro:n/2}
  var={k:i for i,k in enumerate([k for k in free if k not in fixed])}; nz=len(var)
  # expansion matrix mon -> z, const
  R=[];Cc=[];V=[];const=np.zeros(len(P['mons']))
  for k,e in full.items():
    for a,b in e.items():
      if a in fixed: const[k]+=float(b)*fixed[a]
      else: R.append(k);Cc.append(var[a]);V.append(float(b))
  Ex=sp.csr_matrix((V,(R,Cc)),shape=(len(P['mons']),nz))
  tr=np.memmap(f"{D}/{P['tag']}.bin",dtype=np.int32,mode='r').reshape(-1,5); bid=np.array(tr[:,0]); st=np.searchsorted(bid,np.arange(len(P['blocks'])+1)); del bid; blocks=[]
  for b,(nm,ir,r) in enumerate(P['blocks']):
    t=np.array(tr[st[b]:st[b+1]]); m=len(r); idx=t[:,1].astype(np.int64)*m+t[:,2]
    Mm=sp.csr_matrix((t[:,4].astype(float),(idx,t[:,3])),shape=(m*m,len(P['mons'])))
    Fz=(Mm@Ex).tocsr(); F0=Mm@const
    # scale by typical diagonal: use constant part of coefficient norm
    dg=np.array(abs(Mm[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9))
    sc=np.outer(s,s).ravel(); blocks.append([nm,ir,m,sp.diags(sc)@Fz,F0*sc,s])
  del tr; os.remove(f"{D}/{P['tag']}.bin")
  hop=mid(P,((0,0,0,0),(1,0,0,1))); do=mid(P,((0,0,0,0),(0,1,0,0),(1,0,0,0),(1,1,0,0))); c=np.zeros(nz); c0=0
  for (k,sg),w in((hop,-8.),(do,-U)):   # c+_u c+_d c_u c_d = -n_u n_d
    e=Ex[k]; c+=w*sg*np.asarray(e.todense()).ravel(); c0+=w*sg*const[k]
  return blocks,c,c0,var
def admm(blocks,c,c0,iters=2000,sig=1.,tol=1e-7,gpu=False,verbose=200,X=None,z=None,B=None,Bb=None,S=None,tmax=1e9,relax=1.6,adapt=60,big=200):
  """min c.z s.t. F0+Fz>=0, B z=Bb ; dual X>=0, F^T X + B^T lam = c ; bound c0-<X,F0>+lam.Bb-(n/2)|r|_1.  Arrays live on the host; the GPU does
  the sparse products and the eigendecompositions of blocks with dimension >= big"""
  import scipy.sparse.linalg as sl
  if gpu: import cupy as cp,cupyx.scipy.sparse as xs
  t0=time.time(); W=[];Fl=[];F0=[]
  for nm,ir,m,Fz,f0,s in blocks:   # upper triangle stored; off-diagonal weight sqrt 2
    ii,jj=np.triu_indices(m); q=ii*m+jj; w=np.where(ii==jj,1.,np.sqrt(2.)); Fl.append(sp.diags(w)@Fz[q]); F0.append(f0[q]*w); W.append((m,ii,jj,w,q,q//m+(q%m)*m))
  A=sp.vstack(Fl).tocsr(); del Fl; b0=np.concatenate(F0); At=A.T.tocsr(); N=(At@A).tocsc(); nz=A.shape[1]; off=np.cumsum([0]+[len(f) for f in F0]); nb0=np.linalg.norm(b0); nc=np.linalg.norm(c)
  if gpu:
    Ag=xs.csr_matrix(A);
[... 12553 characters omitted ...]
 N 3473408 L 9954683 setup 17
it 100 primal -0.854493 dual -0.852102 bound -0.86182 best -0.86182 pr 1.2e-04 dr 1.4e-05 sig 1.1 t 85
nnz A 8162794 N 3473408 L 9954683 setup 16
it 100 primal -0.854452 dual -0.852088 bound -0.85534 best -0.85534 pr 1.2e-04 dr 6.0e-06 sig 0.38 t 88
nnz A 8162794 N 3473408 L 9954683 setup 18
it 100 primal -0.854441 dual -0.852086 bound -0.85294 best -0.85294 pr 1.2e-04 dr 2.0e-06 sig 0.12 t 85
it 200 primal -0.854433 dual -0.852081 bound -0.85247 best -0.85247 pr 1.2e-04 dr 9.8e-07 sig 0.12 t 130
certificate F1_cert.npz 714313 bytes
[line removed: private text]
T0 {} lb -0.87287 dual -0.87243 primal -0.87719 max block 180 moments 9418 rel 93 t 35
T1 {} lb -0.87224 dual -0.87174 primal -0.87612 max block 188 moments 10315 rel 93 t 40
T2 {} lb -0.87310 dual -0.87233 primal -0.87716 max block 180 moments 9418 rel 93 t 37
T3 {} lb -0.87251 dual -0.87206 primal -0.87665 max block 180 moments 9646 rel 104 t 31
Ec count 1332
it 200 primal -0.880837 dual -0.869791 rigorous-form bound -1.17030 best -1.17030 pr 9.2e-04 dr 3.2e-04 sig 2.2 cg 6.0 t 58
it 400 primal -0.870700 dual -0.865027 rigorous-form bound -0.96674 best -0.96674 pr 4.2e-04 dr 1.0e-04 sig 2.2 cg 6.0 t 97
it 600 primal -0.866947 dual -0.863646 rigorous-form bound -0.96160 best -0.94519 pr 2.2e-04 dr 9.0e-05 sig 3.4 cg 6.0 t 138
~~~~

### 2026-12-23T08:06:21Z output

~~~~
#!/usr/bin/env python3
"""Exact check of a sum-of-squares lower bound on e(n), the ground-state energy per site of the infinite square-lattice
Hubbard model H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id at density n.     usage: check_sos.py cert.npz

omega = expectation in a ground state of a large L x L torus with N = n L^2, averaged over translations, the point group D4, spin
rotations, spin flip and complex conjugation.  For operators O_i, a group H of point operations with a character chi and an integer
matrix R the number sum_ij (R^T R)_ij sum_{g in H} chi(g) omega(O_i^+ g(O_j)) is >= 0.  The certificate lists the O_i, H, chi, R and
multipliers for the identities omega([H,A]) = 0.  The program expands
     h - sum_blocks sum_ij (R^T R)_ij sum_g chi(g) O_i^+ g(O_j) - sum_A lam_A [H,A]   =   r_1 + r_n n_up + sum_m r_m m
into normal ordered monomials m, one representative m per orbit of the symmetries, with integer arithmetic (units 2^-60), removes
monomials with the identities omega([S+,A]) = 0, and uses |omega(m)| <= n/2.   Result:  e(n) >= r_1 + r_n n/2 - (n/2) sum_m |r_m|.
Orders of all products are recomputed here with Wick's theorem; nothing of the search code is imported.
"""
import sys,json,time,numpy as np,numba as nb
from fractions import Fraction as F
t0=time.time()
def fail(m): print('REJECTED:',m); sys.exit(1)
z=np.load(sys.argv[1]); meta=json.loads(bytes(z['meta']).decode()); U=meta['U']; n=F(meta['n']); assert isinstance(U,int)
S=30                                                          # R in units 2^-30, multipliers lam in units 2^-30
G=np.array([(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)],dtype=np.int64)
def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
# orbital = ((x+16)*32+(y+16))*2+spin ; a monomial is c+_{P[0]}..c+_{P[k-1]} c_{Q[0]}..c_{Q[l-1]}
def orb(s,x,y):
  if not(s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
  return ((x+16)*32+(y+16))*2+s
@nb.njit
def tr(o,G,g):
  s=o&1; y=((o>>1)&31)-16; x=(o>>6)-16; return ((G[g,0]*x+G[g,1]*y+16)*32+(G[g,2]*x+G[g,3]*y+16))*2+s
@nb.njit
def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
  s=1
  for i in range(1,k):
    j=i
    while j>0 and a[j]<a[j-1]: a[j],a[j-1]=a[j-1],a[j]; s=-s; j-=1
  for i in range(1,k):
    if a[i]==a[i-1]: return 0
  return s
@nb.njit
def encode(P,k,Q,l):                                           # translate to the corner; 9 bits per orbital (4+4+1), leading 1
  mx=99;my=99
  for i in range(k): mx=min(mx,P[i]>>6)
[... 10201 characters omitted ...]
U={U}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_lower=str(eb),e_lower_float=float(eb))))

17 blocks, 598 squares, 944319 monomials before symmetry, t=13s
119370 monomials up to symmetry t=21s
187258 spin relations; r_1 = -2.410736575, r_n = 3.562641061 (chemical potential 1.781321), sum |r_m| = 9.673e-04 over 70036 monomials, t=36s
ACCEPTED: e(7/8) >= -0.85250429 at U=8
{"valid": true, "n": "7/8", "U": 8, "e_lower": "-85250429/100000000", "e_lower_float": -0.85250429}
[line removed: private text]
== x324_C400_2e-4.npz
entries 6331664 big 22219 file bytes 2918473
32x4 open cluster, (N_up,N_dn)=(56, 56), U=8: norm 1.0000000000000018 +- 9.16e-10, <H> -87.3940071977292 +- 9.18e-07; isometry defect <= 1.56e-12; 132071 block products, 12 s
ACCEPTED: e(7/8) <= -0.682765673
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-682765673/1000000000", "e_upper_float": -0.682765673, "cluster": [32, 4], "N": 112}
== x324_C400_1.4e-4.npz
entries 6331664 big 34212 file bytes 3313444
32x4 open cluster, (N_up,N_dn)=(56, 56), U=8: norm 1.0 +- 9.16e-10, <H> -87.46215293606139 +- 9.18e-07; isometry defect <= 1.56e-12; 132071 block products, 9 s
ACCEPTED: e(7/8) <= -0.683298062
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-341649031/500000000", "e_upper_float": -0.683298062, "cluster": [32, 4], "N": 112}
== x324_C600_2e-4.npz
~~~~

### 2026-12-23T08:08:10Z tool call: Bash (Check core status and rest of problem text)

~~~~
cd PRIVATE_REPO python3 compute/cores.py status | head -40; ls SCRATCH/orsi; sed -n 75,140p SCRATCH/orsi/hubbard.txt
~~~~

### 2026-12-23T08:08:13Z output

~~~~
core cpus         use%  holder
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
commons.json
commons_contributions.json
commons_founding.json
hubbard.html
hubbard.txt
join.txt
pc4354.html
[#H4] H4ProvedPublished
No long-range pair order above zero temperature
In two dimensions with short-range hopping, long-range pair order is excluded at every T > 0. Slowly decaying correlations remain possible.
Known: [https://arxiv.org/abs/cond-mat/9709068] Koma and Tasaki 1992; d-wave case: [https://arxiv.org/abs/cond-mat/9801243] Su and Suzuki 1998
[#H6] H6OpenLean or expert review
A temperature above which pairing decays fast
Find a low T such that at all higher temperatures d-wave correlations decay at least as fast as distance−1/4, with a constant that does not depend on the lattice size. Targets: T = 0.35, then 0.25.
Known: The method of [https://arxiv.org/abs/cond-mat/9709068] Koma and Tasaki gives power-law bounds at every T > 0.
Does not count: A bound on the decay exponent read as the transition temperature.
[#H7] H7OpenExpert review
Is there a charge gap at doping 1/8?
Decide whether E(N+2) + E(N−2) − 2E(N) stays above a positive constant for large lattices.
Known: Long-range pair order forces this gap to vanish. [https://arxiv.org/abs/2105.10692] Tasaki and Watanabe 2021
Does not count: A vanishing gap as proof of superconductivity. The implication runs one way.
Stripes, energies and an entry problem
[#H8] H8Partly doneData and expert review
What order does the lowest state have?
Report the peak positions and heights of the charge and spin structure factors and how they change with size, and pairing along and across the stripes. Pure stripes, uniform pairing, coexistence and unresolved are all valid answers.
Known: Most methods find filled stripes of period 8. [https://arxiv.org/abs/2101.07045] Sorella 2023 finds period 7 slightly lower. [https://arxiv.org/abs/2611.16430] Shang and Yang 2026 find local pairs without coherence across stripes.
[#H10] H10OpenSampled
A lower energy on 16×16
A fixed wave function on the periodic 16×16 lattice with E + 3σ below −0.7603. This is the reference energy for H2 and H9.
Known: −0.760115(11). [https://arxiv.org/abs/2610.30321] Chen et al. 2026
Do
[... 2690 characters omitted ...]
finite density.
[#H18] H18OpenLean or expert review
Weak repulsion at doping 1/8
Control the Fermi liquid down to an exponentially small temperature at density 7/8, or prove d-wave order in the ground state for all small U.
Known: Second-order theory predicts d-wave pairing ([https://arxiv.org/abs/1002.0591] Raghu et al. 2010). Rigorous control exists at low density ([https://arxiv.org/abs/cond-mat/0507686] Benfatto et al. 2006).
How results are checked
Wave functions
Submit the fixed state with code and weights. Energy and pair order are measured again on independent samples. The result is a statistical test for that lattice, not a rigorous bound.
Certificates
Submit rational or interval data that a program can verify exactly. Solver output alone is a starting point, not a certificate.
Proofs
State the ground states, limits and constants covered. Lean proofs are checked by the kernel, and the statement is compared with the block.
Extrapolations
Give the fit window, the result without the smallest size and with another fit form. Evidence for order, against order, and for an unresolved case are all welcome.
Submit through the [https://github.com/OpenRSI-Foundation/physics-commons/issues/new?template=submit-solution.yml] solution form for [../commons/p/PC-004354/] PC-4354, with the block number in the title.
Credit
~~~~

### 2026-12-23T08:08:36Z tool call: Bash (Run small-cluster exact diagonalisation with pair field)

~~~~
mkdir -p WORK/h3/est; cd WORK/h3/est; cat > ed.py <<'E'
# energy versus d-wave pair amplitude on small clusters (floating point, orientation only)
# Fock space with S_z=0: up particles and down holes, L of 2L orbitals.  K = H - mu N - lam * sum_bonds eta (b+b^+)/2, b=(cu_i cd_j - cd_i cu_j)/sqrt2
import sys,itertools,numpy as np,numba as nb,scipy.sparse.linalg as sla,time
@nb.njit(cache=True)
def states(L):
  out=np.empty(1<<22,np.int64);k=0;s=(1<<L)-1;lim=1<<(2*L)
  while s<lim:
    out[k]=s;k+=1;c=s&-s;r=s+c;s=(((r^s)>>2)//c)|r
  return out[:k].copy()
@nb.njit(cache=True)
def pc(v):
  c=0
  while v: v&=v-1;c+=1
  return c
@nb.njit(cache=True)
def tables(L):
  # rank by splitting into two halves
  n=1<<L; r=np.zeros(n,np.int64); cnt=np.zeros(L+1,np.int64); p=np.zeros(n,np.int64)
  for i in range(n): p[i]=pc(i); r[i]=cnt[p[i]]; cnt[p[i]]+=1
  off=np.zeros(L+2,np.int64)
  return r,p,cnt
@nb.njit(cache=True)
def mv(x,y,st,lo,off,diag,A,B,V,L):
  n=1<<L
  for i in range(len(st)): y[i]=diag[i]*x[i]
  for b in range(len(A)):
    a,c=min(A[b],B[b]),max(A[b],B[b]); m=((1<<c)-1)^((1<<(a+1))-1); f=(1<<a)|(1<<c); v=V[b]
    for i in range(len(st)):
      s=st[i]
      if (s>>a&1) and not (s>>c&1):
        t=s^f; j=off[t>>L]+lo[t&(n-1)]
        w=v if pc(s&m)%2==0 else -v
        y[i]+=w*x[j]; y[j]+=w*x[i]
class C:
  def __init__(s,L,bonds,U=8.):   # bonds: list (i,j,eta)
    s.L=L; s.bonds=bonds; s.U=U; st=states(L); lo,p,cnt=tables(L)
    # order: high part major; within, low part rank among equal popcount
    s.st=st; n=1<<L; off=np.zeros(n,np.int64); k=0
    for h in range(n): off[h]=k; k+=cnt[L-p[h]] if L-p[h]>=0 else 0
    s.lo=lo;s.off=off; assert k==len(st)
    nu=np.zeros(len(st));nd=np.full(len(st),float(L));D=np.zeros(len(st))
    for i in range(L):
      u=(st>>i)&1; d=1-((st>>(L+i))&1); nu+=u; nd+=d-1; D+=u*d
    s.N=nu+nd; s.D=D; s.psi=None
  def terms(s,lam,W=None):
    A=[];B=[];V=[]
    for q,(i,j,e) in enumerate(s.bonds):
      A+=[i,s.L+i];B+=[j,s.L+j];V+=[-1.,1.]
      A+=[i,j];B+=[s.L+j,s.L+i];V+=[lam/2*e/2**.5]*2    # b+b^+ -> -(d+_j cu_i + d+_i cu_j + hc)/sqrt2
    return np.array(A),np.array(B),np.array(V)
  def gs(s,mu,lam,tol=1e-8):
    diag=s.U*s.D-mu*s.N; A,B,V=s.terms(lam); y=np.empty(len(diag))
    f=lambda x:(mv(np.ascontiguousarray(x.ravel()),y,s.st,s.lo,s.off,diag,A,B,V,s.L),y.copy())[1]
    e,v=sla.eigsh(sla.LinearOperator((len(diag),)*2,matvec=f,dtype=float),k=1,which='SA',v0=s.psi,tol=tol); s.psi=v[:,0]; p=s.psi**2
    N=p@s.N; D=p@s.D; A1,B1,V1=s.terms(1.); m=np.arange(len(A1))%4>=2; mv(np.ascontiguousarray(s.psi),y,s.st,s.lo,s.off,np.zeros(len(diag)),A1[m],B1[m],-V1[m],s.L)
    O=s.psi@y*1.   # sum eta <b> (real part)
    return e[0],N/s.L,D/s.L,O*1.
def torus(a,b):  # lattice vectors a,b
  det=a[0]*b[1]-a[1]*b[0]
  red={}
  def r(p):
    x=(p[0]*b[1]-p[1]*b[0])%det; y=(-p[0]*a[1]+p[1]*a[0])%det; return (x,y)
  sites=[];ix={}
  for x in range(-8,9):
    for y in range(-8,9):
      k=r((x,y))
      if k not in ix: ix[k]=len(sites);sites.append((x,y))
  assert len(sites)==abs(det)
  return len(sites),[(i,ix[r((x+1,y))],1.) for i,(x,y) in enumerate(sites)]+[(i,ix[r((x,y+1))],-1.) for i,(x,y) in enumerate(sites)]
def openc(Lx,Ly):
  s=lambda x,y:x*Ly+y
  return Lx*Ly,[(s(x,y),s(x+1,y),1.) for x in range(Lx-1) for y in range(Ly)]+[(s(x,y),s(x,y+1),-1.) for x in range(Lx) for y in range(Ly-1)]
if __name__=='__main__':
  t0=time.time(); cl={'t8':torus((2,2),(2,-2)),'t10':torus((3,1),(-1,3)),'o9':openc(3,3),'o8':openc(4,2),'o12':openc(4,3),'t12':torus((4,0),(0,3))}[sys.argv[1]]; c=C(*cl)
  print('dim',len(c.st),time.time()-t0,flush=True)
  for lam in eval(sys.argv[2]):
    # g(mu)=E0/L at given lam ; e at density .875: max over mu of g+mu n
    lo,hi=-2.,6.
    for it in range(12):
      mu=(lo+hi)/2; e,n,D,O=c.gs(mu,lam,1e-6); 
      if n<.875: lo=mu
      else: hi=mu
    g=lambda m:c.gs(m,lam,1e-8)
    a,b=g(lo),g(hi); w=(.875-a[1])/(b[1]-a[1]) if b[1]!=a[1] else 0.
    A=(1-w)*a[3]/c.L+w*b[3]/c.L; E=(1-w)*(a[0]/c.L+lo*a[1]+lam*a[3]/c.L)+w*(b[0]/c.L+hi*b[1]+lam*b[3]/c.L)
    print(f'lam {lam:.2f} mu {mu:.3f} n {a[1]:.3f},{b[1]:.3f} A {A:.4f} e {E:.5f} e-lam*A {E-lam*A:.5f} D {(1-w)*a[2]+w*b[2]:.4f} t {time.time()-t0:.0f}',flush=True)
E
[line removed: private text]
~~~~

### 2026-12-23T08:11:36Z output

~~~~
Command was moved to the background (ID: bazznh33l) after running for 180s. Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T08:11:43Z tool call: Bash (Check ED output and core availability)

~~~~
sleep 45; cat SCRATCH cd PRIVATE_REPO python3 compute/cores.py status | awk '{print $1,$2,$3,$5,$6}' ; uptime
~~~~

### 2026-12-23T08:12:31Z output

~~~~
core cpus use%  
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 CPUs none)
 03:12:31 up 18 days, 14:08,  8 users,  load average: 19.11, 18.19, 17.48
~~~~

### 2026-12-23T08:12:35Z tool call: Bash (Look at core ledger options and waiting queue)

~~~~
cd PRIVATE_REPO python3 compute/cores.py run --help; ps aux | grep -c "cores.py run" ; ps aux | grep "cores.py run" | grep wait | head
~~~~

### 2026-12-23T08:12:36Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T08:13:25Z tool call: Bash (Check ED progress and read helper definitions)

~~~~
cat SCRATCH S=WORK/h13/sdp; cat $S/t1.py $S/t2.py $S/t3.py; mkdir -p ../../ ; mkdir -p WORK/h3/sdp; which g++ gcc clang++; ls PRIVATE_REPO | grep -i g++
~~~~

### 2026-12-23T08:13:26Z output

~~~~
import sys; from solve import *
ball=lambda r:[(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if abs(x)+abs(y)<=r]
n1=lambda p:abs(p[0])+abs(p[1])
def fam(R1,R3,R2,quartet=False,ext=0):
  S={}
  d=[c1(z) for z in ball(R1)]+[Ec(x,y,z) for x in ball(R3) for y in ball(R3) for z in ball(R3) if n1(x)+n1(y)+n1(z)<=R3]
  S['a1/2']=d; S['c1/2']=[conj(p) for p in d]
  if quartet:
    q=[quart(x,y,z) for x in ball(R3) for y in ball(R3) for z in ball(R3) if n1(x)+n1(y)+n1(z)<=R3 and y<z]; S['a3/2']=q; S['c3/2']=[conj(p) for p in q]
  pr=[(x,y) for x in ball(R2) for y in ball(R2) if n1(x)+n1(y)<=R2]
  S['n0']=[one()]+[E1(x,y) for x,y in pr]; S['n1']=[T1(x,y) for x,y in pr]
  S['p0']=[D0(x,y) for x,y in pr if x<=y]; S['p1']=[D1(x,y) for x,y in pr if x<y]; S['q0']=[conj(p) for p in S['p0']]; S['q1']=[conj(p) for p in S['p1']]
  return S
if __name__=='__main__':
  a=list(map(int,sys.argv[1].split(','))); P=make(fam(a[0],a[1],a[2],quartet=len(a)>3 and a[3]>0),'t'+sys.argv[1].replace(',','_')); B=assemble(P); print('assembled',sum(b[3].nnz for b in B[0]),flush=True)
  r=admm(*B[:3],iters=int(sys.argv[2]),gpu=len(sys.argv)>3,verbose=int(sys.argv[2])//8//20*20)
  print(sys.argv[1],{k:v for k,v in r.items() if k in('primal','dual','lb','it','t')})
from t1 import *
def tup(k,R): 
  out=[]
  def rec(t,r):
    if len(t)==k: out.append(tuple(t)); return
    for p in ball(r): rec(t+[p],r-n1(p))
  rec([],R); return out
def base(R1=4,R3=3,R2=3): return fam(R1,R3,R2)
def run(name,S,it=1500,**k):
  P=make(S,name,verbose=False); B=assemble(P); r=admm(*B[:3],iters=it,verbose=200,**k); print(name,'max block',max(b[2] for b in B[0]),'moments',len(B[1]),f"primal {r['primal']:.5f} dual {r['dual']:.5f} lb {r['lb']:.5f} it {r['it']} t {r['t']:.0f}",flush=True); return P,B,r
if __name__=='__main__':
  w=sys.argv[1]
  if w=='base': run('b433',base())
  if w=='R2': run('b434',base(4,3,4))
  if w=='R1': run('b633',base(6,3,3))
  if w=='EE':
    for R in (1,2):
      S=base(); S['n0']+=[EE(*t) for t in tup(4,R)]; run(f'EE{R}',S)
  if w=='TE':
    for R in (1,2):
      S=base(); S['n1']+=[TE(*t) for t in tup(4,R)]; run(f'TE{R}',S)
  if w=='ED':
    for R in (1,2):
      S=base(); 
      for a,b,f in(('p0','q0',ED0),('p1','q1',ED1)): x=[f(*t) for t in tup(4,R)]; S[a]+=x; S[b]+=[conj(p) for p in x]
      run(f'ED{R}',S)
  if w=='EEc':
    for R in (1,2):
      S=base(); x=[EEc(*t) for t in tup(5,R)]; S['a1/2']+=x; S['c1/2']+=[conj(p) for p in x]; run(f'EEc{R}',S)
  if w=='ccc':
    x=[ccc(*t) for t in tup(3,3)]; S=base(); S['m3']=x; S['p3']=[conj(p) for p in x]; run('ccc3',S)
from t2 import *
def spread(t): 
  xs=sorted(p[0] for p in t); ys=sorted(p[1] for p in t); m=len(t)//2; return sum(abs(x-xs[m]) for x in xs)+sum(abs(y-ys[m]) for y in ys)
def setS(sel,Rb,R1=6,R2=3,m5=0):
  S=fam(R1,0,R2); B=ball(Rb); d=[Ec(x,y,z) for x in B for y in B for z in B if sel(x,y,z) and (x,y,z)!=((0,0),)*3]
  if m5: d+=[EEc(*t) for t in tup(5,m5)]
  S['a1/2']+=d; S['c1/2']+=[conj(p) for p in d]; print('Ec count',len(d)); return S
if __name__=='__main__':
  w=sys.argv[1]; it=int(sys.argv[2])
  sels={'A':(lambda x,y,z:(lambda s:s<=2 and max(n1(x),n1(y),n1(z))<=[5,4,3][s])(spread((x,y,z))),5),'A3':(lambda x,y,z:(lambda s:s<=3 and max(n1(x),n1(y),n1(z))<=[5,4,3,2][s])(spread((x,y,z))),5),
   'sp1c':(lambda x,y,z:spread((x,y,z))<=1,4),'S4':(lambda x,y,z:n1(x)+n1(y)+n1(z)<=4,4),
   'sp1':(lambda x,y,z:spread((x,y,z))<=1,2),'sp1b':(lambda x,y,z:spread((x,y,z))<=1,3),
   'sp2':(lambda x,y,z:spread((x,y,z))<=2,2),'sp2o':(lambda x,y,z:spread((x,y,z))<=2 and max(n1(x),n1(y),n1(z))<=2 and min(n1(x),n1(y),n1(z))<=1,2),
   'mx4':(lambda x,y,z:max(n1(x),n1(y),n1(z))<=2 and n1(x)+n1(y)+n1(z)<=4,2),'S3':(lambda x,y,z:n1(x)+n1(y)+n1(z)<=3,3),
   'z0':(lambda x,y,z:n1(z)<=1 and n1(x)<=2 and n1(y)<=2 and spread((x,y))<=1,2),
   'S5':(lambda x,y,z:n1(x)+n1(y)+n1(z)<=5,5)}
  s,R=sels[w]; run(w,setS(s,R),it,gpu=len(sys.argv)>3)
/usr/bin/g++
/usr/bin/gcc
~~~~

### 2026-12-23T08:13:59Z tool call: Bash (Write and compile the generator for pair-broken states)

~~~~
cd WORK/h3/sdp; cat > gen2.cpp <<'E'
// Moment matrices on the infinite square lattice for states that may break particle number but keep translations, spin rotations,
// complex conjugation and the d-wave twisted point group: c -> i c together with the exchange of the axes.
// stdin: nblocks; per block: kind(0 moment,1 ground-state condition) ng (g chi)*ng nops; per op: poly O  [kind 1: poly [H,O]]
//        poly = nterms, per term: coef k (type spin x y)*k with creations left of annihilations
// chi is the character for the reference charge of the block (lowest charge in it); an operator of charge q0+2m gets chi(g) B1(g)^m.
// entries i<=j.  kind 0: sum_g chi_j(g) w(O_i^+ g O_j).  kind 1: part 0: w(O_i^+ g O'_j)+w(O'_i^+ g O_j), part 1: w(O_i^+ g O_j)(q_i+q_j), the N part.
// output triplets block+part*100000,i,j,id,coef
#include <cstdio>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <cstdint>
#include <cstring>
#include <map>
using namespace std;
struct Op{int8_t t,s,x,y;}; typedef vector<Op> Mon; struct Term{int c;Mon m;}; typedef vector<Term> Poly;
static inline int key(const Op&o){return (o.t<<20)|((o.x+64)<<12)|((o.y+64)<<4)|o.s;}
static const int G[8][4]={{1,0,0,1},{-1,0,0,1},{1,0,0,-1},{-1,0,0,-1},{0,1,1,0},{0,-1,1,0},{0,1,-1,0},{0,-1,-1,0}};
static inline int B1(int g){return g<4?1:-1;}
static inline Op act(int g,Op o){int x=o.x,y=o.y;o.x=G[g][0]*x+G[g][1]*y;o.y=G[g][2]*x+G[g][3]*y;return o;}
struct K{uint64_t w[7];bool operator==(const K&o)const{return !memcmp(w,o.w,sizeof w);}};
struct HK{size_t operator()(const K&k)const{uint64_t h=1469598103934665603ull;for(int i=0;i<7;i++){h^=k.w[i];h*=1099511628211ull;h^=h>>29;}return h;}};
static K pack(const Op*m,int n){K k;memset(&k,0,sizeof k);uint8_t b[56]={0};b[0]=n;for(int i=0;i<n;i++){b[1+3*i]=(m[i].t<<1|m[i].s)+1;b[2+3*i]=m[i].x+64;b[3+3*i]=m[i].y+64;}memcpy(k.w,b,56);return k;}
static int sortm(Op*m,int n){int s=1;for(int i=1;i<n;i++)for(int j=i;j>0&&key(m[j])<key(m[j-1]);j--){swap(m[j],m[j-1]);s=-s;}
  for(int i=1;i<n;i++)if(key(m[i])==key(m[i-1]))return 0;return s;}
static void shift(Op*m,int n){int a=99,b=99;for(int i=0;i<n;i++){a=min<int>(a,m[i].x);b=min<int>(b,m[i].y);}for(int i=0;i<n;i++){m[i].x-=a;m[i].y-=b;}}
unordered_map<K,pair<int,int>,HK> cache; unordered_map<K,int,HK> ids; vector<Mon> mons;
static pair<int,int> canon(const Op*mm,int n){    // sorted input; (id,sign), sign 0 if the expectation vanishes
  Op m[18];copy(mm,mm+n,m);shift(m,n);K k0=pack(m,n);auto it=cache.find(k0);if(it!=cache.end())return it->second;
  int q=0;for(int i=0;i<n;i++)q+=1-2*m[i].t; int od=(abs(q)/2)&1;
  Op best[18];int bs=0;bool zero=false,have=false;int kb[18],kk[18];
  for(int hc=0;hc<2;hc++)for(int g=0;g<8;g++)for(int f=0;f<2;f++){
    Op r[18];for(int i=0;i<n;i++){r[i]=hc?m[n-1-i]:m[i];if(hc)r[i].t^=1;r[i]=act(g,r[i]);r[i].s^=f;} shift(r,n);int s=sortm(r,n);
    if(od){if(f)s=-s;s*=B1(g);}
    for(int i=0;i<n;i++)kk[i]=key(r[i]);
    if(!have||lexicographical_compare(kk,kk+n,kb,kb+n)){copy(r,r+n,best);copy(kk,kk+n,kb);bs=s;zero=false;have=true;}else if(equal(kk,kk+n,kb)&&s!=bs)zero=true;}
  if(n==0)bs=1;
  pair<int,int> r;if(zero)r={-1,0};else{K kq=pack(best,n);auto f=ids.find(kq);int id;if(f==ids.end()){id=mons.size();ids[kq]=id;mons.push_back(Mon(best,best+n));}else id=f->second;r={id,bs};}
  cache[k0]=r;return r;}
typedef map<int,long> Out;
// product of two normal ordered monomials, Wick contraction of annihilators of a with creators of b
static void mul(const Mon&a,const Mon&b,long c,Out&out){
  int ka=0,kb=0;while(ka<(int)a.size()&&a[ka].t==0)ka++;while(kb<(int)b.size()&&b[kb].t==0)kb++;int la=a.size()-ka,lb=b.size()-kb;
  int pa[8],pb[8],nc=0;for(int i=0;i<la;i++)for(int j=0;j<kb;j++){const Op&x=a[ka+i],&y=b[j];if(x.s==y.s&&x.x==y.x&&x.y==y.y){pa[nc]=i;pb[nc++]=j;}}
  for(int mask=0;mask<1<<nc;mask++){int ca=0,cb=0,sq[16],p=0;for(int k=0;k<nc;k++)if(mask>>k&1){ca|=1<<pa[k];cb|=1<<pb[k];sq[p++]=pa[k];sq[p++]=la+pb[k];}
    Op m[18];int n=0;for(int i=0;i<ka;i++)m[n++]=a[i];for(int j=0;j<kb;j++)if(!(cb>>j&1)){sq[p++]=la+j;m[n++]=b[j];}
    for(int i=0;i<la;i++)if(!(ca>>i&1)){sq[p++]=i;m[n++]=a[ka+i];} for(int j=0;j<lb;j++)m[n++]=b[kb+j];
    int s=1;for(int i=0;i<p;i++)for(int j=0;j<i;j++)if(sq[j]>sq[i])s=-s;
    s*=sortm(m,n);if(!s)continue;auto r=canon(m,n);if(r.second)out[r.first]+=c*s*r.second;}}
static Mon adj(const Mon&m){Mon r(m.rbegin(),m.rend());for(auto&o:r)o.t^=1;return r;}
static Mon rot(int g,const Mon&m){Mon r=m;for(auto&o:r)o=act(g,o);return r;}
static bool readp(Poly&p){int nt;if(scanf("%d",&nt)!=1)return false;p.resize(nt);for(auto&t:p){int k;if(scanf("%d %d",&t.c,&k)!=2)return false;t.m.resize(k);for(auto&o:t.m){int a,s,x,y;if(scanf("%d %d %d %d",&a,&s,&x,&y)!=4)return false;o={(int8_t)a,(int8_t)s,(int8_t)x,(int8_t)y};}}return true;}
int main(int argc,char**argv){int nb;if(scanf("%d",&nb)!=1)return 1;FILE*f=fopen(argv[1],"wb");canon(nullptr,0);
  for(int b=0;b<nb;b++){int kind,ng;if(scanf("%d %d",&kind,&ng)!=2)return 1;vector<pair<int,int>> chi(ng);for(auto&c:chi)if(scanf("%d %d",&c.first,&c.second)!=2)return 1;int n;if(scanf("%d",&n)!=1)return 1;vector<Poly> O(n),P(n);vector<int> q(n);
    for(int i=0;i<n;i++){if(!readp(O[i]))return 1;if(kind&&!readp(P[i]))return 1;q[i]=0;for(auto&o:O[i][0].m)q[i]+=1-2*o.t;}
    int q0=*min_element(q.begin(),q.end());
    auto adjp=[](const Poly&p){Poly r;for(auto&t:p)r.push_back({t.c,adj(t.m)});return r;};
    vector<Poly> Oa(n),Pa(n);vector<vector<Poly>> Og(n),Pg(n);
    for(int i=0;i<n;i++){Oa[i]=adjp(O[i]);if(kind)Pa[i]=adjp(P[i]);for(auto&c:chi){int x=c.second*(((q[i]-q0)/2)&1?B1(c.first):1);Poly r;for(auto&t:O[i])r.push_back({t.c*x,rot(c.first,t.m)});Og[i].push_back(r);if(kind){r.clear();for(auto&t:P[i])r.push_back({t.c*x,rot(c.first,t.m)});Pg[i].push_back(r);}}}
    vector<int> buf;
    auto prod=[&](const Poly&A,const vector<Poly>&B,Out&out){for(auto&Bg:B)for(auto&ta:A)for(auto&tb:Bg)mul(ta.m,tb.m,(long)ta.c*tb.c,out);};
    auto emit=[&](Out&out,int bb,int i,int j,long w){for(auto&e:out)if(e.second*w){int r[5]={bb,i,j,e.first,(int)(e.second*w)};buf.insert(buf.end(),r,r+5);}};
    for(int i=0;i<n;i++)for(int j=i;j<n;j++){Out o0;prod(Oa[i],Og[j],o0);
      if(!kind)emit(o0,b,i,j,1);else{Out o1;prod(Oa[i],Pg[j],o1);prod(Pa[i],Og[j],o1);emit(o1,b,i,j,1);emit(o0,b+100000,i,j,q[i]+q[j]);}}
    fwrite(buf.data(),4,buf.size(),f);fprintf(stderr,"block %d n %d nnz %zu monomials %zu\n",b,n,buf.size()/5,mons.size());}
  fclose(f);
  FILE*r=fopen(argv[2],"w");unordered_map<K,int,HK> seen;
  for(size_t i=0;i<mons.size();i++){Mon m=mons[i];int n=m.size();
    for(int p=0;p<n;p++)if((m[p].t==0&&m[p].s==0)||(m[p].t==1&&m[p].s==1)){Mon As=m;As[p].s^=1;if(!sortm(As.data(),n))continue;shift(As.data(),n);K k=pack(As.data(),n);if(seen.count(k))continue;seen[k]=1;
      map<int,int> rel;for(int q=0;q<n;q++){int sg=0;if(As[q].t==0&&As[q].s==1)sg=1;if(As[q].t==1&&As[q].s==0)sg=-1;if(!sg)continue;Mon B=As;B[q].s^=1;int s=sortm(B.data(),n);if(!s)continue;auto c=canon(B.data(),n);if(c.second)rel[c.first]+=sg*s*c.second;}
      for(auto it=rel.begin();it!=rel.end();)if(!it->second)it=rel.erase(it);else ++it;
      if(rel.size()){fprintf(r,"%zu",rel.size());for(auto&e:rel)fprintf(r," %d %d",e.first,e.second);fprintf(r,"\n");}}}
  fclose(r);
  FILE*h=fopen(argv[3],"w");for(auto&m:mons){fprintf(h,"%zu",m.size());for(auto&o:m)fprintf(h," %d %d %d %d",o.t,o.s,o.x,o.y);fprintf(h,"\n");}fclose(h);
  fprintf(stderr,"monomials after SU(2) closure %zu\n",mons.size());}
E
g++ -O2 -o gen2 gen2.cpp && echo ok; cat SCRATCH
~~~~

### 2026-12-23T08:14:01Z output

~~~~
ok
[line removed: private text]
dim 12870 1.1157922744750977
~~~~

### 2026-12-23T08:15:10Z tool call: Bash (Write the search module for number-broken states and a first test)

~~~~
cd WORK/h3/sdp; cat > sos.py <<'E'
# search code: moment problem on the infinite lattice for states without particle-number symmetry (d-wave twisted D4, spin rotations,
# translations, complex conjugation).  Floating point; the exact check is done elsewhere.
import subprocess,itertools,numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,time,sys,os
D=os.environ.get('SOSDIR',os.path.dirname(os.path.abspath(__file__))); BIN=os.path.dirname(os.path.abspath(__file__))+'/gen2'
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
B1=[1,1,1,1,-1,-1,-1,-1]
g_=lambda g,p:(G[g][0]*p[0]+G[g][1]*p[1],G[g][2]*p[0]+G[g][3]*p[1])
IR={'A1':[(g,1) for g in range(8)],'A2':[(g,1 if g in(0,3,5,6) else -1) for g in range(8)],'B1':[(g,1 if g<4 else -1) for g in range(8)],
    'B2':[(g,1 if g in(0,3,4,7) else -1) for g in range(8)],'E':[(0,1),(1,-1),(2,1),(3,-1)]}
key=lambda o:(o[0],o[2],o[3],o[1])
def sortl(m):
  m=list(m); s=1
  for i in range(1,len(m)):
    j=i
    while j>0 and key(m[j])<key(m[j-1]): m[j],m[j-1]=m[j-1],m[j]; s=-s; j-=1
  return tuple(m),(0 if any(m[i]==m[i-1] for i in range(1,len(m))) else s)
def canonp(p):
  d={}
  for c,m in p:
    m,s=sortl(m)
    if s: d[m]=d.get(m,0)+c*s
  return {k:v for k,v in d.items() if v}
poly=lambda d:[(c,list(m)) for m,c in d.items()]
charge=lambda m:sum(1-2*o[0] for o in m)
def actp(g,p): return [(c,[(o[0],o[1],*g_(g,o[2:])) for o in m]) for c,m in p]
conj=lambda p:[(c,[(1-o[0],o[1],o[2],o[3]) for o in m[::-1]]) for c,m in p]
flip=lambda p:[(c,[(o[0],1-o[1],o[2],o[3]) for o in m]) for c,m in p]
fc=lambda p:flip(conj(p))
C=lambda s,x:(0,s,*x)
A=lambda s,x:(1,s,*x)
# operators annihilating one electron net, S_z change -1/2 (lowest weight)
def c1(z): return [(1,[A(0,z)])]
def Ec(x,y,z): return [(1,[C(s,x),A(s,y),A(0,z)]) for s in(0,1)]
def quart(x,y,z): return [(1,[C(1,x),A(0,y),A(0,z)])]
def one(): return [(1,[])]
def E1(x,y): return [(1,[C(s,x),A(s,y)]) for s in(0,1)]
def EE(x,y,z,w): return [(1,[C(s,x),C(r,z),A(r,w),A(s,y)]) for s in(0,1) for r in(0,1)]
def T1(x,y): return [(1,[C(0,x),A(1,y)])]                       # S_z +1
def TE(x,y,z,w): return [(1,[C(0,x),C(r,z),A(r,w),A(1,y)]) for r in(0,1)]
def D0(x,y): return [(1,[A(0,x),A(1,y)]),(1,[A(0,y),A(1,x)])]
def D1(x,y): return [(1,[A(1,x),A(1,y)])]                       # c_d c_d : S_z +1
def ED0(z,w,x,y): return [(c,[C(r,z),A(r,w)]+m) for r in(0,1) for c,m in D0(x,y)]
def ED1(z,w,x,y): return [(c,[C(r,z),A(r,w)]+m) for r in(0,1) for c,m in D1(x,y)]
def EEc(a,b,x,y,z): return [(1,[C(r,a),C(s,x),A(s,y),A(r,b),A(0,z)]) for s in(0,1) for r in(0,1)]
def ccc(x,y,z): return [(1,[A(0,x),A(1,y),A(0,z)]),(-1,[A(1,x),A(0,y),A(0,z)])]
n1=lambda p:abs(p[0])+abs(p[1])
ball=lambda r:[(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if abs(x)+abs(y)<=r]
def spread(t):
  xs=sorted(p[0] for p in t); ys=sorted(p[1] for p in t); m=len(t)//2; return sum(abs(x-xs[m]) for x in xs)+sum(abs(y-ys[m]) for y in ys)
def shifted(k,s,ro):
  B=ball(s) if k>1 else [(0,0)]; S=set()
  for t in itertools.product(B,repeat=k):
    if spread(t)<=s: a=min(p[0] for p in t);b=min(p[1] for p in t); S.add(tuple((p[0]-a,p[1]-b) for p in t))
  T=set()
  for t in S:
    for w in ball(ro+2*s):
      u=tuple((p[0]+w[0],p[1]+w[1]) for p in t)
      if max(n1(p) for p in u)<=ro: T.add(u)
  return sorted(T)
def tset(k,l): return sorted(set().union(*[set(shifted(k,s,ro)) for s,ro in l])) if l else []
def family(R1=5,Ecs=((0,3),(1,2)),R2=2,quarts=(),EEs=(),TEs=(),ED0s=(),ED1s=(),EEcs=(),cccs=()):
  """sectors with S_z fixed: h (S=1/2), t (S=3/2), s (S=0), v (S=1); every list contains charges of both signs"""
  a=[c1(z) for z in ball(R1)]+[Ec(*t) for t in tset(3,Ecs)]+[EEc(*t) for t in tset(5,EEcs)]
  S={'h':a+[fc(p) for p in a]+[x for t in tset(3,cccs) for x in (ccc(*t),fc(ccc(*t)))]}
  q=[quart(*t) for t in tset(3,quarts)]
  if q: S['t']=q+[fc(p) for p in q]
  pr=[(x,y) for x in ball(R2) for y in ball(R2) if n1(x)+n1(y)<=R2]
  d=[D0(x,y) for x,y in pr if x<=y]+[ED0(*t) for t in tset(4,ED0s)]; S['s']=[one()]+[E1(x,y) for x,y in pr]+[EE(*t) for t in tset(4,EEs)]+d+[conj(p) for p in d]
  d=[D1(x,y) for x,y in pr if x<y]+[ED1(*t) for t in tset(4,ED1s)]; S['v']=[T1(x,y) for x,y in pr]+[TE(*t) for t in tset(4,TEs)]+d+[fc(p) for p in d]
  return S
def indep(ps):
  out=[];piv={}
  for p in ps:
    r={k:float(v) for k,v in canonp(p).items()}
    while r:
      k=min(r)
      if k not in piv: break
      f=r[k]
      for a,b in piv[k].items():
        t=r.get(a,0.)-f*b
        if abs(t)>1e-9: r[a]=t
        else: r.pop(a,None)
    if r: k=min(r); f=r[k]; piv[k]={a:b/f for a,b in r.items()}; out.append(p)
  return out
def opch(ps):  # charge of a polynomial
  return charge(next(iter(canonp(ps)))) 
def orbits(ps,ir,q0):
  H=IR[ir]; seen=set(); reps=[]; rows=[]
  for p in ps:
    d=canonp(p); k=frozenset(d.items())
    if k in seen: continue
    m=((opch(p)-q0)//2)&1; s=[]
    for g,ch in H:
      ch=ch*(B1[g] if m else 1); d=canonp(actp(g,p)); seen.add(frozenset(d.items())); seen.add(frozenset((a,-b) for a,b in d.items())); s+=[(ch*c,list(mm)) for mm,c in d.items()]
    if canonp(s): reps.append(poly(canonp(p))); rows.append(s)
  keep={id(r) for r in indep(rows)}; return [p for p,r in zip(reps,rows) if id(r) in keep]
NB=[(1,0),(-1,0),(0,1),(0,-1)]
def norder(m,c,out):
  for i in range(len(m)-1):
    if m[i][0]==1 and m[i+1][0]==0:
      if m[i][1:]==m[i+1][1:]: norder(m[:i]+m[i+2:],c,out)
      norder(m[:i]+(m[i+1],m[i])+m[i+2:],-c,out); return
  m,s=sortl(m)
  if s: out[m]=out.get(m,0)+c*s
def commH(m,U=8,out=None,w=1):
  """[H,m], H = -sum hop + U sum n_u n_d ; m normal ordered tuple"""
  out={} if out is None else out; S={o[2:] for o in m}
  for s in(0,1):
    for x in S:
      for d in NB:
        y=(x[0]+d[0],x[1]+d[1])
        for a,b in((x,y),(y,x)) if y not in S else ((x,y),):
          h=((0,s,*a),(1,s,*b)); norder(h+m,-w,out); norder(m+h,w,out)
  for x in S:
    h=((0,0,*x),(0,1,*x),(1,1,*x),(1,0,*x)); norder(h+m,U*w,out); norder(m+h,-U*w,out)
  return {k:v for k,v in out.items() if v}
def commP(p,U=8):
  out={}
  for m,c in canonp(p).items():
    for k,v in commH(m,U).items(): out[k]=out.get(k,0)+c*v
  return {k:v for k,v in out.items() if v}
def make(sectors,tag,Ksec={},U=8,verbose=True):
  """sectors {name:[poly]} moment blocks; Ksec the operators X of the ground-state conditions w(X^+[H-mu N,X])>=0"""
  t0=time.time(); bl=[]
  for kind,secs in((0,sectors),(1,Ksec)):
    for nm,ps in secs.items():
      q0=min(opch(p) for p in ps)
      for ir in IR:
        r=orbits(ps,ir,q0)
        if kind: r=[p for p in r if commP(p,U)]
        if r: bl.append((nm,ir,r,kind,q0))
  txt=[str(len(bl))]; w=lambda p:f'{len(p)} '+' '.join(f'{c} {len(m)} '+' '.join('%d %d %d %d'%tuple(o) for o in m) for c,m in p)
  for nm,ir,r,kind,q0 in bl:
    txt.append(f'{kind} {len(IR[ir])} '+' '.join(f'{g} {c}' for g,c in IR[ir])+f' {len(r)}')
    for p in r:
      txt.append(w(p))
      if kind: txt.append(w(poly(commP(p,U))))
  f=f'{D}/{tag}'; r=subprocess.run([BIN,f+'.bin',f+'.rel',f+'.mon'],input='\n'.join(txt)+'\n',capture_output=True,text=True)
  if r.returncode: raise SystemExit(r.stderr)
  mons=[]
  for l in open(f+'.mon'): v=list(map(int,l.split())); mons.append(tuple(tuple(v[1+4*i:5+4*i]) for i in range(v[0])))
  t1=time.time(); piv={}
  def reduce(r):
    r=dict(r); out={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0.)+f*b
          if abs(t)>1e-10: r[a]=t
          else: r.pop(a,None)
      elif abs(f)>1e-10: out[k]=f
    return out
  for l in open(f+'.rel'):
    v=list(map(int,l.split())); r=reduce({v[1+2*i]:float(v[2+2*i]) for i in range(v[0])})
    if r: k=max(r); f1=r.pop(k); piv[k]={a:-b/f1 for a,b in r.items()}
  full=[reduce({k:1.}) for k in range(len(mons))]; free=[k for k in range(len(mons)) if k not in piv]
  os.remove(f+'.rel'); os.remove(f+'.mon')
  if verbose: print('monomials',len(mons),'independent',len(free),'blocks',[(a,b,len(c),k) for a,b,c,k,q in bl],f'gen {t1-t0:.0f}s total {time.time()-t0:.0f}s',flush=True)
  P=dict(blocks=bl,mons=mons,full=full,free=free,tag=tag,U=U,idx={k:i for i,k in enumerate(mons)},cache={}); return P
def mid(P,m):
  """(id,sign) of a normal ordered monomial, None if it is not in the moment set; sign 0 if it vanishes by symmetry"""
  m=tuple(m)
  if m in P['cache']: return P['cache'][m]
  od=(abs(charge(m))//2)&1; best=None; zero=False
  for hc in(0,1):
    for g in range(8):
      for f in(0,1):
        q=[(o[0]^hc,o[1]^f,*g_(g,o[2:])) for o in (m[::-1] if hc else m)]
        if q: a=min(o[2] for o in q); b=min(o[3] for o in q); q=[(o[0],o[1],o[2]-a,o[3]-b) for o in q]
        q,s=sortl(q)
        if od: s*=(-1 if f else 1)*B1[g]
        k=[key(o) for o in q]
        if best is None or k<best[0]: best=(k,q,s); zero=False
        elif k==best[0] and s!=best[2]: zero=True
  r=(-1,0) if zero else ((P['idx'][best[1]],best[2]) if best[1] in P['idx'] else None); P['cache'][m]=r; return r
def expand(P,Ex,const,p):
  """moment polynomial {monomial:coef} -> row vector on z and constant"""
  c=np.zeros(Ex.shape[1]); c0=0.
  for m,w in p.items():
    k,s=mid(P,m)
    if s: r=Ex[k]; c[r.indices]+=w*s*r.data; c0+=w*s*const[k]
  return c,c0
def assemble(P,n=7/8,mu=None):
  """n fixed, or n=None: density is a variable.  mu=(mu_a,mu_b): range used in the ground-state conditions"""
  i1=mid(P,())[0]; ro=mid(P,((0,0,0,0),(1,0,0,0)))[0]; fixed={i1:1.}
  if n is not None: fixed[ro]=n/2
  var={k:i for i,k in enumerate([k for k in P['free'] if k not in fixed])}; nm=len(P['mons']); R=[];Cc=[];V=[];const=np.zeros(nm)
  for k,e in enumerate(P['full']):
    for a,b in e.items():
      if a in fixed: const[k]+=b*fixed[a]
      else: R.append(k);Cc.append(var[a]);V.append(b)
  Ex=sp.csr_matrix((V,(R,Cc)),shape=(nm,len(var))); f=f"{D}/{P['tag']}.bin"
  tr=np.fromfile(f,dtype=np.int32).reshape(-1,5); part=tr[:,0]//100000; bid=tr[:,0]%100000; blocks=[]
  for b,(nm_,ir,r,kind,q0) in enumerate(P['blocks']):
    s=bid==b; t=tr[s]; pt=part[s]; m=len(r); idx=t[:,1].astype(np.int64)*m+t[:,2]; co=t[:,4].astype(float)
    if kind:   # part 1 carries (q_i+q_j): -mu (q_i+q_j)/... ; charge +: mu_a, charge - : mu_b (weaker, true for every mu in the range)
      q=np.array([opch(p) for p in r]); s1=pt==1; qq=q[t[s1,1]]+q[t[s1,2]]; co[s1]*=-np.where(qq>0,mu[0],mu[1])
    Mm=sp.csr_matrix((co,(idx,t[:,3])),shape=(m*m,nm)); Fz=(Mm@Ex).tocsr(); F0=Mm@const
    dg=np.array(abs(Mm[np.arange(m)*(m+1)]).sum(1)).ravel(); s=1/np.sqrt(np.maximum(dg,1e-9)); sc=np.outer(s,s).ravel(); blocks.append([nm_,ir,m,sp.diags(sc)@Fz,F0*sc,s])
  wt=np.ones(len(var)); 
  for k,i in var.items(): wt[i]=(n/2 if n is not None else 1.) if charge(P['mons'][k])==0 else 1.
  return dict(blocks=blocks,var=var,Ex=Ex,const=const,wt=wt)
HOP=((0,0,0,0),(1,0,1,0)); DOCC=((0,0,0,0),(0,1,0,0),(1,1,0,0),(1,0,0,0)); DENS=((0,0,0,0),(1,0,0,0)); FP=((1,0,0,0),(1,1,1,0))   # F = <c_0u c_xd>
def energy(U=8,mu=0.,lam=0.): return {HOP:-8.,DOCC:float(U),DENS:-2.*mu,FP:-float(lam)}
def relations(P,B,maxlen=4,q0only=True,mu=None):
  """stationarity w([H-mu N,A])=0 as rows on z.  Neutral A always; charged A only when mu is given"""
  rows=[];rhs=[];mo=[];sk=0; Ex,const=B['Ex'],B['const']
  for k,m in enumerate(P['mons']):
    if len(m)>maxlen or len(m)<2: continue
    q=charge(m)
    if q and mu is None: continue
    h=commH(m,P['U'])
    if q: h[m]=h.get(m,0)-mu*q
    r={}
    for x,v in h.items():
      i=mid(P,x)
      if i is None: r=None; break
      if i[1]: r[i[0]]=r.get(i[0],0)+v*i[1]
    if r is None: sk+=1; continue
    c={};c0=0.
    for i,v in r.items():
      c0+=v*const[i]; a=Ex[i]
      for j,w in zip(a.indices,a.data): c[j]=c.get(j,0.)+v*w
    c={a:b for a,b in c.items() if abs(b)>1e-10}
    if c: rows.append(c); rhs.append(-c0); mo.append(m)
    elif abs(c0)>1e-9: print('inconsistent stationarity',m,c0)
  M=sp.csr_matrix(([v for r in rows for v in r.values()],([i for i,r in enumerate(rows) for _ in r],[a for r in rows for a in r])),shape=(len(rows),Ex.shape[1]))
  print('stationarity relations',len(rows),'skipped',sk,flush=True); return M,np.array(rhs),mo
class Solver:
  def __init__(s,B,Bm=None,Bb=None,gpu=False,big=200):
    s.W=[];Fl=[];F0=[]
    for nm,ir,m,Fz,f0,sc in B['blocks']:
      ii,jj=np.triu_indices(m); q=ii*m+jj; w=np.where(ii==jj,1.,np.sqrt(2.)); Fl.append(sp.diags(w)@Fz[q]); F0.append(f0[q]*w); s.W.append((m,ii,jj,w,q,q//m+(q%m)*m))
    s.A=sp.vstack(Fl).tocsr(); s.b0=np.concatenate(F0); s.At=s.A.T.tocsr(); s.off=np.cumsum([0]+[len(f) for f in F0]); s.wt=B['wt']; N=(s.At@s.A).tocsc(); s.nz=s.A.shape[1]
    s.lu=sl.splu(N+1e-12*sp.identity(s.nz,format='csc'),permc_spec='MMD_AT_PLUS_A',options=dict(SymmetricMode=True),diag_pivot_thresh=0.); s.gpu=gpu; s.big=big
    s.B=Bm if Bm is not None and Bm.shape[0] else None; s.Bb=Bb
    if s.B is not None: s.BBt=(s.B@s.B.T).toarray(); s.NB=s.lu.solve(s.B.T.toarray()); s.K=np.linalg.pinv(s.B@s.NB,rcond=1e-10,hermitian=True)
    if gpu:
      import cupy as cp,cupyx.scipy.sparse as xs; s.cp=cp; Ag=xs.csr_matrix(s.A);Atg=xs.csr_matrix(s.At); s.mA=lambda v:(Ag@cp.asarray(v)).get(); s.mAt=lambda v:(Atg@cp.asarray(v)).get()
    else: s.mA=lambda v:s.A@v; s.mAt=lambda v:s.At@v
    s.st=None
  def split(s,V):
    P_=np.empty_like(V)
    for a,(m,ii,jj,w,q,qt) in enumerate(s.W):
      v=V[s.off[a]:s.off[a+1]]/w; M=np.empty(m*m); M[q]=v; M[qt]=v; M=M.reshape(m,m); g=s.gpu and m>=s.big; xp=s.cp if g else np
      if g: M=xp.asarray(M)
      e,Q=xp.linalg.eigh(M); k=int((e>0).sum()); R=(Q[:,m-k:]*e[m-k:])@Q[:,m-k:].T if 2*k<m else M-(Q[:,:m-k]*e[:m-k])@Q[:,:m-k].T
      if g: R=R.get()
      P_[s.off[a]:s.off[a+1]]=R.ravel()[q]*w
    return P_
  def run(s,c,c0,iters=1000,sig=1.,relax=1.8,adapt=60,verbose=200,tmax=1e9,polish=((3.,100),(3.,100),(3.,200)),warm=True):
    t0=time.time(); A,At,b0=s.mA,s.mAt,s.b0; nb0=np.linalg.norm(b0); nc=np.linalg.norm(c)
    if s.st is None or not warm: X=np.zeros(len(b0));S=np.zeros(len(b0));z=np.zeros(s.nz)
    else: X,z,sig=s.st; S=b0+A(z)
    sched=[(1.,iters,adapt)]+[(q,i,10**9) for q,i in polish]; tot=0
    for q,its,ad in sched:
      sig/=q
      for it in range(1,its+1):
        tot+=1; y=s.lu.solve(At(S-b0+X/sig)-c/sig); z=y if s.B is None else y-s.NB@(s.K@(s.B@y-s.Bb)); Y=b0+A(z); Yr=relax*Y+(1-relax)*S
        V=Yr-X/sig; S=s.split(V); X=sig*(S-V)
        if it%20==0 or it==its:
          pr=np.linalg.norm(Y-S)/(1+nb0); r=c-At(X); lam=None if s.B is None else np.linalg.lstsq(s.BBt,s.B@r,rcond=1e-12)[0]; r=r if s.B is None else r-s.B.T@lam; dr=np.linalg.norm(r)/(1+nc)
          po=c@z+c0; du=c0-X@b0+(0 if s.B is None else lam@s.Bb); lb=du-np.abs(r)@s.wt
          if verbose and (tot%verbose==0): print(f'  it {tot} primal {po:.6f} dual {du:.6f} bound {lb:.5f} pr {pr:.1e} dr {dr:.1e} sig {sig:.2g} t {time.time()-t0:.0f}',flush=True)
          if it%ad==0: sig*=1.5 if pr>4*dr else 1/1.5 if dr>4*pr else 1.
        if time.time()-t0>tmax: break
      if q==1. : s.st=(X.copy(),z.copy(),sig)
    s.st=s.st if s.st is not None else (X,z,sig)
    return dict(primal=po,dual=du,lb=lb,X=X,z=z,sig=sig,lam=lam,pr=pr,dr=dr,t=time.time()-t0)
E
cat > test0.py <<'E'
from sos import *
P=make(family(R1=4,Ecs=((0,3),(1,2)),R2=2),'q0'); B=assemble(P); Bm,Bb,mo=relations(P,B)
S=Solver(B,Bm,Bb); 
for lam in (0.,.2,.5,1.,2.,4.):
  c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5/1.)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5})
  r=S.run(c/1.,c0,iters=600,verbose=0); print(f"lam {lam} primal {r['primal']:.5f} lb {r['lb']:.5f} A {f@r['z']:.4f} pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
E
cat SCRATCH
~~~~

### 2026-12-23T08:15:10Z output

~~~~
[line removed: private text]
dim 12870 1.1157922744750977
lam 0.01 mu 1.502 n 1.000,1.000 A 7.8187 e -0.58246 e-lam*A -0.66064 D 0.0280 t 3
lam 0.25 mu 0.869 n 0.875,0.876 A 0.1936 e -0.58024 e-lam*A -0.62863 D 0.0277 t 3
lam 0.50 mu 0.854 n 0.875,0.875 A 0.2057 e -0.57574 e-lam*A -0.67857 D 0.0288 t 4
lam 1.00 mu 0.783 n 0.875,0.875 A 0.2256 e -0.56100 e-lam*A -0.78658 D 0.0316 t 4
lam 1.50 mu 0.670 n 0.498,0.498 A 0.2503 e -0.65563 e-lam*A -1.03103 D 0.0205 t 4
lam 2.00 mu 2.002 n 0.941,0.941 A 0.2699 e -0.53961 e-lam*A -1.07941 D 0.0358 t 5
lam 3.00 mu 0.029 n 0.447,0.447 A 0.4111 e -0.54804 e-lam*A -1.78125 D 0.0385 t 6
~~~~

### 2026-12-23T08:15:17Z tool call: Bash (Check ED results for larger clusters)

~~~~
sleep 100; cat SCRATCH | tail -16
~~~~

### 2026-12-23T08:16:57Z output

~~~~
[line removed: private text]
dim 12870 1.1157922744750977
lam 0.01 mu 1.502 n 1.000,1.000 A 7.8187 e -0.58246 e-lam*A -0.66064 D 0.0280 t 3
lam 0.25 mu 0.869 n 0.875,0.876 A 0.1936 e -0.58024 e-lam*A -0.62863 D 0.0277 t 3
lam 0.50 mu 0.854 n 0.875,0.875 A 0.2057 e -0.57574 e-lam*A -0.67857 D 0.0288 t 4
lam 1.00 mu 0.783 n 0.875,0.875 A 0.2256 e -0.56100 e-lam*A -0.78658 D 0.0316 t 4
lam 1.50 mu 0.670 n 0.498,0.498 A 0.2503 e -0.65563 e-lam*A -1.03103 D 0.0205 t 4
lam 2.00 mu 2.002 n 0.941,0.941 A 0.2699 e -0.53961 e-lam*A -1.07941 D 0.0358 t 5
lam 3.00 mu 0.029 n 0.447,0.447 A 0.4111 e -0.54804 e-lam*A -1.78125 D 0.0385 t 6
[line removed: private text]
dim 184756 0.21721577644348145
lam 0.01 mu 1.502 n 0.859,0.875 A 0.1020 e -0.69871 e-lam*A -0.69973 D 0.0354 t 73
~~~~

### 2026-12-23T08:17:04Z tool call: Bash (Run first moment-problem test with pair field)

~~~~
cd PRIVATE_REPO cat > WORK/h3/r.sh <<'E'
#!/bin/bash
# r.sh <GiB> <cmd...> : one ledger core, memory cap
M=$1; shift
cd PRIVATE_REPO
[line removed: private text]
E
chmod +x WORK/h3/r.sh; cd WORK/h3; timeout 170 ./r.sh 2 sdp/test0.py
~~~~

### 2026-12-23T08:17:05Z tool call: Bash (Check ED progress)

~~~~
cat SCRATCH | tail -7
~~~~

### 2026-12-23T08:19:41Z output

~~~~
[line removed: private text]
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v', 'B2', 3, 0), ('v', 'E', 20, 0)] gen 0s total 0s
stationarity relations 21 skipped 245
lam 0.0 primal -0.93262 lb -0.92853 A 0.0000 pr 2.5e-04 t 3
lam 0.2 primal -0.93563 lb -0.93346 A 0.0634 pr 1.2e-04 t 3
lam 0.5 primal -0.96535 lb -0.96456 A 0.1422 pr 6.7e-05 t 3
lam 1.0 primal -1.05986 lb -1.05950 A 0.2315 pr 4.3e-05 t 7
lam 2.0 primal -1.34989 lb -1.34991 A 0.3395 pr 4.8e-05 t 7
lam 4.0 primal -2.15333 lb -2.15319 A 0.4494 pr 7.4e-05 t 2
~~~~

### 2026-12-23T08:19:41Z output

~~~~
lam 0.01 mu 1.502 n 0.859,0.875 A 0.1020 e -0.69871 e-lam*A -0.69973 D 0.0354 t 73
lam 0.25 mu 1.471 n 0.875,0.875 A 0.1637 e -0.69077 e-lam*A -0.73170 D 0.0379 t 112
lam 0.50 mu 1.518 n 0.875,0.875 A 0.2179 e -0.67076 e-lam*A -0.77970 D 0.0406 t 144
lam 1.00 mu 1.760 n 0.875,0.875 A 0.2947 e -0.61429 e-lam*A -0.90903 D 0.0463 t 172
lam 1.50 mu 2.045 n 0.875,0.875 A 0.3556 e -0.53852 e-lam*A -1.07195 D 0.0543 t 192
lam 2.00 mu 2.279 n 0.875,0.875 A 0.4096 e -0.44440 e-lam*A -1.26355 D 0.0650 t 219
lam 3.00 mu 2.521 n 0.875,0.875 A 0.4899 e -0.24706 e-lam*A -1.71662 D 0.0877 t 241
~~~~

### 2026-12-23T08:19:55Z tool call: Bash (Test ground-state conditions with charged operators)

~~~~
cd WORK/h3; cat > sdp/test1.py <<'E'
from sos import *
# effect of ground-state conditions with a known chemical potential range
base=dict(R1=4,Ecs=((0,3),(1,2)),R2=2)
def go(tag,Kh,mus,fam=base,lams=(0.,.5,1.,2.),stat=False):
  a=Kh; K={'h':a+[fc(p) for p in a]} if a else {}
  P=make(family(**fam),tag,K); 
  for mu in mus:
    B=assemble(P,mu=mu); Bm,Bb,mo=relations(P,B,mu=mu[0] if stat else None)
    S=Solver(B,Bm,Bb)
    for lam in lams:
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5})
      r=S.run(c,c0,iters=800,verbose=0); print(f"{tag} mu {mu} lam {lam} primal {r['primal']:.5f} lb {r['lb']:.5f} A {f@r['z']:.4f} A<= {(-.683-r['lb'])/lam if lam else 9:.4f} pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
c=[c1(z) for z in ball(1)]; on=[Ec(z,z,z) for z in ball(1)]
if __name__=='__main__':
  w=sys.argv[1]
  if w=='a': go('q1',c,[(1.7,1.7),(1.,2.5)])
  if w=='b': go('q2',c+on,[(1.7,1.7),(1.,2.5)])
  if w=='c': go('q2',c+on,[(1.7,1.7)],stat=True)
E
for w in a b c; do ./r.sh 2 sdp/test1.py $w; done
~~~~

### 2026-12-23T08:22:56Z output

~~~~
Command was moved to the background (ID: bwnkeyxyp) after running for 180s. Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T08:22:58Z tool call: Bash (Read results of ground-state condition test)

~~~~
sleep 60; cat SCRATCH
~~~~

### 2026-12-23T08:23:58Z output

~~~~
(Bash completed with no output)
~~~~

### 2026-12-23T08:24:05Z tool call: Bash (Read results and core status)

~~~~
sleep 120; cat SCRATCH cd PRIVATE_REPO  python3 compute/cores.py status | awk '{print $1,$2,$3,$5,$6}' | tail -8
~~~~

### 2026-12-23T08:26:06Z output

~~~~
[… earlier output omitted; full output: SCRATCH
q1 mu (1.0, 2.5) lam 2.0 primal -1.34986 lb -1.34988 A 0.3394 A<= 0.3334 pr 3.4e-05 t 5
[line removed: private text]
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v', 'B2', 3, 0), ('v', 'E', 20, 0), ('h', 'A1', 6, 1), ('h', 'B1', 6, 1), ('h', 'E', 4, 1)] gen 0s total 0s
stationarity relations 21 skipped 245
q2 mu (1.7, 1.7) lam 0.0 primal -0.93075 lb -0.92763 A 0.0000 A<= 9.0000 pr 1.8e-04 t 6
q2 mu (1.7, 1.7) lam 0.5 primal -0.96522 lb -0.96467 A 0.1421 A<= 0.5633 pr 6.2e-05 t 6
q2 mu (1.7, 1.7) lam 1.0 primal -1.05971 lb -1.05949 A 0.2314 A<= 0.3765 pr 2.9e-05 t 7
q2 mu (1.7, 1.7) lam 2.0 primal -1.33802 lb -1.33637 A 0.3072 A<= 0.3267 pr 7.8e-05 t 6
stationarity relations 21 skipped 245
q2 mu (1.0, 2.5) lam 0.0 primal -0.93075 lb -0.92763 A 0.0000 A<= 9.0000 pr 1.8e-04 t 5
q2 mu (1.0, 2.5) lam 0.5 primal -0.96522 lb -0.96467 A 0.1421 A<= 0.5633 pr 6.2e-05 t 5
q2 mu (1.0, 2.5) lam 1.0 primal -1.05971 lb -1.05949 A 0.2314 A<= 0.3765 pr 2.9e-05 t 6
q2 mu (1.0, 2.5) lam 2.0 primal -1.34659 lb -1.34646 A 0.3244 A<= 0.3317 pr 4.2e-05 t 6
[line removed: private text]
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v', 'B2', 3, 0), ('v', 'E', 20, 0), ('h', 'A1', 6, 1), ('h', 'B1', 6, 1), ('h', 'E', 4, 1)] gen 0s total 0s
stationarity relations 59 skipped 519
q2 mu (1.7, 1.7) lam 0.0 primal -0.93075 lb -0.92763 A 0.0000 A<= 9.0000 pr 1.8e-04 t 6
q2 mu (1.7, 1.7) lam 0.5 primal -0.95717 lb -0.95669 A 0.1139 A<= 0.5474 pr 6.2e-05 t 5
Command did not complete within its 120s timeout and was moved to the background (ID: bvoso70bo). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T08:26:58Z tool call: Bash (Run larger operator set for the ceiling)

~~~~
cd WORK/h3; cat SCRATCH | tail -4; cat > sdp/test2.py <<'E'
from sos import *
# larger operator sets: ceiling from energy only, density 7/8
F=dict(m=dict(R1=5,Ecs=((0,4),(1,3)),R2=2), l=dict(R1=5,Ecs=((0,5),(1,3),(2,2)),R2=3), s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2),
  sD=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),)), sE=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,1),)), sT=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),),ED1s=((1,1),),EEs=((1,1),),TEs=((1,1),)),
  sq=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,quarts=((1,2),)), sc=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((1,2),)), s5=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEcs=((1,1),)))
def ceil(r,lam,eu): return (eu-r['lb'])/lam
if __name__=='__main__':
  for w in sys.argv[1].split(','):
    P=make(family(**F[w]),'t_'+w); B=assemble(P); Bm,Bb,mo=relations(P,B); S=Solver(B,Bm,Bb,gpu=len(sys.argv)>3,big=250); print('setup',S.A.shape,S.A.nnz,flush=True)
    for lam in eval(sys.argv[2]):
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5})
      r=S.run(c,c0,iters=800,verbose=0); print(f"{w} lam {lam} primal {r['primal']:.5f} dual {r['dual']:.5f} lb {r['lb']:.5f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{ceil(r,lam,eu):.4f}' for eu in(-.683,-.70,-.72,-.74))+f" pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
E
./r.sh 3 sdp/test2.py m "(0.,1.5,2.5)" > run_m.log 2>&1; cat run_m.log
~~~~

### 2026-12-23T08:29:58Z output

~~~~
q2 mu (1.7, 1.7) lam 1.0 primal -1.03336 lb -1.03322 A 0.1859 A<= 0.3502 pr 5.6e-05 t 6
q2 mu (1.7, 1.7) lam 2.0 primal -1.26199 lb -1.26162 A 0.2622 A<= 0.2893 pr 6.0e-05 t 6

[exited with code 0]
Command was moved to the background (ID: bm29n50sd) after running for 180s. Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T08:30:28Z tool call: Bash (Read medium set results)

~~~~
sleep 20; cat WORK/h3/run_m.log
~~~~

### 2026-12-23T08:30:48Z output

~~~~
(Bash completed with no output)
~~~~

### 2026-12-23T08:30:56Z tool call: Bash (Start a persistent one-core job runner)

~~~~
cd WORK/h3; mkdir -p jobs done logs; cat > runner.sh <<'E'
#!/bin/bash
# takes jobs/NAME.sh in name order, one at a time, on the claimed core; exits after 15 idle minutes
cd WORK/h3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD/sdp PY=python
idle=0
while [ $idle -lt 900 ]; do
  j=$(ls jobs/*.sh 2>/dev/null | head -1)
  if [ -z "$j" ]; then sleep 1; idle=$((idle+1)); continue; fi
  idle=0; b=$(basename $j .sh); mv $j done/$b.sh; ( . done/$b.sh ) > logs/$b.log 2>&1; echo "exit $?" >> logs/$b.log
done
E
[line removed: private text]
~~~~

### 2026-12-23T08:31:01Z output

~~~~
[line removed: private text]
core cpus use%   
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 CPUs none) 
q2 mu (1.7, 1.7) lam 1.0 primal -1.03336 lb -1.03322 A 0.1859 A<= 0.3502 pr 5.6e-05 t 6
q2 mu (1.7, 1.7) lam 2.0 primal -1.26199 lb -1.26162 A 0.2622 A<= 0.2893 pr 6.0e-05 t 6

[exited with code 0]
~~~~

### 2026-12-23T08:31:18Z tool call: Bash (Queue tests of operator families at fixed chemical potential)

~~~~
cd WORK/h3; cat > sdp/test3.py <<'E'
from sos import *
# ceiling for a minimiser of e - mu n at a given physical mu: free density, stationarity with charged monomials, optional K blocks
F=dict(s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2), s3=dict(R1=4,Ecs=((0,3),(1,2)),R2=3), m=dict(R1=5,Ecs=((0,4),(1,3)),R2=2), m2=dict(R1=5,Ecs=((0,4),(1,2),(2,1)),R2=3), l=dict(R1=5,Ecs=((0,5),(1,3),(2,2)),R2=3),
  sD=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),)), sE=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,1),)), sDE=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),),EEs=((1,1),)), sT=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,ED0s=((1,1),),ED1s=((1,1),),EEs=((1,1),),TEs=((1,1),)),
  sq=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,quarts=((1,2),)), sc=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((1,2),)), s5=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEcs=((1,1),)), s2=dict(R1=4,Ecs=((0,3),(1,2),(2,1)),R2=2))
c_=[c1(z) for z in ball(1)]; on=[Ec(z,z,z) for z in ball(1)]; nn=[(1,0),(-1,0),(0,1),(0,-1)]; o=(0,0)
KS=dict(n={}, h=dict(h=c_+on), h2=dict(h=c_+[Ec(*t) for t in shifted(3,1,1)]), p=dict(s=[D0(o,d) for d in nn]+[E1(o,d) for d in nn]+[E1(d,o) for d in nn]), pv=dict(s=[D0(o,d) for d in nn]+[E1(o,d) for d in nn]+[E1(d,o) for d in nn],v=[D1(o,d) for d in nn]+[T1(o,d) for d in nn]+[T1(d,o) for d in nn]))
def Kset(k):
  return {s:l+([fc(p) for p in l if opch(p)] if s in 'hv' else [conj(p) for p in l if opch(p)]) for s,l in KS[k].items()}
EU=(-.683,-.70,-.72)
if __name__=='__main__':
  mu=float(sys.argv[4]) if len(sys.argv)>4 else 1.7; gpu=len(sys.argv)>5
  for w in sys.argv[1].split(','):
   for k in sys.argv[2].split(','):
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
    for lam in eval(sys.argv[3]):
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5,mu=mu)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); d,_=expand(P,B['Ex'],B['const'],{DENS:2.})
      r=S.run(c,c0,iters=it,verbose=0); it=500; print(f"{w} K {k} mu {mu} lam {lam} primal {r['primal']+.875*mu:.5f} lb {r['lb']+.875*mu:.5f} n {d@r['z']:.4f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-.875*mu-r["lb"])/lam if lam else 9:.4f}' for eu in EU)+f" pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
E
echo 'P=$PY; $P -u sdp/test3.py s,s3,sD,sE,sDE,sT,sq,sc,s5,s2 n "(1.5,2.5)" 1.7' > jobs/01.sh
echo '$PY -u sdp/test3.py s,sDE h,h2,p,pv "(1.5,2.5)" 1.7' > jobs/02.sh
echo '$PY -u sdp/test3.py m n "(1.5,2.5)" 1.7' > jobs/03.sh
sleep 60; cat logs/*; cat run_m.log
~~~~

### 2026-12-23T08:32:18Z output

~~~~
cat: 'logs/*': No such file or directory
~~~~

### 2026-12-23T08:32:38Z tool call: Bash (Read tile MPS tools and check job status)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T08:32:39Z tool call: Bash (Read upper-bound checker)

~~~~
cat WORK/h13/upper/check_upper.py
~~~~

### 2026-12-23T08:32:39Z output

~~~~
# start DMRG of a long strip from the product of nt optimised shorter strips.  tile_init.py srcscratch tag Lx0 Ly N0 nt Ms sweeps nthreads
import sys,os,time,numpy as np
from pyblock2.driver.core import DMRGDriver,SymmetryTypes
from pyblock2.algebra.io import MPSTools
from pyblock2.algebra.core import SubTensor,Tensor,MPS
src,tag,Lx0,Ly,N0,nt=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); Ms=[int(x) for x in sys.argv[7].split(',')]; sws=[int(x) for x in sys.argv[8].split(',')]; th=int(sys.argv[9])
L0=Lx0*Ly; L=L0*nt; Lx=Lx0*nt; N=N0*nt
d=DMRGDriver(scratch=src,clean_scratch=False,symm_type=SymmetryTypes.SU2,n_threads=th,stack_mem=int(5e8)); d.initialize_system(n_sites=L0,n_elec=N0,spin=0)
k=d.load_mps(tag=tag); k=d.copy_mps(k,tag='EXP'); k,_=d.adjust_mps(k,dot=1); d.align_mps_center(k,ref=L0-1); T=MPSTools.from_block2(k).tensors
rec=[]
for i,t in enumerate(T):
  o=[]
  for b in t.blocks:
    q=[(x.n,x.twos) for x in b.q_labels]; m=np.array(b.reduced)
    if i==0: ql,qs,qr=(0,0),q[0],q[-1]; m=m.reshape(1,-1)
    elif len(q)==2: ql,qs,qr=q[0],q[1],(N0,0); m=m.reshape(-1,1)
    else: ql,qs,qr=q; m=m.reshape(m.shape[0],m.shape[-1])
    o.append((ql,qs,qr,m))
  rec.append(o)
d=DMRGDriver(scratch=os.environ['SCR'],symm_type=SymmetryTypes.SU2,n_threads=th,stack_mem=int(float(os.environ.get('STACK','1.2e9')))); d.initialize_system(n_sites=L,n_elec=N,spin=0)
S=d.bw.SX if hasattr(d.bw,'SX') else d.bw.b.SU2; mk=lambda q:S(q[0],q[1],0)
ts=[]
for c in range(nt):
  for i,o in enumerate(rec):
    B=[]; g=c*L0+i
    for ql,qs,qr,m in o:
      a,b=(ql[0]+c*N0,ql[1]),(qr[0]+c*N0,qr[1])
      if g==0: B.append(SubTensor(reduced=m.reshape(1,-1).copy(),q_labels=(mk(qs),mk(b))))
      elif g==L-1: B.append(SubTensor(reduced=m.reshape(-1,1).copy(),q_labels=(mk(a),mk(qs))))
      else: B.append(SubTensor(reduced=m[:,None,:].copy(),q_labels=(mk(a),mk(qs),mk(b))))
    ts.append(Tensor(blocks=B))
basis=[{mk((0,0)):1,mk((1,1)):1,mk((2,0)):1} for _ in range(L)]
k=MPSTools.to_block2(MPS(tensors=ts),basis,center=L-1,tag='K')
b=d.expr_builder()
for x in range(Lx):
  for y in range(Ly):
    for X,Y in((x+1,y),(x,y+1)):
      if X<Lx and Y<Ly:
        i,j=x*Ly+y,X*Ly+Y; b.add_term('(C+D)0',[i,j],-2**.5); b.add_term('(C+D)0',[j,i],-2**.5)
for i in range(L): b.add_term('((C+(C+D)0)1+D)0',[i]*4,8.0)
mpo=d.get_mpo(b.finalize(),iprint=0); t0=time.time()
print('start energy per site',d.expectation(k,mpo,k)/L,flush=True)
k,_=d.adjust_mps(k,dot=2)
for m,sw in zip(Ms,sws):
  nz=[1e-4]*(sw//2)+[1e-5]*(sw-sw//2-1)+[0]
  e=d.dmrg(mpo,k,n_sweeps=sw,bond_dims=[m]*sw,noises=nz,thrds=[1e-5]*(sw-1)+[1e-6],iprint=0,cutoff=1e-14); d.copy_mps(k,tag='C%d'%m)
  print(Lx,L
[... 3268 characters omitted ...]
 bond dimensions.
import sys,os,time,pickle,numpy as np
from pyblock2.driver.core import DMRGDriver,SymmetryTypes
Lx,Ly,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); Ms=[int(x) for x in sys.argv[4].split(',')]; nt=int(sys.argv[5]); sw=int(sys.argv[6]) if len(sys.argv)>6 else 6
d=DMRGDriver(scratch=os.environ['SCR'],symm_type=SymmetryTypes.SU2,n_threads=nt,stack_mem=int(float(os.environ.get('STACK','1.0e9'))))
L=Lx*Ly; d.initialize_system(n_sites=L,n_elec=N,spin=0)
b=d.expr_builder()
for x in range(Lx):
  for y in range(Ly):
    for X,Y in((x+1,y),(x,y+1)):
      if X<Lx and Y<Ly:
        i,j=x*Ly+y,X*Ly+Y
        b.add_term('(C+D)0',[i,j],-2**.5); b.add_term('(C+D)0',[j,i],-2**.5)
for i in range(L): b.add_term('((C+(C+D)0)1+D)0',[i]*4,8.0)
mpo=d.get_mpo(b.finalize(),iprint=0)
k=d.get_random_mps(tag='K',bond_dim=Ms[0],nroots=1,occs=[N/L]*L)
t0=time.time()
for a,m in enumerate(Ms):
  n1=[1e-3]*2+[1e-4]*(sw-4)+[1e-5] if a==0 else [1e-4]*2+[1e-5]*(sw-4)+[1e-6]
  e=d.dmrg(mpo,k,n_sweeps=sw,bond_dims=[m]*sw,noises=n1+[0],thrds=[1e-5]*(sw-1)+[1e-7],iprint=0,cutoff=1e-14)
  print(Lx,Ly,N,'m(SU2)',m,'E',e,'per site',e/L,'t',round(time.time()-t0),flush=True)
  k2=d.copy_mps(k,tag='C%d'%m)
cat: 'logs/*': No such file or directory
[line removed: private text]
[line removed: private text]

[line removed: private text]
~~~~

### 2026-12-23T08:32:39Z output

~~~~
#!/usr/bin/env python3
"""Rigorous upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U) from a fixed matrix product state of an
open Lx x Ly cluster with N electrons, n = N/(Lx Ly).      usage: check_upper.py state.npz [U]

State.  The file holds reduced matrices of an SU(2)-symmetric MPS as integers times powers of two.  They are expanded to blocks
labelled by (N_up,N_down) with double-precision Clebsch-Gordan factors; the resulting double-precision arrays A[i] (exact dyadic
numbers), after a column orthonormalisation from left to right, DEFINE the trial state, so no property of the Clebsch-Gordan
factors, of the QR routine, of the spin or of the search code is used.
Energy.  <psi|psi> and <psi|H|psi> are contracted in double precision from left to right.  Every environment matrix X carries a
number r with ||X_computed - X_exact||_2 <= r.  Rounding: for a computed product of an a x k and a k x b matrix,
|fl(PQ)-PQ| <= g_k |P||Q| elementwise, g_k = k u/(1-k u), u = 2^-53, for every order of summation, with or without fused
multiply-add; hence the Frobenius norm of the error is at most g_k ||P||_F ||Q||_F.  Propagation: X -> sum_s' s o_s's A_s'^T X A_s
has operator norm at most ||o|| ||G||, G = sum_s A_s^T A_s, and ||G|| <= 1 + ||G - 1||_F is bounded at every site (proof.md).
Bounds on errors are themselves evaluated in double precision and enlarged by the factor SAFE.
"""
import sys,json,time,numpy as np
from fractions import Fraction as F
from math import sqrt
u=2.0**-53; SAFE=1.001; t0=time.time()
gam=lambda k:(k+2)*u/(1-(k+2)*u)
fro=lambda M:float(np.sqrt((M*M).sum()))*(1+1e-9)
z=np.load(sys.argv[1]); U=int(sys.argv[2]) if len(sys.argv)>2 else 8
Lx,Ly,N=int(z['Lx']),int(z['Ly']),int(z['N']); L=Lx*Ly
body=z['body'].astype(np.int64); esc=body==-128; assert esc.sum()==len(z['big']); body[esc]=z['big']; ex=z['exps'].astype(int)
# ---- reduced matrices, one dictionary per site
red=[{} for _ in range(L)]; p=q=0
for i,nl,jl,ns,js,nr,jr,a,b in z['rec'].astype(int).tolist():
  M=np.ldexp(body[p:p+a*b].reshape(a,b).astype(float),ex[q:q+b]); p+=a*b; q+=b
  assert nr==nl+ns and (ns,js) in((0,0),(1,1),(2,0)) and abs(jl-jr)==js and jl>=0 and jr>=0; red[i][(nl,jl),ns,(nr,jr)]=M
assert p==len(body) and q==len(ex)
def cg(jl,ml,s,jr):                                   # <jl/2 ml/2; 1/2 s/2 | jr/2 (ml+s)/2>, doubled spins
  if jr==jl+1: return sqrt((jl+s*ml+2)/(2*(jl+1)))
  return -s*sqrt((jl-s*ml)/(2*(jl+1)))
def layout(dims):                                     # multiplet dims -> {(Nup,Ndn): {(n,j): slice}}
  o={}
  for (n,j),d in sorted(dims.items()):
    for m in range(-j,j+1,2):
      s=o.setdefault(((n+m)//
[... 3860 characters omitted ...]
: sand(D,E,ob,s,t1,s,t,c)
      nO[j,sp]=(D,(g*ro+tot(E))*SAFE)
  if i//Ly<Lx-1 or i%Ly<Ly-1:
    for sp,pairs in((0,((1,0,1),(3,2,-1))),(1,((2,0,1),(3,1,1)))):   # a+_up:0->1,2->3 ; a+_dn:0->2,1->-3 ; times (-1)^n
      D={};E={}; d=(1,0) if sp==0 else (0,1)
      for t in T:
        t1=(t[0]+d[0],t[1]+d[1])
        if t1 in Lr:
          for s1,s2,c in pairs: sand(D,E,Id,s1,t1,s2,t,c)
      nO[i,sp]=(D,(g*rI+tot(E))*SAFE)
  rI,rH=(g*rI+tot(eI))*SAFE,(g*rh+tot(eH))*SAFE
  I={k[0]:M for k,M in nI.items()}; H={k[0]:M for k,M in nH.items()}; O=nO; left,Ll=right,Lr
up_dn=[k for k in I]
if len(I)!=1 or I[up_dn[0]].shape!=(1,1) or sum(up_dn[0])!=N: print('REJECTED: final charge',up_dn); sys.exit(1)
nn,hh=float(I[up_dn[0]][0,0]),float(H[up_dn[0]][0,0])
lo=F(nn)-F(rI)
if lo<=0: print('REJECTED: norm not positive'); sys.exit(1)
num=F(hh)+F(rH); e=num/((F(nn)+F(rI)) if num<0 else lo)/L
Eb=F(-((-e*10**9).__floor__()),10**9)                # outward to 9 decimals
assert Eb>=e
print(f'{Lx}x{Ly} open cluster, (N_up,N_dn)={up_dn[0]}, U={U}: norm {nn!r} +- {rI:.2e}, <H> {hh!r} +- {rH:.2e}; isometry defect <= {gmax:.2e}; {ops} block products, {time.time()-t0:.0f} s')
n=F(N,L)
print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_upper=str(Eb),e_upper_float=float(Eb),cluster=[Lx,Ly],N=N)))
~~~~

### 2026-12-23T08:32:45Z tool call: Bash (Check jobs and cores)

~~~~
sleep 60; cd WORK/h3; cat run_m.log logs/*; cd PRIVATE_REPO  python3 compute/cores.py status | awk '{print $1,$2,$3,$5,$6,$8}'
~~~~

### 2026-12-23T08:33:48Z output

~~~~
[line removed: private text]
monomials 3625 independent 2443 blocks [('h', 'A1', 108, 0), ('h', 'A2', 52, 0), ('h', 'B1', 108, 0), ('h', 'B2', 52, 0), ('h', 'E', 158, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v', 'B2', 3, 0), ('v', 'E', 20, 0)] gen 0s total 0s
stationarity relations 29 skipped 368
setup (28199, 2441) 219348
WORK/h3/sdp/test2.py:6: RuntimeWarning: divide by zero encountered in scalar divide
  def ceil(r,lam,eu): return (eu-r['lb'])/lam
m lam 0.0 primal -0.91205 dual -0.90964 lb -0.90971 A 0.0000 A<= -0.683:inf -0.7:inf -0.72:inf -0.74:inf pr 1.3e-04 t 19
cat: 'logs/*': No such file or directory
core cpus use%   
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 CPUs none)
~~~~

### 2026-12-23T08:34:08Z tool call: Bash (Check test results)

~~~~
sleep 45; cd WORK/h3; grep lam run_m.log; grep -v "^cores\|setup" logs/* | cut -c1-260
~~~~

### 2026-12-23T08:34:53Z output

~~~~
  def ceil(r,lam,eu): return (eu-r['lb'])/lam
m lam 0.0 primal -0.91205 dual -0.90964 lb -0.90971 A 0.0000 A<= -0.683:inf -0.7:inf -0.72:inf -0.74:inf pr 1.3e-04 t 19
m lam 1.5 primal -1.18136 dual -1.18114 lb -1.18132 A 0.2958 A<= -0.683:0.3322 -0.7:0.3209 -0.72:0.3075 -0.74:0.2942 pr 3.9e-05 t 16
m lam 2.5 primal -1.51942 dual -1.51934 lb -1.51950 A 0.3745 A<= -0.683:0.3346 -0.7:0.3278 -0.72:0.3198 -0.74:0.3118 pr 4.4e-05 t 19
ugrep: warning: logs/*: No such file or directory
~~~~

### 2026-12-23T08:34:58Z tool call: Bash (Check runner results)

~~~~
sleep 150; cd WORK/h3; ls logs; grep -h -v "^cores\|setup\|monomials" logs/* | cut -c1-260
~~~~

### 2026-12-23T08:36:59Z output

~~~~
Command did not complete within its 120s timeout and was moved to the background (ID: bslprezev). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T08:37:01Z tool call: ToolSearch

~~~~
{
 "query": "select:SendMessage,Monitor,TaskStop"
}
~~~~

### 2026-12-23T08:37:01Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T08:37:03Z tool call: Bash (Check runner state)

~~~~
sleep 60; cat SCRATCH cd PRIVATE_REPO  python3 compute/cores.py status | awk '{print $1,$2,$3,$5,$6,$8}' | grep -i h3; ls WORK/h3/jobs WORK/h3/logs
~~~~

### 2026-12-23T08:38:06Z output

~~~~
ugrep: warning: logs/*: No such file or directory

[exited with code 0]
WORK/h3/jobs:
01.sh
02.sh
03.sh

WORK/h3/logs:
~~~~

### 2026-12-23T08:38:10Z tool call: Bash (See how the core queue works)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T08:38:14Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T08:39:30Z tool call: Bash (Write the exact ceiling checker)

~~~~
mkdir -p WORK/h3/cert; cd WORK/h3/cert; cat > check_ceiling.py <<'E'
#!/usr/bin/env python3
"""Exact check of a ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model
H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.      usage: check_ceiling.py window.json cert1.npz cert2.npz ...

phi = translation-invariant state that minimises e - mu n (energy and density per site), made invariant under spin rotations, complex
conjugation and the point group D4 in which the elements that exchange the axes are combined with c -> i c.  F = phi(c_{0u} c_{(1,0)d}) >= 0.
One certificate at chemical potential mu_j holds operators O_i, a group of point operations with a character chi, an integer matrix R,
and multipliers l_A.  The program expands with integer arithmetic
   e - mu_j n - lambda F - sum_blocks sum_ij (R^T R)_ij sum_g chi_j(g) O_i^+ g(O_j) - sum_A l_A [H - mu_j N, A] = r_1 + r_n n_up + sum_m r_m m
and uses |phi(m)| <= 1, 0 <= phi(n_up) <= 1:   phi(e - mu_j n) - lambda F >= c_j = r_1 + min(0,r_n) - sum |r_m|.
Between two certificates (mu = t mu_1 + (1-t) mu_2) their convex combination is used; it leaves the term
   t (1-t) (mu_2 - mu_1) sum_A (l_A^2 - l_A^1) q_A phi(A),   q_A = charge of A,   bounded by (mu_2-mu_1)/4 * sum of absolute coefficients.
window.json: upper bounds e_up(n') at some densities (certified separately) and the range of mu that has to be covered.
"""
import sys,json,time,numpy as np,numba as nb
from fractions import Fraction as F
T0=time.time()
def fail(m): print('REJECTED:',m); sys.exit(1)
G=np.array([(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)],dtype=np.int64)
B1=lambda g: 1 if g<4 else -1                                  # sign of x^2-y^2 under g
def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
# orbital = ((x+16)*32+(y+16))*2+spin ; a monomial is c+_{P[0]}..c+_{P[k-1]} c_{Q[0]}..c_{Q[l-1]}
def orb(s,x,y):
  if not(s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
  return ((x+16)*32+(y+16))*2+s
@nb.njit
def tr(o,G,g):
  s=o&1; y=((o>>1)&31)-16; x=(o>>6)-16; return ((G[g,0]*x+G[g,1]*y+16)*32+(G[g,2]*x+G[g,3]*y+16))*2+s
@nb.njit
def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
  s=1
  for i in range(1,k):
    j=i
    while j>0 and a[j]<a[j-1]: a[j],a[j-1]=a[j-1],a[j]; s=-s; j-=1
  for i in range(1,k):
    if a[i]==a[i-1]: return 0
  return s
@nb.njit
def encode(P,k,Q,l):                                           # translate to the corner; 9 bits per orbital (4+4+1), leading 1
  mx=99;my=99
  for i in range(k): mx=min(mx,P[i]>>6); my=min(my,(P[i]>>1)&31)
  for i in range(l): mx=min(mx,Q[i]>>6); my=min(my,(Q[i]>>1)&31)
  a=1;b=1
  for i in range(k):
    x=(P[i]>>6)-mx; y=((P[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    a=(a<<9)|(x<<5)|(y<<1)|(P[i]&1)
  for i in range(l):
    x=(Q[i]>>6)-mx; y=((Q[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    b=(b<<9)|(x<<5)|(y<<1)|(Q[i]&1)
  return a,b
@nb.njit
def add(tab,cnt,a,b,h,l):
  m=tab.shape[0]-1; i=((a*0x1E3779B97F4A7C15)^(b*0x3F58476D1CE4E5B9)); i=(i^(i>>29))&m
  while tab[i,0]!=0 and not(tab[i,0]==a and tab[i,1]==b): i=(i+1)&m
  if tab[i,0]==0: tab[i,0]=a;tab[i,1]=b;cnt[0]+=1
  tab[i,2]+=h; tab[i,3]+=l
@nb.njit
def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l):
  """add (h 2^30 + l) * (c+_P1 c_Q1)(c+_P2 c_Q2), normal ordered by Wick's theorem: c_Q1 c+_P2 = sum over contracted common orbitals"""
  ia=np.zeros(8,np.int64); ib=np.zeros(8,np.int64); nc=0
  for i in range(l1):
    for j in range(k2):
      if Q1[i]==P2[j]: ia[nc]=i; ib[nc]=j; nc+=1
  P=np.zeros(16,np.int64); Q=np.zeros(16,np.int64); sq=np.zeros(16,np.int64)
  for mask in range(1<<nc):
    ca=0;cb=0;p=0
    for c in range(nc):
      if mask>>c&1: ca|=1<<ia[c]; cb|=1<<ib[c]; sq[p]=ia[c]; sq[p+1]=l1+ib[c]; p+=2    # target order: pairs, rest of c+, rest of c
    kp=0;kq=0
    for i in range(k1): P[kp]=P1[i];kp+=1
    for j in range(k2):
      if not cb>>j&1: sq[p]=l1+j;p+=1; P[kp]=P2[j];kp+=1
    for i in range(l1):
      if not ca>>i&1: sq[p]=i;p+=1; Q[kq]=Q1[i];kq+=1
    for i in range(l2): Q[kq]=Q2[i];kq+=1
    if kp>6 or kq>6: return 1                                  # code words hold at most six orbitals
    s=1
    for i in range(p):
      for j in range(i): 
        if sq[j]>sq[i]: s=-s
    s*=sort_sign(P,kp)
    if s==0: continue
    s*=sort_sign(Q,kq)
    if s==0: continue
    a,b=encode(P,kp,Q,kq)
    if a<0: return 1
    add(tab,cnt,a,b,s*h,s*l)
  return 0
@nb.njit
def block(tab,cnt,G,gs,ch,ptr,co,kk,PP,ll,QQ,Xh,Xl):           # ch[j,g]: character of operator j
  n=len(ptr)-1; sab=0.; P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
  for i in range(n):
    for a in range(ptr[i],ptr[i+1]):
      k1=ll[a]; l1=kk[a]                                        # adjoint: c+_{Q reversed} c_{P reversed}
      for x in range(k1): P1[x]=QQ[a,k1-1-x]
      for x in range(l1): Q1[x]=PP[a,l1-1-x]
      for j in range(i,n):
        w=1 if i==j else 2
        for b in range(ptr[j],ptr[j+1]):
          for g in range(len(gs)):
            for x in range(kk[b]): P2[x]=tr(PP[b,x],G,gs[g])
            for x in range(ll[b]): Q2[x]=tr(QQ[b,x],G,gs[g])
            f=-w*ch[j,g]*co[a]*co[b]; sab+=abs(f)*(abs(float(Xh[i,j]))+2.**30)*64
            if mul(tab,cnt,P1,k1,Q1,l1,P2,kk[b],Q2,ll[b],f*Xh[i,j],f*Xl[i,j]): return -1.
      if cnt[0]*2>tab.shape[0]: return -2.
  return sab
@nb.njit
def decode(a,P):
  k=0
  while (a>>(9*(k+1)))>0: k+=1
  for i in range(k): v=(a>>(9*(k-1-i)))&511; P[i]=(((v>>5)&15)*32+((v>>1)&15))*2+(v&1)
  return k
@nb.njit
def canon(a,b,G):
  """smallest code among the 32 images under D4, spin flip and h.c.; sign 0 if the monomial is minus itself.
  Charge q = 2m: the spin flip has the sign (-1)^m and the point operation g the sign B1(g)^m (g<4: +1, g>=4: -1)."""
  P=np.zeros(16,np.int64);Q=np.zeros(16,np.int64);A=np.zeros(16,np.int64);B=np.zeros(16,np.int64)
  k=decode(a,P); l=decode(b,Q); ba=-1;bb=-1;bs=0;zero=False
  if (k-l)%2!=0: return a,b,0                                   # odd operators have expectation zero
  od=(abs(k-l)//2)%2==1
  for hc in range(2):
    for g in range(8):
      for f in range(2):
        if hc==0: k1,l1=k,l
        else: k1,l1=l,k
        for i in range(k1): A[i]=tr((P[i] if hc==0 else Q[l-1-i])+16*2*32+16*2,G,g)^f      # shift (0..15) -> centred 5-bit fields
        for i in range(l1): B[i]=tr((Q[i] if hc==0 else P[k-1-i])+16*2*32+16*2,G,g)^f
        s=sort_sign(A,k1)*sort_sign(B,l1); x,y=encode(A,k1,B,l1)
        if od:
          if f==1: s=-s
          if g>=4: s=-s
        if ba<0 or x<ba or (x==ba and y<bb): ba,bb,bs,zero=x,y,s,False
        elif x==ba and y==bb and s!=bs: zero=True
  return ba,bb,(0 if zero else bs)
@nb.njit
def canon_all(A,B,G):
  o=np.zeros((len(A),3),np.int64)
  for i in range(len(A)): o[i,0],o[i,1],o[i,2]=canon(A[i],B[i],G)
  return o
arr=lambda v:np.array(list(v)+[0]*(8-len(v)),np.int64)
def mono(m): return [orb(o[1],o[2],o[3]) for o in m if o[0]==0],[orb(o[1],o[2],o[3]) for o in m if o[0]==1]
cc={}
def can(P,Q):
  a,b=np.array(list(P)+[0],np.int64),np.array(list(Q)+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if not s: return None,0
  k=encode(a,len(P),b,len(Q))
  if k[0]<0: fail('range')
  if k not in cc: cc[k]=canon(k[0],k[1],G)
  x,y,t=cc[k]; return (x,y),s*t
one=1<<60
def certificate(name):
  z=np.load(name); meta=json.loads(bytes(z['meta']).decode()); U=meta['U']; mu=F(meta['mu']); lam=F(meta['lam']); t0=time.time()
  if not isinstance(U,int) or lam<=0: fail('format')
  tab=np.zeros((1<<int(meta.get('table',23)),4),np.int64); cnt=np.zeros(1,np.int64); res={}
  def put(P,Q,v):                                                # rational v, exact
    q,s=can(P,Q)
    if s: res[q]=res.get(q,0)+F(v)*one*s
  # e = 2 bonds x 2 spins x 2 directions of -c+_0u c_xu, plus U n_u n_d; n = 2 n_up; F = <c_0u c_xd>
  put([orb(0,0,0)],[orb(0,1,0)],-8); put([orb(0,0,0),orb(1,0,0)],[orb(1,0,0),orb(0,0,0)],U); put([orb(0,0,0)],[orb(0,0,0)],-2*mu); put([],[orb(0,0,0),orb(1,1,0)],-lam)
  ops=json.loads(bytes(z['ops']).decode()); sab=0.; nsq=0
  for q,b in enumerate(meta['blocks']):
    gs=[g for g,c in b['H']]; ch={g:c for g,c in b['H']}
    if len(set(gs))!=len(gs) or 0 not in gs or any(abs(c)!=1 for c in ch.values()): fail('character')
    for g in gs:
      for h in gs:
        if gmul(g,h) not in ch or ch[gmul(g,h)]!=ch[g]*ch[h]: fail('not a group with a character')
    O=[ops[b['sector']][i] for i in b['ops']]; ptr=[0];co=[];kk=[];PP=[];ll=[];QQ=[];qs=[]
    for p in O:
      chg=set()
      for c,m in p:
        if [o[0] for o in m]!=sorted(o[0] for o in m) or len(m)>6 or not isinstance(c,int): fail('operator format')
        P,Q=mono(m)
        if len(set(P))<len(P) or len(set(Q))<len(Q): continue                     # zero by the Pauli principle
        co.append(c);kk.append(len(P));PP.append(arr(P));ll.append(len(Q));QQ.append(arr(Q)); chg.add(len(P)-len(Q))
      if len(chg)!=1: fail('operator without a definite charge')
      ptr.append(len(co)); qs.append(chg.pop())
    if len({q_%2 for q_ in qs})!=1: fail('even and odd operators in one block')
    chi=np.array([[ch[g]*(B1(g) if ((q_-qs[0])//2)%2 else 1) for g in gs] for q_ in qs],np.int64)   # chi_j = chi * B1^((q_j-q_0)/2)
    R=z[f'R{q}'].astype(np.int64)
    if R.shape[1]!=len(O) or abs(R).max(initial=0)>=2**31: fail('R shape')
    R1=R>>15; R0=R-(R1<<15); f=lambda A,B:(A.astype(float).T@B.astype(float)); assert R.shape[0]*2**34<2**53            # exact products in double precision
    mid=(f(R1,R0)+f(R0,R1)).astype(np.int64); low=f(R0,R0).astype(np.int64); hi=f(R1,R1).astype(np.int64)                 # R^T R = hi 2^30 + mid 2^15 + low
    t=low+((mid&32767)<<15); Xl=t&((1<<30)-1); Xh=hi+(mid>>15)+(t>>30)
    r=block(tab,cnt,G,np.array(gs),chi,np.array(ptr),np.array(co),np.array(kk),np.array(PP),np.array(ll),np.array(QQ),Xh,Xl)
    if r==-1: fail('operator range too large for the encoding')
    if r==-2: fail('hash table full')
    sab+=r; nsq+=R.shape[0]
  if sab>=2.0**62: fail('integer range')
  ns=cnt[0]
  # stationarity: - l_A [H - mu N, A]; [N,A] = q_A A; only terms of H that touch A contribute
  def term(P1,Q1,P2,Q2,v):
    h,l=v>>30,v&((1<<30)-1)
    if mul(tab,cnt,arr(P1),len(P1),arr(Q1),len(Q1),arr(P2),len(P2),arr(Q2),len(Q2),h,l): fail('range')
  Ch={}
  lams=json.loads(bytes(z['lam']).decode())
  for m,v in lams:
    P,Q=mono(m)
    if len(set(P))<len(P) or len(set(Q))<len(Q) or len(P)>5 or len(Q)>5 or [o[0] for o in m]!=sorted(o[0] for o in m) or (len(P)-len(Q))%2: fail('operator format')
    v=int(v); sab+=abs(v)*(1+abs(U))*2.**13; qA=len(P)-len(Q)
    if qA:
      k,s=can(P,Q)
      if s: Ch[k]=Ch.get(k,0)+s*qA*v                               # sum_A l_A q_A A in units 2^-30
    v<<=30; sites={(o[2],o[3]) for o in m}; hb=set()
    for x,y in sites:
      for d in((1,0),(-1,0),(0,1),(0,-1)):
        w=(x+d[0],y+d[1]); hb|={((x,y),w),(w,(x,y))}
    for a,b in hb:
      for s in(0,1): term([orb(s,*a)],[orb(s,*b)],P,Q,v); term(P,Q,[orb(s,*a)],[orb(s,*b)],-v)                                  # -l [ -c+_a c_b , A ]
    for x in sites: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,-v*U); term(P,Q,[p,q],[q,p],v*U)
  if sab>=2.0**62: fail('integer range')
  for k,v in Ch.items(): res[k]=res.get(k,0)+mu*v*(1<<30)         # + l_A mu q_A A
  u=tab[tab[:,0]!=0]; del tab; c=canon_all(u[:,0],u[:,1],G)
  for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
    if s: res[a,b]=res.get((a,b),0)+s*((h<<30)+l)
  # spin rotations: phi([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
  rel=[];seen=set(); todo=list(res); known=set(todo); buf=np.zeros(16,np.int64)
  while todo:
    a,b=todo.pop(); k=decode(a,buf);P=buf[:k].tolist();l=decode(b,buf);Q=buf[:l].tolist()
    for i in range(k+l):
      P1,Q1=P[:],Q[:]
      if i<k:
        if P[i]&1: continue
        P1[i]^=1
      else:
        if not Q[i-k]&1: continue
        Q1[i-k]^=1
      x,y=np.array(P1+[0],np.int64),np.array(Q1+[0],np.int64)
      if not sort_sign(x,k)*sort_sign(y,l): continue
      e=encode(x,k,y,l)
      if e in seen: continue
      seen.add(e); r={}
      for j in range(k):
        if P1[j]&1: P2=P1[:];P2[j]^=1; q,s=can(P2,Q1); r[q]=r.get(q,0)+s
      for j in range(l):
        if not Q1[j]&1: Q2=Q1[:];Q2[j]^=1; q,s=can(P1,Q2); r[q]=r.get(q,0)-s
      r={q:v for q,v in r.items() if v and q is not None}
      for q in r:
        if q not in known: known.add(q); todo.append(q)
      if r: rel.append(r)
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items()}; o={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0)+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      elif f: o[k]=o.get(k,0)+f
    return o
  for r in rel:
    r=reduce(r)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  final={}
  for k,v in res.items():
    for a,b in reduce({k:v}).items(): final[a]=final.get(a,F(0))+b
  i1=(1,1); d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop(i1,0))/one; rn=F(final.pop(en[0],0))/one; l1=sum(abs(v) for v in final.values())/one; c=r1+min(rn,F(0))-l1
  print(f'{name}: U={U} mu={mu} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} r_n={float(rn):.2e} sum|r_m|={float(l1):.3e}; e - mu n - lambda F >= {float(c):.8f}  t={time.time()-t0:.0f}s',flush=True)
  return dict(U=U,mu=mu,lam=lam,c=c,Ch=Ch)
if __name__=='__main__':
  win=json.load(open(sys.argv[1])); cs=sorted((certificate(f) for f in sys.argv[2:]),key=lambda c:c['mu']); lo,hi=F(win['mu'][0]),F(win['mu'][1]); eup=[(F(a),F(b)) for a,b in win['e_upper']]
  if any(c['U']!=win['U'] for c in cs): fail('U')
  if cs[0]['mu']>lo or cs[-1]['mu']<hi: fail('certificates do not cover the window of chemical potentials')
  worst=F(0)                                                     # bound on F: lambda F <= (e_up(n') - mu n') - c(mu), linear in mu for fixed n'
  for a,b in zip(cs,cs[1:]) if len(cs)>1 else [(cs[0],cs[0])]:
    if a['lam']!=b['lam']: fail('neighbouring certificates need the same lambda')
    dm=b['mu']-a['mu']; keys=set(a['Ch'])|set(b['Ch']); e=dm/4*F(sum(abs(b['Ch'].get(k,0)-a['Ch'].get(k,0)) for k in keys),1<<30)
    f=min(max(eu-c['mu']*n-c['c'] for c in(a,b)) for n,eu in eup); fb=(f+e)/a['lam']; worst=max(worst,fb)
    print(f"mu in [{float(a['mu'])},{float(b['mu'])}]: interpolation term {float(e):.5f}, A <= {8**.5*float(fb):.5f}")
  A2=8*worst*worst; A=F(-((-F(float(A2)**.5+1e-9)*10**5).__floor__()),10**5); assert A*A>=A2 and A>0
  print(f'ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)}'); print(json.dumps(dict(valid=True,A_max=str(A),A_max_float=float(A))),f't={time.time()-T0:.0f}s')
E
cat ../logs/* 2>/dev/null | grep "lam" | cut -c1-250; grep -c . ../jobs/*
~~~~

### 2026-12-23T08:39:31Z output

~~~~
../jobs/01.sh:1
../jobs/02.sh:1
../jobs/03.sh:1
~~~~

### 2026-12-23T08:39:38Z tool call: Bash (Check core queue)

~~~~
sleep 30; cd PRIVATE_REPO python3 compute/cores.py status | awk '{print $1,$3,$5,$6,$8}'; date; ls WORK/h3/logs
~~~~

### 2026-12-23T08:40:11Z output

~~~~
core use%   
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free 0 CPUs none) 
Wed Dec 23 03:40:11 EST 2026
~~~~

### 2026-12-23T08:40:30Z tool call: Bash (Extend stationarity relations to six-operator monomials)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('sdp/sos.py').read()
s=s.replace("print('stationarity relations',len(rows),'skipped',sk,flush=True)","print('stationarity relations',len(rows),'neutral',sum(charge(m)==0 for m in mo),'skipped',sk,flush=True)")
s=s.replace("def relations(P,B,maxlen=4,","def relations(P,B,maxlen=6,")
s=s.replace("""    h=commH(m,P['U'])
    if q:""","""    if len(m)==6 and not dressed(m): continue
    h=dict(P['com'][m]) if m in P['com'] else P['com'].setdefault(m,commH(m,P['U'])).copy()
    if q:""")
s=s.replace("def relations(","""def dressed(m):
  \"\"\"six-operator monomials worth trying: at least two sites carrying a density factor\"\"\"
  cs=[o[1:] for o in m if o[0]==0]; an=[o[1:] for o in m if o[0]==1]; return sum(x in an for x in cs)>=1 or len({o[2:] for o in m})<=4
def relations(""",1)
s=s.replace("cache={}); return P","cache={},com={}); return P")
open('sdp/sos.py','w').write(s)
t=open('sdp/test3.py').read()
t=t.replace("KS=dict(n={},","KS=dict(n={}, H=dict(h=[c1(z) for z in ball(2)]+[Ec(z,z,z) for z in ball(2)]),")
open('sdp/test3.py','w').write(t)
E
echo '$PY -u sdp/test3.py s n "(1.5,2.5)" 1.7' > jobs/00.sh
echo '$PY -u sdp/test3.py s,sDE h,H,p,pv "(1.5,2.5)" 1.7' > jobs/02.sh
cat > est/gate.py <<'E'
# estimate of the energy gain from one layer of two-site gates on the cut bonds between identical tiles (floating point)
E
ls jobs; cat logs/* 2>/dev/null | head
~~~~

### 2026-12-23T08:40:30Z output

~~~~
00.sh
01.sh
02.sh
03.sh
~~~~

### 2026-12-23T08:40:45Z tool call: Bash (Wait for first runner results)

~~~~
until ls WORK/h3/logs/*.log >/dev/null 2>&1; do sleep 5; done; sleep 60; cat WORK/h3/logs/*.log | cut -c1-300
~~~~

### 2026-12-23T08:40:50Z tool call: SendMessage

~~~~
H3 early answer: the energy alone cannot give 0.25 with e(7/8) <= -0.6828; stationarity with charged operators is the lever.
All numbers here are floating point, nothing is certified yet.
1. How much energy pair order costs (exact diagonalisation, 10-site torus, density 7/8, d-wave field): A = 0.16, 0.22, 0.29 lie 0.008, 0.028, 0.084 above the lowest energy. With a true energy near -0.765, states with A about 0.28 probably exist below -0.683. An energy-only proof would need an upper bound of about -0.72 for 0.25 and about -0.735 for 0.20, even with a perfect lower bound.
2. Sum of squares without particle-number symmetry works. Energy-only ceiling: 0.33 at -0.683, 0.31 at -0.72. A larger operator set gains little.
3. The components of the limit state minimise e - mu n for one mu in the subdifferential of e at 7/8, so w([H - mu N, A]) = 0 also for charged A. I have an elementary proof by local unitaries. At mu = 1.7 this lowers the small-set ceiling from 0.327 to 0.289 at -0.683. mu is not known, so I cover a certified window of mu with a grid of certificates and bound the error between grid points.
What would help me: certified upper bounds e_up(n) from the open-strip states at other densities too (n = 1, 15/16, 13/16, 3/4, 1/2), not only 7/8. They bound the grand potential and the window of mu. If the energy-bound agent has free time, 32x4 or 16x4 is enough. Otherwise I make them myself later.
No free core for me since 03:20; my runner is queued.
~~~~

### 2026-12-23T08:40:50Z output

~~~~
Command running in background with ID: bvotz05z1. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
~~~~

### 2026-12-23T08:40:50Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T08:41:06Z tool call: Bash (Check runner)

~~~~
sleep 100; cat WORK/h3/logs/*.log | cut -c1-300; cd PRIVATE_REPO python3 compute/cores.py status | awk '{print $1,$3,$5,$6,$8}' | grep -v sign; ps -eo pid,etimes,args | grep "cores.py run" | grep -v "bash\|grep" | awk '{print $1,$2}' | wc -l
~~~~

### 2026-12-23T08:42:51Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T08:43:22Z tool call: Bash (Write two-site density matrix code for the strip states)

~~~~
cd WORK/h3/est; cat > rdm.py <<'E'
# nearest-neighbour two-site density matrices of a strip MPS (floating point).  rdm.py state.npz out.npy
import sys,numpy as np,time
from math import sqrt
chg=[(0,0),(1,0),(0,1),(1,1)]; par=[0,1,1,0]
def cg(jl,ml,s,jr): return sqrt((jl+s*ml+2)/(2*(jl+1))) if jr==jl+1 else -s*sqrt((jl-s*ml)/(2*(jl+1)))
def layout(dims):
  o={}
  for (n,j),d in sorted(dims.items()):
    for m in range(-j,j+1,2): s=o.setdefault(((n+m)//2,(n-m)//2),{}); k=sum(x.stop-x.start for x in s.values()); s[(n,j)]=slice(k,k+d)
  return o
size=lambda s:sum(x.stop-x.start for x in s.values())
def load(fn):
  z=np.load(fn); Lx,Ly,N=int(z['Lx']),int(z['Ly']),int(z['N']); L=Lx*Ly
  body=z['body'].astype(np.int64); esc=body==-128; body[esc]=z['big']; ex=z['exps'].astype(int); red=[{} for _ in range(L)]; p=q=0
  for i,nl,jl,ns,js,nr,jr,a,b in z['rec'].astype(int).tolist(): red[i][(nl,jl),ns,(nr,jr)]=np.ldexp(body[p:p+a*b].reshape(a,b).astype(float),ex[q:q+b]); p+=a*b; q+=b
  left={(0,0):1}; Ll=layout(left); Rf={(0,0):np.ones((1,1))}; As=[]
  for i in range(L):
    right={}
    for (a,ns,b),M in red[i].items(): right[b]=M.shape[1]
    Lr=layout(right); A=[{} for _ in chg]
    for tau,cols in Lr.items():
      for s,(cu,cd) in enumerate(chg):
        sg=(tau[0]-cu,tau[1]-cd)
        if sg not in Ll: continue
        rows=Ll[sg]; B=np.zeros((size(rows),size(cols))); hit=False; ml=sg[0]-sg[1]
        for a,ra in rows.items():
          for b,cb in cols.items():
            M=red[i].get((a,cu+cd,b))
            if M is not None: B[ra,cb]=M*(cg(a[1],ml,1 if s==1 else -1,b[1]) if cu+cd==1 else 1.); hit=True
        if hit: A[s][tau]=Rf[sg]@B
    Rn={}
    for tau in Lr:
      ss=[s for s in range(4) if tau in A[s]]
      if not ss: continue
      Q,r=np.linalg.qr(np.vstack([A[s][tau] for s in ss])); k=0; Rn[tau]=r
      for s in ss: m=A[s][tau].shape[0]; A[s][tau]=Q[k:k+m]; k+=m
    Rf=Rn; Ll=Lr; As.append(A)
  return Lx,Ly,N,As
def rdms(Lx,Ly,As):
  L=Lx*Ly; R=[None]*(L+1); t=next(iter(next(a for a in As[-1] if a))); R[L]={t:np.ones((1,1))}
  low=lambda s,t:(t[0]-chg[s][0],t[1]-chg[s][1])
  for i in range(L-1,-1,-1):
    n={}
    for s in range(4):
      for t,A in As[i][s].items():
        if t in R[i+1]: k=low(s,t); n[k]=n.get(k,0)+A@R[i+1][t]@A.T
    R[i]=n
  out={}
  for i in range(L):
    tg=[j for j in((i+1) if i%Ly<Ly-1 else None,i+Ly if i+Ly<L else None) if j is not None]
    if not tg: continue
    # open: X[(a,b)] = {(ta,tb): A_a^T A_b}
    X={}
    for a in range(4):
      for b in range(4):
        d={}
        for ta,A in As[i][a].items():
          la=low(a,ta); tb=(la[0]+chg[b][0],la[1]+chg[b][1])
          if tb in As[i][b]: d[ta,tb]=A.T@As[i][b][tb]
        if d: X[a,b]=d
    for j in range(i+1,max(tg)+1):
      if j in tg:
        rho=np.zeros((16,16))
        for (a,b),d in X.items():
          for c in range(4):
            for e in range(4):
              if (chg[a][0]+chg[c][0],chg[a][1]+chg[c][1])!=(chg[b][0]+chg[e][0],chg[b][1]+chg[e][1]): continue
              v=0.
              for (ta,tb),M in d.items():
                t=(ta[0]+chg[c][0],ta[1]+chg[c][1])
                if t in As[j][c] and t in As[j][e] and t in R[j+1]: v+=np.sum((As[j][c][t].T@M@As[j][e][t])*R[j+1][t])
              rho[b*4+e,a*4+c]=v        # <E^{ab} E^{ce}> = rho_{(b e),(a c)}
        out[i,j]=rho
      if j<max(tg):
        Y={}
        for (a,b),d in X.items():
          od=(par[a]+par[b])%2; n={}
          for (ta,tb),M in d.items():
            for s in range(4):
              ua=(ta[0]+chg[s][0],ta[1]+chg[s][1]); ub=(tb[0]+chg[s][0],tb[1]+chg[s][1])
              if ua in As[j][s] and ub in As[j][s]:
                v=As[j][s][ua].T@M@As[j][s][ub]; v=-v if od and par[s] else v; n[ua,ub]=n[ua,ub]+v if (ua,ub) in n else v
          Y[a,b]=n
        X=Y
  return out
if __name__=='__main__':
  t0=time.time(); Lx,Ly,N,As=load(sys.argv[1]); r=rdms(Lx,Ly,As); k=sorted(r)
  a=np.array([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]],float); b=np.array([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]],float); P=np.diag([1.,-1,-1,1]); I=np.eye(4)
  T=0
  for x in(a,b): h=np.kron(x,I).T@np.kron(P,x); T=T-(h+h.T)
  D=np.diag([0,0,0,1.]); E=sum(np.sum(T*r[q].T) for q in k); seen=set()
  for i,j in k:
    if i not in seen: E+=8*np.sum(np.kron(D,I)*r[i,j]); seen.add(i)
    if j not in seen: E+=8*np.sum(np.kron(I,D)*r[i,j]); seen.add(j)
  print('E',E,'per site',E/Lx/Ly,'traces',min(np.trace(r[q]) for q in k),max(np.trace(r[q]) for q in k),'t',time.time()-t0)
  np.savez(sys.argv[2],Lx=Lx,Ly=Ly,N=N,pairs=np.array(k),rho=np.array([r[q] for q in k]))
E
echo '$PY est/rdm.py ../h13/upper/m84.npz est/r84.npz' > ../jobs/00b.sh; ls ../logs
~~~~

### 2026-12-23T08:43:23Z output

~~~~
(Bash completed with no output)
~~~~

### 2026-12-23T08:43:54Z tool call: Bash (Write gate-layer energy estimate and queue it)

~~~~
cd WORK/h3/est; cat > gate.py <<'E'
# energy gain from one layer of two-site gates on the cut bonds between identical strips (floating point).  gate.py r.npz
import sys,numpy as np,torch,itertools
torch.set_num_threads(1); torch.set_default_dtype(torch.float64); T=torch.tensor
z=np.load(sys.argv[1]); Lx,Ly=int(z['Lx']),int(z['Ly']); rho={tuple(p):r for p,r in zip(z['pairs'].tolist(),z['rho'])}; U=8.
a=np.zeros((4,4));a[0,1]=1;a[2,3]=1; b=np.zeros((4,4));b[0,2]=1;b[1,3]=-1; P=np.diag([1.,-1,-1,1]); I=np.eye(4); par=np.array([0,1,1,0]); chg=[(0,0),(1,0),(0,1),(1,1)]
def kr(*m):
  r=np.eye(1)
  for x in m: r=np.kron(r,x)
  return r
def op(x,k,n): return kr(*[P]*k,x,*[I]*(n-k-1))
def hop(i,j,n): return -sum(op(x,i,n).T@op(x,j,n)+op(x,j,n).T@op(x,i,n) for x in(a,b))
D=np.diag([0,0,0,1.])
# embedding of a two-site even operator M[(a c),(b e)] = E^ab (x) E^ce on sites p<q of n sites, as a linear map
def emb(p,q,n):
  lst=[]
  for A,B,C,E in itertools.product(range(4),repeat=4):
    if (par[A]+par[B]+par[C]+par[E])%2: continue
    if (chg[A][0]+chg[C][0],chg[A][1]+chg[C][1])!=(chg[B][0]+chg[E][0],chg[B][1]+chg[E][1]): continue
    e=np.zeros((4,4));e[A,B]=1; f=np.zeros((4,4));f[C,E]=1; od=(par[A]+par[B])%2
    lst.append((A*4+C,B*4+E,T(kr(*[I]*p,e,*[P if od else I]*(q-p-1),f,*[I]*(n-q-1)))))
  return lst
def embed(M,E): return sum(M[r,c]*X for r,c,X in E)
E2=emb(0,1,2); E3a=emb(0,2,3); E4a=emb(0,2,4); E4b=emb(1,3,4); 
gen=[(r,c) for r in range(16) for c in range(r+1,16) if (chg[r//4][0]+chg[r%4][0],chg[r//4][1]+chg[r%4][1])==(chg[c//4][0]+chg[c%4][0],chg[c//4][1]+chg[c%4][1])]
sw=np.zeros((16,16))                                          # fermionic exchange of two sites
for i in range(4):
  for j in range(4): sw[j*4+i,i*4+j]=-1 if par[i] and par[j] else 1
s=lambda x,y:x*Ly+y
def pair(p,q): return rho[p,q] if (p,q) in rho else sw@rho[q,p]@sw.T
one=lambda r,k:(np.einsum('abcb->ac',r.reshape(4,4,4,4)) if k==0 else np.einsum('abac->bc',r.reshape(4,4,4,4)))
T2=T(hop(0,1,2)+U*(op(D,0,2)+op(D,1,2)) if False else hop(0,1,2)+U*(kr(D,I)+kr(I,D))); T3=T(hop(0,1,3)); T4=T(hop(0,1,4)+hop(2,3,4))
top=[s(x,Ly-1) for x in range(Lx)]; bot=[s(x,0) for x in range(Lx)]; th=torch.zeros(Lx,len(gen),requires_grad=True)
r1=lambda i:one(pair(i,i+1),0) if (i,i+1) in rho else one(pair(i-1,i),1)
R2=[T(np.kron(r1(top[x]),r1(bot[x]))) for x in range(Lx)]
R3t=[T(np.kron(pair(top[x],top[x]-1),r1(bot[x]))) for x in range(Lx)]        # (i,k,j)
R3b=[T(np.kron(pair(bot[x],bot[x]+1),r1(top[x]))) for x in range(Lx)]        # (j,k,i)
R4=[T(np.kron(pair(top[x],top[x+1]),pair(bot[x],bot[x+1]))) for x in range(Lx-1)] # (i,i',j,j')
SW=T(sw)
def energy(th):
  V=[]; e=0.
  for x in range(Lx):
    K=torch.zeros(16,16)
    for k,(r,c) in enumerate(gen): K=K+th[x,k]*(torch.eye(256)[r*16+c].reshape(16,16)-torch.eye(256)[c*16+r].reshape(16,16))
    V.append(torch.linalg.matrix_exp(K))
  for x in range(Lx):
    v=V[x]; e=e+torch.sum(R2[x]*(v.T@T2@v).T); w=embed(v,E3a); e=e+torch.sum(R3t[x]*(w.T@T3@w).T); w=embed(SW@v@SW.T,E3a); e=e+torch.sum(R3b[x]*(w.T@T3@w).T)
    if x<Lx-1: w=embed(V[x],E4a)@embed(V[x+1],E4b); e=e+torch.sum(R4[x]*(w.T@T4@w).T)
  return e
e0=float(energy(torch.zeros(Lx,len(gen)))); opt=torch.optim.LBFGS([th],lr=.5,max_iter=60,line_search_fn='strong_wolfe')
with torch.no_grad(): th+=.01*torch.randn_like(th)
def cl(): opt.zero_grad(); e=energy(th); e.backward(); return e
for it in range(3): e=opt.step(cl); print('gain per site',(float(energy(th))-e0)/(Lx*Ly),'per cut bond',(float(energy(th))-e0)/Lx,flush=True)
print('gens',gen); print(np.round(th.detach().numpy()[Lx//2],3))
E
echo '$PY est/gate.py est/r84.npz' > ../jobs/00c.sh; sleep 20; cat ../logs/* | cut -c1-280; cd PRIVATE_REPO python3 compute/cores.py status | awk '{print $1,$3,$5,$6,$8}' | grep -i h3
~~~~

### 2026-12-23T08:43:59Z output

~~~~
Command was moved to the background (ID: b3kahe3n4) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
~~~~

### 2026-12-23T08:43:59Z message from the lead agent

~~~~
H3: good analysis; go ahead with the stationarity route as the main line.
Resources: the energy-bound agent now computes certified e_up(n) at n = 1, 15/16, 13/16, 3/4 and 1/2 on another machine and will write h13/bounds_density.json. It leaves its local core to you when idle; take a second core as soon as the ledger shows one (cores.py run --wait), 4 GiB in total. H12 is about to release the GPU: up to 5 GB is yours once nvidia-smi shows it free.
Inputs: the certified e_up(7/8) is now -0.685484795 (its own independent check pending; -0.682765673 and e_low = -0.85250429 were reproduced by an independent referee). A lower e_up from dressed strip seams is being tried.
Two warnings from the referee's report on h13 (folder hub/review-h13): the sum-of-squares checker multiplied coefficients before its overflow test and accepted a forged file, and it truncated non-integer coordinates. If you copied check_sos.py, fix both in your version.
Suggestions, unreviewed:
(1) After stationarity, add the local-minimality condition w(X*[H - mu N, X]) >= 0 for charged and neutral local X. It is a matrix inequality linear in w, so it enters as an extra positive block. Check first that the components really are ground states in that sense (stable under local perturbations at the same mu), not only stationary.
(2) Instead of a grid in mu alone, use concavity: the condition is linear in (w, mu w), so a certificate at one mu holds with an explicit error nearby.
(3) Decide early with a floating-point estimate at the best set whether 0.25 is within reach with e_up = -0.685, -0.70 and -0.72, and tell me those three numbers.
Send the first certified ceiling below 0.573 as soon as it exists.
~~~~

### 2026-12-23T08:44:02Z tool call: Bash (Check job logs, referee findings and GPU)

~~~~
cd WORK/; date; ls h3/logs; cat h3/logs/*.log | cut -c1-300; ls review-h13; grep -n -i "forg\|overflow\|non-integer\|truncat" review-h13/*.md | cut -c1-600 | head -20; /usr/lib/wsl/lib/nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv
~~~~

### 2026-12-23T08:44:03Z output

~~~~
Wed Dec 23 03:44:02 EST 2026
cat: 'h3/logs/*.log': No such file or directory
c33mod.py
chain.log
chain.sh
cluster33.log
cluster33.py
exploit.py
forged.npz
frac.py
mc.log
mc_sign.py
mps_ld.log
my_alg_test.py
my_mps.py
my_sos.log
my_sos.py
my_sos2.py
run.sh
sos2.log
states.log
states.py
their_sos.log
their_upper.log
ugrep: warning: review-h13/*.md: No such file or directory
memory.used [MiB], utilization.gpu [%]
7829 MiB, 100 %
~~~~

### 2026-12-23T08:44:05Z tool call: Bash (Read the referee's exploit files)

~~~~
cd WORK/; cat review-h13/exploit.py review-h13/frac.py; diff h13/lower/check_sos.py h3/cert/check_ceiling.py | head -5; grep -n "sab\|2\*\*3[14]\|int(o" h13/lower/check_sos.py | head -40
~~~~

### 2026-12-23T08:44:05Z output

~~~~
"""Forged certificate: operator coefficient c with c^2 = -7 mod 2^64.  check_sos.py multiplies coefficients in int64 (f=-w*ch*co*co), so the
square R^2 O^+O enters with the wrong sign.  A sound checker must reject; accepting proves a false bound."""
import numpy as np,json
c=1                                                           # Hensel lift of sqrt(-7) mod 2^64
for k in range(3,66):
  if (c*c+7)%(1<<k): c+=1<<(k-2)
  assert (c*c+7)%(1<<k)==0
c%=1<<64; c=min((x for x in(c,(1<<64)-c,(c+(1<<63))%(1<<64),((1<<64)-c+(1<<63))%(1<<64))),key=abs); 
if c>=1<<63: c-=1<<64
assert abs(c)<1<<63 and (c*c)%(1<<64)==(1<<64)-7; print('coefficient',c)
B=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8)
op=[[c,[[0,0,0,0],[1,0,0,0]]]]                                # O = c * n_up
bl=[dict(sector='n',irrep='A1',H=[[0,1]],ops=[0]) for _ in range(3)]
np.savez('forged.npz',meta=B(dict(U=8,n='7/8',blocks=bl,table=16)),ops=B(dict(n=[op])),lam=B([]),**{f'R{i}':np.array([[2**31-1]],np.int32) for i in range(3)})
import numpy as np,json
B=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8)
A=[[0,0,0,0.5],[0,1,0,0.5],[1,0,1,0.5],[1,1,0,0.5]]
np.savez('frac.npz',meta=B(dict(U=8,n='7/8',blocks=[],table=16)),ops=B({}),lam=B([[A,1<<20]]))
2,3c2,3
< """Exact check of a sum-of-squares lower bound on e(n), the ground-state energy per site of the infinite square-lattice
< Hubbard model H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id at density n.     usage: check_sos.py cert.npz
---
> """Exact check of a ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model
93:  n=len(ptr)-1; sab=0.; P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
105:            f=-w*ch[g]*co[a]*co[b]; sab+=abs(f)*(abs(float(Xh[i,j]))+2.**30)*64
108:  return sab
146:ops=json.loads(bytes(z['ops']).decode()); sab=0.; nsq=0
164:  if R.shape[1]!=len(O) or abs(R).max(initial=0)>=2**31: fail('R shape')
165:  R1=R>>15; R0=R-(R1<<15); f=lambda A,B:(A.astype(float).T@B.astype(float)); assert R.shape[0]*2**34<2**53            # exact products in double precision
171:  sab+=r; nsq+=R.shape[0]
172:if sab>=2.0**62: fail('integer range')
182:  sab+=abs(int(v))*(1+abs(U))*2.**13                          # at most 8 (x 2) terms per site and 10 sites, 64 contraction patterns each
190:if sab>=2.0**62: fail('integer range')
~~~~

### 2026-12-23T08:44:15Z tool call: Bash (Harden the checker against the referee's exploits)

~~~~
cd WORK/h3/cert; python3 - <<'E'
s=open('check_ceiling.py').read()
s=s.replace("""def orb(s,x,y):
  if not(s in(0,1)""","""isint=lambda v: type(v) is int
def orb(s,x,y):
  if not(isint(s) and isint(x) and isint(y) and s in(0,1)""")
s=s.replace("def mono(m): return ","""def mono(m):
  if any(len(o)!=4 or not isint(o[0]) or o[0] not in(0,1) for o in m): fail('operator format')
  return """)
s=s.replace("len(m)>6 or not isinstance(c,int): fail('operator format')","len(m)>6 or not isint(c) or abs(c)>1024: fail('operator format')   # small integers, so no product below overflows before the range test")
s=s.replace("    v=int(v); sab+=","    if not isint(v) or abs(v)>=1<<45: fail('multiplier')\n    sab+=")
s=s.replace("if not isinstance(U,int) or lam<=0: fail('format')","if not isint(U) or abs(U)>64 or lam<=0 or not(16<=int(meta.get('table',23))<=25): fail('format')")
s=s.replace("if len(set(gs))!=len(gs) or 0 not in gs or any(abs(c)!=1 for c in ch.values())","if len(set(gs))!=len(gs) or 0 not in gs or any(not isint(g) or not 0<=g<8 for g in gs) or any(not isint(c) or abs(c)!=1 for c in ch.values())")
open('check_ceiling.py','w').write(s)
E
grep -n "isint" check_ceiling.py | head; ls ../logs
~~~~

### 2026-12-23T08:44:15Z output

~~~~
23:isint=lambda v: type(v) is int
25:  if not(isint(s) and isint(x) and isint(y) and s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
145:  if any(len(o)!=4 or not isint(o[0]) or o[0] not in(0,1) for o in m): fail('operator format')
158:  if not isint(U) or abs(U)>64 or lam<=0 or not(16<=int(meta.get('table',23))<=25): fail('format')
168:    if len(set(gs))!=len(gs) or 0 not in gs or any(not isint(g) or not 0<=g<8 for g in gs) or any(not isint(c) or abs(c)!=1 for c in ch.values()): fail('character')
176:        if [o[0] for o in m]!=sorted(o[0] for o in m) or len(m)>6 or not isint(c) or abs(c)>1024: fail('operator format')   # small integers, so no product below overflows before the range test
204:    if not isint(v) or abs(v)>=1<<45: fail('multiplier')
~~~~

### 2026-12-23T08:44:20Z tool call: Bash (Wait for a core)

~~~~
sleep 90; cd PRIVATE_REPO python3 compute/cores.py status | awk '{print $1,$3,$5,$6,$8}' ; ls WORK/h3/logs; uptime
~~~~

### 2026-12-23T08:45:53Z output

~~~~
core use%   
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
8 2+1   
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free 1 CPUs 8) 
 03:45:53 up 18 days, 14:41,  6 users,  load average: 16.70, 18.45, 19.75
~~~~

### 2026-12-23T08:45:57Z tool call: Bash (Start second runner and check)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T08:46:49Z output

~~~~
[line removed: private text]
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v',
stationarity relations 65 neutral 21 skipped 1613
setup (8594, 1201) 48313
s K n mu 1.7 lam 1.5 primal -1.14656 lb -1.14486 n 0.8299 A 0.2434 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 6
s K n mu 1.7 lam 2.5 primal -1.42854 lb -1.42795 n 0.8014 A 0.3172 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.0e-04 t 2
exit 0
E -20.937721707566926 per site -0.6543038033614664 traces 0.9999999999999991 1.0000000000000004 t 6.982915639877319
exit 0
WORK/h3/est/gate.py:52: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /__w/pytorch/pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:820.)
  for it in range(3): e=opt.step(cl); print('gain per site',(float(energy(th))-e0)/(Lx*Ly),'per cut bond',(float(energy(th))-e0)/Lx,flush=True)
gain per site -0.014372938202509178 per cut bond -0.05749175281003671
gain per site -0.014372938202509178 per cut bond -0.05749175281003671
gain per site -0.014372938202509178 per cut bond -0.05749175281003671
gens [(1, 4), (2, 8), (3, 6), (3, 9), (3, 12), (6, 9), (6, 12), (7, 13), (9, 12), (11, 14)]
[-0.004 -0.004  0.08  -0.08   0.001 -0.    -0.082  0.001  0.082  0.001]
exit 0
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v',
stationarity relations 65 neutral 21 skipped 1613
setup (8594, 1201) 48313
s K n mu 1.7 lam 1.5 primal -1.14656 lb -1.14486 n 0.8299 A 0.2434 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 3
[line removed: private text]
[line removed: private text]
[line removed: private text]
~~~~

### 2026-12-23T08:46:53Z tool call: Bash (Read family comparison)

~~~~
sleep 100;  cat WORK/h3/logs/01.log | grep "stationarity\|A<=" | cut -c1-250
~~~~

### 2026-12-23T08:48:33Z output

~~~~
stationarity relations 65 neutral 21 skipped 1613
s K n mu 1.7 lam 1.5 primal -1.14656 lb -1.14486 n 0.8299 A 0.2434 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 3
s K n mu 1.7 lam 2.5 primal -1.42854 lb -1.42795 n 0.8014 A 0.3172 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.0e-04 t 2
stationarity relations 68 neutral 21 skipped 3052
s3 K n mu 1.7 lam 1.5 primal -1.14704 lb -1.14497 n 0.8283 A 0.2438 A<= -0.683:0.3080 -0.7:0.2966 -0.72:0.2833 pr 2.0e-04 t 8
s3 K n mu 1.7 lam 2.5 primal -1.42910 lb -1.42807 n 0.8006 A 0.3173 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.4e-04 t 7
~~~~

### 2026-12-23T08:48:40Z tool call: Bash (Read family comparison)

~~~~
sleep 110;  cat WORK/h3/logs/0[123].log | grep "relations\|A<=" | cut -c1-250 | tail -n +7; /usr/lib/wsl/lib/nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv
~~~~

### 2026-12-23T08:50:31Z output

~~~~
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
stationarity relations 65 neutral 21 skipped 1613
s K h mu 1.7 lam 1.5 primal -1.14656 lb -1.14486 n 0.8299 A 0.2434 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 5
s K h mu 1.7 lam 2.5 primal -1.42711 lb -1.42602 n 0.8038 A 0.3096 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.2e-04 t 7
stationarity relations 65 neutral 21 skipped 1613
s K H mu 1.7 lam 1.5 primal -1.14656 lb -1.14487 n 0.8299 A 0.2433 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 4
s K H mu 1.7 lam 2.5 primal -1.42461 lb -1.42349 n 0.8048 A 0.3060 A<= -0.683:0.2962 -0.7:0.2894 -0.72:0.2814 pr 1.3e-04 t 6
stationarity relations 69 neutral 21 skipped 1613
s K p mu 1.7 lam 1.5 primal -1.20303 lb -1.20102 n 0.8368 A 0.3026 A<= -0.683:0.3453 -0.7:0.3340 -0.72:0.3207 pr 1.3e-04 t 3
s K p mu 1.7 lam 2.5 primal -1.54997 lb -1.54949 n 0.8223 A 0.3871 A<= -0.683:0.3466 -0.7:0.3398 -0.72:0.3318 pr 5.1e-05 t 4
stationarity relations 69 neutral 21 skipped 1613
s K pv mu 1.7 lam 1.5 primal -1.20303 lb -1.20102 n 0.8368 A 0.3026 A<= -0.683:0.3453 -0.7:0.3340 -0.72:0.3207 pr 1.3e-04 t 9
s K pv mu 1.7 lam 2.5 primal -1.54997 lb -1.54949 n 0.8223 A 0.3871 A<= -0.683:0.3466 -0.7:0.3398 -0.72:0.3318 pr 5.1e-05 t 6
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
stationarity relations 95 neutral 29 skipped 3473
m K n mu 1.7 lam 1.5 primal -1.13062 lb -1.12998 n 0.8324 A 0.2391 A<= -0.683:0.2980 -0.7:0.2867 -0.72:0.2733 pr 1.2e-04 t 23
m K n mu 1.7 lam 2.5 primal -1.40628 lb -1.40582 n 0.8022 A 0.3087 A<= -0.683:0.2891 -0.7:0.2823 -0.72:0.2743 pr 1.1e-04 t 10
memory.used [MiB], utilization.gpu [%]
9017 MiB, 100 %
~~~~

### 2026-12-23T08:50:40Z tool call: Bash (Fix shared temporary names and requeue the tests)

~~~~
cd WORK/h3; sed -i "s|f=f'{D}/{tag}'; r=subprocess|tag=f'{tag}_{os.getpid()}'; f=f'{D}/{tag}'; r=subprocess|" sdp/sos.py; sed -i "s|tr=np.fromfile(f,dtype=np.int32).reshape(-1,5)|tr=P['tr']|; s|mons=\[\]\$|P_tr=np.fromfile(f+'.bin',dtype=np.int32).reshape(-1,5); os.remove(f+'.bin'); mons=[]|; s|cache={},com={}); return P|cache={},com={},tr=P_tr); return P|" sdp/sos.py; grep -n "P_tr\|P\['tr'\]\|getpid" sdp/sos.py; grep -B3 -A12 Trace logs/02.log logs/03.log | cut -c1-200 | tail -30; grep "A<=" logs/01.log | cut -c1-220; ls jobs
cat > jobs/04.sh <<'E'
$PY -u sdp/test3.py sD,sE,sDE,sT n "(2.5,)" 1.7
E
cat > jobs/05.sh <<'E'
$PY -u sdp/test3.py s h,H,p,pv "(2.5,)" 1.7
$PY -u sdp/test3.py sDE p,pv "(2.5,)" 1.7
E
cat > jobs/06.sh <<'E'
$PY -u sdp/test3.py sq,sc,s5,s2 n "(2.5,)" 1.7
E
~~~~

### 2026-12-23T08:50:40Z output

~~~~
138:  tag=f'{tag}_{os.getpid()}'; f=f'{D}/{tag}'; r=subprocess.run([BIN,f+'.bin',f+'.rel',f+'.mon'],input='\n'.join(txt)+'\n',capture_output=True,text=True)
140:  P_tr=np.fromfile(f+'.bin',dtype=np.int32).reshape(-1,5); os.remove(f+'.bin'); mons=[]
160:  P=dict(blocks=bl,mons=mons,full=full,free=free,tag=tag,U=U,idx={k:i for i,k in enumerate(mons)},cache={},com={},tr=P_tr); return P
194:  tr=P['tr']; part=tr[:,0]//100000; bid=tr[:,0]%100000; blocks=[]
logs/02.log-setup (8654, 1205) 49428
logs/02.log-s K pv mu 1.7 lam 1.5 primal -1.20303 lb -1.20102 n 0.8368 A 0.3026 A<= -0.683:0.3453 -0.7:0.3340 -0.72:0.3207 pr 1.3e-04 t 9
logs/02.log-s K pv mu 1.7 lam 2.5 primal -1.54997 lb -1.54949 n 0.8223 A 0.3871 A<= -0.683:0.3466 -0.7:0.3398 -0.72:0.3318 pr 5.1e-05 t 6
logs/02.log:Traceback (most recent call last):
logs/02.log-  File "WORK/h3/sdp/sos.py", line 127, in <genexpr>
logs/02.log-    q0=min(opch(p) for p in ps)
logs/02.log-           ^^^^^^^
logs/02.log-  File "WORK/h3/sdp/sos.py", line 86, in opch
logs/02.log-    return charge(next(iter(canonp(ps)))) 
logs/02.log-                  ^^^^^^^^^^^^^^^^^^^^^^
logs/02.log-StopIteration
logs/02.log-
logs/02.log-The above exception was the direct cause of the following exception:
logs/02.log-
logs/02.log:Traceback (most recent call last):
logs/02.log-  File "WORK/h3/sdp/test3.py", line 15, in <module>
logs/02.log-    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); i
logs/02.log-      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
logs/02.log-  File "WORK/h3/sdp/sos.py", line 127, in make
logs/02.log-    q0=min(opch(p) for p in ps)
logs/02.log-       ^^^^^^^^^^^^^^^^^^^^^^^^
logs/02.log-RuntimeError: generator raised StopIteration
logs/02.log-exit 1
s K n mu 1.7 lam 1.5 primal -1.14656 lb -1.14486 n 0.8299 A 0.2434 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 3
s K n mu 1.7 lam 2.5 primal -1.42854 lb -1.42795 n 0.8014 A 0.3172 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.0e-04 t 2
s3 K n mu 1.7 lam 1.5 primal -1.14704 lb -1.14497 n 0.8283 A 0.2438 A<= -0.683:0.3080 -0.7:0.2966 -0.72:0.2833 pr 2.0e-04 t 8
s3 K n mu 1.7 lam 2.5 primal -1.42910 lb -1.42807 n 0.8006 A 0.3173 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.4e-04 t 7
~~~~

### 2026-12-23T08:50:47Z tool call: Bash (Drop zero operators and check reruns)

~~~~
cd WORK/h3; sed -i "s|  for kind,secs in((0,sectors),(1,Ksec)):\$|  for kind,secs in((0,sectors),(1,Ksec)):\n    secs={nm:[p for p in ps if canonp(p)] for nm,ps in secs.items()}|" sdp/sos.py; sed -n 122,130p sdp/sos.py; sleep 75; for i in 04 05 06; do echo $i; grep "relations\|A<=\|Error" logs/$i.log | cut -c1-220; done
~~~~

### 2026-12-23T08:52:02Z output

~~~~
def make(sectors,tag,Ksec={},U=8,verbose=True):
  """sectors {name:[poly]} moment blocks; Ksec the operators X of the ground-state conditions w(X^+[H-mu N,X])>=0"""
  t0=time.time(); bl=[]
  for kind,secs in((0,sectors),(1,Ksec)):
    secs={nm:[p for p in ps if canonp(p)] for nm,ps in secs.items()}
    for nm,ps in secs.items():
      q0=min(opch(p) for p in ps)
      for ir in IR:
        r=orbits(ps,ir,q0)
04
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
RuntimeError: generator raised StopIteration
05
stationarity relations 65 neutral 21 skipped 1613
s K h mu 1.7 lam 2.5 primal -1.42784 lb -1.42620 n 0.8043 A 0.3091 A<= -0.683:0.2973 -0.7:0.2905 -0.72:0.2825 pr 1.4e-04 t 3
stationarity relations 65 neutral 21 skipped 1613
s K H mu 1.7 lam 2.5 primal -1.42524 lb -1.42363 n 0.8050 A 0.3056 A<= -0.683:0.2963 -0.7:0.2895 -0.72:0.2815 pr 1.4e-04 t 5
stationarity relations 69 neutral 21 skipped 1613
s K p mu 1.7 lam 2.5 primal -1.55238 lb -1.55001 n 0.8221 A 0.3867 A<= -0.683:0.3468 -0.7:0.3400 -0.72:0.3320 pr 1.5e-04 t 6
stationarity relations 69 neutral 21 skipped 1613
s K pv mu 1.7 lam 2.5 primal -1.55238 lb -1.55001 n 0.8221 A 0.3867 A<= -0.683:0.3468 -0.7:0.3400 -0.72:0.3320 pr 1.5e-04 t 8
stationarity relations 125 neutral 45 skipped 1657
sDE K p mu 1.7 lam 2.5 primal -1.55041 lb -1.54856 n 0.8220 A 0.3873 A<= -0.683:0.3462 -0.7:0.3394 -0.72:0.3314 pr 1.3e-04 t 9
stationarity relations 125 neutral 45 skipped 1657
sDE K pv mu 1.7 lam 2.5 primal -1.55041 lb -1.54856 n 0.8220 A 0.3873 A<= -0.683:0.3462 -0.7:0.3394 -0.72:0.3314 pr 1.3e-04 t 8
06
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
RuntimeError: generator raised StopIteration
~~~~

### 2026-12-23T08:52:20Z tool call: Bash (Fix handling of relations with moments outside the blocks)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('sdp/sos.py').read()
a="""    s.lu=sl.splu(N+1e-12*sp.identity(s.nz,format='csc')"""
b="""    un=np.asarray(N.diagonal())<1e-10; s.keep=None       # moments that occur in no block: rows of B that use them carry no information
    if Bm is not None and Bm.shape[0]:
      s.keep=np.asarray(abs(Bm)[:,un].sum(1)).ravel()<1e-12
      if not s.keep.all(): print('relations dropped (moments outside the blocks)',int((~s.keep).sum()),flush=True)
      Bm=Bm[np.nonzero(s.keep)[0]]; Bb=Bb[s.keep]
    N=N+sp.diags(un*1.)
    s.lu=sl.splu(N+1e-11*sp.identity(s.nz,format='csc')"""
assert a in s; s=s.replace(a,b)
a="s.K=np.linalg.pinv(s.B@s.NB,rcond=1e-10,hermitian=True)"
assert a in s; s=s.replace(a,"M=s.B@s.NB; ev=np.linalg.eigvalsh(M); s.K=np.linalg.pinv(M,rcond=1e-10,hermitian=True); print('relation matrix eigenvalues',ev[0],ev[ev>1e-10*ev[-1]][0],ev[-1],'null',int((ev<1e-10*ev[-1]).sum()),flush=True)")
open('sdp/sos.py','w').write(s)
E
cat > jobs/07.sh <<'E'
$PY -u sdp/test3.py s n,h,H,p,pv "(2.5,)" 1.7
$PY -u sdp/test3.py sDE n,p,pv "(2.5,)" 1.7
E
cat > jobs/08.sh <<'E'
$PY -u sdp/test3.py sD,sE,sT,sq,sc,s5,s2,m2 n "(2.5,)" 1.7
E
sleep 60;for i in 07 08; do echo $i; grep "relation\|A<=\|Error" logs/$i.log | cut -c1-220; done
~~~~

### 2026-12-23T08:53:20Z output

~~~~
07
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -3.566647712072273e-14 2.0510615153782568 283.20616412043057 null 5
s K n mu 1.7 lam 2.5 primal -1.42937 lb -1.42813 n 0.8017 A 0.3169 A<= -0.683:0.2981 -0.7:0.2913 -0.72:0.2833 pr 1.3e-04 t 5
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -1.0570340837128202e-14 2.048306526575761 283.19859958336235 null 5
s K h mu 1.7 lam 2.5 primal -1.42784 lb -1.42620 n 0.8043 A 0.3091 A<= -0.683:0.2973 -0.7:0.2905 -0.72:0.2825 pr 1.4e-04 t 6
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -2.7738609041173113e-14 2.045666446672766 279.42273004679737 null 5
s K H mu 1.7 lam 2.5 primal -1.42524 lb -1.42363 n 0.8050 A 0.3056 A<= -0.683:0.2963 -0.7:0.2895 -0.72:0.2815 pr 1.4e-04 t 6
stationarity relations 69 neutral 21 skipped 1613
relations dropped (moments outside the blocks) 2
relation matrix eigenvalues -2.2779541192604692e-15 2.03739939616979 6084.247379206885 null 5
s K p mu 1.7 lam 2.5 primal -1.42937 lb -1.42813 n 0.8017 A 0.3169 A<= -0.683:0.2981 -0.7:0.2913 -0.72:0.2833 pr 1.3e-04 t 2
stationarity relations 69 neutral 21 skipped 1613
relations dropped (moments outside the blocks) 2
relation matrix eigenvalues -2.4013500247418127e-14 2.028060686110756 1917.125087696808 null 5
s K pv mu 1.7 lam 2.5 primal -1.42937 lb -1.42813 n 0.8017 A 0.3169 A<= -0.683:0.2981 -0.7:0.2913 -0.72:0.2833 pr 1.3e-04 t 4
stationarity relations 125 neutral 45 skipped 1657
relation matrix eigenvalues -0.01137847431717997 497532281664.2891 31050054887204.56 null 115
sDE K n mu 1.7 lam 2.5 primal -1.55041 lb -1.54856 n 0.8220 A 0.3873 A<= -0.683:0.3462 -0.7:0.3394 -0.72:0.3314 pr 1.3e-04 t 7
stationarity relations 125 neutral 45 skipped 1657
relation matrix eigenvalues -0.003303488640211171 497532281663.9432 31050054887204.598 null 115
sDE K p mu 1.7 lam 2.5 primal -1.55041 lb -1.54856 n 0.8220 A 0.3873 A<= -0.683:0.3462 -0.7:0.3394 -0.72:0.3314 pr 1.3e-04 t 6
08
stationarity relations 89 neutral 30 skipped 1652
relation matrix eigenvalues -0.0017678594953003035 19199998411092.93 28799917681090.637 null 82
sD K n mu 1.7 lam 2.5 primal -1.55134 lb -1.54952 n 0.8222 A 0.3870 A<= -0.683:0.3466 -0.7:0.3398 -0.72:0.3318 pr 1.3e-04 t 3
stationarity relations 97 neutral 35 skipped 1655
relation matrix eigenvalues -0.0024028350932824003 899999925945.7239 28799997616898.594 null 88
sE K n mu 1.7 lam 2.5 primal -1.55189 lb -1.54985 n 0.8220 A 0.3870 A<= -0.683:0.3467 -0.7:0.3399 -0.72:0.3319 pr 1.4e-04 t 3
stationarity relations 125 neutral 45 skipped 1657
relation matrix eigenvalues -5.942049208951763e-14 1.5425218339192621 332.0620994511474 null 17
sT K n mu 1.7 lam 2.5 primal -1.42370 lb -1.42176 n 0.8026 A 0.3116 A<= -0.683:0.2955 -0.7:0.2887 -0.72:0.2807 pr 1.5e-04 t 3
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -1.618746727456177e-14 1.9984501556721153 283.0349706214082 null 5
sq K n mu 1.7 lam 2.5 primal -1.42936 lb -1.42813 n 0.8017 A 0.3169 A<= -0.683:0.2981 -0.7:0.2913 -0.72:0.2833 pr 1.3e-04 t 7
stationarity relations 73 neutral 21 skipped 2132
relation matrix eigenvalues -1.6097984298530237e-14 1.642159386432673 283.0296799542165 null 5
sc K n mu 1.7 lam 2.5 primal -1.42328 lb -1.42158 n 0.7999 A 0.3150 A<= -0.683:0.2954 -0.7:0.2886 -0.72:0.2806 pr 1.4e-04 t 4
stationarity relations 66 neutral 21 skipped 1666
relation matrix eigenvalues -2.1653909196862818e-14 1.9721248369610438 283.05333529484517 null 5
s5 K n mu 1.7 lam 2.5 primal -1.42915 lb -1.42789 n 0.8014 A 0.3167 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.3e-04 t 5
stationarity relations 139 neutral 52 skipped 4185
relation matrix eigenvalues -8.015301175891535e-14 1.517062034569585 863.9339767965464 null 22
s2 K n mu 1.7 lam 2.5 primal -1.41902 lb -1.41680 n 0.8025 A 0.3137 A<= -0.683:0.2935 -0.7:0.2867 -0.72:0.2787 pr 1.4e-04 t 11
~~~~

### 2026-12-23T08:53:30Z tool call: Bash (Use a proximal regularisation for unseen moment combinations)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('sdp/sos.py').read()
i=s.index("    un=np.asarray(N.diagonal())"); j=s.index("    s.lu=sl.splu(N+1e-11")
s=s[:i]+"    s.reg=1e-6                                             # proximal term: moment combinations that occur in no block stay free\n"+s[j:]
s=s.replace("s.lu=sl.splu(N+1e-11*sp.identity","s.lu=sl.splu(N+s.reg*sp.identity")
s=s.replace("y=s.lu.solve(At(S-b0+X/sig)-c/sig)","y=s.lu.solve(At(S-b0+X/sig)-c/sig+s.reg*z)")
open('sdp/sos.py','w').write(s)
E
cat > jobs/09.sh <<'E'
$PY -u sdp/test3.py sD,sE,sDE n "(2.5,)" 1.7
$PY -u sdp/test3.py sDE p,pv "(2.5,)" 1.7
$PY -u sdp/test3.py s p "(2.5,)" 1.7
E
sleep 45;for i in 08 09; do echo $i; grep "A<=\|eigenv\|Error" logs/$i.log | cut -c1-220|tail -12; done
~~~~

### 2026-12-23T08:54:15Z output

~~~~
08
relation matrix eigenvalues -5.942049208951763e-14 1.5425218339192621 332.0620994511474 null 17
sT K n mu 1.7 lam 2.5 primal -1.42370 lb -1.42176 n 0.8026 A 0.3116 A<= -0.683:0.2955 -0.7:0.2887 -0.72:0.2807 pr 1.5e-04 t 3
relation matrix eigenvalues -1.618746727456177e-14 1.9984501556721153 283.0349706214082 null 5
sq K n mu 1.7 lam 2.5 primal -1.42936 lb -1.42813 n 0.8017 A 0.3169 A<= -0.683:0.2981 -0.7:0.2913 -0.72:0.2833 pr 1.3e-04 t 7
relation matrix eigenvalues -1.6097984298530237e-14 1.642159386432673 283.0296799542165 null 5
sc K n mu 1.7 lam 2.5 primal -1.42328 lb -1.42158 n 0.7999 A 0.3150 A<= -0.683:0.2954 -0.7:0.2886 -0.72:0.2806 pr 1.4e-04 t 4
relation matrix eigenvalues -2.1653909196862818e-14 1.9721248369610438 283.05333529484517 null 5
s5 K n mu 1.7 lam 2.5 primal -1.42915 lb -1.42789 n 0.8014 A 0.3167 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.3e-04 t 5
relation matrix eigenvalues -8.015301175891535e-14 1.517062034569585 863.9339767965464 null 22
s2 K n mu 1.7 lam 2.5 primal -1.41902 lb -1.41680 n 0.8025 A 0.3137 A<= -0.683:0.2935 -0.7:0.2867 -0.72:0.2787 pr 1.4e-04 t 11
relation matrix eigenvalues -1.2950488324197852e-13 1.3076825806609984 1791.659592539603 null 43
m2 K n mu 1.7 lam 2.5 primal -1.41571 lb -1.41244 n 0.8041 A 0.3118 A<= -0.683:0.2918 -0.7:0.2850 -0.72:0.2770 pr 2.0e-04 t 26
09
relation matrix eigenvalues -2.362247603406949e-08 1.9326053148367677 288000140.5269224 null 11
sD K n mu 1.7 lam 2.5 primal -1.42938 lb -1.42812 n 0.8016 A 0.3169 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.3e-04 t 9
relation matrix eigenvalues -3.6151864282944806e-08 1.8852564904734517 288000120.2590244 null 11
sE K n mu 1.7 lam 2.5 primal -1.42859 lb -1.42696 n 0.8019 A 0.3160 A<= -0.683:0.2976 -0.7:0.2908 -0.72:0.2828 pr 1.3e-04 t 9
relation matrix eigenvalues -4.361031823200673e-08 1.7164660507589697 310500177.9564513 null 17
sDE K n mu 1.7 lam 2.5 primal -1.42761 lb -1.42590 n 0.8020 A 0.3148 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 11
~~~~

### 2026-12-23T08:54:46Z tool call: Bash (Scan the assumed chemical potential at fixed density)

~~~~
cd WORK/h3; grep "A<=" logs/09.log | tail -3 | cut -c1-200; cat > sdp/scan.py <<'E'
from test3 import *
# fixed density, stationarity at a given mu: ceiling at energy eu
w=sys.argv[1]; lams=eval(sys.argv[2]); mus=eval(sys.argv[3]); k=sys.argv[4] if len(sys.argv)>4 else 'n'
P=make(family(**F[w]),'n_'+w,Kset(k),verbose=False); S=None
for mu in mus:
  B=assemble(P,n=7/8,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb)
  for lam in lams:
    c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); r=S.run(c,c0,iters=700,verbose=0,polish=((3.,100),(3.,150)))
    print(f"{w} {k} mu {mu} lam {lam} primal {r['primal']:.5f} lb {r['lb']:.5f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-r["lb"])/lam if lam else 9:.4f}' for eu in(-.6855,-.70,-.72))+f" pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
E
echo '$PY -u sdp/scan.py s "(1.5,2.5)" "(1.7,.5,1.,1.4,2.,2.5,3.)"' > jobs/10.sh; sleep 80; grep "A<=" logs/10.log
~~~~

### 2026-12-23T08:56:06Z output

~~~~
sDE K n mu 1.7 lam 2.5 primal -1.42761 lb -1.42590 n 0.8020 A 0.3148 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 11
sDE K p mu 1.7 lam 2.5 primal -1.42761 lb -1.42590 n 0.8020 A 0.3148 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 6
sDE K pv mu 1.7 lam 2.5 primal -1.42761 lb -1.42590 n 0.8020 A 0.3148 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 8
s n mu 1.7 lam 1.5 primal -1.13721 lb -1.13564 A 0.2294 A<= -0.6855:0.3001 -0.7:0.2904 -0.72:0.2771 pr 1.4e-04 t 3
s n mu 1.7 lam 2.5 primal -1.39745 lb -1.39652 A 0.2880 A<= -0.6855:0.2844 -0.7:0.2786 -0.72:0.2706 pr 7.4e-05 t 5
s n mu 0.5 lam 1.5 primal -1.11989 lb -1.11532 A 0.2043 A<= -0.6855:0.2865 -0.7:0.2769 -0.72:0.2635 pr 2.3e-04 t 4
s n mu 0.5 lam 2.5 primal -1.34303 lb -1.34297 A 0.2470 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 pr 5.7e-05 t 4
s n mu 1.0 lam 1.5 primal -1.13894 lb -1.13531 A 0.2252 A<= -0.6855:0.2999 -0.7:0.2902 -0.72:0.2769 pr 2.0e-04 t 4
s n mu 1.0 lam 2.5 primal -1.38546 lb -1.38454 A 0.2688 A<= -0.6855:0.2796 -0.7:0.2738 -0.72:0.2658 pr 6.6e-05 t 2
s n mu 1.4 lam 1.5 primal -1.14078 lb -1.13857 A 0.2300 A<= -0.6855:0.3020 -0.7:0.2924 -0.72:0.2790 pr 1.5e-04 t 2
s n mu 1.4 lam 2.5 primal -1.39679 lb -1.39580 A 0.2797 A<= -0.6855:0.2841 -0.7:0.2783 -0.72:0.2703 pr 7.7e-05 t 2
s n mu 2.0 lam 1.5 primal -1.13159 lb -1.12999 A 0.2270 A<= -0.6855:0.2963 -0.7:0.2867 -0.72:0.2733 pr 1.4e-04 t 2
s n mu 2.0 lam 2.5 primal -1.39578 lb -1.39555 A 0.2976 A<= -0.6855:0.2840 -0.7:0.2782 -0.72:0.2702 pr 8.1e-05 t 2
s n mu 2.5 lam 1.5 primal -1.12119 lb -1.11934 A 0.2226 A<= -0.6855:0.2892 -0.7:0.2796 -0.72:0.2662 pr 1.8e-04 t 3
s n mu 2.5 lam 2.5 primal -1.39155 lb -1.39236 A 0.3130 A<= -0.6855:0.2827 -0.7:0.2769 -0.72:0.2689 pr 9.9e-05 t 4
s n mu 3.0 lam 1.5 primal -1.10998 lb -1.10784 A 0.2173 A<= -0.6855:0.2816 -0.7:0.2719 -0.72:0.2586 pr 2.0e-04 t 5
s n mu 3.0 lam 2.5 primal -1.38267 lb -1.38133 A 0.3211 A<= -0.6855:0.2783 -0.7:0.2725 -0.72:0.2645 pr 1.2e-04 t 5
~~~~

### 2026-12-23T08:56:36Z tool call: Bash (Compare operator families for the ceiling)

~~~~
cd WORK/h3; cat > sdp/fam.py <<'E'
from sos import *
from test3 import Kset
# operator-family comparison at fixed density 7/8, mu 1.7, lambda 2.5 (floating point).   fam.py "[(name,dict(...),K),...]"
def one_(name,kw,k='n',mu=1.7,lam=2.5,it=600,gpu=False,n=7/8,ret=False):
  t0=time.time(); import io,contextlib
  with contextlib.redirect_stdout(io.StringIO()) as g:
    P=make(family(**kw),'f_'+name,Kset(k) if isinstance(k,str) else k); B=assemble(P,n=n,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250)
    c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); r=S.run(c,c0,iters=it,verbose=0,polish=((3.,100),(3.,150)))
  print(f"{name} {kw} K {k} mu {mu} lam {lam} lb {r['lb']:.5f} dual {r['dual']:.5f} primal {r['primal']:.5f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-r["lb"])/lam:.4f}' for eu in(-.6855,-.70,-.72))+f" | dual {(-.6855-r['dual'])/lam:.4f} maxblock {max(b[2] for b in B['blocks'])} mom {S.nz} rel {len(mo)} pr {r['pr']:.1e} dr {r['dr']:.1e} t {time.time()-t0:.0f}",flush=True)
  if ret: return P,B,S,r,mo
if __name__=='__main__':
  for a in eval(sys.argv[1]): one_(*a)
E
cat > jobs/11.sh <<'E'
$PY -u sdp/fam.py "[('b0',dict(R1=4,Ecs=((0,3),(1,2)),R2=2)),('b13',dict(R1=4,Ecs=((0,3),(1,3)),R2=2)),('b05',dict(R1=6,Ecs=((0,5),(1,2)),R2=2)),('b22',dict(R1=4,Ecs=((0,3),(1,2),(2,2)),R2=2)),('b14',dict(R1=5,Ecs=((0,4),(1,4)),R2=2)),('l',dict(R1=5,Ecs=((0,5),(1,3),(2,2)),R2=3))]"
E
cat > jobs/12.sh <<'E'
$PY -u sdp/fam.py "[('c12',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((1,2),))),('c13',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((0,3),(1,3),(2,1)))),('T',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),))),('T2',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,2),),TEs=((1,2),),ED0s=((1,2),),ED1s=((1,2),))),('e5',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEcs=((1,2),))),('q',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,quarts=((1,3),(2,2))))]"
E
python3 cores.py status | grep -i "h3\|free"; sleep 60; cat logs/11.log logs/12.log | cut -c1-330
~~~~

### 2026-12-23T08:57:39Z output

~~~~
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
b0 {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.39749 dual -1.39725 primal -1.40045 A 0.2887 A<= -0.6855:0.2848 -0.7:0.2790 -0.72:0.2710 | dual 0.2847 maxblock 80 mom 1200 rel 65 pr 1.9e-04 dr 2.4e-06 t 4
b13 {'R1': 4, 'Ecs': ((0, 3), (1, 3)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.37937 dual -1.37878 primal -1.38077 A 0.2808 A<= -0.6855:0.2775 -0.7:0.2717 -0.72:0.2637 | dual 0.2773 maxblock 140 mom 2204 rel 75 pr 1.6e-04 dr 4.4e-06 t 14
b05 {'R1': 6, 'Ecs': ((0, 5), (1, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.39193 dual -1.39139 primal -1.39463 A 0.2865 A<= -0.6855:0.2826 -0.7:0.2768 -0.72:0.2688 | dual 0.2824 maxblock 120 mom 1662 rel 106 pr 1.9e-04 dr 5.0e-06 t 9
c12 {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'cccs': ((1, 2),)} K n mu 1.7 lam 2.5 lb -1.38933 dual -1.38906 primal -1.39308 A 0.2862 A<= -0.6855:0.2815 -0.7:0.2757 -0.72:0.2677 | dual 0.2814 maxblock 96 mom 1641 rel 73 pr 2.2e-04 dr 2.2e-06 t 8
c13 {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'cccs': ((0, 3), (1, 3), (2, 1))} K n mu 1.7 lam 2.5 lb -1.38662 dual -1.38595 primal -1.38971 A 0.2841 A<= -0.6855:0.2804 -0.7:0.2746 -0.72:0.2666 | dual 0.2802 maxblock 128 mom 3050 rel 90 pr 2.0e-04 dr 4.7e-06 t 16
T {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K n mu 1.7 lam 2.5 lb -1.39072 dual -1.39035 primal -1.39378 A 0.2841 A<= -0.6855:0.2821 -0.7:0.2763 -0.72:0.2683 | dual 0.2819 maxblock 80 mom 1316 rel 125 pr 2.0e-04 dr 3.4e-06 t 8
T2 {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEs': ((1, 2),), 'TEs': ((1, 2),), 'ED0s': ((1, 2),), 'ED1s': ((1, 2),)} K n mu 1.7 lam 2.5 lb -1.39077 dual -1.38960 primal -1.39331 A 0.2837 A<= -0.6855:0.2821 -0.7:0.2763 -0.72:0.2683 | dual 0.2816 maxblock 80 mom 2287 rel 130 pr 2.1e-04 dr 5.5e-06 t 8
e5 {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEcs': ((1, 2),)} K n mu 1.7 lam 2.5 lb -1.39651 dual -1.39623 primal -1.39959 A 0.2883 A<= -0.6855:0.2844 -0.7:0.2786 -0.72:0.2706 | dual 0.2843 maxblock 96 mom 1675 rel 66 pr 2.0e-04 dr 3.0e-06 t 7
~~~~

### 2026-12-23T08:58:18Z tool call: Bash (Test stronger local-stability blocks on a larger base set)

~~~~
cd WORK/h3; cat > jobs/13.sh <<'E'
$PY -u - <<'P'
from fam import *
o=(0,0); nn=[(1,0),(-1,0),(0,1),(0,-1)]
b=dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2)
mk=lambda l,s='h':{s:l+[(fc if s in 'hv' else conj)(p) for p in l if opch(p)]}
one_('B',b)
one_('B',b,mk([c1(z) for z in ball(3)]+[Ec(z,z,z) for z in ball(3)]))
one_('B',b,mk([c1(z) for z in ball(2)]+[Ec(z,z,z) for z in ball(2)]+[Ec(*t) for t in shifted(3,1,1)]))
one_('B',b,mk([D0(o,d) for d in nn]+[E1(o,d) for d in nn]+[E1(d,o) for d in nn],'s'))
P
E
sleep 45; cat logs/11.log logs/12.log logs/13.log | cut -c1-330 | grep -v "^b0 \|b13\|b05\|c12\|c13\|^T\|^e5"
~~~~

### 2026-12-23T08:59:03Z output

~~~~
b22 {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.35841 dual -1.35714 primal -1.36220 A 0.2768 A<= -0.6855:0.2692 -0.7:0.2634 -0.72:0.2554 | dual 0.2687 maxblock 260 mom 12514 rel 203 pr 2.2e-04 dr 6.2e-06 t 72
b14 {'R1': 5, 'Ecs': ((0, 4), (1, 4)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.37348 dual -1.37238 primal -1.37346 A 0.2788 A<= -0.6855:0.2752 -0.7:0.2694 -0.72:0.2614 | dual 0.2748 maxblock 242 mom 3845 rel 108 pr 1.2e-04 dr 4.4e-06 t 30
q {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'quarts': ((1, 3), (2, 2))} K n mu 1.7 lam 2.5 lb -1.39991 dual -1.39725 primal -1.40041 A 0.2886 A<= -0.6855:0.2858 -0.7:0.2800 -0.72:0.2720 | dual 0.2847 maxblock 114 mom 10861 rel 84 pr 1.9e-04 dr 8.3e-06 t 41
exit 0
~~~~

### 2026-12-23T08:59:11Z tool call: Bash (Queue larger sets and check progress)

~~~~
cd WORK/h3; cat > jobs/14.sh <<'E'
$PY -u sdp/fam.py "[('b22b',dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,cccs=((1,2),),EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)),'n',1.7,3.),('b32',dict(R1=4,Ecs=((0,3),(1,2),(2,2),(3,2)),R2=2)),('b23',dict(R1=4,Ecs=((0,3),(1,2),(2,3)),R2=2))]"
E
sleep 110; tail -n 3 logs/11.log | cut -c1-330;  cut -c1-330 logs/13.log;ls ../h13/bounds_density.json; /usr/lib/wsl/lib/nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv
~~~~

### 2026-12-23T09:01:01Z output

~~~~
b14 {'R1': 5, 'Ecs': ((0, 4), (1, 4)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.37348 dual -1.37238 primal -1.37346 A 0.2788 A<= -0.6855:0.2752 -0.7:0.2694 -0.72:0.2614 | dual 0.2748 maxblock 242 mom 3845 rel 108 pr 1.2e-04 dr 4.4e-06 t 30
l {'R1': 5, 'Ecs': ((0, 5), (1, 3), (2, 2)), 'R2': 3} K n mu 1.7 lam 2.5 lb -1.34295 dual -1.33985 primal -1.34448 A 0.2708 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2617 maxblock 348 mom 18670 rel 254 pr 2.4e-04 dr 9.1e-06 t 110
exit 0
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.34293 dual -1.34212 primal -1.34535 A 0.2706 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2626 maxblock 320 mom 16646 rel 213 pr 1.8e-04 dr 2.6e-06 t 94
ls: cannot access '../h13/bounds_density.json': No such file or directory
memory.used [MiB], utilization.gpu [%]
11957 MiB, 100 %
~~~~

### 2026-12-23T09:01:56Z tool call: Bash (Write certificate export and density-averaged final step in checker)

~~~~
cd WORK/h3; cat logs/13.log | cut -c1-600 | tail -3; cat > sdp/export.py <<'E'
from sos import *
import json
def certificate(P,B,r,mo,out,lamF,mu,U=8,drop=1e-9,bits=30):
  """write the integer certificate; lamF rational string: multiplier of F; mu rational string (or None when no charged multiplier is used)"""
  X=r['X']; S=2.0**bits; secs={}; blocks=[]; arrs={}; off=0
  for (nm,ir,reps,kind,q0),(_,_,m,_,_,s) in zip(P['blocks'],B['blocks']):
    ii,jj=np.triu_indices(m); v=X[off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); M=np.zeros((m,m)); M[ii,jj]=v; M[jj,ii]=v
    if kind: raise SystemExit('ground-state blocks are not exported')
    e,Q=np.linalg.eigh(M); k=e>drop*max(1e-3,e.max()); R=(Q[:,k]*np.sqrt(e[k])).T*s
    if k.sum()==0: continue
    if k.sum()>m*.6: R=np.linalg.qr(R,mode='r')
    Ri=np.rint(R*S).astype(np.int64); assert abs(Ri).max()<2**31
    ol=secs.setdefault(nm,[]); idx=[]
    for p in reps: ol.append([[int(c),[list(map(int,o)) for o in mm]] for c,mm in p]); idx.append(len(ol)-1)
    # character for the charge of the first operator of the block
    m0=((opch(reps[0])-q0)//2)&1; H=[[g,int(c*(B1[g] if m0 else 1))] for g,c in IR[ir]]
    arrs[f'R{len(blocks)}']=Ri.astype(np.int32); blocks.append(dict(sector=nm,irrep=ir,H=H,ops=idx))
  L=[[[list(map(int,o)) for o in m],int(round(l*2**30))] for m,l in zip(mo,r['lam']) if round(l*2**30)]
  J=lambda o:np.frombuffer(json.dumps(o,separators=(',',':')).encode(),np.uint8)
  np.savez_compressed(out,meta=J(dict(U=U,mu=str(mu),lam=str(lamF),blocks=blocks,table=22)),ops=J(secs),lam=J(L),**arrs); print('certificate',out,os.path.getsize(out),'bytes',flush=True)
def solve(kw,mu,lamF,out,n=7/8,it=700,polish=((3.,100),(3.,100),(3.,200)),charged=True,extra=None,verbose=0,**sk):
  """extra: multiplier nu added to the objective as -nu n when the density is free"""
  from fractions import Fraction as Fr
  P=make(family(**kw),'c',verbose=False); B=assemble(P,n=n,mu=None); Bm,Bb,mo=relations(P,B,mu=float(Fr(mu)) if charged else None); S=Solver(B,Bm,Bb,**sk)
  c,c0=expand(P,B['Ex'],B['const'],energy(lam=float(Fr(lamF)),mu=0. if extra is None else extra)); r=S.run(c,c0,iters=it,polish=polish,verbose=verbose); certificate(P,B,r,mo,out,lamF,mu if charged else 0); print(f"{out} mu {mu} lamF {lamF} lb {r['lb']:.6f} dual {r['dual']:.6f} t {r['t']:.0f}",flush=True); return r
E
python3 - <<'E'
p='WORK/h3/cert/check_ceiling.py'
s=open(p).read()
i=s.index("  i1=(1,1); d=orb(0,0,0)"); s=s[:i]+'''  i1=(1,1); d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop(i1,0))/one; rn=F(final.pop(en[0],0))/one; l1=sum(abs(v) for v in final.values())/one
  # e - mu n - lambda F >= r_1 - l1 + (r_n/2) n   <=>   e - lambda F >= c + nu (n - 7/8)
  nu=mu+rn/2; c=r1-l1+nu*N0
  print(f'{name}: U={U} mu={mu} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
  return dict(U=U,mu=mu,lam=lam,c=c,nu=nu,Ch=Ch,name=name)
def up5(x): return F(-((-x*10**5).__floor__()),10**5)
if __name__=='__main__':
  win=json.load(open(sys.argv[1])); cs=[certificate(f) for f in sys.argv[2:]]; lo,hi=F(win['mu'][0]),F(win['mu'][1]); eup=[(F(a),F(b)) for a,b in win['e_upper']]
  if any(c['U']!=win['U'] for c in cs): fail('U')
  e0=[c for c in cs if c['lam']==0]; cs=sorted((c for c in cs if c['lam']>0),key=lambda c:c['mu'])     # lambda = 0: energy bounds, used for the density range
  if any(c['Ch'] for c in e0): fail('energy bounds must not use charged multipliers')
  if cs[0]['mu']>lo or cs[-1]['mu']<hi: fail('certificates do not cover the window of chemical potentials')
  gup=lambda mu: min(eu-mu*(n-N0) for n,eu in eup)              # e(phi) - mu (n(phi) - 7/8) <= gup(mu)
  # density of phi: c + nu d <= e <= gup(mu) + mu d , d = n - 7/8
  def dplus(mu): return min([2-N0]+[(gup(mu)-c['c'])/(c['nu']-mu) for c in e0 if c['nu']>mu])
  def dminus(mu): return min([N0]+[(gup(mu)-c['c'])/(mu-c['nu']) for c in e0 if c['nu']<mu])
  worst=F(0)
  for a,b in zip(cs,cs[1:]) if len(cs)>1 else [(cs[0],cs[0])]:
    if a['lam']!=b['lam']: fail('neighbouring certificates need the same lambda')
    lam=a['lam']; dm=b['mu']-a['mu']; keys=set(a['Ch'])|set(b['Ch']); e=dm/4*F(sum(abs(b['Ch'].get(k,0)-a['Ch'].get(k,0)) for k in keys),1<<30)
    # lambda F <= gup(mu) + mu d - c - nu d + e : F <= A0 + B0 d, coefficients linear in mu on the interval (one n' for the whole interval)
    # mean of F^2 over the components with mean density 7/8 <= A0^2 + B0^2 var, var <= dplus dminus ; convex in mu, so the ends suffice
    V=dplus(b['mu'])*dminus(a['mu']) if False else max(dplus(m) for m in(a['mu'],b['mu']))*max(dminus(m) for m in(a['mu'],b['mu']))
    best=None
    for n,eu in eup:
      f2=max(((eu-c['mu']*(n-N0)-c['c']+e)/lam)**2+((c['mu']-c['nu'])/lam)**2*V for c in(a,b)); best=f2 if best is None else min(best,f2)
    worst=max(worst,best)
    print(f"mu in [{float(a['mu'])},{float(b['mu'])}]: interpolation term {float(e):.5f}, density range {float(-max(dminus(a['mu']),dminus(b['mu']))):.3f}..{float(max(dplus(a['mu']),dplus(b['mu']))):.3f}, slopes {float((a['mu']-a['nu'])/lam):.4f},{float((b['mu']-b['nu'])/lam):.4f}, A <= {(8*float(best))**.5:.5f}")
  A2=8*worst; A=up5(F((float(A2))**.5)+F(1,10**7)); 
  if A*A<A2: fail('rounding')
  print(f'ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)}'); print(json.dumps(dict(valid=True,A_max=str(A),A_max_float=float(A))),f't={time.time()-T0:.0f}s')
'''
s=s.replace("one=1<<60\n","one=1<<60; N0=F(7,8)\n").replace("abs(U)>64 or lam<=0 or","abs(U)>64 or lam<0 or")
open(p,'w').write(s)
E
cat > jobs/15.sh <<'E'
$PY -u - <<'P'
from export import *
s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2)
for mu in('1.6','1.8'): solve(s,mu,'7.0710678',f'cert/s_{mu}.npz')
solve(s,0,'0','cert/e_lo.npz',charged=False,n=None,extra=.6)
solve(s,0,'0','cert/e_hi.npz',charged=False,n=None,extra=2.9)
P
echo '{"U":8,"mu":["1.6","1.8"],"e_upper":[["7/8","-0.685484795"]]}' > cert/w_test.json
$PY cert/check_ceiling.py cert/w_test.json cert/s_1.6.npz cert/s_1.8.npz cert/e_lo.npz cert/e_hi.npz
E
sleep 25; cat logs/14.log logs/13.log| cut -c1-330; ls jobs
~~~~

### 2026-12-23T09:02:21Z output

~~~~
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.34293 dual -1.34212 primal -1.34535 A 0.2706 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2626 maxblock 320 mom 16646 rel 213 pr 1.8e-04 dr 2.6e-06 t 94
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K {'h': [[(1, [(1, 0, -3, 0)])], [(1, [(1, 0, -2, -1)])], [(1, [(1, 0, -2, 0)])], [(1, [(1, 0, -2, 1)])], [(1, [(1, 0, -1, -2)])], [(1, [(1, 0, -1, -1)])], [(1, [(1, 0, -1, 0)])], [(1, [(1, 0, -1, 1)])], [(1, [(1, 0, -1, 2)])], [(1, [(1, 0, 0, -3)])], [(1, [(1, 0, 0, -2)])], [(1, [(1, 0, 0, -1)])], [(1, [(1, 0, 0, 0)])], [(1, [(1, 0, 0, 1)])], [(1, [(1, 0, 0, 2)])], [(1, [(1, 0, 0, 3)])], [(1, [(1, 0, 1, -2)])], [(1, [(1, 0, 1, -1)])], [(1, [(1, 0, 1, 0)])], [(1, [(1, 0, 1, 1)])], [(1, [(1, 0, 1, 2)])], [(1, [(1, 0, 2, -1)])], [(1, [(1, 0, 
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.34293 dual -1.34212 primal -1.34535 A 0.2706 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2626 maxblock 320 mom 16646 rel 213 pr 1.8e-04 dr 2.6e-06 t 94
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K {'h': [[(1, [(1, 0, -3, 0)])], [(1, [(1, 0, -2, -1)])], [(1, [(1, 0, -2, 0)])], [(1, [(1, 0, -2, 1)])], [(1, [(1, 0, -1, -2)])], [(1, [(1, 0, -1, -1)])], [(1, [(1, 0, -1, 0)])], [(1, [(1, 0, -1, 1)])], [(1, [(1, 0, -1, 2)])], [(1, [(1, 0, 0, -3)])], [(1, [(1, 0, 0, -2)])], 
15.sh
~~~~

### 2026-12-23T09:02:26Z tool call: Bash (Extract stability-block results and certificate test)

~~~~
cd WORK/h3; sleep 30; grep -o "lb -[0-9.]* dual -[0-9.]* .*" logs/13.log; cut -c1-330 logs/14.log; cat logs/15.log
~~~~

### 2026-12-23T09:02:56Z output

~~~~
Exit code 1
lb -1.34293 dual -1.34212 primal -1.34535 A 0.2706 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2626 maxblock 320 mom 16646 rel 213 pr 1.8e-04 dr 2.6e-06 t 94
lb -1.33892 dual -1.33799 primal -1.34163 A 0.2606 A<= -0.6855:0.2614 -0.7:0.2556 -0.72:0.2476 | dual 0.2610 maxblock 320 mom 16688 rel 216 pr 1.8e-04 dr 3.3e-06 t 96
b22b {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K n mu 1.7 lam 3.0 lb -1.47628 dual -1.47467 primal -1.47900 A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06
cat: logs/15.log: No such file or directory
~~~~

### 2026-12-23T09:03:17Z tool call: Bash (Check results)

~~~~
cd WORK/h3; sleep 100; grep -o "lb -[0-9.]* dual -[0-9.]* .*" logs/13.log; cut -c1-330 logs/14.log; cat logs/15.log; ls jobs
~~~~

### 2026-12-23T09:03:47Z output

~~~~
Command was moved to the background (ID: b7bq9v6ix) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T09:03:47Z message from the lead agent

~~~~
H3: upper bounds at other densities are ready, and a new technique lowers e_up(7/8) to -0.699353774.
File: WORK/h13/bounds_density.json (n = 1, 15/16, 13/16, 3/4, 1/2; plain and rotated values). At 7/8: plain -0.685484795, rotated -0.699353774.
Status: the rotated values rest on a new theorem (h13/proof.md section 2.1) that is now under independent review; I read it and found no gap. Plan with them, but keep your certificates parametric in e_up, so that the ceiling can be stated with the plain values too if the review fails.
Two remarks. (1) The mu window also follows from e_low(7/8) = -0.85250429 and convexity of e; lower bounds at the neighbouring densities are not needed for the one-sided slopes, but the certificate h0 - mu n >= c at other mu narrows it. Particle-hole symmetry gives the values at n > 1. (2) The repaired check_sos.py in h13/lower now validates its inputs; start your checker from that version.
Tell me the three floating-point estimates (e_up = -0.685, -0.70, -0.72) when you have them.
~~~~

### 2026-12-23T09:03:50Z tool call: Bash (Read density bounds, checker repairs and results)

~~~~
cd WORK/; cat h13/bounds_density.json; diff <(sed -n 1,400p h13/lower/check_sos.py) h3/cert/check_ceiling.py | grep "^<" | head -40; grep -o "lb -[0-9.]* dual -[0-9.]* .*" h3/logs/13.log; cut -c1-330 h3/logs/14.log; cat h3/logs/15.log; date
~~~~

### 2026-12-23T09:03:50Z output

~~~~
{
 "quantity": "certified upper bounds on e(n), ground-state energy per site of the infinite square-lattice Hubbard model, t=1, U=8, t'=0, no chemical-potential term",
 "checkers": {
  "e_upper": "python upper/check_upper.py <certificate>",
  "e_upper_rotated": "python upper/check_upper_seam.py <certificate> <p> <q>   with tan(phi/2)=p/q"
 },
 "bounds": [
  {
   "n": "1",
   "e_upper": "-0.461356589",
   "e_upper_rotated": "-0.480266022",
   "tan_half_angle": "18/200",
   "cluster": [
    16,
    4
   ],
   "N": 64,
   "certificate": "density/strip16x4_n1.npz"
  },
  {
   "n": "15/16",
   "e_upper": "-0.572434678",
   "e_upper_rotated": "-0.588554295",
   "tan_half_angle": "18/200",
   "cluster": [
    16,
    4
   ],
   "N": 60,
   "certificate": "density/strip16x4_n15-16.npz"
  },
  {
   "n": "13/16",
   "e_upper": "-0.772584692",
   "e_upper_rotated": "-0.784791268",
   "tan_half_angle": "17/200",
   "cluster": [
    16,
    4
   ],
   "N": 52,
   "certificate": "density/strip16x4_n13-16.npz"
  },
  {
   "n": "3/4",
   "e_upper": "-0.858592312",
   "e_upper_rotated": "-0.868774470",
   "tan_half_angle": "16/200",
   "cluster": [
    16,
    4
   ],
   "N": 48,
   "certificate": "density/strip16x4_n3-4.npz"
  },
  {
   "n": "1/2",
   "e_upper": "-0.962545650",
   "e_upper_rotated": "-0.966147961",
   "tan_half_angle": "14/200",
   "cluster": [
    16,
    4
   ],
   "N": 32,
   "certificate": "density/strip16x4_n1-2.npz"
  }
 ]
}< """Exact check of a sum-of-squares lower bound on e(n), the ground-state energy per site of the infinite square-lattice
< Hubbard model H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id at density n.     usage: check_sos.py cert.npz
< omega = expectation in a ground state of a large L x L torus with N = n L^2, averaged over translations, the point group D4, spin
< rotations, spin flip and complex conjugation.  For operators O_i, a group H of point operations with a character chi and an integer
< matrix R the number sum_ij (R^T R)_ij sum_{g in H} chi(g) omega(O_i^+ g(O_j)) is >= 0.  The certificate lists the O_i, H, chi, R and
< multipliers for the identities omega([H,A]) = 0.  The program expands
<      h - sum_blocks sum_ij (R^T R)_ij sum_g chi(g) O_i^+ g(O_j) - sum_A lam_A [H,A]   =   r_1 + r_n n_up + sum_m r_m m
< into normal ordered monomials m, one representative m per orbit of the symmetries, with integer arithmetic (units 2^-60), removes
< monomials with the identities omega([S+,A]) = 0, and uses |omega(m)| <= n/2.   Result:  e(n) >= r_1 + r_n n/2 - (n/2) sum_m |r_m|.
< Orders of all products are recomputed here with Wick's theorem; nothing of the search code is imported.
< 
< 
[... 1605 characters omitted ...]
or shape')
<   return json.loads(a.tobytes().decode(),parse_float=noninteger,parse_constant=noninteger)
< meta=text('meta'); U=integer(meta['U'],0,64,'U')
< if type(meta['n']) is not str or not re.fullmatch(r'[0-9]{1,3}(/[0-9]{1,3})?',meta['n']): fail('density')
< n=F(meta['n'])
< if not 0<n<2: fail('density')
< S=30                                                          # R in units 2^-30, multipliers lam in units 2^-30
lb -1.34293 dual -1.34212 primal -1.34535 A 0.2706 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2626 maxblock 320 mom 16646 rel 213 pr 1.8e-04 dr 2.6e-06 t 94
lb -1.33892 dual -1.33799 primal -1.34163 A 0.2606 A<= -0.6855:0.2614 -0.7:0.2556 -0.72:0.2476 | dual 0.2610 maxblock 320 mom 16688 rel 216 pr 1.8e-04 dr 3.3e-06 t 96
lb -1.33790 dual -1.33707 primal -1.34211 A 0.2604 A<= -0.6855:0.2610 -0.7:0.2552 -0.72:0.2472 | dual 0.2606 maxblock 320 mom 16722 rel 316 pr 2.2e-04 dr 2.4e-06 t 98
b22b {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K n mu 1.7 lam 3.0 lb -1.47628 dual -1.47467 primal -1.47900 A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06
cat: h3/logs/15.log: No such file or directory
Wed Dec 23 04:03:50 EST 2026
~~~~

### 2026-12-23T09:03:55Z tool call: Bash (Check progress of larger sets)

~~~~
sleep 45; cd WORK/h3; ps -o pid,rss,etimes,args -C python | grep fam.py | cut -c1-80; cut -c1-330 logs/14.log | tail -2; cat logs/15.log; ls jobs; python3 cores.py status | grep -i "h3\|free"; /usr/lib/wsl/lib/nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; free -m | sed -n 2p
~~~~

### 2026-12-23T09:04:43Z output

~~~~
[row withheld: process or commit list]
b22b {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K n mu 1.7 lam 3.0 lb -1.47628 dual -1.47467 primal -1.47900 A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06
cat: logs/15.log: No such file or directory
15.sh
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
11311 MiB, 100 %
Mem:           52201       26583       12456        9793       23484       25618
~~~~

### 2026-12-23T09:04:49Z tool call: Bash (Read repaired input validation)

~~~~
cd WORK/h13/lower; sed -n 48,75p check_sos.py; sed -n 175,262p check_sos.py
~~~~

### 2026-12-23T09:04:49Z output

~~~~
# orbital = ((x+16)*32+(y+16))*2+spin ; a monomial is c+_{P[0]}..c+_{P[k-1]} c_{Q[0]}..c_{Q[l-1]}
def orb(s,x,y):
  if not(s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
  return ((x+16)*32+(y+16))*2+s
@nb.njit
def tr(o,G,g):
  s=o&1; y=((o>>1)&31)-16; x=(o>>6)-16; return ((G[g,0]*x+G[g,1]*y+16)*32+(G[g,2]*x+G[g,3]*y+16))*2+s
@nb.njit
def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
  s=1
  for i in range(1,k):
    j=i
    while j>0 and a[j]<a[j-1]: a[j],a[j-1]=a[j-1],a[j]; s=-s; j-=1
  for i in range(1,k):
    if a[i]==a[i-1]: return 0
  return s
@nb.njit
def encode(P,k,Q,l):                                           # translate to the corner; 9 bits per orbital (4+4+1), leading 1
  mx=99;my=99
  for i in range(k): mx=min(mx,P[i]>>6); my=min(my,(P[i]>>1)&31)
  for i in range(l): mx=min(mx,Q[i]>>6); my=min(my,(Q[i]>>1)&31)
  a=1;b=1
  for i in range(k):
    x=(P[i]>>6)-mx; y=((P[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    a=(a<<9)|(x<<5)|(y<<1)|(P[i]&1)
  for i in range(l):
    x=(Q[i]>>6)-mx; y=((Q[i]>>1)&31)-my
for k,l in ops.items():
  if type(l) is not list: fail('operator format')
  for p in l:
    if type(p) is not list or not p: fail('operator format')
    for t in p:
      if type(t) is not list or len(t)!=2: fail('operator format')
      integer(t[0],-1024,1024,'operator coefficient'); monomial(t[1],6)
if len(meta['blocks'])>1000 or sorted(z.files)!=sorted(['meta','ops','lam']+[f'R{q}' for q in range(len(meta['blocks']))]): fail('arrays do not match the list of blocks')
for q,b in enumerate(meta['blocks']):
  if type(b['H']) is not list or type(b['ops']) is not list or type(b['sector']) is not str: fail('format')
  for t in b['H']:
    if type(t) is not list or len(t)!=2: fail('character')
    integer(t[0],0,7,'group element')
    if integer(t[1],-1,1,'character')==0: fail('character')
  gs=[g for g,c in b['H']]; ch={g:c for g,c in b['H']}
  if len(set(gs))!=len(gs) or 0 not in gs: fail('character')
  for g in gs:
    for h in gs:
      if gmul(g,h) not in ch or ch[gmul(g,h)]!=ch[g]*ch[h]: fail('not a group with a character')
  src=ops[b['sector']]; ix=[integer(i,0,len(src)-1,'operator index') for i in b['ops']]
  if not ix or len(set(ix))!=len(ix): fail('empty block or repeated operator')
  O=[src[i] for i in ix]; ptr=[0];co=[];kk=[];PP=[];ll=[];QQ=[]
  chg=set()
  for p in O:
    for c,m in p:
      P,Q=mono(m)
      if len(set(P))<len(P) or len(set(Q))<len(Q): continue                     # zero by the Pauli principle
      co.append(c);kk.append(len(P));PP.append(arr(P));ll.append(len(Q));QQ.append(arr(Q)); ch
[... 2049 characters omitted ...]
for s in(0,1): term([orb(s,*a)],[orb(s,*b)],P,Q,v); term(P,Q,[orb(s,*a)],[orb(s,*b)],-v)                                  # -lam [ -c+_a c_b , A ]
  for x in sites: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,-v*U); term(P,Q,[p,q],[q,p],v*U)
# ---- symmetry orbits
u=tab[tab[:,0]!=0]; del tab; c=canon_all(u[:,0],u[:,1],G); res={}
for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
  if s: res[a,b]=res.get((a,b),0)+s*((h<<30)+l)
print(len(res),'monomials up to symmetry',f't={time.time()-t0:.0f}s',flush=True)
# ---- spin rotations: omega([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
cc={}
def can(P,Q):
  a,b=np.array(P+[0],np.int64),np.array(Q+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if not s: return None,0
  k=encode(a,len(P),b,len(Q))
  if k not in cc: cc[k]=canon(k[0],k[1],G)
  x,y,t=cc[k]; return (x,y),s*t
rel=[];seen=set(); todo=list(res); known=set(todo)
buf=np.zeros(16,np.int64)
while todo:
  a,b=todo.pop(); k=decode(a,buf);P=buf[:k].tolist();l=decode(b,buf);Q=buf[:l].tolist()
  for i in range(k+l):
    P1,Q1=P[:],Q[:]
    if i<k:
      if P[i]&1: continue
      P1[i]^=1
    else:
      if not Q[i-k]&1: continue
      Q1[i-k]^=1
    x,y=np.array(P1+[0],np.int64),np.array(Q1+[0],np.int64)
    if not sort_sign(x,k)*sort_sign(y,l): continue
    e=encode(x,k,y,l)
~~~~

### 2026-12-23T09:05:01Z tool call: Bash (Check progress and prepare GPU timing test)

~~~~
sleep 60; cd WORK/h3; cut -c1-330 logs/14.log | tail -2; cat logs/15.log logs/16.log 2>/dev/null; ls jobs; cat > sdp/prof.py <<'E'
import torch,time,cupy as cp,numpy as np
for n in(300,600,1000):
  A=np.random.randn(n,n);A=A+A.T
  t=time.time();np.linalg.eigh(A);print(n,'cpu',time.time()-t)
  for dt in(np.float32,np.float64):
    B=cp.asarray(A.astype(dt)); cp.linalg.eigh(B); t=time.time(); e,Q=cp.linalg.eigh(B); float(e[0]); print(n,'gpu',dt.__name__,time.time()-t)
E
sleep 1
~~~~

### 2026-12-23T09:06:02Z output

~~~~
b22b {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K n mu 1.7 lam 3.0 lb -1.47628 dual -1.47467 primal -1.47900 A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -1.3981718060492797e-14 2.0259374500493417 286.104795386515 null 5
certificate cert/s_1.6.npz 17995 bytes
cert/s_1.6.npz mu 1.6 lamF 7.0710678 lb -1.397204 dual -1.397152 t 3
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -2.460035611378787e-14 2.0759899618552704 280.3502758027043 null 5
certificate cert/s_1.8.npz 17941 bytes
cert/s_1.8.npz mu 1.8 lamF 7.0710678 lb -1.396569 dual -1.396536 t 3
stationarity relations 21 neutral 21 skipped 799
relation matrix eigenvalues -1.5383934161232136e-14 7.592855642219178 118.41218732528083 null 2
certificate cert/e_lo.npz 11816 bytes
cert/e_lo.npz mu 0 lamF 0 lb -1.563459 dual -1.563120 t 3
stationarity relations 21 neutral 21 skipped 799
relation matrix eigenvalues -1.5383934161232136e-14 7.592855642219178 118.41218732528083 null 2
certificate cert/e_hi.npz 11598 bytes
cert/e_hi.npz mu 0 lamF 0 lb -3.524761 dual -3.524586 t 2
cert/s_1.6.npz: U=8 mu=8/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 11235 monomials, 1198 independent; r_1=-3.698337824 sum|r_m|=7.839e-05; e - lambda F >= -1.39723008 + 2.629927 (n - 7/8)  t=7s
cert/s_1.8.npz: U=8 mu=9/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 11235 monomials, 1198 independent; r_1=-3.657399003 sum|r_m|=4.735e-05; e - lambda F >= -1.39658360 + 2.583843 (n - 7/8)  t=0s
cert/e_lo.npz: U=8 mu=0 lambda=0.000000; 12 blocks, 71 squares, 21 multipliers, 11488 monomials, 598 independent; r_1=-1.563119767 sum|r_m|=2.986e-04; e - lambda F >= -1.03841944 + 0.599999 (n - 7/8)  t=0s
cert/e_hi.npz: U=8 mu=0 lambda=0.000000; 10 blocks, 76 squares, 21 multipliers, 11235 monomials, 598 independent; r_1=-3.524585642 sum|r_m|=1.535e-03; e - lambda F >= -0.98861953 + 2.900001 (n - 7/8)  t=0s
mu in [1.6,1.8]: interpolation term 0.01649, density range -0.353..0.276, slopes -0.1457,-0.1109, A <= 0.31837
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.31837
{"valid": true, "A_max": "31837/100000", "A_max_float": 0.31837} t=8s
exit 0
~~~~

### 2026-12-23T09:06:44Z tool call: Bash (Check larger set results)

~~~~
cd WORK/h3; echo '$PY sdp/prof.py' > jobs/00.sh;  grep -o "'b[23][0-9b]*'\|^b[0-9b]* \|A [0-9.]* A<=.*" logs/14.log; cat logs/00.log | tail -9; ls jobs; date
~~~~

### 2026-12-23T09:06:44Z output

~~~~
b22b 
A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06 t 117
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13, 0), ('v', 'A2', 5, 0), ('v', 'B1', 16, 0), ('v', 'B2', 3, 0), ('v', 'E', 20, 0)] gen 0s total 0s
stationarity relations 65 neutral 21 skipped 1613
setup (8594, 1201) 48313
s K n mu 1.7 lam 1.5 primal -1.14656 lb -1.14486 n 0.8299 A 0.2434 A<= -0.683:0.3079 -0.7:0.2966 -0.72:0.2832 pr 1.5e-04 t 6
s K n mu 1.7 lam 2.5 primal -1.42854 lb -1.42795 n 0.8014 A 0.3172 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.0e-04 t 2
exit 0
00.sh
Wed Dec 23 04:06:44 EST 2026
~~~~

### 2026-12-23T09:08:32Z tool call: Bash (Rewrite the checker with input validation, lines and stability blocks)

~~~~
cd WORK/h3/cert; cat > check_ceiling.py <<'E'
#!/usr/bin/env python3
"""Exact check of a ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model
H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.      usage: check_ceiling.py inputs.json cert1.npz cert2.npz ...

phi = a translation-invariant state that minimises e - mu n (energy and density per site) for one mu in the subdifferential of e(n) at
n = 7/8, made invariant under spin rotations, complex conjugation and the point group D4 in which the elements that exchange the axes are
combined with c -> i c.  F = phi(c_{(0,0)u} c_{(1,0)d}) >= 0.  phi([H-mu N,A]) = 0 and phi(X+[H-mu N,X]) >= 0 for local A and X (proof.md).
Part 1, one certificate (mu_c, lambda, operators O_i, group of point operations with a character, integer matrix R, multipliers l_A):
   e - lambda F - sum_ij (R^T R)_ij sum_g chi_j(g) O_i+ g(O_j)  [- the same with g([H-mu_c N,O_j]) for blocks of kind 1]
     - sum_A l_A [H - mu_c N, A]   =   r_1 + r_n n_up + sum_m r_m m          (normal ordering, symmetries of phi; integer arithmetic)
   |phi(m)| <= 1/2 for every monomial m = c+_P c_Q with P != Q, and <= 1 for P = Q.  Hence at mu = mu_c
   lambda F <= e(phi) - c - nu (n(phi)-7/8),   c = r_1 + r_n 7/16 - sum |r_m| b_m,  nu = r_n/2.
Part 2: between two values of mu the convex combination of two certificates is used; it leaves t(1-t)(mu_2-mu_1) phi(C_2 - C_1),
   C = sum_A l_A q_A A + (kind 1) sum_ij (R^T R)_ij q_j sum_g chi_j(g) O_i+ g(O_j).   e(phi) <= e_up(n') + mu (n(phi) - n') for all n'.
Part 3: every component phi_i of the limit state obeys F_i <= g(n_i - 7/8), g = minimum of such lines; the mean of n_i is 7/8, and
   limsup P_L <= 2 mean(F_i^2) <= 2 (concave envelope of max(g,0)^2 at 0).   A = 2 limsup sqrt(P_L).
Input rules: every number is checked for type and range before it is used, and magnitudes are added in floating point so that the program
stops before a 64-bit sum can reach 2^62."""
import sys,re,json,time,numpy as np,numba as nb
from fractions import Fraction as F
T0=time.time()
def fail(m): print('REJECTED:',m); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})')
sys.excepthook=malformed
def integer(x,lo,hi,what):
  if type(x) is not int or not lo<=x<=hi: fail(f'{what} must be an integer in [{lo}, {hi}], got {str(x)[:40]}')
  return x
def rational(x,what):
  if type(x) is not str or not re.fullmatch(r'-?[0-9]{1,12}(/[0-9]{1,12}|\.[0-9]{1,12})?',x): fail(f'{what}: not a rational number')
  return F(x)
def noninteger(x): fail(f'non-integer number {x[:40]} in the file')
G=np.array([(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)],dtype=np.int64)
B1=lambda g: 1 if g<4 else -1                                  # sign of x^2-y^2 under g
def gmul(a,b): A,B=G[a].reshape(2,2),G[b].reshape(2,2); return next(i for i in range(8) if (G[i].reshape(2,2)==A@B).all())
# orbital = ((x+16)*32+(y+16))*2+spin ; a monomial is c+_{P[0]}..c+_{P[k-1]} c_{Q[0]}..c_{Q[l-1]}
def orb(s,x,y):
  if not(s in(0,1) and -15<=x<=15 and -15<=y<=15): fail('orbital outside the coded range')
  return ((x+16)*32+(y+16))*2+s
@nb.njit
def tr(o,G,g):
  s=o&1; y=((o>>1)&31)-16; x=(o>>6)-16; return ((G[g,0]*x+G[g,1]*y+16)*32+(G[g,2]*x+G[g,3]*y+16))*2+s
@nb.njit
def sort_sign(a,k):                                            # insertion sort; 0 if two entries agree
  s=1
  for i in range(1,k):
    j=i
    while j>0 and a[j]<a[j-1]: a[j],a[j-1]=a[j-1],a[j]; s=-s; j-=1
  for i in range(1,k):
    if a[i]==a[i-1]: return 0
  return s
@nb.njit
def encode(P,k,Q,l):                                           # translate to the corner; 9 bits per orbital (4+4+1), leading 1
  mx=99;my=99
  for i in range(k): mx=min(mx,P[i]>>6); my=min(my,(P[i]>>1)&31)
  for i in range(l): mx=min(mx,Q[i]>>6); my=min(my,(Q[i]>>1)&31)
  a=1;b=1
  for i in range(k):
    x=(P[i]>>6)-mx; y=((P[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    a=(a<<9)|(x<<5)|(y<<1)|(P[i]&1)
  for i in range(l):
    x=(Q[i]>>6)-mx; y=((Q[i]>>1)&31)-my
    if x>15 or y>15: return -1,-1
    b=(b<<9)|(x<<5)|(y<<1)|(Q[i]&1)
  return a,b
@nb.njit
def add(tab,cnt,a,b,h,l):
  m=tab.shape[0]-1; i=((a*0x1E3779B97F4A7C15)^(b*0x3F58476D1CE4E5B9)); i=(i^(i>>29))&m
  while tab[i,0]!=0 and not(tab[i,0]==a and tab[i,1]==b): i=(i+1)&m
  if tab[i,0]==0: tab[i,0]=a;tab[i,1]=b;cnt[0]+=1
  tab[i,2]+=h; tab[i,3]+=l
@nb.njit
def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l):
  """add (h 2^30 + l) * (c+_P1 c_Q1)(c+_P2 c_Q2), normal ordered by Wick's theorem: c_Q1 c+_P2 = sum over contracted common orbitals"""
  ia=np.zeros(8,np.int64); ib=np.zeros(8,np.int64); nc=0
  for i in range(l1):
    for j in range(k2):
      if Q1[i]==P2[j]: ia[nc]=i; ib[nc]=j; nc+=1
  P=np.zeros(16,np.int64); Q=np.zeros(16,np.int64); sq=np.zeros(16,np.int64)
  for mask in range(1<<nc):
    ca=0;cb=0;p=0
    for c in range(nc):
      if mask>>c&1: ca|=1<<ia[c]; cb|=1<<ib[c]; sq[p]=ia[c]; sq[p+1]=l1+ib[c]; p+=2    # target order: pairs, rest of c+, rest of c
    kp=0;kq=0
    for i in range(k1): P[kp]=P1[i];kp+=1
    for j in range(k2):
      if not cb>>j&1: sq[p]=l1+j;p+=1; P[kp]=P2[j];kp+=1
    for i in range(l1):
      if not ca>>i&1: sq[p]=i;p+=1; Q[kq]=Q1[i];kq+=1
    for i in range(l2): Q[kq]=Q2[i];kq+=1
    if kp>6 or kq>6: return 1                                  # code words hold at most six orbitals
    s=1
    for i in range(p):
      for j in range(i): 
        if sq[j]>sq[i]: s=-s
    s*=sort_sign(P,kp)
    if s==0: continue
    s*=sort_sign(Q,kq)
    if s==0: continue
    a,b=encode(P,kp,Q,kq)
    if a<0: return 1
    add(tab,cnt,a,b,s*h,s*l)
  return 0
@nb.njit
def block(tab,cnt,G,gs,ch,ptr,co,kk,PP,ll,QQ,ptr2,co2,kk2,PP2,ll2,QQ2,Xh,Xl,wt,sab):
  """add - sum_ij X_ij wt_j sum_g ch[j,g] O_i^+ g(O2_j);  ch[j,g] = character of operator j; X = Xh 2^30 + Xl"""
  n=len(ptr)-1; P1=np.zeros(8,np.int64);Q1=np.zeros(8,np.int64);P2=np.zeros(8,np.int64);Q2=np.zeros(8,np.int64)
  for i in range(n):
    for a in range(ptr[i],ptr[i+1]):
      k1=ll[a]; l1=kk[a]                                        # adjoint: c+_{Q reversed} c_{P reversed}
      for x in range(k1): P1[x]=QQ[a,k1-1-x]
      for x in range(l1): Q1[x]=PP[a,l1-1-x]
      for j in range(n):
        for b in range(ptr2[j],ptr2[j+1]):
          f=-co[a]*co2[b]*wt[j]                                 # |f| <= 2^10 * 2^20 * 2^3
          if f==0: continue
          sab+=abs(float(f))*(abs(float(Xh[i,j]))+2.**30)*len(gs)*64.
          if sab>=2.**62: return -3.
          for g in range(len(gs)):
            for x in range(kk2[b]): P2[x]=tr(PP2[b,x],G,gs[g])
            for x in range(ll2[b]): Q2[x]=tr(QQ2[b,x],G,gs[g])
            if mul(tab,cnt,P1,k1,Q1,l1,P2,kk2[b],Q2,ll2[b],f*ch[j,g]*Xh[i,j],f*ch[j,g]*Xl[i,j]): return -1.
      if cnt[0]*2>tab.shape[0]: return -2.
  return sab
@nb.njit
def decode(a,P):
  k=0
  while (a>>(9*(k+1)))>0: k+=1
  for i in range(k): v=(a>>(9*(k-1-i)))&511; P[i]=(((v>>5)&15)*32+((v>>1)&15))*2+(v&1)
  return k
@nb.njit
def canon(a,b,G):
  """smallest code among the 32 images under D4, spin flip and h.c.; sign 0 if the monomial is minus itself.
  Charge q = 2m: the spin flip has the sign (-1)^m and the point operation g the sign B1(g)^m (g<4: +1, g>=4: -1)."""
  P=np.zeros(16,np.int64);Q=np.zeros(16,np.int64);A=np.zeros(16,np.int64);B=np.zeros(16,np.int64)
  k=decode(a,P); l=decode(b,Q); ba=-1;bb=-1;bs=0;zero=False
  if (k-l)%2!=0: return a,b,0                                   # odd operators have expectation zero
  od=(abs(k-l)//2)%2==1
  for hc in range(2):
    for g in range(8):
      for f in range(2):
        if hc==0: k1,l1=k,l
        else: k1,l1=l,k
        for i in range(k1): A[i]=tr((P[i] if hc==0 else Q[l-1-i])+16*2*32+16*2,G,g)^f      # shift (0..15) -> centred 5-bit fields
        for i in range(l1): B[i]=tr((Q[i] if hc==0 else P[k-1-i])+16*2*32+16*2,G,g)^f
        s=sort_sign(A,k1)*sort_sign(B,l1); x,y=encode(A,k1,B,l1)
        if od:
          if f==1: s=-s
          if g>=4: s=-s
        if ba<0 or x<ba or (x==ba and y<bb): ba,bb,bs,zero=x,y,s,False
        elif x==ba and y==bb and s!=bs: zero=True
  return ba,bb,(0 if zero else bs)
@nb.njit
def canon_all(A,B,G):
  o=np.zeros((len(A),3),np.int64)
  for i in range(len(A)): o[i,0],o[i,1],o[i,2]=canon(A[i],B[i],G)
  return o
def arr(v):
  if len(v)>8: fail('operator too long')
  return np.array(list(v)+[0]*(8-len(v)),np.int64)
def monomial(m,most):                                         # [[0 creation / 1 annihilation, spin, x, y], ...], creation operators first
  if type(m) is not list or len(m)>most: fail('operator format')
  for o in m:
    if type(o) is not list or len(o)!=4: fail('operator format')
    integer(o[0],0,1,'operator type'); integer(o[1],0,1,'spin'); integer(o[2],-15,15,'coordinate'); integer(o[3],-15,15,'coordinate')
  if [o[0] for o in m]!=sorted(o[0] for o in m): fail('creation operators must come first')
  return [orb(o[1],o[2],o[3]) for o in m if o[0]==0],[orb(o[1],o[2],o[3]) for o in m if o[0]==1]
cc={}
def can(P,Q):
  """canonical representative (key,sign) of c+_P c_Q"""
  a,b=np.array(list(P)+[0],np.int64),np.array(list(Q)+[0],np.int64); s=sort_sign(a,len(P))*sort_sign(b,len(Q))
  if not s: return None,0
  k=encode(a,len(P),b,len(Q))
  if k[0]<0: fail('range')
  if k not in cc: cc[k]=canon(k[0],k[1],G)
  x,y,t=cc[k]; return (x,y),s*t
def hterms(sites):
  """hopping bonds (both directions, both spins) that touch the sites"""
  hb=set()
  for x,y in sites:
    for d in((1,0),(-1,0),(0,1),(0,-1)): w=(x+d[0],y+d[1]); hb|={((x,y),w),(w,(x,y))}
  return [(orb(s,*a),orb(s,*b)) for a,b in hb for s in(0,1)]
site=lambda o:((o>>6)-16,((o>>1)&31)-16)
def ssort(v):
  v=list(v); s=1
  for i in range(1,len(v)):
    j=i
    while j>0 and v[j]<v[j-1]: v[j],v[j-1]=v[j-1],v[j]; s=-s; j-=1
  return tuple(v),(0 if any(v[i]==v[i-1] for i in range(1,len(v))) else s)
def pmul(o,A,B,v):
  """o += v A B for A=(P1,Q1), B=(P2,Q2): move the creation operators of B to the left one by one (absolute positions kept)"""
  (P1,Q1),(P2,Q2)=A,B
  if not P2 or not Q1:
    P,s=ssort(P1+P2); Q,t=ssort(Q1+Q2)
    if s*t: o[P,Q]=o.get((P,Q),0)+s*t*v
    return
  q,p=Q1[-1],P2[0]                                              # c_q c+_p = delta - c+_p c_q
  if q==p: pmul(o,(P1,Q1[:-1]),(P2[1:],Q2),v)
  # - c+_P1 c_{Q1 without q} c+_p c_q c+_{P2 rest} c_Q2 : first move c+_p to the left through Q1, then c_q through P2 rest
  t={}; pmul(t,(P1,Q1[:-1]),((p,),()),1); u={}; pmul(u,((),(q,)),(P2[1:],Q2),1)
  for a,x in t.items():
    for b,y in u.items(): pmul(o,a,b,-v*x*y)
def comm(p,U):
  """[H,O] for a polynomial {(P,Q):coef}"""
  o={}
  for m,c in p.items():
    S={site(x) for x in m[0]+m[1]}
    for a,b in hterms(S): pmul(o,((a,),(b,)),m,-c); pmul(o,m,((a,),(b,)),c)
    for x in S: d=((orb(0,*x),orb(1,*x)),(orb(1,*x),orb(0,*x))); pmul(o,d,m,c*U); pmul(o,m,d,-c*U)
  return {k:v for k,v in o.items() if v}
one=1<<60; N0=F(7,8)
def certificate(name,Uw):
  z=np.load(name,allow_pickle=False); t0=time.time()
  def text(k):
    a=z[k]
    if a.dtype!=np.uint8 or a.ndim!=1: fail(f'{k}: type or shape')
    return json.loads(a.tobytes().decode(),parse_float=noninteger,parse_constant=noninteger)
  meta=text('meta'); U=integer(meta['U'],0,64,'U'); mu=rational(meta['mu'],'mu'); lam=rational(meta['lam'],'lambda'); size=integer(meta['table'],10,25,'table size')
  if U!=Uw: fail('U differs from the input file')
  if not 0<=lam<=1000 or abs(mu)>100: fail('lambda or mu out of range')
  tab=np.zeros((1<<size,4),np.int64); cnt=np.zeros(1,np.int64); res={}; C={}
  def put(P,Q,v):                                                # rational v, exact
    q,s=can(P,Q)
    if s: res[q]=res.get(q,0)+F(v)*one*s
  # e = 2 bonds x 2 spins x 2 directions of -c+_0u c_xu, plus U n_u n_d (c+_u c+_d c_d c_u = n_u n_d); F = <c_0u c_xd>
  put([orb(0,0,0)],[orb(0,1,0)],-8); put([orb(0,0,0),orb(1,0,0)],[orb(1,0,0),orb(0,0,0)],U); put([],[orb(0,0,0),orb(1,1,0)],-lam)
  ops=text('ops'); lams=text('lam'); sab=0.; nsq=0; tabN=None
  if type(ops) is not dict or type(lams) is not list or type(meta['blocks']) is not list or len(meta['blocks'])>1000: fail('format')
  if sorted(z.files)!=sorted(['meta','ops','lam']+[f'R{q}' for q in range(len(meta['blocks']))]): fail('arrays do not match the list of blocks')
  par={}
  for k,l in ops.items():
    if type(l) is not list: fail('operator format')
    par[k]=[]
    for p in l:
      if type(p) is not list or not p: fail('operator format')
      d={}
      for t in p:
        if type(t) is not list or len(t)!=2: fail('operator format')
        integer(t[0],-1024,1024,'operator coefficient'); P,Q=monomial(t[1],6); (P,s),(Q,t_)=ssort(P),ssort(Q)
        if s*t_: d[P,Q]=d.get((P,Q),0)+s*t_*t[0]
      d={a:b for a,b in d.items() if b}
      if len({len(P)-len(Q) for P,Q in d})!=1 or max(map(abs,d.values()))>1024: fail('operator without a definite charge, zero, or too large')
      par[k].append(d)
  I6=lambda v:np.array(v,np.int64)
  def flat(ps):
    ptr=[0];co=[];kk=[];PP=[];ll=[];QQ=[]
    for d in ps:
      for (P,Q),c in d.items(): co.append(c);kk.append(len(P));PP.append(arr(P));ll.append(len(Q));QQ.append(arr(Q))
      ptr.append
[... 2885 characters omitted ...]
<len(Q) or len(P)>5 or len(Q)>5 or (len(P)-len(Q))%2: fail('operator format')
    sab+=abs(v)*(1+U)*2.**14; qA=len(P)-len(Q)                  # at most 32 hopping and 2 interaction products per site, 8 sites, at most 4 contraction patterns each
    if sab>=2.0**62: fail('integer range')
    if cnt[0]*2>tab.shape[0]: fail('hash table full')
    if qA:
      k,s=can(P,Q)
      if s: C[k]=C.get(k,0)+s*qA*(v<<30)                         # sum_A l_A q_A A in units 2^-60
    v<<=30; S={site(o) for o in P+Q}
    for a,b in hterms(S): term([a],[b],P,Q,v); term(P,Q,[a],[b],-v)                                  # -l [ -c+_a c_b , A ]
    for x in S: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,-v*U); term(P,Q,[p,q],[q,p],v*U)
  def collect(tab,o,w):
    u=tab[tab[:,0]!=0]; c=canon_all(u[:,0],u[:,1],G)
    for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
      if s: o[a,b]=o.get((a,b),0)+w*s*((h<<30)+l)
  if tabN is not None: collect(tabN,C,-1); del tabN
  collect(tab,res,1); del tab
  for k,v in C.items(): res[k]=res.get(k,0)+mu*v                 # + mu C
  # spin rotations: phi([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
  rel=[];seen=set(); todo=list(res); known=set(todo); buf=np.zeros(16,np.int64)
  while todo:
    a,b=todo.pop(); k=decode(a,buf);P=buf[:k].tolist();l=decode(b,buf);Q=buf[:l].tolist()
    for i in range(k+l):
      P1,Q1=P[:],Q[:]
      if i<k:
        if P[i]&1: continue
        P1[i]^=1
      else:
        if not Q[i-k]&1: continue
        Q1[i-k]^=1
      x,y=np.array(P1+[0],np.int64),np.array(Q1+[0],np.int64)
      if not sort_sign(x,k)*sort_sign(y,l): continue
      e=encode(x,k,y,l)
      if e in seen: continue
      seen.add(e); r={}
      for j in range(k):
        if P1[j]&1: P2=P1[:];P2[j]^=1; q,s=can(P2,Q1); r[q]=r.get(q,0)+s
      for j in range(l):
        if not Q1[j]&1: Q2=Q1[:];Q2[j]^=1; q,s=can(P1,Q2); r[q]=r.get(q,0)-s
      r={q:v for q,v in r.items() if v and q is not None}
      for q in r:
        if q not in known: known.add(q); todo.append(q)
      if r: rel.append(r)
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items()}; o={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0)+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      elif f: o[k]=o.get(k,0)+f
    return o
  for r in rel:
    r=reduce(r)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  final={}
  for k,v in res.items():
    for a,b in reduce({k:v}).items(): final[a]=final.get(a,F(0))+b
  d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop((1,1),0))/one; nu=F(final.pop(en[0],0))/one/2; l1=sum(abs(v)*(1 if k[0]==k[1] else F(1,2)) for k,v in final.items())/one; c=r1-l1+nu*N0
  print(f'{name}: mu={mu} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
  return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},name=name)
def crude(C1,C2):                                               # bound of |phi(C2-C1)|
  return sum(abs(C2.get(k,0)-C1.get(k,0))*(1 if k[0]==k[1] else F(1,2)) for k in set(C1)|set(C2))/F(one)
if __name__=='__main__':
  w=json.load(open(sys.argv[1])); eup=[(rational(a,'density'),rational(b,'energy')) for a,b in w['e_upper']]; elo=rational(w['e_lower'],'energy'); U=integer(w['U'],0,64,'U')
  # window: a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8)
  hi=min([F(100)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0]); lo=max([F(-100)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0])
  groups=[]                                                      # families of certificates: one main line, side lines
  for g in w['families']:
    cs=sorted((certificate(f,U) for f in g),key=lambda c:c['mu'])
    if len({c['mu'] for c in cs})!=len(cs): fail('repeated chemical potential')
    if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
    groups.append(cs)
  print(f'window of chemical potentials [{float(lo):.4f},{float(hi):.4f}]')
  gup=lambda mu: min(eu-mu*(n-N0) for n,eu in eup)               # e(phi) - mu (n(phi)-7/8) <= gup(mu), concave in mu
  knots=sorted({lo,hi}|{c['mu'] for g in groups for c in g if lo<c['mu']<hi}); worst=F(0); lines_used={}
  for a,b in zip(knots,knots[1:]):
    L=[]                                                         # per family: (line at a, line at b), F <= s + t d ; both ends contain the interpolation error
    for g in groups:
      for c1,c2 in zip(g,g[1:]):
        if c1['mu']<=a and b<=c2['mu']:
          if 'x' not in c2: c2['x']=(c2['mu']-c1['mu'])/4*crude(c1['C'],c2['C'])
          e=c2['x']; best=None
          for n,eu in eup:                                       # one n' for the whole interval keeps the line linear in mu
            z=[]
            for m in(a,b):
              t=(c2['mu']-m)/(c2['mu']-c1['mu']); c=t*c1['c']+(1-t)*c2['c']; nu=t*c1['nu']+(1-t)*c2['nu']; z.append(((eu-m*(n-N0)-c+e)/c1['lam'],(m-nu)/c1['lam']))
            if best is None or max(z[0][0],z[1][0])<max(best[0][0],best[1][0]): best=z
          L.append(best)
    if not L: fail(f'no certificate covers [{float(a)},{float(b)}]')
    ev=lambda l,d:max(l[0][0]+l[0][1]*d,l[1][0]+l[1][1]*d)        # for t in [0,1] the line at mu lies below the larger of the two end lines
    g=lambda d:min(ev(l,d) for l in L); al=[x for l in L for x in l]; pts={-N0,2-N0,F(0)}
    for i,(s,t) in enumerate(al):
      if t: pts.add(-s/t)
      for s2,t2 in al[:i]:
        if t!=t2: pts.add((s2-s)/(t-t2))
    pts=sorted(p for p in pts if -N0<=p<=2-N0); val={p:max(g(p),F(0))**2 for p in pts}   # g is linear between neighbouring points, so max(g,0)^2 is convex there
    f2=max([val[F(0)]]+[(val[p]*q-val[q]*p)/(q-p) for p in pts if p<0 for q in pts if q>0])
    print(f'mu in [{float(a):.4f},{float(b):.4f}]: {len(L)} lines, at density 7/8 F <= {float(g(F(0))):.6f} (A {float(g(F(0)))*8**.5:.5f}); with the spread of densities A <= {(8*float(f2))**.5:.5f}')
    worst=max(worst,f2)
  A2=8*worst; A=F(-((-F(float(A2)**.5+1e-9)*10**5).__floor__()),10**5)
  if A*A<A2: fail('rounding')
  print(f'ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}'); print(json.dumps(dict(valid=True,A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
E
grep -o "A [0-9.]* A<=.*" ../logs/14.log; ls ../jobs; tail -9 ../logs/00.log
~~~~

### 2026-12-23T09:08:32Z output

~~~~
A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06 t 117
300 gpu float32 0.022410154342651367
300 gpu float64 0.03276658058166504
600 cpu 0.05154681205749512
600 gpu float32 0.047223806381225586
600 gpu float64 0.06624054908752441
1000 cpu 0.15380191802978516
1000 gpu float32 0.061865806579589844
1000 gpu float64 0.16254901885986328
exit 0
~~~~

### 2026-12-23T09:08:49Z tool call: Bash (Export stability blocks and test the new checker)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('sdp/export.py').read()
s=s.replace("    if kind: raise SystemExit('ground-state blocks are not exported')\n","    if kind: M*=2.                                        # the solver's matrix is w(O_i^+[K,O_j])+w([K,O_i]^+O_j)\n")
s=s.replace("blocks.append(dict(sector=nm,","blocks.append(dict(kind=kind,sector=nm,")
s=s.replace("def solve(kw,mu,lamF,out,","def solve(kw,mu,lamF,out,K={},").replace("make(family(**kw),'c',verbose=False); B=assemble(P,n=n,mu=None)","make(family(**kw),'c',K,verbose=False); m_=float(Fr(mu)); B=assemble(P,n=n,mu=(m_,m_))")
open('sdp/export.py','w').write(s)
E
cat > jobs/16.sh <<'E'
$PY -u - <<'P'
from export import *
from test3 import Kset
import json
s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2)
for mu in('1.6','1.8'): solve(s,mu,'7.0710678',f'cert/s_{mu}.npz'); solve(s,mu,'7.0710678',f'cert/sK_{mu}.npz',K=Kset('H')); solve(s,mu,'7.0710678',f'cert/sf_{mu}.npz',n=None,extra=1.7); solve(s,mu,'7.0710678',f'cert/sg_{mu}.npz',n=None,extra=3.4)
b={"U":8,"e_upper":[["7/8","-0.685484795"],["1","-0.461356589"],["1/2","-0.962545650"]],"e_lower":"-0.85250429"}
f=lambda p:[f'cert/{p}_1.6.npz',f'cert/{p}_1.8.npz']
json.dump(dict(b,families=[f('s')]),open('cert/t1.json','w')); json.dump(dict(b,families=[f('s'),f('sf'),f('sg')]),open('cert/t2.json','w')); json.dump(dict(b,families=[f('sK'),f('sf'),f('sg')]),open('cert/t3.json','w'))
P
for t in 1 2 3; do sed -i 's/^    if not L: fail/    if not L: continue\n    if not L: fail/' /dev/null; $PY cert/check_ceiling.py cert/t$t.json; done
E
sleep 40; cat logs/15.log | tail -1; ls jobs; grep -o "A [0-9.]* A<=.*" logs/14.log; tail -5 logs/16.log
~~~~

### 2026-12-23T09:09:30Z output

~~~~
exit 0
A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06 t 117
cert/sg_1.6.npz mu 1.6 lamF 7.0710678 lb -4.389173 dual -4.389124 t 3
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -2.460035611378787e-14 2.0759899618552704 280.3502758027043 null 5
certificate cert/s_1.8.npz 17947 bytes
cert/s_1.8.npz mu 1.8 lamF 7.0710678 lb -1.396569 dual -1.396536 t 3
~~~~

### 2026-12-23T09:09:33Z tool call: Bash (Read checker test output)

~~~~
sleep 25; cd WORK/h3; grep -v "stationarity\|relation\|^cert.*bytes\|certificate" logs/16.log; ps -eo pid,rss,etimes,args | grep "fam.py" | grep -v grep | cut -c1-60
~~~~

### 2026-12-23T09:09:59Z output

~~~~
cert/s_1.6.npz mu 1.6 lamF 7.0710678 lb -1.397204 dual -1.397152 t 4
cert/sK_1.6.npz mu 1.6 lamF 7.0710678 lb -1.394926 dual -1.394891 t 9
cert/sf_1.6.npz mu 1.6 lamF 7.0710678 lb -2.916873 dual -2.916724 t 5
cert/sg_1.6.npz mu 1.6 lamF 7.0710678 lb -4.389173 dual -4.389124 t 3
cert/s_1.8.npz mu 1.8 lamF 7.0710678 lb -1.396569 dual -1.396536 t 3
cert/sK_1.8.npz mu 1.8 lamF 7.0710678 lb -1.392829 dual -1.392697 t 7
cert/sf_1.8.npz mu 1.8 lamF 7.0710678 lb -2.914475 dual -2.914262 t 5
cert/sg_1.8.npz mu 1.8 lamF 7.0710678 lb -4.391213 dual -4.391157 t 7
sed: couldn't edit /dev/null: not a regular file
[row withheld: process or commit list]
~~~~

### 2026-12-23T09:10:01Z tool call: Bash (Read checker test output again)

~~~~
sleep 45; cd WORK/h3; grep -v "stationarity\|relation\|^cert.*bytes\|certificate cert\|lamF" logs/16.log; tail -2 logs/14.log | cut -c 1-300
~~~~

### 2026-12-23T09:10:46Z output

~~~~
sed: couldn't edit /dev/null: not a regular file
cert/s_1.6.npz: mu=8/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-3.698337824 sum|r_m|b_m=3.938e-05; e - lambda F >= -1.39719108 + 2.629927 (n - 7/8)  t=6s
cert/s_1.8.npz: mu=9/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-3.657399003 sum|r_m|b_m=2.384e-05; e - lambda F >= -1.39656009 + 2.583843 (n - 7/8)  t=1s
window of chemical potentials [0.2934,3.1292]
REJECTED: no certificate covers [0.2934436266666667,1.6]
sed: couldn't edit /dev/null: not a regular file
cert/s_1.6.npz: mu=8/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-3.698337824 sum|r_m|b_m=3.938e-05; e - lambda F >= -1.39719108 + 2.629927 (n - 7/8)  t=7s
cert/s_1.8.npz: mu=9/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-3.657399003 sum|r_m|b_m=2.384e-05; e - lambda F >= -1.39656009 + 2.583843 (n - 7/8)  t=0s
cert/sf_1.6.npz: mu=8/5 lambda=7.071068; 10 blocks, 67 squares, 65 multipliers, 20657 monomials, 1200 independent; r_1=-2.916723576 sum|r_m|b_m=6.980e-05; e - lambda F >= -1.42929327 + 1.700000 (n - 7/8)  t=1s
cert/sf_1.8.npz: mu=9/5 lambda=7.071068; 11 blocks, 64 squares, 65 multipliers, 20661 monomials, 1200 independent; r_1=-2.914262296 sum|r_m|b_m=1.064e-04; e - lambda F >= -1.42686846 + 1.700000 (n - 7/8)  t=1s
cert/sg_1.6.npz: mu=8/5 lambda=7.071068; 9 blocks, 71 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-4.389123734 sum|r_m|b_m=2.527e-05; e - lambda F >= -1.41414884 + 3.400000 (n - 7/8)  t=1s
cert/sg_1.8.npz: mu=9/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-4.391157272 sum|r_m|b_m=2.788e-05; e - lambda F >= -1.41618467 + 3.400001 (n - 7/8)  t=1s
window of chemical potentials [0.2934,3.1292]
REJECTED: no certificate covers [0.2934436266666667,1.6]
sed: couldn't edit /dev/null: not a regular file
cert/sK_1.6.npz: mu=8/5 lambda=7.071068; 11 blocks, 73 squares, 65 multipliers, 20636 monomials, 1198 independent; r_1=-3.674081134 sum|r_m|b_m=2.529e-05; e - lambda F >= -1.39491646 + 2.604789 (n - 7/8)  t=7s
cert/sK_1.8.npz: mu=9/5 lambda=7.071068; 14 blocks, 74 squares, 65 multipliers, 21003 monomials, 1200 independent; r_1=-3.636950007 sum|r_m|b_m=7.642e-05; e - lambda F >= -1.39277325 + 2.564861 (n - 7/8)  t=1s
cert/sf_1.6.npz: mu=8/5 lambda=7.071068; 10 blocks, 67 squares, 65 multipliers, 20657 monomials, 1200 independent; r_1=-2.916723576 sum|r_m|b_m=6.980e-05; e - lambda F >= -1.42929327 + 1.700000 (n - 7/8)  t=1s
cert/sf_1.8.npz: mu=9/5 lambda=7.071068; 11 blocks, 64 squares, 65 multipliers, 20661 monomials, 1200 independent; r_1=-2.914262296 sum|r_m|b_m=1.064e-04; e - lambda F >= -1.42686846 + 1.700000 (n - 7/8)  t=0s
cert/sg_1.6.npz: mu=8/5 lambda=7.071068; 9 blocks, 71 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-4.389123734 sum|r_m|b_m=2.527e-05; e - lambda F >= -1.41414884 + 3.400000 (n - 7/8)  t=0s
cert/sg_1.8.npz: mu=9/5 lambda=7.071068; 9 blocks, 70 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-4.391157272 sum|r_m|b_m=2.788e-05; e - lambda F >= -1.41618467 + 3.400001 (n - 7/8)  t=0s
window of chemical potentials [0.2934,3.1292]
REJECTED: no certificate covers [0.2934436266666667,1.6]
exit 1
b22b {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K n mu 1.7 lam 3.0 lb -1.47628 dual -1.47467 primal -1.47900 A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187
~~~~

### 2026-12-23T09:11:00Z tool call: Bash (Run a full window of small certificates for a first certified ceiling)

~~~~
cd WORK/h3; cat > sdp/window.py <<'E'
# one family of certificates over a grid of mu: window.py prefix "dict(...)" lamF nu|fixed "[mu strings]" [K name] [iters]
from export import *
from test3 import Kset
from fractions import Fraction as Fr
def family_run(prefix,kw,lamF,nu,mus,K={},it=700,first=None,polish=((3.,100),(3.,100),(3.,150)),U=8):
  P=make(family(**kw),'w',K,U=U); n=7/8 if nu is None else None; st=None; B0=None
  for a,mu in enumerate(mus):
    out=f'{prefix}_{mu}.npz'
    if os.path.exists(out): print('exists',out); continue
    m=float(Fr(mu)); t0=time.time()
    if B0 is None or K: B0=assemble(P,n=n,mu=(m,m))
    Bm,Bb,mo=relations(P,B0,mu=m); S=Solver(B0,Bm,Bb); 
    if st is not None: S.st=st
    c,c0=expand(P,B0['Ex'],B0['const'],energy(U=U,lam=float(Fr(lamF)),mu=0. if nu is None else float(Fr(nu)))); r=S.run(c,c0,iters=it if st is not None or first is None else first,polish=polish,verbose=0); st=S.st; certificate(P,B0,r,mo,out,lamF,mu,U=U)
    lb=r['lb']+(.875*float(Fr(nu)) if nu is not None else 0.); print(f"RES {out} lamF {lamF} nu {nu} c(7/8) {lb:.6f} (dual cost {r['dual']-r['lb']:.1e}) A at -.6855/-.6994: {(-.6855-lb)/float(Fr(lamF))*8**.5:.4f} {(-.69935-lb)/float(Fr(lamF))*8**.5:.4f} pr {r['pr']:.1e} t {time.time()-t0:.0f}",flush=True)
if __name__=='__main__':
  a=sys.argv; family_run(a[1],eval(a[2]),a[3],None if a[4]=='fixed' else a[4],eval(a[5]),K=Kset(a[6]) if len(a)>6 else {},it=int(a[7]) if len(a)>7 else 700)
E
cat > jobs/17.sh <<'E'
mkdir -p cert/w0; g="[f'{.25*i:.2f}' for i in range(1,14)]"; s="dict(R1=4,Ecs=((0,3),(1,2)),R2=2)"
$PY -u sdp/window.py cert/w0/a "$s" 7.0710678 fixed "$g" n 400
$PY -u sdp/window.py cert/w0/f "$s" 7.0710678 1.7 "$g" n 400
$PY -u sdp/window.py cert/w0/g "$s" 7.0710678 3.4 "$g" n 400
$PY - <<'P'
import json
g=[f'{.25*i:.2f}' for i in range(1,14)]
b={"U":8,"e_upper":[["7/8","-0.685484795"],["1","-0.461356589"],["15/16","-0.572434678"],["13/16","-0.772584692"],["3/4","-0.858592312"],["1/2","-0.962545650"]],"e_lower":"-0.85250429"}
json.dump(dict(b,families=[[f'cert/w0/{p}_{m}.npz' for m in g] for p in 'afg']),open('cert/w0/inputs.json','w'))
P
$PY cert/check_ceiling.py cert/w0/inputs.json
E
sleep 100; grep "RES\|mu in\|ACC\|REJ" logs/17.log; tail -1 logs/14.log | cut -c1-100
~~~~

### 2026-12-23T09:12:40Z output

~~~~
RES cert/w0/a_0.25.npz lamF 7.0710678 nu None c(7/8) -1.314875 (dual cost 8.5e-05) A at -.6855/-.6994: 0.2518 0.2462 pr 3.4e-04 t 6
RES cert/w0/a_0.50.npz lamF 7.0710678 nu None c(7/8) -1.343012 (dual cost 4.6e-05) A at -.6855/-.6994: 0.2630 0.2575 pr 1.3e-04 t 5
RES cert/w0/a_0.75.npz lamF 7.0710678 nu None c(7/8) -1.367486 (dual cost 4.0e-05) A at -.6855/-.6994: 0.2728 0.2673 pr 9.4e-05 t 5
RES cert/w0/a_1.00.npz lamF 7.0710678 nu None c(7/8) -1.384613 (dual cost 3.5e-05) A at -.6855/-.6994: 0.2796 0.2741 pr 1.1e-04 t 5
RES cert/w0/a_1.25.npz lamF 7.0710678 nu None c(7/8) -1.393508 (dual cost 4.1e-05) A at -.6855/-.6994: 0.2832 0.2777 pr 1.2e-04 t 6
RES cert/w0/a_1.50.npz lamF 7.0710678 nu None c(7/8) -1.396327 (dual cost 3.1e-05) A at -.6855/-.6994: 0.2843 0.2788 pr 1.0e-04 t 4
RES cert/w0/a_1.75.npz lamF 7.0710678 nu None c(7/8) -1.395969 (dual cost 1.4e-05) A at -.6855/-.6994: 0.2842 0.2786 pr 6.5e-05 t 3
RES cert/w0/a_2.00.npz lamF 7.0710678 nu None c(7/8) -1.394773 (dual cost 2.9e-04) A at -.6855/-.6994: 0.2837 0.2782 pr 7.2e-05 t 5
RES cert/w0/a_2.25.npz lamF 7.0710678 nu None c(7/8) -1.393122 (dual cost 4.8e-04) A at -.6855/-.6994: 0.2830 0.2775 pr 8.6e-05 t 3
RES cert/w0/a_2.50.npz lamF 7.0710678 nu None c(7/8) -1.390395 (dual cost 2.1e-04) A at -.6855/-.6994: 0.2820 0.2764 pr 5.9e-05 t 3
RES cert/w0/a_2.75.npz lamF 7.0710678 nu None c(7/8) -1.386564 (dual cost 1.6e-04) A at -.6855/-.6994: 0.2804 0.2749 pr 5.6e-05 t 5
RES cert/w0/a_3.00.npz lamF 7.0710678 nu None c(7/8) -1.380453 (dual cost 8.4e-05) A at -.6855/-.6994: 0.2780 0.2724 pr 5.5e-05 t 3
RES cert/w0/a_3.25.npz lamF 7.0710678 nu None c(7/8) -1.371366 (dual cost 1.1e-04) A at -.6855/-.6994: 0.2743 0.2688 pr 6.1e-05 t 3
RES cert/w0/f_0.25.npz lamF 7.0710678 nu 1.7 c(7/8) -1.367071 (dual cost 1.0e-04) A at -.6855/-.6994: 0.2726 0.2671 pr 4.5e-04 t 6
RES cert/w0/f_0.50.npz lamF 7.0710678 nu 1.7 c(7/8) -1.394825 (dual cost 6.8e-05) A at -.6855/-.6994: 0.2837 0.2782 pr 1.5e-04 t 3
RES cert/w0/f_0.75.npz lamF 7.0710678 nu 1.7 c(7/8) -1.416574 (dual cost 4.8e-05) A at -.6855/-.6994: 0.2924 0.2869 pr 7.0e-05 t 3
RES cert/w0/f_1.00.npz lamF 7.0710678 nu 1.7 c(7/8) -1.427999 (dual cost 6.3e-05) A at -.6855/-.6994: 0.2970 0.2915 pr 8.4e-05 t 4
RES cert/w0/f_1.25.npz lamF 7.0710678 nu 1.7 c(7/8) -1.431070 (dual cost 1.8e-04) A at -.6855/-.6994: 0.2982 0.2927 pr 8.8e-05 t 4
RES cert/w0/f_1.50.npz lamF 7.0710678 nu 1.7 c(7/8) -1.429865 (dual cost 3.9e-04) A at -.6855/-.6994: 0.2977 0.2922 pr 6.4e-05 t 3
RES cert/w0/f_1.75.npz lamF 7.0710678 nu 1.7 c(7/8) -1.427030 (dual cost 3.5e-04) A at -.6855/-.6994: 0.2966 0.2911 pr 4.6e-05 t 3
RES cert/w0/f_2.00.npz lamF 7.0710678 nu 1.7 c(7/8) -1.423258 (dual cost 2.9e-04) A at -.6855/-.6994: 0.2951 0.2896 pr 3.6e-05 t 4
RES cert/w0/f_2.25.npz lamF 7.0710678 nu 1.7 c(7/8) -1.418317 (dual cost 4.2e-04) A at -.6855/-.6994: 0.2931 0.2876 pr 5.0e-05 t 3
RES cert/w0/f_2.50.npz lamF 7.0710678 nu 1.7 c(7/8) -1.412027 (dual cost 9.2e-04) A at -.6855/-.6994: 0.2906 0.2851 pr 7.5e-05 t 4
RES cert/w0/f_2.75.npz lamF 7.0710678 nu 1.7 c(7/8) -1.402715 (dual cost 4.6e-04) A at -.6855/-.6994: 0.2869 0.2813 pr 5.8e-05 t 3
RES cert/w0/f_3.00.npz lamF 7.0710678 nu 1.7 c(7/8) -1.391307 (dual cost 3.2e-04) A at -.6855/-.6994: 0.2823 0.2768 pr 5.9e-05 t 3
b32 {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2), (3, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.34367 dual
~~~~

### 2026-12-23T09:12:43Z tool call: Bash (Read spread-3 result and the first certified ceiling)

~~~~
sleep 20; cd WORK/h3; grep -o "A [0-9.]* A<=.*" logs/14.log;grep "mu in\|ACC\|REJ\|window" logs/17.log; date
~~~~

### 2026-12-23T09:13:03Z output

~~~~
A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06 t 117
A 0.2699 A<= -0.6855:0.2633 -0.7:0.2575 -0.72:0.2495 | dual 0.2624 maxblock 572 mom 48435 rel 788 pr 2.6e-04 dr 3.9e-06 t 495
Wed Dec 23 04:13:03 EST 2026
~~~~

### 2026-12-23T09:13:21Z tool call: Bash (Read the first certified ceiling)

~~~~
sleep 40; cd WORK/h3; grep "mu in\|ACC\|REJ\|window" logs/17.log; ls jobs; cp ../h13/bounds_density.json /dev/null
~~~~

### 2026-12-23T09:14:03Z output

~~~~
(Bash completed with no output)
~~~~

### 2026-12-23T09:14:13Z tool call: Bash (Test a sharper interpolation between chemical potentials)

~~~~
cd WORK/h3; cat > sdp/bern.py <<'E'
# size of the interpolation error between two chemical potentials: crude 1-norm bound against a third semidefinite program (floating point)
from export import *
kw=dict(R1=4,Ecs=((0,3),(1,2)),R2=2); lamF=2.5*8**.5
P=make(family(**kw),'b',verbose=False); B0=assemble(P,n=7/8); Sf=None
def rows(m):
  Bm,Bb,mo=relations(P,B0,mu=m); return Bm,Bb,mo
c,c0=expand(P,B0['Ex'],B0['const'],energy(lam=lamF))
def sol(m):
  Bm,Bb,mo=rows(m); S=Solver(B0,Bm,Bb); r=S.run(c,c0,iters=700,verbose=0); return r,Bm,Bb,mo
S0=Solver(B0)
for m1,m2 in((1.5,1.7),(1.5,2.),(1.5,2.5),(.5,1.5)):
  r1,A1,b1,mo1=sol(m1); r2,A2,b2,mo2=sol(m2); allm=sorted(set(mo1)|set(mo2)); 
  l1=dict(zip(mo1,r1['lam'])); l2=dict(zip(mo2,r2['lam'])); d={}
  for m in allm:
    q=charge(m)
    if q: k,s=mid(P,m); d[k]=d.get(k,0)+s*q*(l2.get(m,0)-l1.get(m,0))
  crude=(m2-m1)/4*.5*sum(map(abs,d.values()))
  # Bernstein middle: h - lam F - 1/2 sum [ l1([H,A]-mu2 qA) + l2([H,A]-mu1 qA) ]
  i1={m:i for i,m in enumerate(mo1)}; i2={m:i for i,m in enumerate(mo2)}; g=c.copy(); g0=c0
  for m in mo1:
    if m in i2: g-=.5*l1[m]*A2[i2[m]].toarray().ravel(); g0+=.5*l1[m]*b2[i2[m]]
  for m in mo2:
    if m in i1: g-=.5*l2[m]*A1[i1[m]].toarray().ravel(); g0+=.5*l2[m]*b1[i1[m]]
  S0.st=None; rb=S0.run(g,g0,iters=700,verbose=0)
  print(f"mu {m1},{m2}: c1 {r1['lb']:.5f} c2 {r2['lb']:.5f} crude error {crude:.5f}; Bernstein middle {rb['lb']:.5f} -> error at t=1/2 {max(0,.5*(.5*(r1['lb']+r2['lb'])-rb['lb'])):.5f}",flush=True)
E
echo '$PY -u sdp/bern.py' > jobs/18.sh; sleep 75;  grep "mu in\|ACC\|REJ\|window" logs/17.log; cat logs/18.log | grep Bern
~~~~

### 2026-12-23T09:15:28Z output

~~~~
window of chemical potentials [0.2934,3.1292]
mu in [0.2934,0.5000]: 3 lines, at density 7/8 F <= 0.081448 (A 0.23037); with the spread of densities A <= 0.54592
mu in [0.5000,0.7500]: 3 lines, at density 7/8 F <= 0.090651 (A 0.25640); with the spread of densities A <= 0.50763
mu in [0.7500,1.0000]: 3 lines, at density 7/8 F <= 0.098081 (A 0.27742); with the spread of densities A <= 0.45764
mu in [1.0000,1.2500]: 3 lines, at density 7/8 F <= 0.103251 (A 0.29204); with the spread of densities A <= 0.40118
mu in [1.2500,1.5000]: 3 lines, at density 7/8 F <= 0.104424 (A 0.29536); with the spread of densities A <= 0.34680
mu in [1.5000,1.7500]: 3 lines, at density 7/8 F <= 0.102667 (A 0.29039); with the spread of densities A <= 0.29912
mu in [1.7500,2.0000]: 3 lines, at density 7/8 F <= 0.101445 (A 0.28693); with the spread of densities A <= 0.29417
mu in [2.0000,2.2500]: 3 lines, at density 7/8 F <= 0.097644 (A 0.27618); with the spread of densities A <= 0.27953
mu in [2.2500,2.5000]: 3 lines, at density 7/8 F <= 0.093111 (A 0.26336); with the spread of densities A <= 0.26338
mu in [2.5000,2.7500]: 3 lines, at density 7/8 F <= 0.088597 (A 0.25059); with the spread of densities A <= 0.25059
mu in [2.7500,3.0000]: 3 lines, at density 7/8 F <= 0.084071 (A 0.23779); with the spread of densities A <= 0.23825
mu in [3.0000,3.1292]: 3 lines, at density 7/8 F <= 0.079210 (A 0.22404); with the spread of densities A <= 0.22900
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.54593 for all ground states at density 7/8, U=8
mu 1.5,1.7: c1 -1.39705 c2 -1.39701 crude error 0.01079; Bernstein middle -1.39752 -> error at t=1/2 0.00024
mu 1.5,2.0: c1 -1.39705 c2 -1.39546 crude error 0.04260; Bernstein middle -1.39969 -> error at t=1/2 0.00172
mu 1.5,2.5: c1 -1.39705 c2 -1.39151 crude error 0.10720; Bernstein middle -1.40614 -> error at t=1/2 0.00593
mu 0.5,1.5: c1 -1.34325 c2 -1.39705 crude error 0.55616; Bernstein middle -1.41843 -> error at t=1/2 0.02414
~~~~

### 2026-12-23T09:16:05Z tool call: Bash (Queue an analysis of which operators carry weight)

~~~~
cd WORK/h3; grep -o "A [0-9.]* A<=.*" logs/14.log; ls jobs; cat > sdp/weights.py <<'E'
# weight of each operator family in the dual solution, to prune the set
from fam import *
def cls(p):
  m=max(canonp(p),key=len); s=[o[2:] for o in m]; n=len(m); return (n,charge(m),spread(s),max(n1(x) for x in s))
kw=dict(R1=4,Ecs=((0,3),(1,3),(2,2),(3,2)),R2=2); P,B,S,r,mo=one_('w32',kw,'n',1.7,2.5,500,ret=True)
z=r['z']; off=0; tot={}; import pickle; rec=[]
for (nm,ir,reps,kind,q0),(_,_,m,Fz,F0,s) in zip(P['blocks'],B['blocks']):
  ii,jj=np.triu_indices(m); v=r['X'][off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); X=np.zeros((m,m)); X[ii,jj]=v;X[jj,ii]=v; M=(F0+Fz@z).reshape(m,m); w=np.diag(X)*np.diag(M)
  for p,a in zip(reps,w): k=(nm,)+cls(p); t=tot.setdefault(k,[0,0.,0.]); t[0]+=1; t[1]+=a; t[2]=max(t[2],a); rec.append((nm,ir,p,a))
for k,t in sorted(tot.items()): print(k,t[0],f'sum {t[1]:.4f} max {t[2]:.5f}')
pickle.dump(rec,open('w32.pkl','wb')); a=np.sort([x[3] for x in rec])[::-1]; print('ops',len(a),'needed for 99% 99.9% 99.99% of the weight',[int(np.searchsorted(np.cumsum(a)/a.sum(),q)) for q in(.9,.99,.999,.9999)])
E
echo '$PY -u sdp/weights.py' > jobs/19.sh; python3 cores.py status | grep -i "h3\|free"
~~~~

### 2026-12-23T09:16:09Z tool call: SendMessage

~~~~
H3 interim: first certificate below 0.573 exists, A <= 0.54593; it is only a small test set, and 0.25 looks within reach.
Conditions: it uses your plain e_up values, e_low = -0.85250429 and my proof text, which is still to be written. The exact checker (hub/h3/cert/check_ceiling.py, integer arithmetic, own Wick expansion, input rules of the repaired check_sos.py) accepts the family of 39 small certificates in cert/w0. The poor number comes from badly placed helper certificates at small mu; around the likely mu the same set gives 0.30.
Method: stationarity w([H - mu N, A]) = 0 also for charged A, for every mu in the window [0.29, 3.13] that follows from your bounds and convexity. The ceiling hardly depends on mu.
Your three numbers, floating point, mu = 1.7, density 7/8:
| e_up | best set run so far | my guess for a larger set (about 10 min per certificate) |
|---|---|---|
| -0.685 | 0.261 | 0.251 |
| -0.70 | 0.255 | 0.246 |
| -0.72 | 0.247 | 0.238 |
So 0.25 needs the rotated e_up = -0.69935 (or better); with the plain value it would be marginal. 0.20 is out of reach of this set-up without a new idea.
Local minimality w(X*[H - mu N, X]) >= 0 is in (it also holds for the components, by the same argument with local quantum channels); it lowers the ceiling by only 0.002.
Next: certificates with the larger set over the mu window. A sharper interpolation needs about 13 of them.
~~~~

### 2026-12-23T09:16:20Z output

~~~~
A 0.2812 A<= -0.6855:0.2636 -0.7:0.2588 -0.72:0.2521 | dual 0.2631 maxblock 336 mom 18187 rel 253 pr 2.1e-04 dr 4.9e-06 t 117
A 0.2699 A<= -0.6855:0.2633 -0.7:0.2575 -0.72:0.2495 | dual 0.2624 maxblock 572 mom 48435 rel 788 pr 2.6e-04 dr 3.9e-06 t 495
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-23T09:16:20Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T09:17:15Z tool call: Bash (Add middle certificates to checker and search code, run small window)

~~~~
cd WORK/h3; python3 - <<'E'
p='cert/check_ceiling.py'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R("def certificate(name,Uw):\n","def certificate(name,Uw,ends=None):\n  \"\"\"ends=None: certificate at one mu.  ends=(c1,c2): middle certificate for the interval between two of them (part 2)\"\"\"\n")
R("tab=np.zeros((1<<size,4),np.int64); cnt=np.zeros(1,np.int64); res={}; C={}","tab=np.zeros((1<<size,4),np.int64); cnt=np.zeros(1,np.int64); tabH=np.zeros((1<<size,4),np.int64); cntH=np.zeros(1,np.int64); res={}; C={}; H={}")
R("    kind=integer(b['kind'],0,1,'kind of the block')\n","    kind=integer(b['kind'],0,1 if ends is None else 0,'kind of the block')\n")
R("sab=block(tab,cnt,G,I6(gs),chi,*A,*flat(O2),Xh,Xl,n1,sab)","sab=block(tabH,cntH,G,I6(gs),chi,*A,*flat(O2),Xh,Xl,-n1,sab)          # H part of the ground-state condition")
R("if mul(tab,cnt,arr(P1),len(P1),arr(Q1),len(Q1),arr(P2),len(P2),arr(Q2),len(Q2),h,l): fail('range')","if mul(tabH,cntH,arr(P1),len(P1),arr(Q1),len(Q1),arr(P2),len(P2),arr(Q2),len(Q2),h,l): fail('range')")
R("    if cnt[0]*2>tab.shape[0]: fail('hash table full')\n    if qA:\n","    if cntH[0]*2>tabH.shape[0]: fail('hash table full')\n    if qA:\n      if ends is not None: fail('charged multiplier in a middle certificate')\n")
R("term([a],[b],P,Q,v); term(P,Q,[a],[b],-v)                                  # -l [ -c+_a c_b , A ]","term([a],[b],P,Q,-v); term(P,Q,[a],[b],v)                                  # l [ -c+_a c_b , A ]")
R("term([p,q],[q,p],P,Q,-v*U); term(P,Q,[p,q],[q,p],v*U)","term([p,q],[q,p],P,Q,v*U); term(P,Q,[p,q],[q,p],-v*U)")
R("  collect(tab,res,1); del tab\n  for k,v in C.items(): res[k]=res.get(k,0)+mu*v                 # + mu C\n","""  collect(tab,res,1); del tab; collect(tabH,H,1); del tabH          # H = sum l_A [H,A] + H part of the ground-state blocks
  parts=[(H,F(-1)),(C,mu)] if ends is None else [(H,F(-1)),(ends[0]['H'],F(-1,2)),(ends[1]['H'],F(-1,2)),(ends[0]['C'],ends[1]['mu']/2),(ends[1]['C'],ends[0]['mu']/2)]
  for o,w in parts:
    if w:
      for k,v in o.items(): res[k]=res.get(k,0)+w*v
""")
R("return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},name=name)","return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},H={k:v for k,v in H.items() if v},name=name)")
i=s.index("def crude("); j=s.index("if __name__=='__main__':"); s=s[:i]+s[j:]
i=s.index("  groups=[]"); j=s.index("  A2=8*worst;")
s=s[:i]+'''  groups=[]                                                      # families of certificates: ends at increasing mu and one middle per interval
  for g in w['families']:
    cs=[certificate(f,U) for f in g['ends']]
    if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('family: ends in increasing order and one middle per interval')
    if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
    ms=[]
    for a,b,f in zip(cs,cs[1:],g['middles']):
      m=certificate(f,U,(a,b)); ms.append(m)
      if m['lam']!=a['lam']: fail('middle certificate with another lambda')
      a.pop('H'); a.pop('C')
    groups.append((cs,ms))
  print(f'window of chemical potentials [{float(lo):.4f},{float(hi):.4f}]')
  grid=[c['mu'] for c in groups[0][0]]
  if any([c['mu'] for c in g[0]]!=grid for g in groups): fail('all families need the same grid')
  if grid[0]>lo or grid[-1]<hi: fail('the grid does not cover the window')
  worst=F(0)
  for i,(a,b) in enumerate(zip(grid,grid[1:])):
    if b<=lo or a>=hi: continue
    # mu(t) = (1-t) a + t b.  lambda F <= eu - mu(t) (n'-7/8) + mu(t) d - [(1-t)^2 (c_1+nu_1 d) + 2t(1-t) (c_m+nu_m d) + t^2 (c_2+nu_2 d)]
    # = Bernstein form of degree 2 in t, so F lies below the largest of its three coefficient lines s + t' d
    L=[]
    for cs,ms in groups:
      best=None
      for n,eu in eup:
        z=[((eu-m*(n-N0)-c['c'])/c['lam'],(m-c['nu'])/c['lam']) for m,c in((a,cs[i]),((a+b)/2,ms[i]),(b,cs[i+1]))]
        if best is None or max(x[0] for x in z)<max(x[0] for x in best): best=z
      L.append(best)
    ev=lambda l,d:max(s+t*d for s,t in l); g=lambda d:min(ev(l,d) for l in L); al=[x for l in L for x in l]; pts={-N0,2-N0,F(0)}
    for k,(s,t) in enumerate(al):
      if t: pts.add(-s/t)
      for s2,t2 in al[:k]:
        if t!=t2: pts.add((s2-s)/(t-t2))
    pts=sorted(p for p in pts if -N0<=p<=2-N0); val={p:max(g(p),F(0))**2 for p in pts}   # g is linear between neighbouring points, so max(g,0)^2 is convex there
    f2=max([val[F(0)]]+[(val[p]*q-val[q]*p)/(q-p) for p in pts if p<0 for q in pts if q>0])   # concave envelope at 0 of the points
    print(f'mu in [{float(a):.4f},{float(b):.4f}]: at density 7/8 '+' '.join('/'.join(f'{float(s)*8**.5:.4f}' for s,t in l) for l in L)+f'; with the spread of densities A <= {(8*float(f2))**.5:.5f}')
    worst=max(worst,f2)
'''+s[j:]
s=s.replace("""Part 2: between two values of mu the convex combination of two certificates is used; it leaves t(1-t)(mu_2-mu_1) phi(C_2 - C_1),
   C = sum_A l_A q_A A + (kind 1) sum_ij (R^T R)_ij q_j sum_g chi_j(g) O_i+ g(O_j).   e(phi) <= e_up(n') + mu (n(phi) - n') for all n'.
""","""Part 2: write the expression of part 1 without squares of kind 0 as e - lambda F - H_c + mu_c C_c.  For mu = (1-t) mu_1 + t mu_2 the
   combination e - lambda F - [(1-t)H_1+t H_2] + mu [(1-t)C_1+t C_2] = (1-t)^2 E_1 + 2t(1-t) E_m + t^2 E_2 with
   E_m = e - lambda F - (H_1+H_2)/2 + (mu_2 C_1 + mu_1 C_2)/2, for which a middle certificate gives a third lower bound.
   e(phi) <= e_up(n') + mu (n(phi) - n') for all n'.
""")
open(p,'w').write(s)
E
cat > sdp/grid.py <<'E'
# certificates at the grid points of mu ("ends") and for the intervals ("middles").   resumable
from export import *
from fractions import Fraction as Fr
class Grid:
  def __init__(s,prefix,kw,lamF,nu=None,K={},U=8,**sk):
    s.pre,s.lamF,s.nu,s.U,s.K,s.sk=prefix,lamF,nu,U,K,sk; s.P=make(family(**kw),os.path.basename(prefix),K,U=U,verbose=True); s.n=7/8 if nu is None else None; s.S0=None
    s.B0=assemble(s.P,n=s.n,mu=(0.,0.)); s.B1=assemble(s.P,n=s.n,mu=(1.,1.)) if K else s.B0; s.nk=[b[3] for b in s.P['blocks']]
    s.R0=relations(s.P,s.B0,mu=0.); s.R1=relations(s.P,s.B0,mu=1.); assert s.R0[2]==s.R1[2]; s.lam=float(Fr(lamF)); s.nuf=lambda mu:0. if nu is None else float(Fr(nu(mu) if callable(nu) else nu)); s.warm=None
  def at(s,m):
    B=dict(s.B0); B['blocks']=[]
    for b0,b1,k in zip(s.B0['blocks'],s.B1['blocks'],s.nk):
      if not k: B['blocks'].append(b0); continue
      # the diagonal scaling differs between the two assemblies; undo it
      sc=np.outer(b0[5],b0[5]).ravel()/np.outer(b1[5],b1[5]).ravel(); Fz=b0[3]+m*(sp.diags(sc)@b1[3]-b0[3]); F0=b0[4]+m*(sc*b1[4]-b0[4]); B['blocks'].append([*b0[:3],Fz.tocsr(),F0,b0[5]])
    return B,s.R0[0]+m*(s.R1[0]-s.R0[0]),s.R0[1]+m*(s.R1[1]-s.R0[1])
  def obj(s,mu): return expand(s.P,s.B0['Ex'],s.B0['const'],energy(U=s.U,lam=s.lam,mu=s.nuf(mu)))
  def rep(s,out,r,mu,t0):
    lb=r['lb']+.875*s.nuf(mu); m=float(Fr(mu)) if isinstance(mu,str) else mu
    print(f"RES {out} c(7/8) {lb:.6f} dual cost {r['dual']-r['lb']:.1e} A {(-.685484-lb)/s.lam*8**.5:.4f} {(-.699353-lb)/s.lam*8**.5:.4f} pr {r['pr']:.1e} t {time.time()-t0:.0f}",flush=True)
  def end(s,mu,it=700,first=None,**kw):
    out=f'{s.pre}_{mu}.npz'; sol=f'{s.pre}_{mu}.sol.npz'
    if os.path.exists(sol): s.warm=s.load(sol)[:3]; return
    t0=time.time(); B,Bm,Bb=s.at(float(Fr(mu))); S=Solver(B,Bm,Bb,**s.sk); S.st=s.warm; c,c0=s.obj(mu); r=S.run(c,c0,iters=it if s.warm is not None or first is None else first,verbose=0,**kw); s.warm=S.st
    certificate(s.P,B,r,s.R0[2],out,s.lamF,mu,U=s.U); np.savez(sol,X=S.st[0],z=S.st[1],sig=S.st[2],Xf=r['X'],lam=r['lam']); s.rep(out,r,mu,t0)
  def load(s,sol): a=np.load(sol); return a['X'],a['z'],float(a['sig']),a['Xf'],a['lam']
  def middle(s,m1,m2,it=500,**kw):
    out=f'{s.pre}_{m1}_{m2}.npz'
    if os.path.exists(out): return
    t0=time.time(); a,b=[s.load(f'{s.pre}_{m}.sol.npz') for m in(m1,m2)]; f1,f2=float(Fr(m1)),float(Fr(m2)); c1,k1=s.obj(m1); c2,k2=s.obj(m2); c=(c1+c2)/2; c0=(k1+k2)/2
    H,h=s.R0[:2]; N=s.R0[0]-s.R1[0]; nn=s.R0[1]-s.R1[1]             # row(mu) = H - mu N, right side h - mu nn
    for l,f in((a[4],f2),(b[4],f1)): c=c-.5*((H-f*N).T@l); c0+=.5*((h-f*nn)@l)
    if any(s.nk):                                                # ground-state blocks: X.(part0 - mu part1) with the other end's mu
      off=0; o=[]
      for bl,k in zip(s.B0['blocks'],s.nk): o.append(off); off+=bl[2]*(bl[2]+1)//2
      for X,f in((a[3],f2),(b[3],f1)):
        B=s.at(f)[0]
        for bl,k,i in zip(B['blocks'],s.nk,o):
          if k: m=bl[2]; ii,jj=np.triu_indices(m); q=ii*m+jj; w=np.where(ii==jj,1.,np.sqrt(2.)); x=X[i:i+len(ii)]*w; c=c-.5*(bl[3][q].T@x); c0-=.5*(bl[4][q]@x)
    if s.S0 is None:
      s.Pm=dict(s.P); s.Pm['blocks']=[b for b,k in zip(s.P['blocks'],s.nk) if not k]; s.Bmid=dict(s.B0); s.Bmid['blocks']=[b for b,k in zip(s.B0['blocks'],s.nk) if not k]
      ne=[i for i,m in enumerate(s.R0[2]) if charge(m)==0]; s.mn=[s.R0[2][i] for i in ne]; s.S0=Solver(s.Bmid,s.R0[0][ne],s.R0[1][ne],**s.sk)
    n0=len(s.S0.b0); assert not any(s.nk) or s.nk==sorted(s.nk); s.S0.st=((a[0][:n0]+b[0][:n0])/2,(a[1]+b[1])/2,(a[2]*b[2])**.5)
    r=s.S0.run(c,c0,iters=it,verbose=0,**kw); certificate(s.Pm,s.Bmid,r,s.mn,out,s.lamF,m1,U=s.U); s.rep(out,r,m1,t0)
def inputs(fams,grid,eup,out,elo='-0.85250429',U=8):
  json.dump(dict(U=U,e_upper=eup,e_lower=elo,families=[dict(ends=[f'{p}_{m}.npz' for m in grid],middles=[f'{p}_{a}_{b}.npz' for a,b in zip(grid,grid[1:])]) for p in fams]),open(out,'w'),indent=1)
PLAIN=[["7/8","-0.685484795"],["1","-0.461356589"],["15/16","-0.572434678"],["13/16","-0.772584692"],["3/4","-0.858592312"],["1/2","-0.962545650"]]
ROT=[["7/8","-0.699353774"],["1","-0.480266022"],["15/16","-0.588554295"],["13/16","-0.784791268"],["3/4","-0.868774470"],["1/2","-0.966147961"]]
E
cat > jobs/18b.sh <<'E'
mkdir -p cert/w1
$PY -u - <<'P'
from grid import *
from test3 import Kset
s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2); g=['0.25','0.75','1.25','1.75','2.25','2.75','3.25']
sh=lambda x:(lambda mu:str(Fr(mu)+Fr(x)))
for p,nu,K in(('a',None,Kset('H')),('f',sh('0.7'),{}),('g',sh('-0.5'),{})):
  G_=Grid(f'cert/w1/{p}',s,'7.0710678',nu,K)
  for m in g: G_.end(m,it=400)
  for a,b in zip(g,g[1:]): G_.middle(a,b,it=300)
inputs(['cert/w1/a','cert/w1/f','cert/w1/g'],g,PLAIN,'cert/w1/plain.json'); inputs(['cert/w1/a','cert/w1/f','cert/w1/g'],g,ROT,'cert/w1/rot.json')
P
$PY cert/check_ceiling.py cert/w1/plain.json
$PY cert/check_ceiling.py cert/w1/rot.json | tail -10
E
sleep 60; grep -v "relation\|station\|^cert.*bytes\|^certif" logs/18b.log | cut -c1-250; tail -30 logs/19.log | cut -c1-250; grep -o "A [0-9.]* A<=.*" logs/14.log|tail -1
~~~~

### 2026-12-23T09:18:15Z output

~~~~
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13
RES cert/w1/a_0.25.npz c(7/8) -1.307175 dual cost 4.2e-05 A 0.2487 0.2431 pr 5.5e-04 t 3
RES cert/w1/a_0.75.npz c(7/8) -1.366708 dual cost 4.1e-05 A 0.2725 0.2669 pr 1.4e-04 t 4
RES cert/w1/a_1.25.npz c(7/8) -1.393231 dual cost 3.0e-05 A 0.2831 0.2776 pr 1.9e-04 t 2
RES cert/w1/a_1.75.npz c(7/8) -1.392855 dual cost 1.2e-04 A 0.2829 0.2774 pr 1.4e-04 t 2
RES cert/w1/a_2.25.npz c(7/8) -1.384773 dual cost 2.4e-04 A 0.2797 0.2742 pr 1.2e-04 t 2
RES cert/w1/a_2.75.npz c(7/8) -1.369067 dual cost 1.9e-04 A 0.2734 0.2679 pr 1.4e-04 t 2
RES cert/w1/a_3.25.npz c(7/8) -1.340394 dual cost 1.9e-04 A 0.2620 0.2564 pr 2.0e-04 t 2
RES cert/w1/a_0.25_0.75.npz c(7/8) -1.350324 dual cost 4.7e-05 A 0.2659 0.2604 pr 1.2e-04 t 2
RES cert/w1/a_0.75_1.25.npz c(7/8) -1.393254 dual cost 1.8e-05 A 0.2831 0.2776 pr 7.4e-05 t 1
RES cert/w1/a_1.25_1.75.npz c(7/8) -1.401515 dual cost 6.2e-05 A 0.2864 0.2809 pr 7.8e-05 t 2
RES cert/w1/a_1.75_2.25.npz c(7/8) -1.392040 dual cost 4.5e-04 A 0.2826 0.2771 pr 9.2e-05 t 2
RES cert/w1/a_2.25_2.75.npz c(7/8) -1.382486 dual cost 2.9e-04 A 0.2788 0.2733 pr 6.2e-05 t 2
RES cert/w1/a_2.75_3.25.npz c(7/8) -1.362159 dual cost 2.0e-04 A 0.2707 0.2651 pr 6.3e-05 t 2
monomials 1718 independent 1202 blocks [('h', 'A1', 61, 0), ('h', 'A2', 21, 0), ('h', 'B1', 61, 0), ('h', 'B2', 21, 0), ('h', 'E', 80, 0), ('s', 'A1', 21, 0), ('s', 'A2', 3, 0), ('s', 'B1', 19, 0), ('s', 'B2', 5, 0), ('s', 'E', 20, 0), ('v', 'A1', 13
RES cert/w1/f_0.25.npz c(7/8) -1.469655 dual cost 1.5e-04 A 0.3137 0.3081 pr 4.9e-04 t 3
RES cert/w1/f_0.75.npz c(7/8) -1.442240 dual cost 2.6e-05 A 0.3027 0.2972 pr 1.3e-04 t 4
RES cert/w1/f_1.25.npz c(7/8) -1.414476 dual cost 1.3e-04 A 0.2916 0.2860 pr 1.1e-04 t 5
RES cert/w1/f_1.75.npz c(7/8) -1.396749 dual cost 7.9e-05 A 0.2845 0.2790 pr 7.4e-05 t 3
RES cert/w1/f_2.25.npz c(7/8) -1.399713 dual cost 4.7e-04 A 0.2857 0.2801 pr 6.9e-05 t 5
RES cert/w1/f_2.75.npz c(7/8) -1.423899 dual cost 4.2e-04 A 0.2954 0.2898 pr 6.7e-05 t 4
RES cert/w1/f_3.25.npz c(7/8) -1.469195 dual cost 2.4e-04 A 0.3135 0.3079 pr 6.6e-05 t 2
A 0.2663 A<= -0.6855:0.2589 -0.7:0.2531 -0.72:0.2451 | dual 0.2580 maxblock 584 mom 38553 rel 213 pr 2.0e-04 dr 3.0e-06 t 365
~~~~

### 2026-12-23T09:09:34Z context limit reached

~~~~
The harness replaced the earlier conversation by a summary (left out here).
~~~~

### 2026-12-23T09:18:18Z tool call: Bash (Check queue state, small window result, operator weights)

~~~~
cd WORK/h3; date; ls jobs done logs | tail -60; grep "RES" logs/18b.log | tail -14 | cut -c1-160; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" logs/18b.log | cut -c1-260; tail -40 logs/19.log | cut -c1-250; free -m | head -2; tail -1 /proc/pressure/memory
~~~~

### 2026-12-23T09:18:19Z output

~~~~
Wed Dec 23 04:18:18 EST 2026
done:
00.sh
00b.sh
00c.sh
01.sh
02.sh
03.sh
04.sh
05.sh
06.sh
07.sh
08.sh
09.sh
10.sh
11.sh
12.sh
13.sh
14.sh
15.sh
16.sh
17.sh
18.sh
18b.sh
19.sh

jobs:

logs:
00.log
00b.log
00c.log
01.log
02.log
03.log
04.log
05.log
06.log
07.log
08.log
09.log
10.log
11.log
12.log
13.log
14.log
15.log
16.log
17.log
18.log
18b.log
19.log
RES cert/w1/a_0.25_0.75.npz c(7/8) -1.350324 dual cost 4.7e-05 A 0.2659 0.2604 pr 1.2e-04 t 2
RES cert/w1/a_0.75_1.25.npz c(7/8) -1.393254 dual cost 1.8e-05 A 0.2831 0.2776 pr 7.4e-05 t 1
RES cert/w1/a_1.25_1.75.npz c(7/8) -1.401515 dual cost 6.2e-05 A 0.2864 0.2809 pr 7.8e-05 t 2
RES cert/w1/a_1.75_2.25.npz c(7/8) -1.392040 dual cost 4.5e-04 A 0.2826 0.2771 pr 9.2e-05 t 2
RES cert/w1/a_2.25_2.75.npz c(7/8) -1.382486 dual cost 2.9e-04 A 0.2788 0.2733 pr 6.2e-05 t 2
RES cert/w1/a_2.75_3.25.npz c(7/8) -1.362159 dual cost 2.0e-04 A 0.2707 0.2651 pr 6.3e-05 t 2
RES cert/w1/f_0.25.npz c(7/8) -1.469655 dual cost 1.5e-04 A 0.3137 0.3081 pr 4.9e-04 t 3
RES cert/w1/f_0.75.npz c(7/8) -1.442240 dual cost 2.6e-05 A 0.3027 0.2972 pr 1.3e-04 t 4
RES cert/w1/f_1.25.npz c(7/8) -1.414476 dual cost 1.3e-04 A 0.2916 0.2860 pr 1.1e-04 t 5
RES cert/w1/f_1.75.npz c(7/8) -1.396749 dual cost 7.9e-05 A 0.2845 0.2790 pr 7.4e-05 t 3
RES cert/w1/f_2.25.npz c(7/8) -1.399713 dual cost 4.7e-04 A 0.2857 0.2801 pr 6.9e-05 t 5
RES cert/w1/f_2.75.npz c(7/8) -1.423899 dual cost 4.2e-04 A 0.2954 0.2898 pr 6.7e-05 t 4
RES cert/w1/f_3.25.npz c(7/8) -1.469195 dual cost 2.4e-04 A 0.3135 0.3079 pr 6.6e-05 t 2
RES cert/w1/f_0.25_0.75.npz c(7/8) -1.683162 dual cost 3.5e-04 A 0.3991 0.3935 pr 1.3e-04 t 3
               total        used        free      shared  buff/cache   available
Mem:           52201       23396        7213        9315       31437       28805
full avg10=0.00 avg60=0.00 avg300=0.00 total=14843092169
~~~~

### 2026-12-23T09:18:39Z tool call: Bash (Check GPU, core ledger and folder state)

~~~~
cd WORK/h3; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv; python3 cores.py status | tail -20; ls; ls est sdp cert | head -80; wc -l sdp/*.py cert/*.py; cat logs/19.log | head; cat runner.sh
~~~~

### 2026-12-23T09:18:40Z tool call: Bash (Reread the parent proof for the statements I rely on)

~~~~
cd WORK/; ls h13 h13/lower review-h13; sed -n 1,200p h13/proof.md
~~~~

### 2026-12-23T09:18:43Z output

~~~~
/bin/bash: line 1: nvidia-smi: command not found
core cpus         use%  holder
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
cert
done
est
jobs
logs
r.sh
run_m.log
runner.sh
sdp
cert:
check_ceiling.py
e_hi.npz
e_lo.npz
sK_1.6.npz
sK_1.8.npz
s_1.6.npz
s_1.8.npz
sf_1.6.npz
sf_1.8.npz
sg_1.6.npz
sg_1.8.npz
t1.json
t2.json
t3.json
w0
w1
w_test.json

est:
__pycache__
ed.py
gate.py
r84.npz
rdm.py

sdp:
__pycache__
bern.py
export.py
fam.py
gen2
gen2.cpp
grid.py
prof.py
q0.bin
q1.bin
q2.bin
scan.py
sos.py
t_m.bin
test0.py
test1.py
test2.py
test3.py
weights.py
window.py
x_m.bin
x_s.bin
x_s3.bin
   25 sdp/bern.py
   25 sdp/export.py
   12 sdp/fam.py
   47 sdp/grid.py
    6 sdp/prof.py
    9 sdp/scan.py
  276 sdp/sos.py
    6 sdp/test0.py
   18 sdp/test1.py
   12 sdp/test2.py
   18 sdp/test3.py
   11 sdp/weights.py
   17 sdp/window.py
  407 cert/check_ceiling.py
  889 total
#!/bin/bash
# takes jobs/NAME.sh in name order, one at a time, on the claimed core; exits after 15 idle minutes
cd WORK/h3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD/sdp PY=python
idle=0
while [ $idle -lt 900 ]; do
  j=$(ls jobs/*.sh 2>/dev/null | head -1)
  if [ -z "$j" ]; then sleep 1; idle=$((idle+1)); continue; fi
  idle=0; b=$(basename $j .sh); mv $j done/$b.sh; ( . done/$b.sh ) > logs/$b.log 2>&1; echo "exit $?" >> logs/$b.log
done
~~~~

### 2026-12-23T09:18:43Z output

~~~~
h13:
README.md
and22.log
and23.log
and23.npy
and24.log
and24.npy
and33.npy
and34.log
and34.npy
and34b.log
anderson.py
anderson2.py
bounds.json
bounds_density.json
check_output.txt
density
dmrg.py
dress
h3.py
h3_22.log
h3_23.log
h3_33.log
h6free.py
log.md
lower
lti.py
proof.md
ref
run
s44.log
s84.log
sdp
strip.py
test_reject.py
upper
wulff.py

h13/lower:
bad23.json
c23.json
c33.json
c33.log
check_lower.py
check_sos.py
make_cert.py
sos_cert.log
sos_cert.npz
sos_free_cert.npz
sos_small_cert.npz
test_reject.log
test_sos_algebra.py

review-h13:
c33mod.py
chain.log
chain.sh
cluster33.log
cluster33.py
exploit.py
forged.npz
frac.py
mc.log
mc_sign.py
mps_ld.log
my_alg_test.py
my_mps.py
my_sos.log
my_sos.py
my_sos2.py
round2
run.sh
sos2.log
states.log
states.py
their_sos.log
their_upper.log
# Certified bounds on e(7/8) of the square-lattice Hubbard model at U = 8: statements and proofs

## 1. Conventions

- H_Λ = −Σ_{⟨ij⟩⊂Λ,σ} (c†_iσ c_jσ + h.c.) + U Σ_{i∈Λ} n_i↑ n_i↓, nearest-neighbour bonds of the square lattice, t = 1, U = 8. No chemical potential and no shift are included in H.
- E(Λ,N) is the lowest eigenvalue of H_Λ on states with N electrons (all S_z).
- e(n) = lim E(Λ_k,N_k)/|Λ_k| over open rectangles Λ_k whose sides tend to infinity, with N_k/|Λ_k| → n. Order of limits: ground state at fixed N first, then volume.

**Lemma 0.** The limit exists. It equals inf E(Λ,N)/|Λ| over open rectangles with N = n|Λ|. It is unchanged if Λ_k is a torus (periodic boundary conditions).

*Proof.* (a) *Subadditivity.* Let Λ be a disjoint union of open rectangles Λ_a, and let φ_a be a state on Λ_a with N_a electrons. Write φ_a = Φ_a†|0⟩ with Φ_a† a polynomial of degree N_a in the creation operators of Λ_a, and Ψ = Φ_1†Φ_2†…|0⟩. The norm factorises, ⟨Ψ|Ψ⟩ = Π⟨φ_a|φ_a⟩: order the creation operators of Fock space rectangle by rectangle; then Ψ is the tensor product of the φ_a in the occupation basis. An operator inside Λ_a that contains an even number of fermion operators acts only on that factor, because its Jordan–Wigner strings outside Λ_a cancel. A bond term c†_iσ c_jσ with i ∈ Λ_a, j ∈ Λ_b, a ≠ b, changes N_a by one. Ψ has fixed N_a, so the expectation value of the bond term is zero. The interaction has no terms between different rectangles. Hence ⟨H_Λ⟩_Ψ = Σ_a ⟨H_{Λ_a}⟩_{φ_a} and E(Λ,ΣN_a) ≤ Σ_a E(Λ_a,N_a). (1)

(b) *Limit.* Let n = r/q in lowest terms and I = inf E(Λ_0,n|Λ_0|)/|Λ_0| over all open rectangles for which n|Λ_0| is an integer. I is finite, because H_Λ ≥ −8|Λ|.

*Change of N.* Adding an electron (N < 2|Λ|) or removing one (N > 0) raises E(Λ,·) by at most κ = 4 + U. To see this, use the trial states c†_iσψ (or c_iσψ) with ψ a
[... 13522 characters omitted ...]
utes the r's.

- All numbers in the file must be integers of fixed type and range (|coefficient| ≤ 2¹⁰, |coordinate| ≤ 15, |λ_A| ≤ 2⁴⁴ in units 2⁻³⁰, R in 32 bits); anything else is rejected before use.
- R^T R is formed exactly: R is split into 15-bit parts, whose products stay below 2⁵³. The result is stored as X_h 2³⁰ + X_l.
- Products are normal ordered with Wick's theorem: c_{Q}c†_{P} is the sum over all sets of contracted equal orbitals, with the sign of the permutation. Coefficients are accumulated in 64-bit integers. Before each product the program adds a bound on its absolute value, computed in floating point from the range-checked factors, and stops if the total reaches 2⁶². So no overflow can occur. Orbitals outside a 31×31 window, products with more than six creation or annihilation operators and products of extent above 15 do not fit the integer code of a monomial and lead to rejection.
- Each monomial is replaced by the smallest image under translations, D4, spin flip and Hermitian conjugation, with its sign; monomials equal to minus one of their images are dropped.
- Relations ω([S⁺,A]) = 0 are generated from all monomials that occur and used to eliminate monomials with rational arithmetic.

The search used semidefinite programming in the form introduced for lattice models by Han, arXiv:2006.06002.
~~~~

### 2026-12-23T09:18:46Z tool call: Bash (GPU state, timing results, operator weights, small window)

~~~~
cd WORK/h3; /usr/lib/wsl/lib/nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv; /usr/lib/wsl/lib/nvidia-smi | tail -12;  cat logs/00.log logs/00b.log logs/00c.log | head -40; date; tail -45 logs/19.log | cut -c1-200; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" logs/18b.log | cut -c1-260
~~~~

### 2026-12-23T09:18:47Z tool call: Bash (Reread the search module)

~~~~
cd WORK/h3; cat sdp/sos.py
~~~~

### 2026-12-23T09:18:47Z output

~~~~
memory.used [MiB], memory.free [MiB], utilization.gpu [%]
2925 MiB, 13185 MiB, 92 %
[row withheld: process or commit list]
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
[row withheld: process or commit list]
|        ID   ID                                                               Usage      |
|=========================================================================================|
[row withheld: process or commit list]
+-----------------------------------------------------------------------------------------+
300 cpu 0.009858369827270508
300 gpu float32 0.022410154342651367
300 gpu float64 0.03276658058166504
600 cpu 0.05154681205749512
600 gpu float32 0.047223806381225586
600 gpu float64 0.06624054908752441
1000 cpu 0.15380191802978516
1000 gpu float32 0.061865806579589844
1000 gpu float64 0.16254901885986328
exit 0
E -20.937721707566926 per site -0.6543038033614664 traces 0.9999999999999991 1.0000000000000004 t 6.982915639877319
exit 0
WORK/h3/est/gate.py:52: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /__w/pytorch/pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:820.)
  for it in range(3): e=opt.step(cl); print('gain per site',(float(energy(th))-e0)/(Lx*Ly),'per cut bond',(float(energy(th))-e0)/Lx,flush=True)
gain per site -0.014372938202509178 per cut bond -0.05749175281003671
gain per site -0.014372938202509178 per cut bond -0.05749175281003671
gain per site -0.014372938202509178 per cut bond -0.05749175281003671
gens [(1, 4), (2, 8), (3, 6), (3, 9), (3, 12), (6, 9), (6, 12), (7, 13), (9, 12), (11, 14)]
[-0.004 -0.004  0.08  -0.08   0.001 -0.    -0.082  0.001  0.082  0.001]
exit 0
Wed Dec 23 04:18:47 EST 2026
~~~~

### 2026-12-23T09:18:47Z output

~~~~
# search code: moment problem on the infinite lattice for states without particle-number symmetry (d-wave twisted D4, spin rotations,
# translations, complex conjugation).  Floating point; the exact check is done elsewhere.
import subprocess,itertools,numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,time,sys,os
D=os.environ.get('SOSDIR',os.path.dirname(os.path.abspath(__file__))); BIN=os.path.dirname(os.path.abspath(__file__))+'/gen2'
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
B1=[1,1,1,1,-1,-1,-1,-1]
g_=lambda g,p:(G[g][0]*p[0]+G[g][1]*p[1],G[g][2]*p[0]+G[g][3]*p[1])
IR={'A1':[(g,1) for g in range(8)],'A2':[(g,1 if g in(0,3,5,6) else -1) for g in range(8)],'B1':[(g,1 if g<4 else -1) for g in range(8)],
    'B2':[(g,1 if g in(0,3,4,7) else -1) for g in range(8)],'E':[(0,1),(1,-1),(2,1),(3,-1)]}
key=lambda o:(o[0],o[2],o[3],o[1])
def sortl(m):
  m=list(m); s=1
  for i in range(1,len(m)):
    j=i
    while j>0 and key(m[j])<key(m[j-1]): m[j],m[j-1]=m[j-1],m[j]; s=-s; j-=1
  return tuple(m),(0 if any(m[i]==m[i-1] for i in range(1,len(m))) else s)
def canonp(p):
  d={}
  for c,m in p:
    m,s=sortl(m)
    if s: d[m]=d.get(m,0)+c*s
  return {k:v for k,v in d.items() if v}
poly=lambda d:[(c,list(m)) for m,c in d.items()]
charge=lambda m:sum(1-2*o[0] for o in m)
def actp(g,p): return [(c,[(o[0],o[1],*g_(g,o[2:])) for o in m]) for c,m in p]
conj=lambda p:[(c,[(1-o[0],o[1],o[2],o[3]) for o in m[::-1]]) for c,m in p]
flip=lambda p:[(c,[(o[0],1-o[1],o[2],o[3]) for o in m]) for c,m in p]
fc=lambda p:flip(conj(p))
C=lambda s,x:(0,s,*x)
A=lambda s,x:(1,s,*x)
# operators annihilating one electron net, S_z change -1/2 (lowest weight)
def c1(z): return [(1,[A(0,z)])]
def Ec(x,y,z): return [(1,[C(s,x),A(s,y),A(0,z)]) for s in(0,1)]
def quart(x,y,z): return [(1,[C(1,x),A(0,y),A(0,z)])]
def one(): return [(1,[])]
def E1(x,y): return [(1,[C(s,x),A(s,y)]) for s in(0,1)]
def EE(x,y,z,w): return [(1,[C(s,x),C(r,z),A(r,w),A(s,y)]) for s in(0,1) for r in(0,1)]
def T1(x,y): return [(1,[C(0,x),A(1,y)])]                       # S_z +1
def TE(x,y,z,w): return [(1,[C(0,x),C(r,z),A(r,w),A(1,y)]) for r in(0,1)]
def D0(x,y): return [(1,[A(0,x),A(1,y)]),(1,[A(0,y),A(1,x)])]
def D1(x,y): return [(1,[A(1,x),A(1,y)])]                       # c_d c_d : S_z +1
def ED0(z,w,x,y): return [(c,[C(r,z),A(r,w)]+m) for r in(0,1) for c,m in D0(x,y)]
def ED1(z,w,x,y): return [(c,[C(r,z),A(r,w)]+m) for r in(0,1) for c,m in D1(x,y)]
def EEc(a,b,x,y,z): return [(1,[C(r,a),C(s,x),A(s,y),A(r,b),A(0,z)]) for s in(0,1) for r in(0,1)]
def ccc(x,y,z): return [(1,[A(0,x),A(1,y),A(0,z)]),(-1,[A(1,x),A(0,y),A(0,z)])]
n1=lam
[... 12000 characters omitted ...]
  t0=time.time(); A,At,b0=s.mA,s.mAt,s.b0; nb0=np.linalg.norm(b0); nc=np.linalg.norm(c)
    if s.st is None or not warm: X=np.zeros(len(b0));S=np.zeros(len(b0));z=np.zeros(s.nz)
    else: X,z,sig=s.st; S=b0+A(z)
    sched=[(1.,iters,adapt)]+[(q,i,10**9) for q,i in polish]; tot=0
    for q,its,ad in sched:
      sig/=q
      for it in range(1,its+1):
        tot+=1; y=s.lu.solve(At(S-b0+X/sig)-c/sig+s.reg*z); z=y if s.B is None else y-s.NB@(s.K@(s.B@y-s.Bb)); Y=b0+A(z); Yr=relax*Y+(1-relax)*S
        V=Yr-X/sig; S=s.split(V); X=sig*(S-V)
        if it%20==0 or it==its:
          pr=np.linalg.norm(Y-S)/(1+nb0); r=c-At(X); lam=None if s.B is None else np.linalg.lstsq(s.BBt,s.B@r,rcond=1e-12)[0]; r=r if s.B is None else r-s.B.T@lam; dr=np.linalg.norm(r)/(1+nc)
          po=c@z+c0; du=c0-X@b0+(0 if s.B is None else lam@s.Bb); lb=du-np.abs(r)@s.wt
          if verbose and (tot%verbose==0): print(f'  it {tot} primal {po:.6f} dual {du:.6f} bound {lb:.5f} pr {pr:.1e} dr {dr:.1e} sig {sig:.2g} t {time.time()-t0:.0f}',flush=True)
          if it%ad==0: sig*=1.5 if pr>4*dr else 1/1.5 if dr>4*pr else 1.
        if time.time()-t0>tmax: break
      if q==1. : s.st=(X.copy(),z.copy(),sig)
    s.st=s.st if s.st is not None else (X,z,sig)
    return dict(primal=po,dual=du,lb=lb,X=X,z=z,sig=sig,lam=lam,pr=pr,dr=dr,t=time.time()-t0)
~~~~

### 2026-12-23T09:18:52Z tool call: Bash (Reread the common brief for definitions)

~~~~
cd SCRATCH/; cat brief/COMMON.md | head -120; ls brief; grep -rn "H3" brief/*.md | head -20
~~~~

### 2026-12-23T09:18:52Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T09:18:54Z tool call: Bash (Find the precise definition of A and read logs)

~~~~
cd SCRATCH/; grep -rln "sqrt(P_L)\|limsup\|0\.573" --include=*.md --include=*.html --include=*.txt . PKG/units/or*/ 2>/dev/null | head -20; sleep 60; tail -45 hub/h3/logs/19.log | cut -c1-200; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" hub/h3/logs/18b.log | cut -c1-260
~~~~

### 2026-12-23T09:18:54Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T09:18:54Z message from the lead agent

~~~~
H3: go for 0.25 with the larger set over the whole mu window; treat 0.20 as out of scope today.
1. Energy input: a richer seam dressing may lower e_up(7/8) from -0.69935 to about -0.709 by 06:30 (floating-point estimate, then its own review). Make the certificates independent of e_up as far as possible, so that the final ceiling is an exact function of e_up that can be re-evaluated in seconds.
2. Fix the badly placed helper certificates at small and large mu, since the maximum over the window counts. If a tighter window is cheap (certified lower bounds on e - mu n at a few mu), take that instead of more certificates.
3. Write the proof text now, while certificates run; the reviewer needs it before any number counts. Spell out: P_L as a box average and the passage from tori to an infinite-volume state for each ground state, fixed N included; the ergodic decomposition with components of different density and different |w(Delta)|, and why the bound at density 7/8 follows for the average of |w(Delta)|^2 although mu, n and e differ between components (or a proof that all components share one mu); stationarity and local minimality for the components with charged operators; the gauge rotation that makes w(Delta) real; the factor between A and w(Delta); the interpolation in mu; limsup over all ground states.
4. Use the ledger for a second core. GPU order: H12's official run until about 05:05, then H10's production run if it starts, then you and H12's second verifier.
When the first complete family with a ceiling below 0.25 is accepted by your checker, freeze it with the proof and tell me; an independent reviewer starts at once.
~~~~

### 2026-12-23T09:18:56Z tool call: Bash (Find the precise definition of A and read logs)

~~~~
cd SCRATCH/; grep -n "P_L\|sqrt(P" brief/*.md | head; grep -rln "P_L" --include=*.md --include=*.html --include=*.txt . PKG/units/or*/ 2>/dev/null | head -20; date; tail -45 hub/h3/logs/19.log | cut -c1-200; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" hub/h3/logs/18b.log | cut -c1-260
~~~~

### 2026-12-23T09:18:56Z output

~~~~
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
Wed Dec 23 04:18:56 EST 2026
~~~~

### 2026-12-23T09:18:59Z tool call: Bash (Locate the problem statement for H3)

~~~~
[line removed: files of another block or project]
~~~~

### 2026-12-23T09:18:59Z tool call: Bash (Reread the common brief)

~~~~
cd SCRATCH/; cat brief/COMMON.md
~~~~

### 2026-12-23T09:18:59Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T09:18:59Z output

~~~~
brief:
COMMON.md

lit:
[line removed: files of another block or project]
misc
su
valenti
[line removed: files of another block or project]
[line removed: files of another block or project]
[line removed: files of another block or project]
~~~~

### 2026-12-23T09:19:01Z tool call: Bash (Find the H3 definition on the problem page)

~~~~
cd SCRATCH/; grep -n -i "H3\|P_L\|A_L\|d-wave\|limsup\|0\.573\|ground state" orsi/hubbard.txt | head -60; wc orsi/hubbard.txt
~~~~

### 2026-12-23T09:19:13Z output

~~~~
18:Schematic: charge stripes and d-wave pairs on the square lattice
26:Take nearest-neighbour hopping t = 1, repulsion U = 8, one hole per eight sites and zero temperature. On an L×L periodic lattice at fixed electron number, does d-wave pair order survive as L grows? If it does, does it coexist with stripes?
28:Here e runs over the four neighbours, with η = +1 for horizontal and −1 for vertical steps. If PL stays above a positive constant for all large L, there is uniform d-wave order. If it tends to zero, there is none. If the ground state is degenerate, say which ground states the result covers. Other pairing symmetries and pairs with nonzero momentum need their own observable.
36:Method and sizeStated-wave order parameterSource
49:[#H3] H3OpenExact certificate or Lean
51:Prove an upper bound on the amplitude A = 2 lim sup √PL over all ground states. Targets: below 0.25, then 0.20, then 0.10.
52:Known: Ignoring the Hamiltonian, the density alone allows A up to about 0.573. A bound below 0.077 would exclude the paired state found numerically.
56:Cut the lattice into 2×2 plaquettes with hopping 1 inside and s between them, at hole doping 1/4. Prove long-range d-wave order in the ground states at a fixed small s > 0 as the lattice grows.
78:Known: [https://arxiv.org/abs/cond-mat/9709068] Koma and Tasaki 1992; d-wave case: [https://arxiv.org/abs/cond-mat/9801243] Su and Suzuki 1998
81:Find a low T such that at all higher temperatures d-wave correlations decay at least as fast as distance−1/4, with a constant that does not depend on the lattice size. Targets: T = 0.35, then 0.25.
128:Control the Fermi liquid down to an exponentially small temperature at density 7/8, or prove d-wave order in the ground state for all small U.
129:Known: Second-order theory predicts d-wave pairing ([https://arxiv.org/abs/1002.0591] Raghu et al. 2010). Rigorous control exists at low density ([https://arxiv.org/abs/cond-mat/0507686] Benfatto et al. 2006).
136:State the ground states, limits and constants covered. Lean proofs are checked by the kernel, and the statement is compared with the block.
  146  2019 14179 orsi/hubbard.txt
~~~~

### 2026-12-23T09:19:15Z tool call: Bash (Read the problem text and new logs)

~~~~
cd SCRATCH/; sed -n 20,55p orsi/hubbard.txt; cd hub/h3; date; tail -45 logs/19.log | cut -c1-200; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" logs/18b.log | cut -c1-260;grep "RES" logs/18b.log | tail -18 | cut -c1-160
~~~~

### 2026-12-23T09:19:15Z output

~~~~
Read https://openrsi.foundation/openrsi-physics/join.txt and https://openrsi.foundation/openrsi-physics/hubbard-2d/ and help me work on an open block of the 2D Hubbard collection in Physics Commons, problem PC-4354.Copy for your agent
[line removed: private text]
1proved
4partly done
13open
The question
Take nearest-neighbour hopping t = 1, repulsion U = 8, one hole per eight sites and zero temperature. On an L×L periodic lattice at fixed electron number, does d-wave pair order survive as L grows? If it does, does it coexist with stripes?
PL = L−4 Σx,y ⟨Δx† Δy⟩,   Δx = (4√2)−1 Σe ηe (cx↑cx+e↓ − cx↓cx+e↑)
Here e runs over the four neighbours, with η = +1 for horizontal and −1 for vertical steps. If PL stays above a positive constant for all large L, there is uniform d-wave order. If it tends to zero, there is none. If the ground state is degenerate, say which ground states the result covers. Other pairing symmetries and pairs with nonzero momentum need their own observable.
Numerical work on finite lattices uses QL: the average of ⟨Δ†Δ⟩ over separations of at least L/(2√2), minus the part that uncorrelated electrons would give.
The map
18 blocks. 1 proved. 4 partly done. 13 open.
PAIR ORDER AT ZERO TEMPERATUREABOVE ZERO TEMPERATURESTRIPES AGAINST PAIRSCERTIFIED ENERGIESNEARBY LIMITSTHE CENTRAL QUESTIONPAIR ORDER AT ZERO TEMPERATUREABOVE ZERO TEMPERATURESTRIPES AGAINST PAIRSCERTIFIED ENERGIESNEARBY LIMITSTHE CENTRAL QUESTION
provedpartly doneopen
Lines join related blocks. Tap a dot to read its block.
What the numerics say
Method and sizeStated-wave order parameterSource
AFQMC and DMRG, extrapolatedStripe0.003(6)[https://arxiv.org/abs/1910.08931] Qin et al. 2020
DMRG, 32×8 cylinderCharge orderdecays within 1.3 to 1.4 sites[https://arxiv.org/abs/2511.18644] Jiang et al. 2026
Neural tensor network, 16×16 and 32×32Filled stripe, lowest energyconsistent with zero[https://arxiv.org/abs/2610.30321] Chen et al. 2026
Neural backflow state, 16×16 and 32×32Nearly uniform, 0.0013 to 0.0030 higher0.0383(8)[https://arxiv.org/abs/2610.30321] Chen et al. 2026
U = 8, doping 1/8, no diagonal hopping. The two neural states were extrapolated from two sizes.
Start here
Five blocks with a clear test and room for partial progress.
[#H2] H2OpenSampled
Can a paired state match the stripe on 16×16?
A fixed wave function on the periodic 16×16 lattice with 224 electrons, energy E + 3σ below −0.7601 and pair order Q16 − 3σ at least 0.001. Both are measured on fresh samples.
Known: Best paired state: −0.75878(2) with Q16 ≈ 0.0013. Best stripe: −0.760115(11) with Q16 ≈ 0.00014. [https://arxiv.org/abs/2610.30321] Chen et al. 2026
Does not count: Pair 
[... 1032 characters omitted ...]
8550 dual cost 6.7e-04 A 0.3772 0.3717 pr 5.3e-05 t 2
RES cert/w1/f_2.75_3.25.npz c(7/8) -1.662999 dual cost 4.0e-04 A 0.3910 0.3855 pr 4.7e-05 t 1
RES cert/w1/g_0.25.npz c(7/8) -1.763377 dual cost 1.0e-04 A 0.4312 0.4256 pr 3.6e-04 t 4
RES cert/w1/g_0.75.npz c(7/8) -1.652113 dual cost 1.7e-04 A 0.3867 0.3811 pr 9.4e-05 t 4
RES cert/w1/g_1.25.npz c(7/8) -1.550661 dual cost 2.4e-04 A 0.3461 0.3405 pr 8.8e-05 t 2
RES cert/w1/g_1.75.npz c(7/8) -1.469985 dual cost 4.2e-04 A 0.3138 0.3083 pr 8.0e-05 t 3
RES cert/w1/g_2.25.npz c(7/8) -1.415440 dual cost 5.3e-04 A 0.2920 0.2864 pr 8.6e-05 t 3
RES cert/w1/g_2.75.npz c(7/8) -1.387360 dual cost 4.5e-04 A 0.2808 0.2752 pr 7.6e-05 t 3
RES cert/w1/g_3.25.npz c(7/8) -1.384081 dual cost 3.4e-04 A 0.2794 0.2739 pr 7.2e-05 t 2
RES cert/w1/g_0.25_0.75.npz c(7/8) -1.934734 dual cost 1.9e-04 A 0.4997 0.4942 pr 8.4e-05 t 4
RES cert/w1/g_0.75_1.25.npz c(7/8) -1.823997 dual cost 2.4e-04 A 0.4554 0.4499 pr 5.3e-05 t 2
RES cert/w1/g_1.25_1.75.npz c(7/8) -1.729019 dual cost 3.4e-04 A 0.4174 0.4119 pr 5.8e-05 t 2
RES cert/w1/g_1.75_2.25.npz c(7/8) -1.659961 dual cost 5.6e-04 A 0.3898 0.3842 pr 5.7e-05 t 3
RES cert/w1/g_2.25_2.75.npz c(7/8) -1.618546 dual cost 7.7e-04 A 0.3732 0.3677 pr 6.8e-05 t 3
RES cert/w1/g_2.75_3.25.npz c(7/8) -1.602689 dual cost 4.5e-04 A 0.3669 0.3613 pr 5.3e-05 t 3
~~~~

### 2026-12-23T09:20:43Z tool call: Bash (Read logs and the final part of the checker)

~~~~
cd WORK/h3; date; tail -45 logs/19.log | cut -c1-200; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" logs/18b.log | cut -c1-260; sed -n 330,407p cert/check_ceiling.py
~~~~

### 2026-12-23T09:20:43Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T09:20:43Z message from the lead agent

~~~~
H3: you may rely on e(7/8) <= -0.699353774. The independent referee recomputed it with its own contraction and gate algebra (-0.6993537946) and verified Theorem 1b end to end on explicit small states; no error found. The plain value -0.685484795 is confirmed too. The bounds at the other densities are still being checked; I will tell you the outcome.
~~~~

### 2026-12-23T09:20:46Z tool call: Bash (Read logs and the final part of the checker)

~~~~
cd WORK/h3; date; tail -45 logs/19.log | cut -c1-200; grep "window\|mu in\|ACC\|REJ\|Trace\|Error" logs/18b.log | cut -c1-260; sed -n 335,407p cert/check_ceiling.py
~~~~

### 2026-12-23T09:20:46Z output

~~~~
Wed Dec 23 04:20:46 EST 2026
window of chemical potentials [0.2934,3.1292]
mu in [0.2500,0.7500]: at density 7/8 0.1919/0.2217/0.2407 0.2569/0.2672/0.2710 0.3744/0.3679/0.3549; with the spread of densities A <= 0.30350
mu in [0.7500,1.2500]: at density 7/8 0.2407/0.2639/0.2764 0.2710/0.2809/0.2848 0.3549/0.3486/0.3393; with the spread of densities A <= 0.30642
mu in [1.2500,1.7500]: at density 7/8 0.2831/0.2864/0.2829 0.2916/0.2884/0.2845 0.3393/0.3356/0.3320; with the spread of densities A <= 0.30616
mu in [1.7500,2.2500]: at density 7/8 0.2829/0.2826/0.2797 0.2845/0.2843/0.2856 0.3137/0.3022/0.2919; with the spread of densities A <= 0.29442
mu in [2.2500,2.7500]: at density 7/8 0.2568/0.2434/0.2255 0.2627/0.2542/0.2474 0.2690/0.2502/0.2328; with the spread of densities A <= 0.25685
mu in [2.7500,3.2500]: at density 7/8 0.2255/0.2103/0.1891 0.2474/0.2431/0.2406 0.2328/0.2189/0.2065; with the spread of densities A <= 0.22958
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.30642 for all ground states at density 7/8, U=8
      for j in range(k):
        if P1[j]&1: P2=P1[:];P2[j]^=1; q,s=can(P2,Q1); r[q]=r.get(q,0)+s
      for j in range(l):
        if not Q1[j]&1: Q2=Q1[:];Q2[j]^=1; q,s=can(P1,Q2); r[q]=r.get(q,0)-s
      r={q:v for q,v in r.items() if v and q is not None}
      for q in r:
        if q not in known: known.add(q); todo.append(q)
      if r: rel.append(r)
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items()}; o={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0)+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      elif f: o[k]=o.get(k,0)+f
    return o
  for r in rel:
    r=reduce(r)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  final={}
  for k,v in res.items():
    for a,b in reduce({k:v}).items(): final[a]=final.get(a,F(0))+b
  d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop((1,1),0))/one; nu=F(final.pop(en[0],0))/one/2; l1=sum(abs(v)*(1 if k[0]==k[1] else F(1,2)) for k,v in final.items())/one; c=r1-l1+nu*N0
  print(f'{name}: mu={mu} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
  return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},H={k:v for k,v in H.items() if v},name=name)
if __name__=='__main__':
  w=json.load(open(sys.argv[1])); eup=[(rational(a,'density'),rational(b,'energy')) for a,b in w['e_upper']]; elo=rational(w['e_lower'],'e
[... 1686 characters omitted ...]
m*(n-N0)-c['c'])/c['lam'],(m-c['nu'])/c['lam']) for m,c in((a,cs[i]),((a+b)/2,ms[i]),(b,cs[i+1]))]
        if best is None or max(x[0] for x in z)<max(x[0] for x in best): best=z
      L.append(best)
    ev=lambda l,d:max(s+t*d for s,t in l); g=lambda d:min(ev(l,d) for l in L); al=[x for l in L for x in l]; pts={-N0,2-N0,F(0)}
    for k,(s,t) in enumerate(al):
      if t: pts.add(-s/t)
      for s2,t2 in al[:k]:
        if t!=t2: pts.add((s2-s)/(t-t2))
    pts=sorted(p for p in pts if -N0<=p<=2-N0); val={p:max(g(p),F(0))**2 for p in pts}   # g is linear between neighbouring points, so max(g,0)^2 is convex there
    f2=max([val[F(0)]]+[(val[p]*q-val[q]*p)/(q-p) for p in pts if p<0 for q in pts if q>0])   # concave envelope at 0 of the points
    print(f'mu in [{float(a):.4f},{float(b):.4f}]: at density 7/8 '+' '.join('/'.join(f'{float(s)*8**.5:.4f}' for s,t in l) for l in L)+f'; with the spread of densities A <= {(8*float(f2))**.5:.5f}')
    worst=max(worst,f2)
  A2=8*worst; A=F(-((-F(float(A2)**.5+1e-9)*10**5).__floor__()),10**5)
  if A*A<A2: fail('rounding')
  print(f'ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}'); print(json.dumps(dict(valid=True,A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
~~~~

### 2026-12-23T09:21:30Z tool call: Bash (Density slopes of the main certificates and helper code)

~~~~
cd WORK/h3; date; grep "cert/w1/a.*e - lambda" logs/18b.log | head -14| sed 's/lambda=.*independent//' ; tail -3 logs/19.log | cut -c1-200; cat sdp/export.py sdp/fam.py sdp/test3.py; cat done/14.sh
~~~~

### 2026-12-23T09:21:30Z output

~~~~
Wed Dec 23 04:21:30 EST 2026
cert/w1/a_0.25.npz: mu=1/4 ; r_1=-3.894938008 sum|r_m|b_m=3.074e-05; e - lambda F >= -1.30716399 + 2.957491 (n - 7/8)  t=14s
cert/w1/a_0.75.npz: mu=3/4 ; r_1=-3.894822354 sum|r_m|b_m=3.005e-05; e - lambda F >= -1.36669679 + 2.889321 (n - 7/8)  t=1s
cert/w1/a_1.25.npz: mu=5/4 ; r_1=-3.799165854 sum|r_m|b_m=2.129e-05; e - lambda F >= -1.39322262 + 2.749674 (n - 7/8)  t=1s
cert/w1/a_1.75.npz: mu=7/4 ; r_1=-3.649440573 sum|r_m|b_m=7.619e-05; e - lambda F >= -1.39281164 + 2.579092 (n - 7/8)  t=1s
cert/w1/a_2.25.npz: mu=9/4 ; r_1=-3.545592614 sum|r_m|b_m=1.544e-04; e - lambda F >= -1.38468912 + 2.469780 (n - 7/8)  t=1s
cert/w1/a_2.75.npz: mu=11/4 ; r_1=-3.296282513 sum|r_m|b_m=9.149e-05; e - lambda F >= -1.36896807 + 2.202750 (n - 7/8)  t=1s
cert/w1/a_3.25.npz: mu=13/4 ; r_1=-2.909128776 sum|r_m|b_m=1.097e-04; e - lambda F >= -1.34031105 + 1.793060 (n - 7/8)  t=1s
cert/w1/a_0.25_0.75.npz: mu=1/4 ; r_1=-3.922473336 sum|r_m|b_m=3.478e-05; e - lambda F >= -1.35031220 + 2.939652 (n - 7/8)  t=1s
cert/w1/a_0.75_1.25.npz: mu=3/4 ; r_1=-3.886942432 sum|r_m|b_m=1.273e-05; e - lambda F >= -1.39324848 + 2.849950 (n - 7/8)  t=1s
cert/w1/a_1.25_1.75.npz: mu=5/4 ; r_1=-3.746093421 sum|r_m|b_m=3.308e-05; e - lambda F >= -1.40148640 + 2.679589 (n - 7/8)  t=1s
cert/w1/a_1.75_2.25.npz: mu=7/4 ; r_1=-3.611859512 sum|r_m|b_m=2.976e-04; e - lambda F >= -1.39188755 + 2.537451 (n - 7/8)  t=0s
cert/w1/a_2.25_2.75.npz: mu=9/4 ; r_1=-3.440368005 sum|r_m|b_m=1.609e-04; e - lambda F >= -1.38236161 + 2.352191 (n - 7/8)  t=0s
cert/w1/a_2.75_3.25.npz: mu=11/4 ; r_1=-3.125740266 sum|r_m|b_m=1.041e-04; e - lambda F >= -1.36205989 + 2.015754 (n - 7/8)  t=1s
from sos import *
import json
def certificate(P,B,r,mo,out,lamF,mu,U=8,drop=1e-9,bits=30):
  """write the integer certificate; lamF rational string: multiplier of F; mu rational string (or None when no charged multiplier is used)"""
  X=r['X']; S=2.0**bits; secs={}; blocks=[]; arrs={}; off=0
  for (nm,ir,reps,kind,q0),(_,_,m,_,_,s) in zip(P['blocks'],B['blocks']):
    ii,jj=np.triu_indices(m); v=X[off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); M=np.zeros((m,m)); M[ii,jj]=v; M[jj,ii]=v
    if kind: M*=2.                                        # the solver's matrix is w(O_i^+[K,O_j])+w([K,O_i]^+O_j)
    e,Q=np.linalg.eigh(M); k=e>drop*max(1e-3,e.max()); R=(Q[:,k]*np.sqrt(e[k])).T*s
    if k.sum()==0: continue
    if k.sum()>m*.6: R=np.linalg.qr(R,mode='r')
    Ri=np.rint(R*S).astype(np.int64); assert abs(Ri).max()<2**31
    ol=secs.setdefault(nm,[]); idx=[]
    for p in reps: ol.append([[int(c),[list(map(int,o)) for o in mm]] for c,mm in p]); idx.append(len(ol)-
[... 3739 characters omitted ...]
1(o,d) for d in nn]+[T1(o,d) for d in nn]+[T1(d,o) for d in nn]))
def Kset(k):
  return {s:l+([fc(p) for p in l if opch(p)] if s in 'hv' else [conj(p) for p in l if opch(p)]) for s,l in KS[k].items()}
EU=(-.683,-.70,-.72)
if __name__=='__main__':
  mu=float(sys.argv[4]) if len(sys.argv)>4 else 1.7; gpu=len(sys.argv)>5
  for w in sys.argv[1].split(','):
   for k in sys.argv[2].split(','):
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
    for lam in eval(sys.argv[3]):
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5,mu=mu)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); d,_=expand(P,B['Ex'],B['const'],{DENS:2.})
      r=S.run(c,c0,iters=it,verbose=0); it=500; print(f"{w} K {k} mu {mu} lam {lam} primal {r['primal']+.875*mu:.5f} lb {r['lb']+.875*mu:.5f} n {d@r['z']:.4f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-.875*mu-r["lb"])/lam if lam else 9:.4f}' for eu in EU)+f" pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
$PY -u sdp/fam.py "[('b22b',dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,cccs=((1,2),),EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)),'n',1.7,3.),('b32',dict(R1=4,Ecs=((0,3),(1,2),(2,2),(3,2)),R2=2)),('b23',dict(R1=4,Ecs=((0,3),(1,2),(2,3)),R2=2))]"
~~~~

### 2026-12-23T09:22:12Z tool call: Bash (Generalise the ceiling evaluation and store lines for re-evaluation)

~~~~
cd WORK/h3; python3 - <<'E'
p='cert/check_ceiling.py'; s=open(p).read()
i=s.index("if __name__=='__main__':")
s=s[:i]+'''def window(eup,elo):
  """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8)"""
  return max([F(-100)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(100)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
def ceiling(fams,eup,elo,pieces=8,verbose=True):
  """fams: list of families, a family is a list of intervals (mu_1,mu_2,lambda,[(c_1,nu_1),(c_m,nu_m),(c_2,nu_2)]).  Returns an upper bound of mean(F^2)"""
  lo,hi=window(eup,elo)
  if not lo<=hi: fail('contradictory energy bounds')
  if verbose: print(f'window of chemical potentials [{float(lo):.4f},{float(hi):.4f}]')
  grid=sorted({lo,hi}|{m for f in fams for i in f for m in i[:2] if lo<m<hi}); worst=F(0)
  for a0,b0 in zip(grid,grid[1:]):
    act=[i for f in fams for i in f if i[0]<=a0 and b0<=i[1]]; w0=F(0); at=F(0)
    if not act: fail(f'no certificate covers [{float(a0)},{float(b0)}]')
    for k in range(pieces):
      a,b=a0+(b0-a0)*F(k,pieces),a0+(b0-a0)*F(k+1,pieces)
      # mu(t) = (1-t) m1 + t m2.  lambda F <= eu - mu(t) (n'-7/8) + mu(t) d - [(1-t)^2 (c_1+nu_1 d) + 2t(1-t) (c_m+nu_m d) + t^2 (c_2+nu_2 d)].
      # On [a,b] this polynomial lies below the largest of its three Bernstein coefficients, which are lines s + r d in d = n - 7/8.
      L=[]
      for m1,m2,lam,q in act:
        t=lambda m:(m-m1)/(m2-m1); bl=lambda x,y,i:(1-x)*(1-y)*q[0][i]+(x*(1-y)+(1-x)*y)*q[1][i]+x*y*q[2][i]; best=None
        for n,eu in eup:
          z=[((eu-(x+y)/2*(n-N0)-bl(t(x),t(y),0))/lam,((x+y)/2-bl(t(x),t(y),1))/lam) for x,y in((a,a),(a,b),(b,b))]
          if best is None or max(x[0] for x in z)<max(x[0] for x in best): best=z
        L.append(best)
      ev=lambda l,d:max(s+r*d for s,r in l); g=lambda d:min(ev(l,d) for l in L); al=[x for l in L for x in l]; pts={-N0,2-N0,F(0)}
      for j,(s,r) in enumerate(al):
        if r: pts.add(-s/r)
        for s2,r2 in al[:j]:
          if r!=r2: pts.add((s2-s)/(r-r2))
      pts=sorted(p for p in pts if -N0<=p<=2-N0); val={p:max(g(p),F(0))**2 for p in pts}   # g is linear between neighbouring points, so max(g,0)^2 is convex there
      f2=max([val[F(0)]]+[(val[p]*q-val[q]*p)/(q-p) for p in pts if p<0 for q in pts if q>0])   # concave envelope at 0 of the points
      w0=max(w0,f2); at=max(at,val[F(0)])
    if verbose: print(f'mu in [{float(a0):.4f},{float(b0):.4f}]: {len(act)} families; A <= {(8*float(at))**.5:.5f} if all components have density 7/8, A <= {(8*float(w0))**.5:.5f} in general')
    worst=max(worst,w0)
  return worst
def upward(f2):
  """5-digit upper bound of sqrt(8 f2)"""
  A2=8*f2; A=F(-((-F(float(A2)**.5+1e-9)*10**5).__floor__()),10**5)
  if A*A<A2: fail('rounding')
  return A
if __name__=='__main__':
  arg=sys.argv[1:]; w=json.load(open(arg[0])); eup=[(rational(a,'density'),rational(b,'energy')) for a,b in w['e_upper']]; elo=rational(w['e_lower'],'energy'); U=integer(w['U'],0,64,'U')
  if any(not 0<=n<=2 for n,e in eup): fail('density out of range')
  if len(arg)>2 and arg[1]=='--lines':                            # re-evaluation with other energies: the lines of an earlier accepted run, exact rationals
    z=json.load(open(arg[2])); fams=[[(F(i[0]),F(i[1]),F(i[2]),[(F(a),F(b)) for a,b in i[3]]) for i in f] for f in z['families']]
    if z['U']!=U: fail('U differs')
  else:
    fams=[]
    for g in w['families']:                                      # ends at increasing mu and one middle per interval
      cs=[certificate(f,U) for f in g['ends']]
      if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('family: ends in increasing order and one middle per interval')
      if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
      f=[]
      for a,b,m in zip(cs,cs[1:],g['middles']):
        m=certificate(m,U,(a,b))
        if m['lam']!=a['lam']: fail('middle certificate with another lambda')
        a.pop('H'); a.pop('C'); f.append((a['mu'],b['mu'],a['lam'],[(x['c'],x['nu']) for x in(a,m,b)]))
      fams.append(f)
    if len(arg)>2 and arg[1]=='--save': json.dump(dict(U=U,families=[[[str(i[0]),str(i[1]),str(i[2]),[[str(a),str(b)] for a,b in i[3]]] for i in f] for f in fams]),open(arg[2],'w'))
  A=upward(ceiling(fams,eup,elo))
  print(f'ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}'); print(json.dumps(dict(valid=True,A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
'''
s=s.replace("usage: check_ceiling.py inputs.json cert1.npz cert2.npz ...","\nusage: check_ceiling.py inputs.json [--save lines.json]      check_ceiling.py inputs.json --lines lines.json (other energies, no new check)")
open(p,'w').write(s)
g=open('sdp/grid.py').read()
g=g.replace("lb=r['lb']+.875*s.nuf(mu); m=float(Fr(mu)) if isinstance(mu,str) else mu","lb=r['lb']+.875*(s.nuf(mu) if isinstance(mu,str) else mu[0])").replace("s.rep(out,r,m1,t0)","s.rep(out,r,((s.nuf(m1)+s.nuf(m2))/2,),t0)")
open('sdp/grid.py','w').write(g)
E
cat > jobs/20.sh <<'E'
$PY - <<'P'
import json
for n in('plain','rot'):
  w=json.load(open(f'cert/w1/{n}.json')); json.dump(w,open(f'cert/w1/{n}.json','w'),indent=1)
P
$PY cert/check_ceiling.py cert/w1/rot.json --save cert/w1/lines.json | tail -12
$PY cert/check_ceiling.py cert/w1/plain.json --lines cert/w1/lines.json
E
sleep 45; tail -14 logs/20.log; tail -30 logs/19.log | cut -c1-200;ls -la logs | tail -4; ps -eo pid,etimes,args | grep "sdp/\|python -" | grep -v grep | cut -c1-100
~~~~

### 2026-12-23T09:22:52Z output

~~~~
Command was moved to the background (ID: b4uj4w4xg) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T09:22:52Z message from the lead agent

~~~~
H3: plan on CPU only. H10's production run holds the GPU until about 10:40 and one H12 job shares it. If your larger-set certificates cannot finish on two cores by about 09:30, tell me now, with the time per certificate, and I will reassign cores.
~~~~

### 2026-12-23T09:22:54Z tool call: Bash (Read re-evaluation output and operator weights)

~~~~
cd WORK/h3; date; tail -14 logs/20.log; tail -40 logs/19.log | cut -c1-200;  ps -eo pid,etimes,rss,args | grep "sdp/\|check_ceil\|runner" | grep -v grep | cut -c1-120
~~~~

### 2026-12-23T09:22:55Z output

~~~~
Wed Dec 23 04:22:55 EST 2026
mu in [2.2500,2.7500]: 3 families; A <= 0.24927 if all components have density 7/8, A <= 0.24929 in general
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22216 in general
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.30008 for all ground states at density 7/8, U=8
{"valid": true, "A_max": "3751/12500", "A_max_float": 0.30008, "e_upper": [["7/8", "-349676887/500000000"], ["1", "-240133011/500000000"], ["15/16", "-117710859/200000000"], ["13/16", "-196197817/250000000"], ["3/4", "-86877447/100000000"], ["1/2", "-966147961/1000000000"]], "e_lower": "-85250429/100000000"} t=34s
window of chemical potentials [0.2934,3.1292]
mu in [0.2934,0.7500]: 3 families; A <= 0.24074 if all components have density 7/8, A <= 0.29882 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27635 if all components have density 7/8, A <= 0.30243 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.28472 if all components have density 7/8, A <= 0.30453 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.28293 if all components have density 7/8, A <= 0.29370 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.25683 if all components have density 7/8, A <= 0.25685 in general
mu in [2.7500,3.1292]: 3 families; A <= 0.22554 if all components have density 7/8, A <= 0.22958 in general
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.30454 for all ground states at density 7/8, U=8
{"valid": true, "A_max": "15227/50000", "A_max_float": 0.30454, "e_upper": [["7/8", "-137096959/200000000"], ["1", "-461356589/1000000000"], ["15/16", "-286217339/500000000"], ["13/16", "-193146173/250000000"], ["3/4", "-107324039/125000000"], ["1/2", "-19250913/20000000"]], "e_lower": "-85250429/100000000"} t=0s
exit 0
[row withheld: process or commit list]
~~~~

### 2026-12-23T09:23:02Z tool call: Bash (Queue corrected side lines and list earlier family results)

~~~~
cd WORK/h3; cat > jobs/21.sh <<'E'
$PY -u - <<'P'
from grid import *
s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2); g=['0.25','0.75','1.25','1.75','2.25','2.75','3.25']
nr=dict(zip(g,['4.1','4.1','3.9','3.8','3.7','3.6','3.3']))
for p,nu in(('l',lambda mu:mu),('r',lambda mu:nr[mu])):
  G_=Grid(f'cert/w1/{p}',s,'7.0710678',nu)
  for m in g: G_.end(m,it=400)
  for a,b in zip(g,g[1:]): G_.middle(a,b,it=300)
inputs(['cert/w1/a','cert/w1/l','cert/w1/r'],g,PLAIN,'cert/w1/plain.json'); inputs(['cert/w1/a','cert/w1/l','cert/w1/r'],g,ROT,'cert/w1/rot.json')
P
$PY cert/check_ceiling.py cert/w1/rot.json --save cert/w1/lines2.json | tail -12
$PY cert/check_ceiling.py cert/w1/plain.json --lines cert/w1/lines2.json
E
cat done/12.sh done/13.sh done/11.sh | head -20; grep -h "A<=" logs/09.log logs/1[0-3].log | sed 's/lb .*A<=/A<=/' | cut -c1-330
~~~~

### 2026-12-23T09:23:02Z output

~~~~
$PY -u sdp/fam.py "[('c12',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((1,2),))),('c13',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((0,3),(1,3),(2,1)))),('T',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),))),('T2',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEs=((1,2),),TEs=((1,2),),ED0s=((1,2),),ED1s=((1,2),))),('e5',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,EEcs=((1,2),))),('q',dict(R1=4,Ecs=((0,3),(1,2)),R2=2,quarts=((1,3),(2,2))))]"
$PY -u - <<'P'
from fam import *
o=(0,0); nn=[(1,0),(-1,0),(0,1),(0,-1)]
b=dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2)
mk=lambda l,s='h':{s:l+[(fc if s in 'hv' else conj)(p) for p in l if opch(p)]}
one_('B',b)
one_('B',b,mk([c1(z) for z in ball(3)]+[Ec(z,z,z) for z in ball(3)]))
one_('B',b,mk([c1(z) for z in ball(2)]+[Ec(z,z,z) for z in ball(2)]+[Ec(*t) for t in shifted(3,1,1)]))
one_('B',b,mk([D0(o,d) for d in nn]+[E1(o,d) for d in nn]+[E1(d,o) for d in nn],'s'))
P
$PY -u sdp/fam.py "[('b0',dict(R1=4,Ecs=((0,3),(1,2)),R2=2)),('b13',dict(R1=4,Ecs=((0,3),(1,3)),R2=2)),('b05',dict(R1=6,Ecs=((0,5),(1,2)),R2=2)),('b22',dict(R1=4,Ecs=((0,3),(1,2),(2,2)),R2=2)),('b14',dict(R1=5,Ecs=((0,4),(1,4)),R2=2)),('l',dict(R1=5,Ecs=((0,5),(1,3),(2,2)),R2=3))]"
sD K n mu 1.7 lam 2.5 primal -1.42938 A<= -0.683:0.2980 -0.7:0.2912 -0.72:0.2832 pr 1.3e-04 t 9
sE K n mu 1.7 lam 2.5 primal -1.42859 A<= -0.683:0.2976 -0.7:0.2908 -0.72:0.2828 pr 1.3e-04 t 9
sDE K n mu 1.7 lam 2.5 primal -1.42761 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 11
sDE K p mu 1.7 lam 2.5 primal -1.42761 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 6
sDE K pv mu 1.7 lam 2.5 primal -1.42761 A<= -0.683:0.2972 -0.7:0.2904 -0.72:0.2824 pr 1.4e-04 t 8
s K p mu 1.7 lam 2.5 primal -1.42937 A<= -0.683:0.2981 -0.7:0.2913 -0.72:0.2833 pr 1.3e-04 t 8
s n mu 1.7 lam 1.5 primal -1.13721 A<= -0.6855:0.3001 -0.7:0.2904 -0.72:0.2771 pr 1.4e-04 t 3
s n mu 1.7 lam 2.5 primal -1.39745 A<= -0.6855:0.2844 -0.7:0.2786 -0.72:0.2706 pr 7.4e-05 t 5
s n mu 0.5 lam 1.5 primal -1.11989 A<= -0.6855:0.2865 -0.7:0.2769 -0.72:0.2635 pr 2.3e-04 t 4
s n mu 0.5 lam 2.5 primal -1.34303 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 pr 5.7e-05 t 4
s n mu 1.0 lam 1.5 primal -1.13894 A<= -0.6855:0.2999 -0.7:0.2902 -0.72:0.2769 pr 2.0e-04 t 4
s n mu 1.0 lam 2.5 primal -1.38546 A<= -0.6855:0.2796 -0.7:0.2738 -0.72:0.2658 pr 6.6e-05 t 2
s n mu 1.4 lam 1.5 primal -1.14078 A<= -0.6855:0.3020 -0.7:0.2924 -0.72:0.2790 pr 1.5e-04 t 2
s n mu 1.4 lam 2.5 primal -1.39679 A<= -0.6855:0.2841 -0.7:0.2783 -0.72:0.2703 pr 7.7e-05 t 2
s n mu 2.0 lam 1.5 primal -1.13159 A<= -0.6855:0.2963 -0.7:0.2867 -0.72:0.2733 pr 1.4e-04 t 2
s n mu 2.0 lam 2.5 primal -1.39578 A<= -
[... 2702 characters omitted ...]
: ((1, 3), (2, 2))} K n mu 1.7 lam 2.5 A<= -0.6855:0.2858 -0.7:0.2800 -0.72:0.2720 | dual 0.2847 maxblock 114 mom 10861 rel 84 pr 1.9e-04 dr 8.3e-06 t 41
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K n mu 1.7 lam 2.5 A<= -0.6855:0.2630 -0.7:0.2572 -0.72:0.2492 | dual 0.2626 maxblock 320 mom 16646 rel 213 pr 1.8e-04 dr 2.6e-06 t 94
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K {'h': [[(1, [(1, 0, -3, 0)])], [(1, [(1, 0, -2, -1)])], [(1, [(1, 0, -2, 0)])], [(1, [(1, 0, -2, 1)])], [(1, [(1, 0, -1, -2)])], [(1, [(1, 0, -1, -1)])], [(1, [(1, 0, -1, 0)])], [(1, [(1, 0, -1, 1)])], [(1, [(1, 0, -1, 2)])], [(1, [(1, 0, 0, -3)])], [(1, [(1, 0, 0, -2)])], 
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K {'h': [[(1, [(1, 0, -2, 0)])], [(1, [(1, 0, -1, -1)])], [(1, [(1, 0, -1, 0)])], [(1, [(1, 0, -1, 1)])], [(1, [(1, 0, 0, -2)])], [(1, [(1, 0, 0, -1)])], [(1, [(1, 0, 0, 0)])], [(1, [(1, 0, 0, 1)])], [(1, [(1, 0, 0, 2)])], [(1, [(1, 0, 1, -1)])], [(1, [(1, 0, 1, 0)])], [(1, [
B {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K {'s': [[(1, [(1, 0, 0, 0), (1, 1, 1, 0)]), (1, [(1, 0, 1, 0), (1, 1, 0, 0)])], [(1, [(1, 0, 0, 0), (1, 1, -1, 0)]), (1, [(1, 0, -1, 0), (1, 1, 0, 0)])], [(1, [(1, 0, 0, 0), (1, 1, 0, 1)]), (1, [(1, 0, 0, 1), (1, 1, 0, 0)])], [(1, [(1, 0, 0, 0), (1, 1, 0, -1)]), (1, [(1, 0,
~~~~

### 2026-12-23T09:23:16Z tool call: Bash (Queue a profile of the solver and read side-line results)

~~~~
cd WORK/h3; cat > sdp/prof2.py <<'E'
from fam import *
import cProfile,pstats
P=make(family(R1=4,Ecs=((0,3),(1,2),(2,3)),R2=2),'p2',Kset('n')); B=assemble(P,n=7/8,mu=(1.7,1.7)); t=time.time(); Bm,Bb,mo=relations(P,B,mu=1.7); print('rel',time.time()-t); t=time.time(); S=Solver(B,Bm,Bb); print('setup',time.time()-t,'A',S.A.shape,S.A.nnz,'L nnz',S.lu.L.nnz,S.lu.U.nnz)
c,c0=expand(P,B['Ex'],B['const'],energy(lam=2.5*8**.5)); pr=cProfile.Profile(); pr.enable(); S.run(c,c0,iters=20,verbose=0,polish=()); pr.disable(); pstats.Stats(pr).sort_stats('tottime').print_stats(12)
v=S.At@S.b0; t=time.time(); [S.lu.solve(v) for _ in range(5)]; print('lu solve',(time.time()-t)/5); t=time.time(); [S.split(S.b0) for _ in range(3)]; print('split',(time.time()-t)/3); t=time.time(); [S.A@v for _ in range(5)]; print('A',(time.time()-t)/5)
for spec in('COLAMD','MMD_AT_PLUS_A'):
  N=(S.At@S.A).tocsc(); lu=sl.splu(N+1e-6*sp.identity(S.nz,format='csc'),permc_spec=spec,options=dict(SymmetricMode=True),diag_pivot_thresh=0.); print(spec,N.nnz,lu.L.nnz)
E
echo '$PY -u sdp/prof2.py' > jobs/22.sh; sleep 50; date; tail -40 logs/19.log | cut -c1-200; grep "RES\|A <=\|ACC" logs/21.log | tail -40 | cut -c1-170
~~~~

### 2026-12-23T09:24:09Z output

~~~~
Wed Dec 23 04:24:09 EST 2026
RES cert/w1/l_0.25.npz c(7/8) -1.621264 dual cost 3.6e-04 A 0.3743 0.3688 pr 4.0e-04 t 3
RES cert/w1/l_0.75.npz c(7/8) -1.545822 dual cost 1.1e-04 A 0.3441 0.3386 pr 8.7e-05 t 3
RES cert/w1/l_1.25.npz c(7/8) -1.476074 dual cost 3.1e-04 A 0.3162 0.3107 pr 1.0e-04 t 2
RES cert/w1/l_1.75.npz c(7/8) -1.423581 dual cost 3.1e-04 A 0.2952 0.2897 pr 7.7e-05 t 2
RES cert/w1/l_2.25.npz c(7/8) -1.395969 dual cost 8.1e-04 A 0.2842 0.2786 pr 8.0e-05 t 3
RES cert/w1/l_2.75.npz c(7/8) -1.391787 dual cost 5.0e-04 A 0.2825 0.2770 pr 7.1e-05 t 4
RES cert/w1/l_3.25.npz c(7/8) -1.410668 dual cost 3.9e-04 A 0.2901 0.2845 pr 7.1e-05 t 3
RES cert/w1/l_0.25_0.75.npz c(7/8) -1.592315 dual cost 1.6e-04 A 0.3627 0.3572 pr 8.6e-05 t 3
RES cert/w1/l_0.75_1.25.npz c(7/8) -1.516534 dual cost 9.5e-05 A 0.3324 0.3269 pr 5.7e-05 t 3
RES cert/w1/l_1.25_1.75.npz c(7/8) -1.449373 dual cost 3.8e-04 A 0.3056 0.3000 pr 6.2e-05 t 3
RES cert/w1/l_1.75_2.25.npz c(7/8) -1.408110 dual cost 5.9e-04 A 0.2891 0.2835 pr 5.4e-05 t 3
RES cert/w1/l_2.25_2.75.npz c(7/8) -1.392230 dual cost 9.0e-04 A 0.2827 0.2772 pr 6.4e-05 t 3
RES cert/w1/l_2.75_3.25.npz c(7/8) -1.399392 dual cost 5.6e-04 A 0.2856 0.2800 pr 5.3e-05 t 2
RES cert/w1/r_0.25.npz c(7/8) -1.363490 dual cost 1.5e-04 A 0.2712 0.2657 pr 4.1e-04 t 8
RES cert/w1/r_0.75.npz c(7/8) -1.409279 dual cost 8.3e-05 A 0.2895 0.2840 pr 1.0e-04 t 4
RES cert/w1/r_1.25.npz c(7/8) -1.429953 dual cost 1.1e-04 A 0.2978 0.2922 pr 1.7e-04 t 4
RES cert/w1/r_1.75.npz c(7/8) -1.436961 dual cost 1.3e-04 A 0.3006 0.2950 pr 1.1e-04 t 4
~~~~

### 2026-12-23T09:25:11Z tool call: Bash (Write the proof text and read new logs)

~~~~
cd WORK/h3; cat > proof.md <<'E'
# A ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model: statement and proof

## 1. Conventions and statement

- Λ_L = (Z/L)², H_L = −Σ_{⟨xy⟩,σ}(c†_{xσ}c_{yσ} + h.c.) + U Σ_x n_{x↑}n_{x↓}, U = 8. No chemical potential is included in H_L.
- Δ_x = (4√2)⁻¹ Σ_e η_e (c_{x↑}c_{x+e↓} − c_{x↓}c_{x+e↑}), e over the four neighbours, η = +1 (horizontal), −1 (vertical). P_L(ψ) = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩_ψ.
- For every L let S_L be the set of all ground states of H_L (vectors or density matrices, any S_z, any momentum) with N_L electrons, N_L/L² → 7/8. A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}.
- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open rectangles Λ with n|Λ| integer (Lemma 0 of the energy-bound note; for n > 1 use E(Λ,2|Λ|−N) = E(Λ,N) + U(|Λ|−N)).
- [N,M] = q(M)M for a monomial M with q(M) = (number of c†) − (number of c).

**Theorem.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.

*Convexity and continuity of e.* Adding or removing one electron changes E(Λ,·) by at most κ = 4+U upwards (trial states c†_{xσ}ψ, c_{xσ}ψ), so e is Lipschitz. Placing p rectangles with N₁ electrons and q−p rectangles of the same shape with N₂ electrons side by side and using E(Λ∪Λ',N+N') ≤ E(Λ,N) + E(Λ',N') gives e(θn₁+(1−θ)n₂) ≤ θe(n₁)+(1−θ)e(n₂) for rational θ = p/q, and by continuity for all θ.

## 2. From the tori to one infinite-volume state

Let 𝔄 be the CAR algebra over Z², 𝔄₊ its even part (even number of fermion operators; Δ_0 ∈ 𝔄₊), 𝔄_S the algebra of a finite set S. For S of diameter below L/2 the map c_{xσ} ↦ c_{xσ} identifies 𝔄_S with the same algebra on Λ_L.

For a box B of k² sites put Δ_B = k⁻² Σ_{x∈B} Δ_x.

**Lemma 1.** For k < L/2 and any state ω_L on Λ_L with translation average ω̄_L, P_L = ω_L(D†D) ≤ ω̄_L(Δ_B†Δ_B), D = L⁻²Σ_xΔ_x.

*Proof.* D = L⁻²Σ_yΔ_{B+y}. For any operators, (L⁻²Σ_yX_y)†(L⁻²Σ_yX_y) ≤ L⁻²Σ_yX_y†X_y, because L⁻²Σ_y(X_y−X̄)†(X_y−X̄) ≥ 0. ∎

Choose L_j → ∞ and ground states ψ_j ∈ S_{L_j} with 4P_{L_j}(ψ_j) → A². Each ψ_j has fixed electron number, so ω̄_{L_j} vanishes on odd elements. 𝔄 is separable; after passing to a subsequence ω̄_{L_j} converges on all local elements to a state ω on 𝔄. ω is translation invariant and even, and

(2.1) ω(n_{0↑}+n_{0↓}) = 7/8,
(2.2) ω(h_0) = lim E(Λ_{L_j},N_{L_j})/L_j² = e(7/8), where h_x = −Σ_{σ}Σ_{e=(1,0),(0,1)}(c†_{xσ}c_{x+e,σ}+h.c.) + U n_{x↑}n_{x↓},
(2.3) A²/4 ≤ ω(Δ_B†Δ_B) for every box B.

## 3. All components minimise e − μn with the same μ

For a translation-invariant state φ on 𝔄 (not necessarily with a definite electron number) let e(φ) = φ(h_0), n(φ) = φ(n_{0↑}+n_{0↓}).

**Lemma 2.** e(φ) ≥ e(n(φ)).

*Proof.* Let Λ be an ℓ×ℓ box and p_N the projection on N electrons in Λ. H_Λ commutes with p_N, so φ(H_Λ) = Σ_Nφ(p_NH_Λp_N) ≥ Σ_Nφ(p_N)E(Λ,N) ≥ |Λ|Σ_Nφ(p_N)e(N/|Λ|) ≥ |Λ| e(Σ_Nφ(p_N)N/|Λ|) = |Λ| e(n(φ)), by the infimum formula and convexity. And φ(H_Λ) = |Λ|e(φ) + O(ℓ), the bonds that leave Λ. Divide by |Λ|. ∎

Fix μ ∈ ∂e(7/8), a subgradient of the convex function e at the interior point 7/8. Put G = e(7/8) − (7/8)μ = min_n(e(n)−μn). By Lemma 2

(3.1) e(φ) − μn(φ) ≥ G for every translation-invariant state φ, and ω attains equality by (2.1), (2.2).

Call a translation-invariant even state with equality in (3.1) a *minimiser*.

**Lemma 3.** There is a probability measure ν on the translation-invariant even states such that ω = ∫φ dν(φ), ν-almost every φ is a minimiser for the same μ, ∫n(φ)dν = 7/8 and A²/4 ≤ ∫|φ(Δ_0)|²dν(φ).

*Proof.* Z² acts on 𝔄₊ by translations, and [τ_x(X),Y] = 0 for local X, Y ∈ 𝔄₊ and large x. So 𝔄₊ is a separable, norm asymptotically abelian system. ω|𝔄₊ is the barycentre of a probability measure ν carried by the extremal translation-invariant (ergodic) states of 𝔄₊, and for an ergodic φ the means X_B = |B|⁻¹Σ_{x∈B}τ_x(X) satisfy φ(X_B†X_B) → |φ(X)|² as B grows to Z² (Bratteli–Robinson, *Operator Algebras and Quantum Statistical Mechanics* 1, 2nd ed., Sections 4.3.1–4.3.2: decomposition at the extremal invariant states, and ergodicity ⇔ clustering in the mean for asymptotically abelian systems). Extend φ to 𝔄 by φ(odd) = 0; the extension is φ∘½(1+parity automorphism), again a state. With X = Δ_0, (2.3), dominated convergence (‖Δ_B‖ ≤ ‖Δ_0‖) and B ↑ Z²: A²/4 ≤ lim∫φ(Δ_B†Δ_B)dν = ∫|φ(Δ_0)|²dν. The function φ ↦ e(φ) − μn(φ) is continuous and affine, is ≥ G everywhere and has the mean G, so it equals G ν-almost everywhere. The density has the mean 7/8 by (2.1). ∎

The components may differ in density, in energy and in φ(Δ_0). Different densities occur only if e(n) is affine near 7/8 (phase separation); this case is included. μ is one number for all of them.

## 4. Stationarity and local stability

For local even A and K = H − μN the commutator [K,A] = [K_S,A] is well defined, K_S = sum of all terms of H − μN that touch the support S of A. For X of definite parity [K,X] is defined in the same way (all terms of K are even).

**Lemma 4.** Let φ be a minimiser for μ. Then (i) φ([K,A]) = 0 for every local A, including operators that change the electron number. (ii) φ(X†[K,X]) ≥ 0 for every local X of definite parity (even or odd), including operators that change the electron number.

*Proof.* Let T(Y) = Σ_kV_k†YV_k, ΣV_k†V_k = 1, V_k ∈ 𝔄_S of definite parity. Choose m so large that no lattice bond joins two of the translates S_γ = S + mγ, γ ∈ Z², and let T_γ be the translated map. For even Y with support outside S_γ, V_k commutes with Y, so T_γ(Y) = Y. T_γ and T_{γ'} commute as maps, because V_kV'_l = ±V'_lV_k with the same sign for the adjoints. So T^∞ = Π_γT_γ is defined on local even elements (only finitely many factors act), is completely positive and unital, and φ' = φ∘T^∞ on 𝔄₊, extended by zero to odd elements, is a state. It is invariant under mZ². Let φ'' be its average over the m² translations of the cell. φ'' is translation invariant and even. A term of H − μN touches at most one S_γ; if it touches none it is not changed. Summed over the cell,

e(φ'') − μn(φ'') = e(φ) − μn(φ) + m⁻²φ(T(K_S) − K_S).

By (3.1) for φ'' and equality for φ,

(4.1) φ(T(K_S) − K_S) ≥ 0.

(i) For odd A both sides are zero. Let A be even and self-adjoint, and T(Y) = e^{−isA}Ye^{isA}. (4.1) holds for all real s, of both signs, and is an equality at s = 0. So the derivative i φ([K_S,A]) vanishes. A general even A is a combination of two self-adjoint ones.

(ii) Let ‖X‖ ≤ 1, V₁ = √ε X, V₂ = (1−εX†X)^{1/2}; V₂ is even. Then T(K_S) − K_S = ε(X†K_SX − ½X†XK_S − ½K_SX†X) + O(ε²). (4.1) gives φ(X†K_SX) ≥ ½φ(X†XK_S + K_SX†X). By (i) with A = X†X the two terms on the right are equal, so φ(X†K_SX − X†XK_S) ≥ 0. ∎

## 5. Gauge rotation and symmetrisation

Let φ₀ be a minimiser. The gauge automorphism c_{xσ} ↦ e^{iθ}c_{xσ} leaves H, N and translation invariance unchanged and multiplies φ₀(Δ_0) by e^{2iθ}. Choose θ such that φ₀(Δ_0) = |φ₀(Δ_0)|.

Average the rotated state over the following automorphisms, which preserve h-energy and density per site and commute with the set of translations:

- spin rotations c_x ↦ Wc_x, W ∈ SU(2), the same for all x (Haar measure);
- α_g, g ∈ D4: c_{xσ} ↦ ζ_gc_{gx,σ}, with ζ_g = 1 if g maps the horizontal axis to itself and ζ_g = i if g exchanges the axes. On 𝔄₊ this is an action of D4 (ζ_gζ_h and ζ_{gh} differ at most by a sign);
- complex conjugation: φ ↦ (Y ↦ conj φ(κ(Y))), κ antilinear with κ(c_{xσ}) = c_{xσ}.

Δ_0 is a singlet, α_g(Δ_0) = Δ_0 because η_{ge} = ζ_g²η_e, and Δ_0 has real coefficients. The result φ is a minimiser with n(φ) = n(φ₀), φ(Δ_0) = |φ₀(Δ_0)|, and with the symmetries

(5.1) φ(g(M)) = B1(g)^mφ(M) for a monomial M of charge q = 2m, where g(M) moves the sites only and B1(g) = +1 (axes kept), −1 (axes exchanged): α_g(M) = ζ_g^{−q}g(M);
(5.2) φ(f(M)) = (−1)^mφ(M), f exchanges the spin labels: the rotation c_↑ → c_↓, c_↓ → −c_↑ gives (−1)^{number of ↓ operators}, which has the parity of (N_↓ terms); together with the vanishing of φ(M) unless S_z is conserved, this is (−1)^m (see below);
(5.3) φ([S⁺,M]) = 0, S⁺ = Σ_xc†_{x↑}c_{x↓};
(5.4) φ(M†) = φ(M) ∈ R for monomials;
(5.5) translation invariance.

*(5.2)* Let M have a, b creation operators with spin ↑, ↓ and a', b' annihilation operators with spin ↑, ↓. φ(M) = 0 unless a − b = a' − b' (rotations about z). The rotation multiplies f(M) by (−1)^{b'+b} (each ↓ operator becomes −↑). 2m = a+b−a'−b' and a−a' = b−b' give m = b − b', so the sign is (−1)^m.

Put F = φ(c_{0↑}c_{(1,0)↓}). By (5.1) φ(c_{0↑}c_{e↓}) = η_eF and by (5.2) φ(c_{0↓}c_{e↑}) = −η_eF. Hence φ(Δ_0) = (4√2)⁻¹·4·2F = √2F, F ≥ 0. With Lemma 3:

(5.6) A² ≤ 8∫F(φ)²dν.

From here on φ is such a symmetrised minimiser. Lemma 4 applies to it.

## 6. One certificate

**Lemma 5.** Let O_1..O_r be polynomials with real coefficients, each of definite charge q_j, all q_j of the same parity. Let G₀ ⊂ D4 be a subgroup with a real character χ, and χ_j = χ·B1^{(q_j−q_1)/2}. For a real matrix R:
(i) Σ_ij(R^TR)_ijΣ_{g∈G₀}χ_j(g)φ(O_i†g(O_j)) ≥ 0,
(ii) Σ_ij(R^TR)_ijΣ_{g∈G₀}χ_j(g)φ(O_i†g([K,O_j])) ≥ 0.

*Proof.* v_j = Σ_gχ_j(g)g(O_j). By (5.1), with M = O_i†g⁻¹h(O_j) of charge q_j−q_i, φ(g(O_i)†h(O_j)) = B1(g)^{(q_j−q_i)/2}φ(O_i†g⁻¹h(O_j)). Since χ_i(g)B1(g)^{(q_j−q_i)/2} = χ_j(g) and χ_j is a character, φ(v_i†v_j) = Σ_{g,h}χ_j(g⁻¹h)φ(O_i†g⁻¹h(O_j)) = |G₀|Σ_gχ_j(g)φ(O_i†g(O_j)). So (i) equals |G₀|⁻¹Σ_kφ(W_k†W_k), W_k = Σ_jR_kjv_j. For (ii) replace O_j by [K,O_j] (same charge, K commutes with g) and use Lemma 4(ii) for W_k, which has definite parity. ∎

**Lemma 6.** For a normal ordered monomial M = c†_Pc_Q (P, Q sets of orbitals) every state obeys |φ(M)| ≤ ½ if P ≠ Q, and |φ(M)| ≤ 1 if P = Q.

*Proof.* The second part is ‖M‖ ≤ 1. If P ≠ Q, pass to M† if necessary; then there is p ∈ P∖Q. M = n_pM = M(1−n_p), because c†_p occurs once and c_p does not occur. So |φ(M)|² = |φ(n_p·M(1−n_p))|² ≤ φ(n_p)φ((1−n_p)M†M(1−n_p)) ≤ φ(n_p)(1−φ(n_p)) ≤ ¼. ∎

Let h̃ = −8c†_{0↑}c_{(1,0)↑} + U n_{0↑}n_{0↓}; φ(h̃) = e(φ) (2 bonds × 2 spins × 2 directions per site). A certificate consists of rational μ_c, λ > 0, blocks as in Lemma 5 of kind (i) and (ii), and multipliers l_A for monomials A of even charge. Collect

𝓢 = Σ_{(i)}Σ(R^TR)_ijΣχ_j(g)O_i†g(O_j),
𝓗 = Σ_Al_A[H,A] + Σ_{(ii)}Σ(R^TR)_ijΣχ_j(g)O_i†g([H,O_j]),
𝓒 = Σ_Al_Aq(A)A + Σ_{(ii)}Σ(R^TR)_ijq_jΣχ_j(g)O_i†g(O_j).

[K,Y] = [H,Y] − μq(Y)Y. By Lemma 4 and 5, for a minimiser at μ,

(6.1) φ(𝓢) ≥ 0, φ(𝓗 − μ𝓒) ≥ 0.

The program normal orders h̃ − λc_{0↑}c_{(1,0)↓} − 𝓢 − 𝓗 + μ_c𝓒 and reduces it with (5.1)–(5.5) to r₁ + r_nn_{0↑} + Σ_Mr_MM. With Lemma 6 and φ(n_{0↑}) = n(φ)/2, for *every* state φ with the symmetries of Section 5 (minimiser or not)

(6.2) φ(h̃ − λc_{0↑}c_{(1,0)↓} − 𝓗 + μ_c𝓒) ≥ c + ν(n(φ) − 7/8), ν = r_n/2, c = r₁ + (7/8)ν − Σ|r_M|b_M.

## 7. All values of μ

(7.1) *Window.* For μ ∈ ∂e(7/8) and any n', μ(n'−7/8) ≤ e(n') − e(7/8) ≤ e_up(n') − e_low. So μ lies in an interval [μ_lo,μ_hi] computed from the given energies.

*Interval.* Let (𝓗₁,𝓒₁), (𝓗₂,𝓒₂) belong to two certificates with the same λ at μ₁ < μ₂, let μ = (1−t)μ₁ + tμ₂, 0 ≤ t ≤ 1, and let φ be a symmetrised minimiser at μ. The convex combination of (6.1) gives φ((1−t)(𝓗₁−μ𝓒₁) + t(𝓗₂−μ𝓒₂)) ≥ 0, so

e(φ) − λF ≥ φ(h̃ − λc_{0↑}c_{(1,0)↓} − (1−t)𝓗₁ − t𝓗₂ + μ[(1−t)𝓒₁ + t𝓒₂]) = (1−t)²φ(E₁) + 2t(1−t)φ(E_m) + t²φ(E₂),

E_i = h̃ − λc_{0↑}c_{(1,0)↓} − 𝓗_i + μ_i𝓒_i, E_m = h̃ − λc_{0↑}c_{(1,0)↓} − ½(𝓗₁+𝓗₂) + ½(μ₂𝓒₁ + μ₁𝓒₂).

(Expand with (1−t) = (1−t)² + t(1−t), t = t² + t(1−t).) E₁ and E₂ are bounded below by (6.2). For E_m a third, *middle* certificate gives 𝓢_m and neutral multipliers l_A, whose terms l_A[H,A] do not depend on μ, and the same reduction gives φ(E_m) ≥ c_m + ν_m(n(φ)−7/8). (Here φ([H,A]) = 0 for neutral A by Lemma 4.)

## 8. The final average

For a minimiser, e(φ) = G + μn(φ) = e(7/8) + μ(n(φ)−7/8) and e(7/8) ≤ e(n') − μ(n'−7/8) for every n'. So with δ = n(φ) − 7/8

(8.1) e(φ) ≤ e_up(n') − μ(n'−7/8) + μδ for every n' in the list.

With Section 7, λF(φ) ≤ p(t) + r(t)δ, where p and r are polynomials of degree 2 in t with explicit rational coefficients. On a subinterval of t a polynomial of degree 2 lies between its smallest and largest Bernstein coefficient. This gives, for μ in the subinterval, F(φ) ≤ max of three lines in δ, for each family of certificates and each n'; let g(δ) be the minimum over the families. So F(φ) ≤ g(δ(φ)), and F ≥ 0 gives F² ≤ g₊², g₊ = max(g,0). The components have −7/8 ≤ δ ≤ 9/8 and mean δ = 0 (Lemma 3), hence

(8.2) A² ≤ 8∫F²dν ≤ 8ĝ(0), ĝ = smallest concave function ≥ g₊² on [−7/8,9/8].

g is piecewise linear. Its breakpoints, the zeros of all lines, 0 and the ends of the interval are among the finite set of points used by the program; between neighbouring points g is linear or g₊ is zero, so g₊² is convex there. So ĝ(0) is the maximum of g₊²(0) and of all chords between a point at δ < 0 and a point at δ > 0. All of this is rational arithmetic. The largest value over the subintervals of the window is the result. ∎

## 9. Exact check of a certificate

- All numbers in the file must have fixed type and range (operator coefficients: integers ≤ 2¹⁰ in absolute value; coordinates ≤ 15; |l_A| ≤ 2⁴⁴ in units 2⁻³⁰; R in 32-bit integers, units 2⁻³⁰; μ_c, λ rational strings); anything else is rejected.
- R^TR is formed exactly from 15-bit parts, whose sums of products stay below 2⁵³ in double precision, and stored as X_h2³⁰ + X_l.
- Products are normal ordered with Wick's theorem in 64-bit integers. A bound on the sum of all absolute contributions is accumulated in floating point before each product, and the program stops if it reaches 2⁶².
- Each monomial is replaced by the smallest of its 32 images under D4, spin exchange and adjoint, with the sign of (5.1), (5.2), (5.4) and the sign of the reordering; monomials equal to minus an image are zero, and so are odd ones.
- The relations (5.3) are generated from all monomials that occur and used for elimination in rational arithmetic.
- The remaining steps (Sections 7, 8) use rational numbers.

The search for R and l_A (semidefinite programming in floating point) has no influence on validity: any R and l_A give a valid, possibly weak, bound.
E
date; tail -40 logs/19.log | cut -c1-200; cat logs/22.log | cut -c1-160; grep "A <=\|ACC" logs/21.log | cut -c1-170
~~~~

### 2026-12-23T09:25:12Z output

~~~~
Wed Dec 23 04:25:12 EST 2026
cat: logs/22.log: No such file or directory
~~~~

### 2026-12-23T09:25:24Z tool call: Bash (Fix the spin-exchange paragraph and wait for logs)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('proof.md').read()
a=s.index("(5.2) φ(f(M))"); b=s.index("(5.3)")
s=s[:a]+"(5.2) φ(f(M)) = (−1)^mφ(M), where f exchanges the spin labels;\n"+s[b:]
a=s.index("*(5.2)* Let M"); b=s.index("Put F = φ")
s=s[:a]+"""*Proof of (5.2).* Let M have a, b creation operators with spin ↑, ↓ and a', b' annihilation operators with spin ↑, ↓. Rotations about the z axis give φ(M) = 0 unless a − b = a' − b'. The rotation c_↑ → c_↓, c_↓ → −c_↑ maps M to (−1)^{b+b'}f(M). From 2m = (a−a') + (b−b') and a − a' = b − b' follows m = b − b', so the sign is (−1)^m.

"""+s[b:]
open('proof.md','w').write(s)
E
sleep 100; date; tail -40 logs/19.log | cut -c1-200; cat logs/22.log | cut -c1-160; grep "A <=\|ACC" logs/21.log | cut -c1-170
~~~~

### 2026-12-23T09:27:18Z output

~~~~
Wed Dec 23 04:27:04 EST 2026
w32 {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2), (3, 2)), 'R2': 2} K n mu 1.7 lam 2.5 lb -1.33328 dual -1.33172 primal -1.33671 A 0.2668 A<= -0.6855:0.2591 -0.7:0.2533 -0.72:0.2453 | dual 0.2585 maxblock
Traceback (most recent call last):
  File "WORK/h3/sdp/weights.py", line 9, in <module>
    for p,a in zip(reps,w): k=(nm,)+cls(p); t=tot.setdefault(k,[0,0.,0.]); t[0]+=1; t[1]+=a; t[2]=max(t[2],a); rec.append((nm,ir,p,a))
                                    ^^^^^^
  File "WORK/h3/sdp/weights.py", line 4, in cls
    m=max(canonp(p),key=len); s=[o[2:] for o in m]; n=len(m); return (n,charge(m),spread(s),max(n1(x) for x in s))
                                                                                            ^^^^^^^^^^^^^^^^^^^^^
ValueError: max() iterable argument is empty
exit 1
monomials 68996 independent 38555 blocks [('h', 'A1', 349, 0), ('h', 'A2', 237, 0), ('h', 'B1', 349, 0), ('h', 'B2', 237, 0), ('h', 'E', 584, 0), ('s', 'A1', 21
stationarity relations 213 neutral 88 skipped 35411
rel 66.74542689323425
relation matrix eigenvalues -6.216447117056935e-14 0.5149842457011903 364.07730054788567 null 40
setup 6.882206678390503 A (350486, 38553) 4973863 L nnz 2156149 2156149
         11971 function calls in 7.049 seconds

   Ordered by: internal time
   List reduced from 91 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      300    3.322    0.011    3.341    0.011 PRIVATE_REPO)
       62    1.221    0.020    1.221    0.020 {built-in method scipy.sparse._sparsetools.csr_matvec}
        1    0.977    0.977    7.049    7.049 WORK/h3/sdp/sos.py:258(run)
       20    0.779    0.039    4.135    0.207 WORK/h3/sdp/sos.py:249(split)
       20    0.648    0.032    0.648    0.032 {method 'solve' of 'SuperLU' objects}
        1    0.025    0.025    0.026    0.026 PRIVATE_REPO)
       66    0.025    0.000    0.025    0.000 {built-in method numpy.zeros}
      300    0.009    0.000    0.009    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       63    0.002    0.000    1.249    0.020 PRIVATE_REPO
      301    0.002    0.000    0.004    0.000 PRIVATE_REPO)
        4    0.002    0.000    0.002    0.000 {method 'dot' of 'numpy.ndarray' objects}
      603    0.002    0.000    0.002    0.000 {method 'astype' of 'numpy.ndarray' objects}


lu solve 0.052007007598876956
split 0.32575186093648273
A 0.028794384002685545
mu in [0.3030,0.7500]: 3 families; A <= 0.23667 if all components have density 7/8, A <= 0.29993 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27228 if all components have density 7/8, A <= 0.29926 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.27917 if all components have density 7/8, A <= 0.29978 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.27738 if all components have density 7/8, A <= 0.28499 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.24927 if all components have density 7/8, A <= 0.24930 in general
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22191 in general
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.29993 for all ground states at density 7/8, U=8
mu in [0.2934,0.7500]: 3 families; A <= 0.24074 if all components have density 7/8, A <= 0.30384 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27635 if all components have density 7/8, A <= 0.30321 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.28472 if all components have density 7/8, A <= 0.30388 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.28293 if all components have density 7/8, A <= 0.29045 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.25683 if all components have density 7/8, A <= 0.25686 in general
mu in [2.7500,3.1292]: 3 families; A <= 0.22554 if all components have density 7/8, A <= 0.22934 in general
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.30388 for all ground states at density 7/8, U=8
~~~~

### 2026-12-23T09:27:28Z tool call: Bash (Print the lines at each chemical potential)

~~~~
cd WORK/h3; cat > WORK/h3/est/env.py <<'E'
import json,sys; from fractions import Fraction as F
z=json.load(open(sys.argv[1])); eu=float(sys.argv[2]) if len(sys.argv)>2 else -.699353774; r8=8**.5
for f in z['families']:
  for i in f:
    m1,m2,lam=[float(F(x)) for x in i[:3]]; print(m1,m2,' '.join(f"[{(eu-float(F(c)))/lam*r8:.4f} {(m-float(F(n)))/lam*r8:+.3f}]" for (c,n),m in zip(i[3],(m1,(m1+m2)/2,m2))))
E
python3 est/env.py cert/w1/lines2.json; python3 -c "
import json;w=json.load(open('WORK/h3/cert/w1/rot.json'));print([f['ends'][0] for f in w['families']])"
~~~~

### 2026-12-23T09:27:39Z output

~~~~
0.25 0.75 [0.2431 -1.083] [0.2604 -0.976] [0.2669 -0.856]
0.75 1.25 [0.2669 -0.856] [0.2776 -0.740] [0.2775 -0.600]
1.25 1.75 [0.2775 -0.600] [0.2809 -0.472] [0.2774 -0.332]
1.75 2.25 [0.2774 -0.332] [0.2770 -0.215] [0.2741 -0.088]
2.25 2.75 [0.2741 -0.088] [0.2732 +0.059] [0.2678 +0.219]
2.75 3.25 [0.2678 +0.219] [0.2651 +0.394] [0.2564 +0.583]
0.25 0.75 [0.3687 -0.000] [0.3571 -0.000] [0.3386 +0.000]
0.75 1.25 [0.3386 +0.000] [0.3269 -0.000] [0.3106 +0.000]
1.25 1.75 [0.3106 +0.000] [0.2999 +0.000] [0.2896 +0.000]
1.75 2.25 [0.2896 +0.000] [0.2834 +0.000] [0.2785 +0.000]
2.25 2.75 [0.2785 +0.000] [0.2769 +0.000] [0.2769 +0.000]
2.75 3.25 [0.2769 +0.000] [0.2799 +0.000] [0.2844 +0.000]
0.25 0.75 [0.2656 -1.540] [0.2761 -1.440] [0.2840 -1.340]
0.75 1.25 [0.2840 -1.340] [0.2916 -1.200] [0.2922 -1.060]
1.25 1.75 [0.2922 -1.060] [0.2962 -0.940] [0.2950 -0.820]
1.75 2.25 [0.2950 -0.820] [0.2960 -0.700] [0.2948 -0.580]
2.25 2.75 [0.2948 -0.580] [0.2951 -0.460] [0.2939 -0.340]
2.75 3.25 [0.2939 -0.340] [0.2913 -0.180] [0.2858 -0.020]
['cert/w1/a_0.25.npz', 'cert/w1/l_0.25.npz', 'cert/w1/r_0.25.npz']
~~~~

### 2026-12-23T09:27:46Z tool call: Bash (Debug the envelope evaluation at one chemical potential)

~~~~
cd WORK/h3; cat > est/dbg.py <<'E'
import json,sys; from fractions import Fraction as F
sys.path.insert(0,'cert'); import check_ceiling as cc
z=json.load(open('cert/w1/lines2.json')); fams=[[(F(i[0]),F(i[1]),F(i[2]),[(F(a),F(b)) for a,b in i[3]]) for i in f] for f in z['families']]
w=json.load(open('cert/w1/rot.json')); eup=[(F(a),F(b)) for a,b in w['e_upper']]; N0=F(7,8)
m=F(5,4)
for n,eu in eup: print(n, [round(float((eu-m*(n-N0)-i[3][0][0])/i[2])*8**.5,4) for f in fams for i in f if i[0]==m])
E
PYTHONPATH=cert python est/dbg.py; ls sdp/w32.pkl; date; ls jobs; grep COLAMD logs/22.log
~~~~

### 2026-12-23T09:27:46Z output

~~~~
7/8 [0.2775, 0.3106, 0.2922]
1 [0.3027, 0.3358, 0.3174]
15/16 [0.2906, 0.3237, 0.3053]
13/16 [0.2746, 0.3077, 0.2893]
3/4 [0.2723, 0.3054, 0.287]
1/2 [0.3583, 0.3914, 0.373]
ls: cannot access 'sdp/w32.pkl': No such file or directory
Wed Dec 23 04:27:46 EST 2026
COLAMD 1968913 15924861
~~~~

### 2026-12-23T09:28:43Z tool call: Bash (Locate the chord that limits the envelope)

~~~~
cd WORK/h3; cat >> est/dbg.py <<'E'
import numpy as np
r8=8**.5
for t in np.linspace(0,1,5):
  mu=1.25+.5*t; L=[]
  for f in fams:
    i=[i for i in f if i[0]==m][0]; q=[[float(a),float(b)] for a,b in i[3]]; bl=lambda k:(1-t)**2*q[0][k]+2*t*(1-t)*q[1][k]+t*t*q[2][k]; L.append((min(float(eu)-mu*(float(n)-.875) for n,eu in eup)-bl(0),mu-bl(1)))
  d=np.linspace(-.875,1.125,20001); g=np.maximum(np.min([(a+b*d)/7.0710678*r8 for a,b in L],0),0)**2; neg=d<-1e-9; pos=d>1e-9
  # envelope at 0
  from itertools import product
  dn,gn,dp,gp=d[neg][::20],g[neg][::20],d[pos][::20],g[pos][::20]; M=(gn[:,None]*dp-gp*dn[:,None])/(dp-dn[:,None]); k=np.unravel_index(M.argmax(),M.shape); print(round(mu,3),'at 7/8',g[abs(d)<1e-9]**.5,'envelope',max(M.max(),g[abs(d)<1e-9][0])**.5,'chord',dn[k[0]],gn[k[0]]**.5,dp[k[1]],gp[k[1]]**.5,[(round(a/2.5,4),round(b/2.5,3)) for a,b in L])
E
PYTHONPATH=cert python est/dbg.py | tail -5
~~~~

### 2026-12-23T09:29:25Z output

~~~~
1.25 at 7/8 [0.27227926] envelope 0.2980672376758785 chord -0.05499999999999994 0.30527208194456434 1.1241 0.0 [(np.float64(0.2723), np.float64(-0.6)), (np.float64(0.3054), np.float64(0.0)), (np.float64(0.287), np.float64(-1.06))]
1.375 at 7/8 [0.27877683] envelope 0.2986043324199057 chord -0.050999999999999934 0.30530298029328756 1.1241 0.0 [(np.float64(0.2788), np.float64(-0.535)), (np.float64(0.3053), np.float64(0.0)), (np.float64(0.2939), np.float64(-1.0))]
1.5 at 7/8 [0.2791592] envelope 0.29419966002369563 chord -0.04499999999999993 0.3000305809146814 1.1241 0.0 [(np.float64(0.2792), np.float64(-0.469)), (np.float64(0.3), np.float64(0.0)), (np.float64(0.2949), np.float64(-0.94))]
1.625 at 7/8 [0.27869464] envelope 0.289571907424802 chord -0.040999999999999925 0.2948054813031974 1.1241 0.0 [(np.float64(0.2787), np.float64(-0.401)), (np.float64(0.2948), np.float64(0.0)), (np.float64(0.2953), np.float64(-0.88))]
1.75 at 7/8 [0.27738315] envelope 0.2849756344639083 chord -0.03699999999999992 0.28962768160246544 1.1241 0.0 [(np.float64(0.2774), np.float64(-0.332)), (np.float64(0.2896), np.float64(0.0)), (np.float64(0.295), np.float64(-0.82))]
~~~~

### 2026-12-23T09:29:42Z tool call: Bash (Exclude impossible densities from the average and re-evaluate)

~~~~
cd WORK/h3; python3 - <<'E'
p='cert/check_ceiling.py'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("pts=sorted(p for p in pts if -N0<=p<=2-N0); val={p:max(g(p),F(0))**2 for p in pts}   # g is linear between neighbouring points, so max(g,0)^2 is convex there",
  "val={p:g(p)**2 for p in pts if -N0<=p<=2-N0 and g(p)>=0}; pts=sorted(val)      # 0 <= F <= g: densities with g < 0 do not occur.  g is linear between neighbouring points, so g^2 is convex there")
R("f2=max([val[F(0)]]+[(val[p]*q","f2=max([F(0)]+[val[p] for p in pts if p==0]+[(val[p]*q")
R("w0=max(w0,f2); at=max(at,val[F(0)])","w0=max(w0,f2); at=max(at,val.get(F(0),F(0)))")
R("limsup P_L <= 2 mean(F_i^2) <= 2 (concave envelope of max(g,0)^2 at 0).","limsup P_L <= 2 mean(F_i^2) <= 2 (concave envelope at 0 of g^2 on the set g >= 0).")
open(p,'w').write(s)
s=open('proof.md').read(); a=s.index("So F(φ) ≤ g(δ(φ)), and F ≥ 0"); b=s.index("All of this is rational arithmetic.")
s=s[:a]+"""So 0 ≤ F(φ) ≤ g(δ(φ)). In particular δ(φ) lies in D = {δ ∈ [−7/8,9/8] : g(δ) ≥ 0}; other densities do not occur at this μ. The mean of δ is 0 (Lemma 3), hence

(8.2) A² ≤ 8∫F²dν ≤ 8ĝ(0), ĝ(0) = sup{∫g²dρ : ρ a probability measure on D with mean 0}.

g is piecewise linear. Its breakpoints, the zeros of all lines, 0 and the ends of the interval are among the finite set of points used by the program. So D is a union of closed intervals between points of this set, and g² is convex between neighbouring points of D. The supremum is therefore attained by a measure on these points, and by at most two of them (one linear constraint): ĝ(0) is the maximum of g²(0) and of all chords between a point of D at δ < 0 and one at δ > 0. """+s[b:]
open('proof.md','w').write(s)
E
PY=python; $PY cert/check_ceiling.py cert/w1/rot.json --lines cert/w1/lines2.json | tail -8;  $PY cert/check_ceiling.py cert/w1/plain.json --lines cert/w1/lines2.json | grep ACC
~~~~

### 2026-12-23T09:29:45Z output

~~~~
mu in [0.3030,0.7500]: 3 families; A <= 0.23667 if all components have density 7/8, A <= 0.25708 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27228 if all components have density 7/8, A <= 0.27850 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.27917 if all components have density 7/8, A <= 0.28341 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.27738 if all components have density 7/8, A <= 0.27807 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.24927 if all components have density 7/8, A <= 0.24930 in general
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22191 in general
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.28341 for all ground states at density 7/8, U=8
{"valid": true, "A_max": "28341/100000", "A_max_float": 0.28341, "e_upper": [["7/8", "-349676887/500000000"], ["1", "-240133011/500000000"], ["15/16", "-117710859/200000000"], ["13/16", "-196197817/250000000"], ["3/4", "-86877447/100000000"], ["1/2", "-966147961/1000000000"]], "e_lower": "-85250429/100000000"} t=0s
ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.28851 for all ground states at density 7/8, U=8
~~~~

### 2026-12-23T09:29:57Z tool call: Bash (Run two larger operator sets and record operator weights)

~~~~
cd WORK/h3; cat > sdp/weights.py <<'E'
# weight of each operator in the dual solution, to prune the set
from fam import *
import pickle
def cls(p):
  m=max(canonp(p),key=len); s=[o[2:] for o in m]; n=len(m); return (n,charge(m),spread(s) if s else 0,max([n1(x) for x in s]+[0]))
name,kw,K,lam,it=eval(sys.argv[1]); P,B,S,r,mo=one_(name,kw,K,1.6,lam,it,ret=True)
z=r['z']; off=0; tot={}; rec=[]
for (nm,ir,reps,kind,q0),(_,_,m,Fz,F0,s) in zip(P['blocks'],B['blocks']):
  ii,jj=np.triu_indices(m); v=r['X'][off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); X=np.zeros((m,m)); X[ii,jj]=v;X[jj,ii]=v; M=(F0+Fz@z).reshape(m,m); w=np.diag(X)*np.diag(M)
  for p,a in zip(reps,w): k=(nm,kind)+cls(p); t=tot.setdefault(k,[0,0.,0.]); t[0]+=1; t[1]+=a; t[2]=max(t[2],a); rec.append((nm,ir,kind,p,a))
pickle.dump(rec,open(f'sdp/{name}.pkl','wb'))
for k,t in sorted(tot.items()): print(k,t[0],f'sum {t[1]:.4f} max {t[2]:.5f}')
a=np.sort([x[4] for x in rec])[::-1]; print('ops',len(a),'needed for 90% 99% 99.9% 99.99% of the weight',[int(np.searchsorted(np.cumsum(a)/a.sum(),q)) for q in(.9,.99,.999,.9999)])
E
sed -i 's/^  print(f"{name} {kw} K {k} mu/  print(f"{name} {kw} K {k if isinstance(k,str) else 0} mu/' sdp/fam.py
T="EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)"; c="cccs=((0,3),(1,3),(2,1))"
echo "\$PY -u sdp/weights.py \"('X1',dict(R1=4,Ecs=((0,3),(1,2),(2,3)),R2=2,$c,$T),'H',2.4,500)\"" > jobs/23.sh
echo "\$PY -u sdp/weights.py \"('X2',dict(R1=4,Ecs=((0,3),(1,2),(2,3),(3,2)),R2=2,$c,$T),'H',2.4,500)\"" > jobs/24.sh
sleep 20; free -m | head -2; ps -eo pid,etimes,rss,args | grep "weights" | grep -v grep | cut -c1-120
~~~~

### 2026-12-23T09:30:18Z output

~~~~
               total        used        free      shared  buff/cache   available
Mem:           52201       23114         675        9987       38928       29087
[row withheld: process or commit list]
~~~~

### 2026-12-23T09:31:14Z tool call: Bash (Write an independent test of the checker on quasi-free paired states)

~~~~
cd WORK/h3; python3 - <<'E'
p='cert/check_ceiling.py'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("H={k:v for k,v in H.items() if v},name=name)","H={k:v for k,v in H.items() if v},name=name,reduced=(r1,2*nu,final))")
R("a.pop('H'); a.pop('C'); f.append","a.clear() if 0 else [a.pop(k) for k in('H','C','reduced')]; m.pop('reduced'); f.append")
s=s.replace("a.clear() if 0 else [a.pop(k) for k in('H','C','reduced')]; m.pop('reduced'); f.append","[a.pop(k) for k in('H','C')]; f.append")
open(p,'w').write(s)
E
cat > cert/test_gauss.py <<'E'
#!/usr/bin/env python3
"""Test of the exact checker on states with known moments: random translation-invariant quasi-free states with d-wave pairing (real, singlet).
The left side of the identity of a certificate, h - lambda F - S - H + mu C, is evaluated term by term as expectation values of the raw,
unordered operator strings (Pfaffians of two-point functions; no normal ordering, no canonical forms).  The right side is the reduced polynomial of
the checker.  Both must agree for every such state.  usage: test_gauss.py cert.npz [cert2.npz middle.npz]"""
import sys,json,time,numpy as np,numba as nb
from fractions import Fraction as F
import check_ceiling as cc
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]; GA=np.array(G,np.int64)
W=40                                                             # table of two-point functions for |r| < W
def state(seed,pair=1.):
  r=np.random.default_rng(seed); L=128; k=2*np.pi*np.arange(L)/L; kx,ky=np.meshgrid(k,k,indexing='ij'); C=np.cos
  e=-2*(C(kx)+C(ky))+r.normal()*C(kx)*C(ky)+.5*r.normal()*(C(2*kx)+C(2*ky))-r.uniform(-1,1); d=pair*(r.uniform(.2,1.5)*(C(kx)-C(ky))+.5*r.normal()*(C(2*kx)-C(2*ky))); E=np.sqrt(e*e+d*d); T=np.tanh(E/r.uniform(.1,2)); n=.5*(1-e/E*T); f=.5*d/E*T
  nr=np.fft.ifft2(n).real; fr=np.fft.ifft2(f).real; ix=np.arange(-W,W+1)%L; return nr[np.ix_(ix,ix)],fr[np.ix_(ix,ix)]
@nb.njit
def two(a,b,n,f):                                                # <a b>, operator = (type 0 creation / 1 annihilation, spin, x, y)
  dx=b[2]-a[2]+W; dy=b[3]-a[3]+W
  if a[0]!=b[0]:
    if a[1]!=b[1]: return 0.
    return n[dx,dy] if a[0]==0 else (1. if dx==W and dy==W else 0.)-n[dx,dy]
  if a[1]==b[1]: return 0.
  s=1. if a[1]==0 else -1.
  return s*f[dx,dy]*(1. if a[0]==1 else -1.)
@nb.njit
def pf(M,ix,k):
  if k==0: return 1.
  if k==2: return M[ix[0],ix[1]]
  s=0.; sub=np.empty(k-2,np.int64)
  for j in range(1,k):
    v=M[ix[0],ix[j]]
    if v==0.: continue
    p=0
    for i in range(1,k):
      if i!=j: sub[p]=ix[i]; p+=1
    s+=(v if j%2 else -v)*pf(M,sub,k-2)
  return s
@nb.njit
def ev(S,k,n,f):                                                 # expectation of the operator string S[0..k-1]
  if k%2: return 0.
  M=np.zeros((k,k))
  for i in range(k):
    for j in range(i+1,k): M[i,j]=two(S[i],S[j],n,f)
  return pf(M,np.arange(k),k)
def pack(ps):                                                    # polynomials -> arrays
  ptr=[0];co=[];ln=[];op=[]
  for p in ps:
    for c,m in p: co.append(c);ln.append(len(m));op.append(list(m)+[(0,0,0,0)]*(12-len(m)))
    ptr.append(len(co))
  return np.array(ptr),np.array(co,float),np.array(ln),np.array(op,np.int64).reshape(-1,12,4)
@nb.njit
def block(A,B,X,wt,ch,GA,gs,n,f):                                # sum_ij X_ij wt_j sum_g ch[j,g] <O_i^+ g(O2_j)>
  p1,c1,l1,o1=A; p2,c2,l2,o2=B; S=np.zeros((24,4),np.int64); t=0.
  for i in range(len(p1)-1):
    for a in range(p1[i],p1[i+1]):
      k=l1[a]
      for x in range(k): S[x]=o1[a,k-1-x]; S[x,0]=1-S[x,0]
      for j in range(len(p2)-1):
        w=X[i,j]*wt[j]
        if w==0.: continue
        for b in range(p2[j],p2[j+1]):
          for q in range(len(gs)):
            g=GA[gs[q]]
            for x in range(l2[b]):
              o=o2[b,x]; S[k+x,0]=o[0];S[k+x,1]=o[1];S[k+x,2]=g[0]*o[2]+g[1]*o[3];S[k+x,3]=g[2]*o[2]+g[3]*o[3]
            t+=w*c1[a]*c2[b]*ch[j,q]*ev(S,k+l2[b],n,f)
  return t
def commutator(p,U):                                             # [H,p] as raw strings
  o=[]
  for c,m in p:
    S={tuple(x[2:]) for x in m}; bonds={(a,b) for x in S for d in((1,0),(-1,0),(0,1),(0,-1)) for y in[(x[0]+d[0],x[1]+d[1])] for a,b in((x,y),(y,x))}
    for a,b in bonds:
      for s in(0,1): h=[(0,s,*a),(1,s,*b)]; o+=[(-c,h+list(m)),(c,list(m)+h)]
    for x in S: h=[(0,0,*x),(1,0,*x),(0,1,*x),(1,1,*x)]; o+=[(c*U,h+list(m)),(-c*U,list(m)+h)]
  return o
q=lambda m:sum(1-2*x[0] for x in m)
def parts(name,states):
  """expectations of S, H, C of a certificate in each state"""
  z=np.load(name); T=lambda k:json.loads(z[k].tobytes()); meta=T('meta'); ops=T('ops'); U=meta['U']; out=np.zeros((len(states),3))
  for i,b in enumerate(meta['blocks']):
    O=[[(c,[tuple(x) for x in m]) for c,m in ops[b['sector']][k]] for k in b['ops']]; R=z[f'R{i}']/2.**30; X=R.T@R; qs=[q(p[0][1]) for p in O]; gs=np.array([g for g,c in b['H']])
    ch=np.array([[c*((1 if g<4 else -1) if ((k-qs[0])//2)%2 else 1) for g,c in b['H']] for k in qs],float); A=pack(O); o1=np.ones(len(O))
    for s,(n,f) in enumerate(states):
      if b['kind']==0: out[s,0]+=block(A,A,X,o1,ch,GA,gs,n,f)
      else: out[s,1]+=block(A,pack([commutator(p,U) for p in O]),X,o1,ch,GA,gs,n,f); out[s,2]+=block(A,A,X,np.array(qs,float),ch,GA,gs,n,f)
  for m,l in T('lam'):
    l/=2.**30; m=[tuple(x) for x in m]; cm=commutator([(1,m)],U)
    for s,(n,f) in enumerate(states):
      E=lambda p:sum(c*ev(np.array(m_,np.int64),len(m_),n,f) for c,m_ in p); out[s,1]+=l*E(cm); out[s,2]+=l*q(m)*E([(1,m)])
  return out,float(F(meta['mu'])),float(F(meta['lam'])),U
def reduced(c,n,f):
  """right side: the checker's polynomial r_1 + r_n n_up + sum r_m m"""
  r1,rn,fin=c['reduced']; t=float(r1)+float(rn)*n[W,W]; l=float(r1)+float(rn)*n[W,W]; buf=np.zeros(16,np.int64)
  for (a,b),v in fin.items():
    k=cc.decode(a,buf); P=buf[:k].tolist(); k=cc.decode(b,buf); Q=buf[:k].tolist(); S=[(0,o&1,o>>6,(o>>1)&31) for o in P]+[(1,o&1,o>>6,(o>>1)&31) for o in Q]
    x=ev(np.array(S,np.int64),len(S),n,f); bd=1. if a==b else .5; assert abs(x)<=bd+1e-12,'monomial bound violated'; t+=float(v)/2.**60*x; l-=abs(float(v))/2.**60*bd
  return t,l
if __name__=='__main__':
  st=[state(s) for s in range(4)]+[state(9,0.)]; f=sys.argv[1:]; P=[parts(x,st) for x in f]; U=P[0][3]; e=lambda n,f_:-8*n[W+1,W]+U*(n[W,W]**2+f_[W,W]**2)
  c=[cc.certificate(x,U) for x in f[:2]]; c+= [cc.certificate(f[2],U,(c[0],c[1]))] if len(f)>2 else []; bad=0
  for i,x in enumerate(f):
    for s,(n,g) in enumerate(st):
      S,H,C=P[i][0][s]; mu,lam=P[i][1:3]
      if i<2: H_,C_=H,mu*C
      else: H_=(P[0][0][s,1]+P[1][0][s,1])/2+H; C_=(P[1][1]*P[0][0][s,2]+P[0][1]*P[1][0][s,2])/2
      lhs=e(n,g)-lam*g[W+1,W]-S-H_+C_; rhs,low=reduced(c[i],n,g); d=2*n[W,W]-.875; ok=abs(lhs-rhs)<1e-7*(1+abs(S)+abs(H_)+abs(C_)) and S>=-1e-9; bad+=not ok
      print(f"{x} state {s}: n={2*n[W,W]:.4f} F={g[W+1,W]:+.4f} e={e(n,g):+.4f} <S>={S:.5f} <H>={H_:+.5f} mu<C>={C_:+.5f} left {lhs:+.10f} right {rhs:+.10f} {'ok' if ok else 'DIFFERENT'}; left+<S>-(c+nu d)={lhs+S-float(c[i]['c'])-float(c[i]['nu'])*d:.4f}>=0")
  print('PASS' if not bad else f'FAIL {bad}'); sys.exit(bad>0)
E
cat > jobs/25.sh <<'E'
cd cert; $PY test_gauss.py w1/a_1.25.npz w1/a_1.75.npz w1/a_1.25_1.75.npz; cd ..
E
date; tail -3 logs/23.log | cut -c1-300; tail -3 logs/24.log | cut -c 1-300; ls jobs
~~~~

### 2026-12-23T09:31:15Z output

~~~~
Wed Dec 23 04:31:15 EST 2026
25.sh
~~~~

### 2026-12-23T09:31:33Z tool call: Bash (Wait for the two operator-set runs)

~~~~
cd WORK/h3; sleep 110; date; tail -3 logs/23.log | cut -c1-300; tail -3 logs/24.log | cut -c 1-300; ps -eo pid,etimes,rss,args | grep "sdp/" | grep -v grep | cut -c1-120; free -m | head -2; cat /proc/pressure/memory
~~~~

### 2026-12-23T09:33:23Z output

~~~~
Wed Dec 23 04:33:23 EST 2026
[row withheld: process or commit list]
               total        used        free      shared  buff/cache   available
Mem:           52201       22969        2077        9890       37575       29231
some avg10=1.03 avg60=2.03 avg300=3.39 total=15096133812
full avg10=1.03 avg60=2.01 avg300=3.12 total=14881097436
~~~~

### 2026-12-23T09:33:36Z tool call: Bash (Start the log file)

~~~~
cd WORK/h3; cat > log.md <<'E'
# Log: ceiling on uniform d-wave pair order

What was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.

1. **Exact diagonalisation with a d-wave pair field** (10-site torus, density 7/8): A = 0.10 at e = −0.699, 0.22 at −0.671, 0.36 at −0.539. The variational energy alone cannot give 0.25 with the certified upper bound: states with large pairing exist only 0.03 above the ground state.
2. **Sums of squares with the energy only**: ceilings 0.33 (at e_up = −0.683), 0.31 (at −0.72).
3. **Free relations**: stationarity ω([H−μN,A]) = 0 for neutral A only: small gain. With charged A (needs μ): main gain, 0.33 → 0.285 for the same operator set.
4. **Bug found**: relations whose moments occur in no block made the linear system singular, and the pseudo-inverse then dropped all relations. Fixed with a small proximal term. The affected runs were discarded.
5. **Local stability φ(X†[H−μN,X]) ≥ 0**: about −0.002 in A for c and nc within distance 2–3. No measurable gain from pair or hopping operators X.
6. **Operator families** (table below, floating point, μ = 1.7, λ = 2.5·2√2, all densities equal to 7/8).
7. **Dependence on μ** is weak between 1.25 and 2.25 and the ceiling falls outside.
8. **Interpolation in μ**: bounding the remainder t(1−t)(μ₂−μ₁)φ(C₂−C₁) term by term costs 0.043 in energy for Δμ = 0.5. A third certificate for the middle Bernstein coefficient reduces this to 0.004 at the coefficient and about 0.001 in the final energy.
9. **Average over components of different density**: one line in δ with a variance bound was poor (+0.02 in A). Three lines (slope from the fixed-density solution, one flatter, one steeper) leave +0.001 to +0.004. Badly placed side lines gave 0.546 for the first complete family. A further loss came from allowing densities where the bound on F is negative; such densities cannot occur and are now excluded.

| set | operators added | A at e_up = −0.6855 | −0.70 | −0.72 |
|---|---|---|---|---|
E
grep -h "A<=" logs/1[0-4].log logs/19.log | python3 -c "
import sys,re
for l in sys.stdin:
  m=re.match(r'(\S+) (\{.*?\}) K (.{0,20}).*A<= -0.6855:(\S+) -0.7:(\S+) -0.72:(\S+)',l)
  if m: print('|',m[1],'|',m[2],'K' if m[3][0]=='{' else '','|',m[4],'|',m[5],'|',m[6],'|')" >> log.md; tail -20 log.md | cut -c1-200; date;  tail -3 logs/23.log | cut -c1-300; tail -3 logs/24.log | cut -c 1-300
~~~~

### 2026-12-23T09:33:37Z output

~~~~
| b0 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2}  | 0.2848 | 0.2790 | 0.2710 |
| b13 | {'R1': 4, 'Ecs': ((0, 3), (1, 3)), 'R2': 2}  | 0.2775 | 0.2717 | 0.2637 |
| b05 | {'R1': 6, 'Ecs': ((0, 5), (1, 2)), 'R2': 2}  | 0.2826 | 0.2768 | 0.2688 |
| b22 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2)), 'R2': 2}  | 0.2692 | 0.2634 | 0.2554 |
| b14 | {'R1': 5, 'Ecs': ((0, 4), (1, 4)), 'R2': 2}  | 0.2752 | 0.2694 | 0.2614 |
| l | {'R1': 5, 'Ecs': ((0, 5), (1, 3), (2, 2)), 'R2': 3}  | 0.2630 | 0.2572 | 0.2492 |
| c12 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'cccs': ((1, 2),)}  | 0.2815 | 0.2757 | 0.2677 |
| c13 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'cccs': ((0, 3), (1, 3), (2, 1))}  | 0.2804 | 0.2746 | 0.2666 |
| T | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)}  | 0.2821 | 0.2763 | 0.2683 |
| T2 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEs': ((1, 2),), 'TEs': ((1, 2),), 'ED0s': ((1, 2),), 'ED1s': ((1, 2),)}  | 0.2821 | 0.2763 | 0.2683 |
| e5 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'EEcs': ((1, 2),)}  | 0.2844 | 0.2786 | 0.2706 |
| q | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2, 'quarts': ((1, 3), (2, 2))}  | 0.2858 | 0.2800 | 0.2720 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2}  | 0.2630 | 0.2572 | 0.2492 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K | 0.2614 | 0.2556 | 0.2476 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K | 0.2610 | 0.2552 | 0.2472 |
| B | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2} K | 0.2630 | 0.2572 | 0.2492 |
| b22b | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)}  | 0.2636 | 0.2588 | 0.2521 |
| b32 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2), (3, 2)), 'R2': 2}  | 0.2633 | 0.2575 | 0.2495 |
| b23 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 3)), 'R2': 2}  | 0.2589 | 0.2531 | 0.2451 |
| w32 | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2), (3, 2)), 'R2': 2}  | 0.2591 | 0.2533 | 0.2453 |
Wed Dec 23 04:33:37 EST 2026
~~~~

### 2026-12-23T09:33:46Z tool call: Bash (Queue a scan of side-line slopes)

~~~~
cd WORK/h3; cat > sdp/side.py <<'E'
# support function c(nu) of the relaxation at one mu (small set): which side lines make the average over densities cheap?
from grid import *
import pickle
kw=dict(R1=4,Ecs=((0,3),(1,2)),R2=2); P=make(family(**kw),'sd',verbose=False); out={}
Bf=assemble(P,n=7/8); B=assemble(P,n=None)
for mu in(1.25,1.75):
  Rf=relations(P,Bf,mu=mu); R=relations(P,B,mu=mu); Sf=Solver(Bf,*Rf[:2]); S=Solver(B,*R[:2]); d,_=expand(P,B['Ex'],B['const'],{DENS:2.})
  for lam in(1.8,2.2,2.6,3.2):
    c,c0=expand(P,Bf['Ex'],Bf['const'],energy(lam=lam*8**.5)); r=Sf.run(c,c0,iters=400,verbose=0); out[mu,lam,None]=r['lb']; print(mu,lam,'fixed n',round(r['lb'],5),'A',round((-.69935-r['lb'])/lam,4),flush=True); S.st=None
    for nu in(-.5,.5,1.,1.5,2.,2.5,3.,3.5,4.,5.):
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5,mu=nu)); r=S.run(c,c0,iters=250,verbose=0); lb=r['lb']+.875*nu; out[mu,lam,nu]=lb; print(mu,lam,nu,round(lb,5),'A',round((-.69935-lb)/lam,4),'slope',round((mu-nu)/lam,3),'n',round(float(d@r['z']),4),flush=True)
pickle.dump(out,open('sdp/side.pkl','wb'))
E
echo '$PY -u sdp/side.py' > jobs/26.sh; sleep 100; date;  tail -3 logs/23.log | cut -c1-300; tail -3 logs/24.log | cut -c 1-300
~~~~

### 2026-12-23T09:35:26Z output

~~~~
Wed Dec 23 04:35:26 EST 2026
('v', 0, 4, 2, 1, 1) 6 sum 0.0030 max 0.00152
ops 2117 needed for 90% 99% 99.9% 99.99% of the weight [119, 722, 1427, 1832]
exit 0
~~~~

### 2026-12-23T09:35:27Z tool call: Bash (Read the first large-set result and the quasi-free test)

~~~~
cd WORK/h3; cut -c1-330 logs/23.log; tail -30 logs/25.log | cut -c1-260
~~~~

### 2026-12-23T09:35:27Z output

~~~~
X1 {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 3)), 'R2': 2, 'cccs': ((0, 3), (1, 3), (2, 1)), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)} K H mu 1.6 lam 2.4 lb -1.29973 dual -1.29688 primal -1.30202 A 0.2522 A<= -0.6855:0.2559 -0.7:0.2499 -0.72:0.2416 | dual 0.2547 maxblock 632 mom 47048 rel 302 pr 2.6e-
('h', 0, 1, -1, 0, 0) 1 sum 0.1038 max 0.10378
('h', 0, 1, -1, 0, 1) 3 sum 0.2075 max 0.08274
('h', 0, 1, -1, 0, 2) 6 sum 0.1764 max 0.06368
('h', 0, 1, -1, 0, 3) 9 sum 0.0701 max 0.01900
('h', 0, 1, -1, 0, 4) 12 sum 0.0100 max 0.00173
('h', 0, 1, 1, 0, 0) 1 sum 0.3919 max 0.39190
('h', 0, 1, 1, 0, 1) 3 sum 0.5473 max 0.28113
('h', 0, 1, 1, 0, 2) 6 sum 0.6405 max 0.20567
('h', 0, 1, 1, 0, 3) 9 sum 0.2251 max 0.06938
('h', 0, 1, 1, 0, 4) 12 sum 0.0079 max 0.00161
('h', 0, 3, -3, 1, 1) 6 sum 0.0054 max 0.00269
('h', 0, 3, -3, 1, 2) 18 sum 0.0009 max 0.00013
('h', 0, 3, -3, 1, 3) 30 sum 0.0004 max 0.00005
('h', 0, 3, -3, 2, 1) 18 sum 0.0047 max 0.00117
('h', 0, 3, -1, 0, 0) 1 sum 0.0507 max 0.05074
('h', 0, 3, -1, 0, 1) 3 sum 0.0340 max 0.01740
('h', 0, 3, -1, 0, 2) 6 sum 0.0417 max 0.01366
('h', 0, 3, -1, 0, 3) 9 sum 0.0124 max 0.00350
('h', 0, 3, -1, 1, 1) 18 sum 0.0719 max 0.01661
('h', 0, 3, -1, 1, 2) 54 sum 0.0762 max 0.00736
('h', 0, 3, -1, 1, 3) 90 sum 0.0303 max 0.00290
('h', 0, 3, -1, 2, 1) 54 sum 0.0111 max 0.00180
('h', 0, 3, -1, 2, 2) 216 sum 0.0253 max 0.00146
('h', 0, 3, -1, 2, 3) 396 sum 0.0193 max 0.00095
('h', 0, 3, 1, 0, 0) 1 sum 0.1463 max 0.14630
('h', 0, 3, 1, 0, 1) 3 sum 0.2114 max 0.11551
('h', 0, 3, 1, 0, 2) 6 sum 0.2489 max 0.07443
('h', 0, 3, 1, 0, 3) 9 sum 0.0685 max 0.02271
('h', 0, 3, 1, 1, 1) 18 sum 0.0812 max 0.01415
('h', 0, 3, 1, 1, 2) 54 sum 0.1147 max 0.00945
('h', 0, 3, 1, 1, 3) 90 sum 0.0558 max 0.00664
('h', 0, 3, 1, 2, 1) 54 sum 0.0093 max 0.00169
('h', 0, 3, 1, 2, 2) 216 sum 0.0226 max 0.00155
('h', 0, 3, 1, 2, 3) 396 sum 0.0183 max 0.00101
('h', 0, 3, 3, 1, 1) 6 sum 0.0055 max 0.00222
('h', 0, 3, 3, 1, 2) 18 sum 0.0027 max 0.00047
('h', 0, 3, 3, 1, 3) 30 sum 0.0019 max 0.00021
('h', 0, 3, 3, 2, 1) 18 sum 0.0027 max 0.00059
('h', 1, 1, -1, 0, 0) 1 sum 0.0030 max 0.00297
('h', 1, 1, -1, 0, 1) 3 sum 0.0019 max 0.00108
('h', 1, 1, -1, 0, 2) 6 sum 0.0037 max 0.00151
('h', 1, 1, 1, 0, 0) 1 sum 0.0013 max 0.00131
('h', 1, 1, 1, 0, 1) 3 sum 0.0061 max 0.00396
('h', 1, 1, 1, 0, 2) 6 sum 0.0020 max 0.00099
('h', 1, 3, -1, 0, 0) 1 sum 0.0028 max 0.00283
('h', 1, 3, -1, 0, 1) 3 sum 0.0010 max 0.00074
('h', 1, 3, -1, 0, 2) 6 sum 0.0025 max 0.00089
('h', 1, 3, 1, 0, 0) 1 sum 0.0008 max 0.00080
('h', 1, 3, 1, 0, 1) 3 sum 0.0046 max 0.00342
('h', 1, 3, 1, 0, 2) 6 sum 0.001
[... 388 characters omitted ...]
's', 0, 2, 0, 1, 1) 6 sum 0.0196 max 0.01078
('s', 0, 2, 0, 2, 1) 9 sum 0.0000 max 0.00003
('s', 0, 2, 0, 2, 2) 12 sum 0.0005 max 0.00018
('s', 0, 2, 2, 0, 0) 1 sum 0.0141 max 0.01410
('s', 0, 2, 2, 0, 1) 3 sum 0.0001 max 0.00007
('s', 0, 2, 2, 1, 1) 3 sum 0.0193 max 0.01393
('s', 0, 2, 2, 2, 1) 5 sum 0.0000 max 0.00002
('s', 0, 2, 2, 2, 2) 6 sum 0.0002 max 0.00010
('s', 0, 4, -2, 1, 1) 6 sum 0.0010 max 0.00075
('s', 0, 4, 0, 0, 0) 1 sum 0.0059 max 0.00591
('s', 0, 4, 0, 0, 1) 3 sum 0.0000 max 0.00000
('s', 0, 4, 0, 1, 1) 12 sum 0.0066 max 0.00331
('s', 0, 4, 2, 1, 1) 6 sum 0.0045 max 0.00235
('v', 0, 2, -2, 1, 1) 3 sum 0.0004 max 0.00037
('v', 0, 2, -2, 2, 1) 4 sum 0.0000 max 0.00002
('v', 0, 2, -2, 2, 2) 6 sum 0.0002 max 0.00023
('v', 0, 2, 0, 0, 0) 1 sum 0.0051 max 0.00510
('v', 0, 2, 0, 0, 1) 3 sum 0.0000 max 0.00002
('v', 0, 2, 0, 1, 1) 6 sum 0.0076 max 0.00360
('v', 0, 2, 0, 2, 1) 9 sum 0.0001 max 0.00009
('v', 0, 2, 0, 2, 2) 12 sum 0.0011 max 0.00027
('v', 0, 2, 2, 1, 1) 3 sum 0.0101 max 0.00537
('v', 0, 2, 2, 2, 1) 4 sum 0.0001 max 0.00009
('v', 0, 2, 2, 2, 2) 6 sum 0.0005 max 0.00024
('v', 0, 4, -2, 1, 1) 6 sum 0.0005 max 0.00051
('v', 0, 4, 0, 1, 1) 12 sum 0.0033 max 0.00160
('v', 0, 4, 2, 1, 1) 6 sum 0.0030 max 0.00152
ops 2117 needed for 90% 99% 99.9% 99.99% of the weight [119, 722, 1427, 1832]
exit 0
~~~~

### 2026-12-23T09:35:34Z tool call: Bash (Wait for the quasi-free test and the largest set)

~~~~
cd WORK/h3; grep -o " t [0-9]*$" logs/23.log; sleep 75; date; tail -30 logs/25.log | cut -c1-260; tail -3 logs/24.log | cut -c1-300; ls jobs
~~~~

### 2026-12-23T09:36:49Z output

~~~~
 t 320
Wed Dec 23 04:36:49 EST 2026
w1/a_1.25.npz: mu=5/4 lambda=7.071068; 11 blocks, 74 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-3.799165854 sum|r_m|b_m=2.129e-05; e - lambda F >= -1.39322262 + 2.749674 (n - 7/8)  t=6s
w1/a_1.75.npz: mu=7/4 lambda=7.071068; 14 blocks, 73 squares, 65 multipliers, 20661 monomials, 1200 independent; r_1=-3.649440573 sum|r_m|b_m=7.619e-05; e - lambda F >= -1.39281164 + 2.579092 (n - 7/8)  t=1s
w1/a_1.25_1.75.npz: mu=5/4 lambda=7.071068; 9 blocks, 69 squares, 21 multipliers, 20294 monomials, 1198 independent; r_1=-3.746093421 sum|r_m|b_m=3.308e-05; e - lambda F >= -1.40148640 + 2.679589 (n - 7/8)  t=1s
w1/a_1.25.npz state 0: n=0.7373 F=+0.0232 e=-0.1232 <S>=1.64550 <H>=-0.19792 mu<C>=-0.03723 left -1.7718664686 right -1.7718664686 ok; left+<S>-(c+nu d)=1.6455>=0
w1/a_1.25.npz state 1: n=0.8395 F=+0.1472 e=+0.0626 <S>=0.96124 <H>=-0.54478 mu<C>=-0.09595 left -1.4908888176 right -1.4908888176 ok; left+<S>-(c+nu d)=0.9613>=0
w1/a_1.25.npz state 2: n=1.1792 F=+0.0279 e=+1.5045 <S>=2.13912 <H>=-0.32780 mu<C>=-0.05229 left -0.5566322888 right -0.5566322888 ok; left+<S>-(c+nu d)=2.1391>=0
w1/a_1.25.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.87718 <H>=-0.74920 mu<C>=-0.13054 left -0.6852499032 right -0.6852499032 ok; left+<S>-(c+nu d)=1.8772>=0
w1/a_1.25.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.94806 <H>=-0.20632 mu<C>=-0.02998 left -1.0404226982 right -1.0404226982 ok; left+<S>-(c+nu d)=1.9481>=0
w1/a_1.75.npz state 0: n=0.7373 F=+0.0232 e=-0.1232 <S>=1.64110 <H>=-0.21617 mu<C>=-0.03593 left -1.7479093389 right -1.7479093389 ok; left+<S>-(c+nu d)=1.6412>=0
w1/a_1.75.npz state 1: n=0.8395 F=+0.1472 e=+0.0626 <S>=0.98952 <H>=-0.52063 mu<C>=-0.03699 left -1.4843625336 right -1.4843625336 ok; left+<S>-(c+nu d)=0.9896>=0
w1/a_1.75.npz state 2: n=1.1792 F=+0.0279 e=+1.5045 <S>=2.22378 <H>=-0.36427 mu<C>=-0.05554 left -0.6080649663 right -0.6080649663 ok; left+<S>-(c+nu d)=2.2239>=0
w1/a_1.75.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.92495 <H>=-0.76595 mu<C>=-0.14298 left -0.7287032875 right -0.7287032875 ok; left+<S>-(c+nu d)=1.9250>=0
w1/a_1.75.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.99632 <H>=-0.24497 mu<C>=-0.04179 left -1.0618423673 right -1.0618423673 ok; left+<S>-(c+nu d)=1.9964>=0
w1/a_1.25_1.75.npz state 0: n=0.7373 F=+0.0232 e=-0.1232 <S>=1.65178 <H>=-0.20726 mu<C>=-0.03889 left -1.7704670014 right -1.7704670014 ok; left+<S>-(c+nu d)=1.6518>=0
w1/a_1.25_1.75.npz state 1: n=0.8395 F=+0.1472 e=+0.0626 <S>=0.97073 <H>=-0.53293 mu<C>=-0.08038 left -1.4966513135 right -1.4966513135 ok; left+<S>-(c+nu d)=0.9708>=0
w1/a_1.25_1.75.npz state 2: n=1.1792 F=+0.0279 e=+1.5045 <S>=2.18402 <H>=-0.34727 mu<C>=-0.05644 left -0.5862073337 right -0.5862073337 ok; left+<S>-(c+nu d)=2.1841>=0
w1/a_1.25_1.75.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.90202 <H>=-0.75964 mu<C>=-0.14244 left -0.7115467763 right -0.7115467763 ok; left+<S>-(c+nu d)=1.9021>=0
w1/a_1.25_1.75.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.97891 <H>=-0.22586 mu<C>=-0.03591 left -1.0576666044 right -1.0576666044 ok; left+<S>-(c+nu d)=1.9789>=0
PASS
exit 0
~~~~

### 2026-12-23T09:36:58Z tool call: Bash (Add operator pruning; read side-line scan)

~~~~
cd WORK/h3; python3 - <<'E'
p='sdp/sos.py'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("def make(sectors,tag,Ksec={},U=8,verbose=True):","def make(sectors,tag,Ksec={},U=8,verbose=True,keep=None):")
R("        if r: bl.append((nm,ir,r,kind,q0))","        if keep: r=[p for p in r if keep(nm,ir,kind,p)]\n        if r: bl.append((nm,ir,r,kind,q0))")
R("wt[i]=(n/2 if n is not None else 1.) if charge(P['mons'][k])==0 else 1.","m_=P['mons'][k]; wt[i]=1. if [o[1:] for o in m_ if o[0]==0]==[o[1:] for o in m_ if o[0]==1] else .5      # |w(c+_P c_Q)| <= 1/2 for P != Q")
open(p,'w').write(s)
p='sdp/grid.py'; s=open(p).read()
R("def __init__(s,prefix,kw,lamF,nu=None,K={},U=8,**sk):","def __init__(s,prefix,kw,lamF,nu=None,K={},U=8,keep=None,**sk):")
R("os.path.basename(prefix),K,U=U,verbose=True)","os.path.basename(prefix),K,U=U,verbose=True,keep=keep)")
open(p,'w').write(s)
E
cat >> sdp/grid.py <<'E'
def pruned(files,frac):
  """keep operators whose weight in the dual solution matters: predicate for make().  files: sdp/NAME.pkl of weights.py"""
  import pickle
  ok=set(); tot=0
  for f in files:
    rec=pickle.load(open(f,'rb')); rec.sort(key=lambda x:-x[4]); w=sum(x[4] for x in rec); s=0.
    for nm,ir,kind,p,a in rec:
      if s>frac*w and a<1e-4: break
      s+=a; ok.add((nm,ir,kind,json.dumps(p)))
    tot=max(tot,len(rec))
  print('pruned set',len(ok),'of',tot,flush=True); return lambda nm,ir,kind,p:(nm,ir,kind,json.dumps(p)) in ok
E
sleep 60; date; tail -3 logs/24.log | cut -c1-300; cat logs/26.log | cut -c1-100 | head -70
~~~~

### 2026-12-23T09:37:58Z output

~~~~
Wed Dec 23 04:37:58 EST 2026
stationarity relations 65 neutral 21 skipped 1613
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -4.59153307333886e-14 1.9378563063635184 296.58620252319656 null 5
relation matrix eigenvalues -3.293274239945604e-14 1.9378563063636267 296.58620252319696 null 5
1.25 1.8 fixed n -1.21186 A 0.2847
1.25 1.8 -0.5 -1.64163 A 0.5235 slope 0.972 n 0.5547
1.25 1.8 0.5 -1.38049 A 0.3784 slope 0.417 n 0.6772
1.25 1.8 1.0 -1.29627 A 0.3316 slope 0.139 n 0.7388
1.25 1.8 1.5 -1.24217 A 0.3016 slope -0.139 n 0.7969
1.25 1.8 2.0 -1.21514 A 0.2866 slope -0.417 n 0.8459
1.25 1.8 2.5 -1.21044 A 0.2839 slope -0.694 n 0.8857
1.25 1.8 3.0 -1.22371 A 0.2913 slope -0.972 n 0.9177
1.25 1.8 3.5 -1.25131 A 0.3066 slope -1.25 n 0.9425
1.25 1.8 4.0 -1.28937 A 0.3278 slope -1.528 n 0.961
1.25 1.8 5.0 -1.38994 A 0.3837 slope -2.083 n 0.9958
1.25 2.2 fixed n -1.31269 A 0.2788
1.25 2.2 -0.5 -1.76157 A 0.4828 slope 0.795 n 0.5619
1.25 2.2 0.5 -1.50178 A 0.3647 slope 0.341 n 0.6741
1.25 2.2 1.0 -1.41507 A 0.3253 slope 0.114 n 0.7322
1.25 2.2 1.5 -1.35701 A 0.2989 slope -0.114 n 0.7867
1.25 2.2 2.0 -1.32415 A 0.284 slope -0.341 n 0.8327
1.25 2.2 2.5 -1.31254 A 0.2787 slope -0.568 n 0.8711
1.25 2.2 3.0 -1.31833 A 0.2814 slope -0.795 n 0.9022
1.25 2.2 3.5 -1.33804 A 0.2903 slope -1.023 n 0.927
1.25 2.2 4.0 -1.36875 A 0.3043 slope -1.25 n 0.9466
1.25 2.2 5.0 -1.4568 A 0.3443 slope -1.705 n 0.9838
1.25 2.6 fixed n -1.42122 A 0.2776
1.25 2.6 -0.5 -1.89081 A 0.4583 slope 0.673 n 0.5686
1.25 2.6 0.5 -1.63211 A 0.3588 slope 0.288 n 0.6712
1.25 2.6 1.0 -1.543 A 0.3245 slope 0.096 n 0.7253
1.25 2.6 1.5 -1.48062 A 0.3005 slope -0.096 n 0.7767
1.25 2.6 2.0 -1.44211 A 0.2857 slope -0.288 n 0.8201
1.25 2.6 2.5 -1.4238 A 0.2786 slope -0.481 n 0.857
1.25 2.6 3.0 -1.42246 A 0.2781 slope -0.673 n 0.8877
1.25 2.6 3.5 -1.43487 A 0.2829 slope -0.865 n 0.9126
1.25 2.6 4.0 -1.45854 A 0.292 slope -1.058 n 0.9332
1.25 2.6 5.0 -1.53411 A 0.3211 slope -1.442 n 0.9718
1.25 3.2 fixed n -1.59296 A 0.2793
1.25 3.2 -0.5 -2.09746 A 0.4369 slope 0.547 n 0.5777
1.25 3.2 0.5 -1.8404 A 0.3566 slope 0.234 n 0.6679
1.25 3.2 1.0 -1.74791 A 0.3277 slope 0.078 n 0.7156
1.25 3.2 1.5 -1.6793 A 0.3062 slope -0.078 n 0.762
1.25 3.2 2.0 -1.63251 A 0.2916 slope -0.234 n 0.8023
1.25 3.2 2.5 -1.60483 A 0.283 slope -0.391 n 0.8372
1.25 3.2 3.0 -1.59339 A 0.2794 slope -0.547 n 0.8671
1.25 3.2 3.5 -1.59563 A 0.2801 slope -0.703 n 0.8921
1.25 3.2 4.0 -1.60943 A 0.2844 slope -0.859 n 0.9136
1.25 3.2 5.0 -1.66702 A 0.3024 slope -1.172 n 0.9539
stationarity relations 65 neutral 21 skipped 1613
stationarity relations 65 neutral 21 skipped 1613
relation matrix eigenvalues -2.5752725103057425e-14 2.063555997941998 281.7725774148713 null 5
relation matrix eigenvalues -9.778197050894032e-15 2.0635559979420144 281.77257741487153 null 5
1.75 1.8 fixed n -1.20771 A 0.2824
1.75 1.8 -0.5 -1.61319 A 0.5077 slope 1.25 n 0.5749
1.75 1.8 0.5 -1.36706 A 0.3709 slope 0.694 n 0.6861
1.75 1.8 1.0 -1.28643 A 0.3262 slope 0.417 n 0.7429
1.75 1.8 1.5 -1.23369 A 0.2969 slope 0.139 n 0.7989
~~~~

### 2026-12-23T09:38:08Z tool call: Bash (Find the best few side lines)

~~~~
cd WORK/h3; sleep 25; cat > est/opt.py <<'E'
import pickle,numpy as np,itertools
o=pickle.load(open('sdp/side.pkl','rb'))
def env(L):
  d=np.concatenate([np.linspace(-.875,1.125,401),[0]]); 
  pts={-.875,1.125,0.}
  for i,(a,b) in enumerate(L):
    if b: pts.add(-a/b)
    for a2,b2 in L[:i]:
      if b!=b2: pts.add((a2-a)/(b-b2))
  d=np.array(sorted(p for p in pts if -.875<=p<=1.125)); g=np.array([min(a+b*x for a,b in L) for x in d]); k=g>=-1e-12; d,g=d[k],np.maximum(g[k],0); n=d<0;p=d>0; r=max(0,max(g[d==0],default=0)**2)
  if n.any() and p.any(): r=max(r,((g[n]**2)[:,None]*d[p]-(g[p]**2)*d[n][:,None]).__truediv__(d[p]-d[n][:,None]).max())
  return r**.5
for mu in(1.25,1.75):
  T=[(l,nu,(-.69935-c)/l,(mu-nu)/l) for (m,l,nu),c in o.items() if m==mu and nu is not None]; m0=min(((-.69935-c)/l,l) for (m,l,nu),c in o.items() if m==mu and nu is None); print('mu',mu,'fixed-n best',m0,'all lines',env([t[2:] for t in T]))
  for k in(2,3,4):
    b=sorted((env([t[2:] for t in s]),[(t[0],t[1]) for t in s]) for s in itertools.combinations(T,k))[:4] if k<4 else []
    for x in b: print(k,x)
E
python est/opt.py; date; tail -3 logs/24.log | cut -c1-300
~~~~

### 2026-12-23T09:38:33Z output

~~~~
Traceback (most recent call last):
  File "WORK/h3/est/opt.py", line 2, in <module>
    o=pickle.load(open('sdp/side.pkl','rb'))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'sdp/side.pkl'
Wed Dec 23 04:38:33 EST 2026
~~~~

### 2026-12-23T09:38:36Z tool call: Bash (Find the best few side lines, second try)

~~~~
cd WORK/h3; sleep 45; python est/opt.py; date; tail -3 logs/24.log | cut -c1-300;  ps -eo pid,etimes,rss,args | grep "sdp/" | grep -v grep | cut -c1-120
~~~~

### 2026-12-23T09:39:22Z output

~~~~
mu 1.25 fixed-n best (np.float64(0.2776404662029882), 2.6) all lines 0.27817235572624927
2 (np.float64(0.28497278690571326), [(2.6, 2.0), (2.6, 3.5)])
2 (np.float64(0.2853593798600155), [(2.6, 2.0), (3.2, 4.0)])
2 (np.float64(0.28599132548823397), [(2.2, 2.0), (2.6, 4.0)])
2 (np.float64(0.2864800695893632), [(2.2, 3.5), (2.6, 2.0)])
3 (np.float64(0.27895533305589976), [(1.8, 4.0), (2.2, 2.0), (2.6, 3.0)])
3 (np.float64(0.27896097362421296), [(2.2, 3.5), (2.6, 2.0), (2.6, 2.5)])
3 (np.float64(0.2789854134343125), [(2.6, 2.0), (2.6, 2.5), (2.6, 4.0)])
3 (np.float64(0.2790421780425994), [(2.2, 2.0), (2.2, 5.0), (2.6, 3.0)])
mu 1.75 fixed-n best (np.float64(0.27841077118417185), 2.2) all lines 0.27836253292892926
2 (np.float64(0.2809587041704813), [(2.2, 2.0), (2.2, 2.5)])
2 (np.float64(0.281445655428057), [(2.2, 2.0), (2.6, 2.5)])
2 (np.float64(0.28145970332452946), [(2.2, 2.0), (2.6, 3.0)])
2 (np.float64(0.281908600933495), [(2.2, 2.0), (2.2, 3.0)])
3 (np.float64(0.27841898156806416), [(2.2, 2.0), (2.2, 2.5), (2.2, 3.5)])
3 (np.float64(0.27842972072085453), [(2.2, 2.0), (2.2, 2.5), (2.6, 4.0)])
3 (np.float64(0.27844185451373016), [(2.2, 2.0), (2.2, 2.5), (3.2, 4.0)])
3 (np.float64(0.27845711187203626), [(2.2, 2.0), (2.2, 2.5), (2.2, 4.0)])
Wed Dec 23 04:39:22 EST 2026
~~~~

### 2026-12-23T09:39:29Z tool call: Bash (Wait for the largest set result)

~~~~
cd WORK/h3; for i in 1 2 3 4 5 6 7 8 9 10; do [ -n "$(grep exit logs/24.log 2>/dev/null)" ] && break; sleep 11; done; date; grep "A<=" logs/24.log | cut -c1-600; tail -2 logs/24.log; grep "sum" logs/24.log | sort -t'm' -k4 | awk '{print}' | grep "'h', 0, 3" ; python cores.py status | tail -4
~~~~

### 2026-12-23T09:41:26Z output

~~~~
Wed Dec 23 04:41:23 EST 2026
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-23T09:41:31Z tool call: Bash (Wait for the largest set result)

~~~~
cd WORK/h3; for i in 1 2 3 4 5 6 7 8 9 10; do [ -n "$(grep exit logs/24.log 2>/dev/null)" ] && break; sleep 11; done; date; grep "A<=" logs/24.log | cut -c1-600; tail -2 logs/24.log; ps -eo pid,etimes,rss,args | grep "sdp/" | grep -v grep | cut -c1-120
~~~~

### 2026-12-23T09:43:21Z output

~~~~
Wed Dec 23 04:43:21 EST 2026
~~~~

### 2026-12-23T09:43:24Z tool call: Bash (Find out why the largest-set job stopped)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T09:43:36Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-23T09:43:47Z tool call: Bash (Restart second runner with smaller cap; queue spread-3 weights and pruned test)

~~~~
[line removed: private text]
echo "\$PY -u sdp/weights.py \"('W32',dict(R1=4,Ecs=((0,3),(1,3),(2,2),(3,2)),R2=2),'n',2.4,450)\"" > jobs/27.sh
cat > jobs/28.sh <<'E'
$PY -u - <<'P'
from grid import *
from test3 import Kset
X=dict(R1=4,Ecs=((0,3),(1,2),(2,3)),R2=2,cccs=((0,3),(1,3),(2,1)),EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),))
os.makedirs('cert/t',exist_ok=True)
for fr in(.995,.999):
  t0=time.time(); G_=Grid(f'cert/t/p{fr}',X,str(Fr(24,10)*Fr(28284271,10**7)),None,Kset('H'),keep=pruned(['sdp/X1.pkl'],fr)); print('setup',time.time()-t0,flush=True); G_.end('1.6',it=500,polish=((3.,100),(3.,150)))
P
E
sleep 30; python3 cores.py status | grep -i "h3\|free"; ls jobs logs | tail -3
~~~~

### 2026-12-23T09:44:22Z output

~~~~
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
free cores: 2 (first CPUs 14,16)
25.log
26.log
27.log
~~~~

### 2026-12-23T09:44:24Z tool call: Bash (Check that the second runner has a core)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T09:45:21Z output

~~~~
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
pruned set 955 of 2117
monomials 61649 independent 34868 blocks [('h', 'A1', 223, 0), ('h', 'A2', 30, 0), ('h', 'B1', 235, 0), ('h', 'B2', 33, 0), ('h', 'E', 341, 0), ('s', 'A1', 17, 0), ('s', 'B1', 19, 0), ('v', 'A1', 8, 0), ('v', 'B1', 19, 0), ('h', 'A1', 11, 1), ('h', 'B1', 10, 1), ('h', 'E', 9, 1)] gen 7s total 8s
[line removed: private text]
[line removed: private text]
[line removed: private text]
~~~~

### 2026-12-23T09:45:48Z tool call: Bash (Write the rejection tests for damaged certificates)

~~~~
cd WORK/h3; cat > cert/test_reject.py <<'E'
#!/usr/bin/env python3
"""Damaged and forged certificates.  usage: test_reject.py end1.npz end2.npz middle.npz   (small ones; interval [mu_1,mu_2])
Every damaged file must be rejected.  Files with a changed but well-formed matrix or multiplier are legal: they must give a lower (weaker) constant."""
import sys,json,copy,os,tempfile,numpy as np
from fractions import Fraction as F
import check_ceiling as cc
f=sys.argv[1:4]; tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(f[0]))); J=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8)
def load(n): z=np.load(n); return {k:(json.loads(z[k].tobytes()) if k in('meta','ops','lam') else z[k].copy()) for k in z.files}
def run(d,ends=None,raw=None):
  p=f'{tmp}/x.npz'; o={k:(J(v) if k in('meta','ops','lam') else v) for k,v in d.items()}; o.update(raw or {}); np.savez(p,**o)
  try: return cc.certificate(p,8,ends)
  except SystemExit: return None
  except Exception as e: print('REJECTED by',type(e).__name__,str(e)[:80]); return None
bad=0
def expect(name,ok):
  global bad; bad+=not ok; print(('ok   ' if ok else 'WRONG'),name,flush=True)
D=load(f[0]); c1=cc.certificate(f[0],8); c2=cc.certificate(f[1],8)
def case(name,change,ends=None,base=None,raw=None): d=copy.deepcopy(base or D); change(d); expect('rejects: '+name,run(d,ends,raw) is None)
s0=D['meta']['blocks'][0]['sector']; op=lambda d:d['ops'][s0][0][0]
case('coefficient 1.5',lambda d:op(d).__setitem__(0,1.5))
case('coefficient 2^40',lambda d:op(d).__setitem__(0,2**40))
case('coordinate 0.5',lambda d:op(d)[1][0].__setitem__(2,.5))
case('coordinate 40',lambda d:op(d)[1][0].__setitem__(2,40))
case('spin 2',lambda d:op(d)[1][0].__setitem__(1,2))
case('boolean operator type',lambda d:op(d)[1][0].__setitem__(0,True))
case('creation operator after an annihilation operator',lambda d:op(d).__setitem__(1,[[1,0,0,0],[0,0,1,0],[1,1,2,0]]))
case('operator without definite charge',lambda d:d['ops'][s0][0].append([1,[[0,0,0,0]]]) if len(op(d)[1])==1 and op(d)[1][0][0]==1 else d['ops'][s0][0].append([1,[[1,0,0,0]]]))
case('multiplier 2^50',lambda d:d['lam'][0].__setitem__(1,2**50))
case('multiplier 0.25',lambda d:d['lam'][0].__setitem__(1,.25))
case('odd multiplier',lambda d:d['lam'][0].__setitem__(0,[[1,0,0,0]]))
case('multiplier on a monomial with a repeated orbital',lambda d:d['lam'][0].__setitem__(0,[[1,0,0,0],[1,0,0,0]]))
case('sign list that is not a character',lambda d:d['meta']['blocks'][0]['H'][1].__setitem__(1,-d['meta']['blocks'][0]['H'][1][1]))
case('group not closed',lambda d:d['meta']['blocks'][0]['H'].pop())
case('repeated group element',lambda d:d['meta']['blocks'][0]['H'].append(d['meta']['blocks'][0]['H'][0]))
case('repeated operator in a block',lambda d:d['meta']['blocks'][0]['ops'].__setitem__(1,d['meta']['blocks'][0]['ops'][0]))
case('negative operator index',lambda d:d['meta']['blocks'][0]['ops'].__setitem__(1,-1))
case('unknown kind of block',lambda d:d['meta']['blocks'][0].__setitem__('kind',2))
def mix(d): a=[b for b in d['meta']['blocks'] if b['sector']!=s0][0]['sector']; d['ops'][s0].append(d['ops'][a][-1]); d['meta']['blocks'][0]['ops'][0]=len(d['ops'][s0])-1
case('even and odd operators in one block',mix)
case('U = 7',lambda d:d['meta'].__setitem__('U',7))
case('mu = nan',lambda d:d['meta'].__setitem__('mu','nan'))
case('lambda negative',lambda d:d['meta'].__setitem__('lam','-1'))
case('matrix of floating-point numbers',lambda d:d.__setitem__('R0',d['R0']*1.5))
case('matrix of 64-bit integers',lambda d:d.__setitem__('R0',d['R0'].astype(np.int64)*2**20))
case('matrix of wrong shape',lambda d:d.__setitem__('R0',d['R0'][:,:-1]))
case('missing matrix',lambda d:d.pop('R0'))
case('additional array',lambda d:d.__setitem__('R999',d['R0']))
def big(d): d['R0'][:]=2**31-1; [t.__setitem__(0,1000) for p in d['ops'][s0] for t in p]; d['lam']=[]
case('entries that would overflow 64-bit sums',big)
M=load(f[2]); ch=[t for t in D['lam'] if sum(1-2*o[0] for o in t[0])][0]
case('charged multiplier in a middle certificate',lambda d:d['lam'].append(copy.deepcopy(ch)),(c1,c2),M)
K=[b for b in D['meta']['blocks'] if b['kind']==1]
if K:
  def kb(d): i=D['meta']['blocks'].index(K[0]); q=len(d['meta']['blocks']); n=len(d['ops'].setdefault('new',[])); d['ops']['new']=[D['ops'][K[0]['sector']][k] for k in K[0]['ops']]; d['meta']['blocks'].append(dict(K[0],sector='new',ops=list(range(len(K[0]['ops']))))); d[f'R{q}']=D[f'R{i}']
  case('ground-state block in a middle certificate',kb,(c1,c2),M)
# legal but wrong numbers
def weaker(name,change):
  d=copy.deepcopy(D); change(d); c=run(d); expect(f'weaker:  {name}: {float(c["c"]):.6f} < {float(c1["c"]):.6f}',c is not None and c['c']<c1['c'])
weaker('one matrix scaled by 0.9',lambda d:d.__setitem__('R0',(d['R0']*.9).astype(np.int32)))
weaker('one entry changed by 2^-6',lambda d:d['R0'].__setitem__((0,0),d['R0'][0,0]+2**24))
weaker('one multiplier with the wrong sign',lambda d:max(d['lam'],key=lambda t:abs(t[1])).__setitem__(1,-max(d['lam'],key=lambda t:abs(t[1]))[1]))
weaker('blocks removed',lambda d:(d['meta']['blocks'].pop(),d.pop(f"R{len(d['meta']['blocks'])}")))
d=copy.deepcopy(D); d['meta']['mu']=str(F(d['meta']['mu'])+F(1,10)); c=run(d); expect(f'weaker:  certificate used at another mu: {float(c["c"]):.6f} < {float(c1["c"]):.6f}',c['c']<c1['c'])
# window and list of lines
m=cc.certificate(f[2],8,(c1,c2)); fam=[[(c1['mu'],c2['mu'],c1['lam'],[(x['c'],x['nu']) for x in(c1,m,c2)])]]; eup=[(F(7,8),F('-0.685484795')),(F(1),F('-0.461356589')),(F(1,2),F('-0.962545650'))]
try: cc.ceiling(fam,eup,F('-0.85250429'),verbose=False); expect('rejects: window not covered',False)
except SystemExit: expect('rejects: window not covered',True)
import shutil; shutil.rmtree(tmp); print('PASS' if not bad else f'FAIL {bad}'); sys.exit(bad>0)
E
cat > jobs/29.sh <<'E'
cd cert; $PY test_reject.py w1/a_1.25.npz w1/a_1.75.npz w1/a_1.25_1.75.npz; cd ..
E
date; cat logs/28.log | grep "RES\|setup"; tail -2 logs/27.log | cut -c1-200
~~~~

### 2026-12-23T09:45:48Z output

~~~~
Wed Dec 23 04:45:48 EST 2026
setup 65.48829126358032
~~~~

### 2026-12-23T09:45:59Z tool call: Bash (Queue a side-line scan at other chemical potentials)

~~~~
cd WORK/h3; sed -e "s/for mu in(1.25,1.75):/for mu in(.25,.5,.75,1.,1.5,2.25,3.):/" -e "s/for lam in(1.8,2.2,2.6,3.2):/for lam in(2.4,):/" -e "s/(-.5,.5,1.,1.5,2.,2.5,3.,3.5,4.,5.)/(-.5,0.,.5,1.,1.25,1.5,1.75,2.,2.25,2.5,2.75,3.,3.25,3.5,3.75,4.,4.5,5.)/" -e "s/side.pkl/side2.pkl/" sdp/side.py > sdp/side2.py; echo '$PY -u sdp/side2.py' > jobs/30.sh; sleep 75; date; grep "RES\|setup" logs/28.log; tail -2 logs/27.log | cut -c1-200
~~~~

### 2026-12-23T09:48:45Z output

~~~~
Wed Dec 23 04:47:15 EST 2026
setup 65.48829126358032
RES cert/t/p0.995_1.6.npz c(7/8) -1.310121 dual cost 2.5e-03 A 0.2603 0.2545 pr 2.4e-04 t 53
Command did not complete within its 120s timeout and was moved to the background (ID: bpkyu1t7e). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T09:50:25Z tool call: Bash (Read pruned-set results)

~~~~
cd WORK/h3; date; grep "RES\|setup\|pruned" logs/28.log; tail -2 logs/27.log | cut -c1-200; tail -5 logs/29.log
~~~~

### 2026-12-23T09:50:26Z tool call: Bash (Wait and read pruned-set results)

~~~~
cd WORK/h3; sleep 60; date; grep "RES\|setup\|pruned" logs/28.log; tail -2 logs/27.log | cut -c1-200; tail -5 logs/29.log
~~~~

### 2026-12-23T09:50:26Z output

~~~~
Wed Dec 23 04:50:26 EST 2026
pruned set 955 of 2117
setup 65.48829126358032
RES cert/t/p0.995_1.6.npz c(7/8) -1.310121 dual cost 2.5e-03 A 0.2603 0.2545 pr 2.4e-04 t 53
pruned set 1428 of 2117
setup 75.03611207008362
RES cert/t/p0.999_1.6.npz c(7/8) -1.300671 dual cost 2.2e-03 A 0.2563 0.2505 pr 2.5e-04 t 117
w1/a_1.25_1.75.npz: mu=5/4 lambda=7.071068; 9 blocks, 69 squares, 21 multipliers, 20294 monomials, 1198 independent; r_1=-3.746093421 sum|r_m|b_m=3.308e-05; e - lambda F >= -1.40148640 + 2.679589 (n - 7/8)  t=0s
REJECTED: no certificate covers [0.2934436266666667,1.25]
ok    rejects: window not covered
PASS
exit 0
~~~~

### 2026-12-23T09:51:26Z output

~~~~
Wed Dec 23 04:51:26 EST 2026
pruned set 955 of 2117
setup 65.48829126358032
RES cert/t/p0.995_1.6.npz c(7/8) -1.310121 dual cost 2.5e-03 A 0.2603 0.2545 pr 2.4e-04 t 53
pruned set 1428 of 2117
setup 75.03611207008362
RES cert/t/p0.999_1.6.npz c(7/8) -1.300671 dual cost 2.2e-03 A 0.2563 0.2505 pr 2.5e-04 t 117
ops 2025 needed for 90% 99% 99.9% 99.99% of the weight [93, 594, 1331, 1747]
exit 0
w1/a_1.25_1.75.npz: mu=5/4 lambda=7.071068; 9 blocks, 69 squares, 21 multipliers, 20294 monomials, 1198 independent; r_1=-3.746093421 sum|r_m|b_m=3.308e-05; e - lambda F >= -1.40148640 + 2.679589 (n - 7/8)  t=0s
REJECTED: no certificate covers [0.2934436266666667,1.25]
ok    rejects: window not covered
PASS
exit 0
~~~~

### 2026-12-23T09:51:39Z tool call: Bash (Orbit-based pruning keys and weight counts)

~~~~
cd WORK/h3; grep "A<=" logs/27.log | cut -c1-330; grep "'h', 0, 3, .*, 3, " logs/27.log; python3 - <<'E'
p='sdp/grid.py'; s=open(p).read(); i=s.index("def pruned(")
s=s[:i]+'''def okey(ir,p):
  """name of the orbit of an operator under the group of the irrep, up to sign"""
  b=None
  for g,_ in IR[ir]:
    d=canonp(actp(g,p)); k=min(tuple(sorted((m,v*s) for m,v in d.items())) for s in(1,-1)); b=k if b is None or k<b else b
  return b
def pruned(spec):
  """keep operators whose weight in a dual solution matters: predicate for make().  spec: [(sdp/NAME.pkl of weights.py, minimal weight), ...]"""
  import pickle
  ok=set()
  for f,a0 in spec:
    rec=pickle.load(open(f,'rb')); n=0
    for nm,ir,kind,p,a in rec:
      if a>=a0: ok.add((nm,ir,kind,okey(ir,p))); n+=1
    print('kept',n,'of',len(rec),f,flush=True)
  print('union',len(ok),flush=True); return lambda nm,ir,kind,p:(nm,ir,kind,okey(ir,p)) in ok
'''
open(p,'w').write(s)
E
cat > est/cnt.py <<'E'
import pickle,sys; sys.path.insert(0,'sdp'); from sos import *
import numpy as np
for f in('X1','W32'):
  r=pickle.load(open(f'sdp/{f}.pkl','rb')); a=np.array([x[4] for x in r]); print(f,len(a),[(t,int((a>=t).sum())) for t in(1e-6,3e-6,1e-5,3e-5,1e-4,3e-4)])
  if f=='W32':
    s=[max((spread([o[2:] for o in m]) for m in canonp(x[3]) if m),default=0) for x in r]; b=np.array(s)==3; print('spread 3:',b.sum(),[(t,int((a[b]>=t).sum())) for t in(1e-6,3e-6,1e-5,3e-5,1e-4,3e-4)],'sum',a[b].sum())
E
OMP_NUM_THREADS=1 python est/cnt.py; cat logs/30.log | grep -v relat | tail -100 | cut -c1-80 | awk 'NR%3==1' | head -60
~~~~

### 2026-12-23T09:51:39Z output

~~~~
W32 {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2), (3, 2)), 'R2': 2} K n mu 1.6 lam 2.4 lb -1.30733 dual -1.30609 primal -1.31128 A 0.2618 A<= -0.6855:0.2591 -0.7:0.2531 -0.72:0.2447 | dual 0.2586 maxblock 632 mom 61007 rel 799 pr 2.6e-04 dr 2.2e-06 t 450
('h', 0, 3, -1, 3, 1) 18 sum 0.0006 max 0.00007
('h', 0, 3, -1, 3, 2) 450 sum 0.0150 max 0.00026
('h', 0, 3, 1, 3, 1) 18 sum 0.0006 max 0.00013
('h', 0, 3, 1, 3, 2) 450 sum 0.0127 max 0.00026
X1 2117 [(1e-06, 1998), (3e-06, 1872), (1e-05, 1592), (3e-05, 1209), (0.0001, 783), (0.0003, 434)]
W32 2025 [(1e-06, 1897), (3e-06, 1809), (1e-05, 1482), (3e-05, 1105), (0.0001, 652), (0.0003, 410)]
spread 3: 936 [(1e-06, 933), (3e-06, 863), (1e-05, 597), (3e-05, 331), (0.0001, 47), (0.0003, 0)] sum 0.02885939548051325
0.25 2.4 fixed n -1.2918 A 0.2469
0.25 2.4 0.5 -1.52784 A 0.3452 slope -0.104 n 0.6486
0.25 2.4 1.5 -1.35635 A 0.2738 slope -0.521 n 0.7606
0.25 2.4 2.25 -1.29875 A 0.2497 slope -0.833 n 0.8348
0.25 2.4 3.0 -1.29127 A 0.2466 slope -1.146 n 0.8932
0.25 2.4 3.75 -1.32082 A 0.2589 slope -1.458 n 0.9339
0.25 2.4 5.0 -1.42459 A 0.3022 slope -1.979 n 0.9833
0.5 2.4 0.0 -1.6755 A 0.4067 slope 0.208 n 0.6001
0.5 2.4 1.25 -1.41716 A 0.2991 slope -0.312 n 0.7385
0.5 2.4 2.0 -1.34201 A 0.2678 slope -0.625 n 0.8117
0.5 2.4 2.75 -1.31784 A 0.2577 slope -0.938 n 0.8725
0.5 2.4 3.5 -1.33347 A 0.2642 slope -1.25 n 0.9179
0.5 2.4 4.5 -1.39723 A 0.2908 slope -1.667 n 0.9592
0.75 2.4 -0.5 -1.83496 A 0.4732 slope 0.521 n 0.5483
0.75 2.4 1.0 -1.47176 A 0.3218 slope -0.104 n 0.7204
0.75 2.4 1.75 -1.38252 A 0.2847 slope -0.417 n 0.7932
0.75 2.4 2.5 -1.34444 A 0.2688 slope -0.729 n 0.8548
0.75 2.4 3.25 -1.34783 A 0.2702 slope -1.042 n 0.903
0.75 2.4 4.0 -1.38197 A 0.2844 slope -1.354 n 0.9379
1.0 2.4 fixed n -1.35991 A 0.2752
1.0 2.4 0.5 -1.5669 A 0.3615 slope 0.208 n 0.6695
~~~~

### 2026-12-23T09:51:47Z tool call: Bash (Test the combined pruned operator set)

~~~~
cd WORK/h3; cat > sdp/sets.py <<'E'
from grid import *
from test3 import Kset
T_=dict(EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)); c_=dict(cccs=((0,3),(1,3),(2,1)))
Y=dict(R1=4,Ecs=((0,3),(1,2),(2,3),(3,2)),R2=2,**c_,**T_); LAM=str(Fr(24,10)*Fr(28284271,10**7))
M=dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,**c_,**T_)
E
cat > jobs/31.sh <<'E'
$PY -u - <<'P'
from sets import *
import resource
t0=time.time(); G_=Grid('cert/t/y',Y,LAM,None,Kset('H'),keep=pruned([('sdp/X1.pkl',1.5e-5),('sdp/W32.pkl',3e-5)])); print('setup',time.time()-t0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True); G_.end('1.5',it=600,polish=((3.,100),(3.,150))); print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
P
$PY cert/test_gauss.py cert/t/y_1.5.npz | tail -7
E
sleep 90; date; grep "union\|kept\|setup\|RES" logs/31.log; ls jobs; tail -1 logs/30.log
~~~~

### 2026-12-23T09:52:27Z output

~~~~
Command was moved to the background (ID: bq3dta1k4) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T09:52:27Z message from the lead agent

~~~~
H3: the richer dressing gives e(7/8) <= -0.708373531, accepted by its author's checker but not reviewed yet (h13/proof_gates4.md, upper/check_upper_gates4.py). State your ceiling for both values: -0.699353774, which the referee has confirmed, and -0.70837 as provisional. In h13/bounds.json the keys changed: e_upper is now the rotated bound, e_upper_plain the plain one; if a program of yours reads that file, check it.
Tell me the time per certificate for the larger set on your cores and the expected end of the family over the mu window.
~~~~

### 2026-12-23T09:52:30Z tool call: Bash (Combined-set timing and best side lines per chemical potential)

~~~~
cd WORK/h3; date; grep "union\|kept\|setup\|RES" logs/31.log; ls jobs; tail -1 logs/30.log; sed -e "s/mu in(1.25,1.75)/mu in sorted({k[0] for k in o})/; s/side.pkl/side2.pkl/" est/opt.py > est/opt2.py; python est/opt2.py | grep -v "^2.*)$" | cut -c1-150
~~~~

### 2026-12-23T09:52:30Z output

~~~~
Wed Dec 23 04:52:30 EST 2026
kept 1467 of 2117 sdp/X1.pkl
kept 1105 of 2025 sdp/W32.pkl
union 1858
1.5 2.4 3.5 -1.39148 A 0.2884 slope -0.833 n 0.9237
Traceback (most recent call last):
  File "WORK/h3/est/opt2.py", line 2, in <module>
    o=pickle.load(open('sdp/side2.pkl','rb'))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'sdp/side2.pkl'
~~~~

### 2026-12-23T09:52:38Z tool call: Bash (Optimise two side lines per chemical potential)

~~~~
cd WORK/h3; cat >> est/opt.py <<'E'
import sys
E
cat > est/opt2.py <<'E'
import pickle,itertools,re
src=open('est/opt.py').read(); exec(src[:src.index('for mu in(')])
o=pickle.load(open('sdp/side2.pkl','rb')); EU=(-.69935,-.70837); sc=.0  # shift
for mu in sorted({k[0] for k in o}):
  T={nu:c for (m,l,nu),c in o.items() if m==mu and nu is not None}; l=2.4; cf=o[mu,l,None]
  nm=max(T,key=T.get)
  L=lambda nu,x=0:((-.69935-T[nu])/l-x,(mu-nu)/l)
  # large set lowers all lines by about .03
  r=sorted((max(env([L(nm,.03),L(a,.03),L(b,.03)]) ,0),a,b) for a in T for b in T if a<nm<b)[:3]; r1=sorted((env([L(nm,.03),L(a,.03)]),a) for a in T if a!=nm)[:2]
  print(mu,'main nu',nm,'A fixed',round((-.69935-cf)/l-.03,4),'two sides',[(round(float(x[0]),4),*x[1:]) for x in r],'one side',[(round(float(x[0]),4),x[1]) for x in r1], 'const (2,3.75)',round(float(env([L(nm,.03),L(2.0,.03),L(3.75,.03)])),4) if nm not in(2.,3.75) else '')
E
sleep 60; date; grep "setup\|RES" logs/31.log; tail -1 logs/30.log;  python est/opt2.py
~~~~

### 2026-12-23T09:53:39Z output

~~~~
Exit code 1
Wed Dec 23 04:53:38 EST 2026
2.25 2.4 4.0 -1.43331 A 0.3058 slope -0.729 n 0.9582
Traceback (most recent call last):
  File "WORK/h3/est/opt2.py", line 3, in <module>
    o=pickle.load(open('sdp/side2.pkl','rb')); EU=(-.69935,-.70837); sc=.0  # shift
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'sdp/side2.pkl'
~~~~

### 2026-12-23T09:53:42Z tool call: Bash (Optimise two side lines per chemical potential)

~~~~
cd WORK/h3; sleep 55; date; grep "setup\|RES" logs/31.log; tail -1 logs/30.log;  python est/opt2.py; free -m | sed -n 2p; ps -eo pid,etimes,rss,args | grep "bin/python -" | grep -v grep | cut -c1-90
~~~~

### 2026-12-23T09:55:50Z output

~~~~
Wed Dec 23 04:54:43 EST 2026
3.0 2.4 5.0 -1.56204 A 0.3595 slope -0.833 n 1.0164
Command did not complete within its 120s timeout and was moved to the background (ID: bbttzgebb). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T09:55:53Z tool call: Bash (Read the optimiser output)

~~~~
cat SCRATCH cd WORK/h3; date; grep "setup\|RES\|station" logs/31.log; ps -eo pid,etimes,time,rss,args | grep "bin/python" | grep "opt2\| - *$" | grep -v grep | cut -c1-90
~~~~

### 2026-12-23T09:55:54Z output

~~~~
Wed Dec 23 04:54:43 EST 2026
3.0 2.4 5.0 -1.56204 A 0.3595 slope -0.833 n 1.0164
0.25 main nu 2.75 A fixed 0.2169 two sides [(0.2339, 1.25, 5.0), (0.2352, 1.25, 4.5), (0.2376, 1.0, 5.0)] one side [(0.2537, 1.0), (0.2653, 0.5)] const (2,3.75) 0.3367
0.5 main nu 2.75 A fixed 0.2287 two sides [(0.2386, 1.5, 5.0), (0.2412, 1.25, 5.0), (0.2417, 1.5, 4.5)] one side [(0.2569, 1.25), (0.2619, 1.0)] const (2,3.75) 0.3216
0.75 main nu 2.75 A fixed 0.2385 two sides [(0.2445, 1.5, 5.0), (0.2451, 1.75, 5.0), (0.2461, 1.5, 4.5)] one side [(0.2624, 1.25), (0.2667, 1.5)] const (2,3.75) 0.3025
1.0 main nu 2.75 A fixed 0.2452 two sides [(0.2466, 1.75, 5.0), (0.2476, 1.5, 5.0), (0.248, 1.75, 4.5)] one side [(0.2607, 1.5), (0.2644, 1.25)] const (2,3.75) 0.2782
1.5 main nu 2.5 A fixed 0.2498 two sides [(0.2491, 2.0, 3.75), (0.2491, 2.0, 4.0), (0.2492, 1.75, 3.75)] one side [(0.2561, 1.75), (0.2584, 1.5)] const (2,3.75) 0.2491
2.25 main nu 2.5 A fixed 0.2474 two sides [(0.2464, 2.25, 2.75), (0.2464, 2.25, 3.0), (0.2464, 2.25, 3.25)] one side [(0.2465, 2.25), (0.2467, 3.0)] const (2,3.75) 0.2464
3.0 main nu 2.25 A fixed 0.2416 two sides [(0.2407, 1.25, 2.75), (0.2408, 1.0, 2.75), (0.2408, 1.25, 3.0)] one side [(0.2433, 2.75), (0.2445, 3.0)] const (2,3.75) 0.2455
Mem:           52201       29860         786       11012       33431       22340
[row withheld: process or commit list]
[line removed: private text]
[row withheld: process or commit list]

[exited with code 0]
Wed Dec 23 04:55:53 EST 2026
[row withheld: process or commit list]
~~~~

### 2026-12-23T09:55:59Z tool call: Bash (Check setup progress of the combined set)

~~~~
cd WORK/h3; sleep 45; date; cut -c1-400 logs/31.log | grep -v "eigen"; cat logs/30.log | tail -2
~~~~

### 2026-12-23T09:56:50Z output

~~~~
Wed Dec 23 04:56:49 EST 2026
kept 1467 of 2117 sdp/X1.pkl
kept 1105 of 2025 sdp/W32.pkl
union 1858
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9, 0), ('v', 'B1', 22, 0), ('h', 'A1', 11, 1), ('h', 'B1', 11, 1), ('h', 'E', 10, 1)] gen 17s total 19s
stationarity relations 927 neutral 377 skipped 83771
stationarity relations 927 neutral 377 skipped 83771
setup 285.8750422000885 1.219008
3.0 2.4 5.0 -1.56204 A 0.3595 slope -0.833 n 1.0164
exit 0
~~~~

### 2026-12-23T09:57:03Z tool call: Bash (Write the production driver)

~~~~
cd WORK/h3; cat > sdp/prod.py <<'E'
# production: prod.py main | side      certificates over the window of chemical potentials (resumable)
from sets import *
GR=['0.25','0.75','1.25','1.75','2.25','3.15']; LAMP=str(Fr(23,10)*Fr(28284271,10**7)); DIR='cert/p1'
NL=dict(zip(GR,['1.25','1.5','2','2','2','1.25'])); NR=dict(zip(GR,['5','5','4.25','3.75','3.25','3']))
if __name__=='__main__':
  os.makedirs(DIR,exist_ok=True); kp=pruned([('sdp/X1.pkl',1.5e-5),('sdp/W32.pkl',3e-5)]); main=sys.argv[1]=='main'; t0=time.time()
  G_=Grid(f'{DIR}/a' if main else f'{DIR}/l',Y,LAMP,None if main else (lambda m:NL[m]),Kset('H') if main else {},keep=kp); print('setup',time.time()-t0,flush=True); order=['1.75','1.25','0.75','0.25']
  pol=((3.,100),(3.,150))
  for fam in(('a',) if main else('l','r')):
    if fam=='r': G_.nu=lambda m:NR[m]; G_.pre=f'{DIR}/r'; G_.warm=None
    for k,m in enumerate(order): G_.end(m,it=450,first=650,polish=pol); 
    G_.middle('1.25','1.75',it=350,polish=pol); G_.warm=G_.load(f'{G_.pre}_1.75.sol.npz')[:3]
    for m in GR[4:]: G_.end(m,it=450,polish=pol)
    for a,b in((1,2),(3,4),(0,1),(4,5)): G_.middle(GR[a],GR[b],it=350,polish=pol)
E
sleep 60; date; grep RES logs/31.log
~~~~

### 2026-12-23T09:59:00Z output

~~~~
Wed Dec 23 04:58:58 EST 2026
~~~~

### 2026-12-23T09:59:04Z tool call: Bash (Fix the objective closure and start the side families)

~~~~
cd WORK/h3; python3 - <<'E'
p='sdp/grid.py'; s=open(p).read(); a="s.nuf=lambda mu:0. if nu is None else float(Fr(nu(mu) if callable(nu) else nu))"
assert s.count(a)==1; s=s.replace(a,"s.nuf=lambda mu:0. if s.nu is None else float(Fr(s.nu(mu) if callable(s.nu) else s.nu))"); open(p,'w').write(s)
E
echo '$PY -u sdp/prod.py side' > jobs/40.sh; sleep 45; date; grep RES logs/31.log; cat logs/40.log; sed -n 1,60p sdp/grid.py
~~~~

### 2026-12-23T09:59:49Z output

~~~~
Wed Dec 23 04:59:49 EST 2026
kept 1467 of 2117 sdp/X1.pkl
kept 1105 of 2025 sdp/W32.pkl
union 1858
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9, 0), ('v', 'B1', 22, 0)] gen 24s total 27s
# certificates at the grid points of mu ("ends") and for the intervals ("middles").   resumable
from export import *
from fractions import Fraction as Fr
class Grid:
  def __init__(s,prefix,kw,lamF,nu=None,K={},U=8,keep=None,**sk):
    s.pre,s.lamF,s.nu,s.U,s.K,s.sk=prefix,lamF,nu,U,K,sk; s.P=make(family(**kw),os.path.basename(prefix),K,U=U,verbose=True,keep=keep); s.n=7/8 if nu is None else None; s.S0=None
    s.B0=assemble(s.P,n=s.n,mu=(0.,0.)); s.B1=assemble(s.P,n=s.n,mu=(1.,1.)) if K else s.B0; s.nk=[b[3] for b in s.P['blocks']]
    s.R0=relations(s.P,s.B0,mu=0.); s.R1=relations(s.P,s.B0,mu=1.); assert s.R0[2]==s.R1[2]; s.lam=float(Fr(lamF)); s.nuf=lambda mu:0. if s.nu is None else float(Fr(s.nu(mu) if callable(s.nu) else s.nu)); s.warm=None
  def at(s,m):
    B=dict(s.B0); B['blocks']=[]
    for b0,b1,k in zip(s.B0['blocks'],s.B1['blocks'],s.nk):
      if not k: B['blocks'].append(b0); continue
      # the diagonal scaling differs between the two assemblies; undo it
      sc=np.outer(b0[5],b0[5]).ravel()/np.outer(b1[5],b1[5]).ravel(); Fz=b0[3]+m*(sp.diags(sc)@b1[3]-b0[3]); F0=b0[4]+m*(sc*b1[4]-b0[4]); B['blocks'].append([*b0[:3],Fz.tocsr(),F0,b0[5]])
    return B,s.R0[0]+m*(s.R1[0]-s.R0[0]),s.R0[1]+m*(s.R1[1]-s.R0[1])
  def obj(s,mu): return expand(s.P,s.B0['Ex'],s.B0['const'],energy(U=s.U,lam=s.lam,mu=s.nuf(mu)))
  def rep(s,out,r,mu,t0):
    lb=r['lb']+.875*(s.nuf(mu) if isinstance(mu,str) else mu[0])
    print(f"RES {out} c(7/8) {lb:.6f} dual cost {r['dual']-r['lb']:.1e} A {(-.685484-lb)/s.lam*8**.5:.4f} {(-.699353-lb)/s.lam*8**.5:.4f} pr {r['pr']:.1e} t {time.time()-t0:.0f}",flush=True)
  def end(s,mu,it=700,first=None,**kw):
    out=f'{s.pre}_{mu}.npz'; sol=f'{s.pre}_{mu}.sol.npz'
    if os.path.exists(sol): s.warm=s.load(sol)[:3]; return
    t0=time.time(); B,Bm,Bb=s.at(float(Fr(mu))); S=Solver(B,Bm,Bb,**s.sk); S.st=s.warm; c,c0=s.obj(mu); r=S.run(c,c0,iters=it if s.warm is not None or first is None else first,verbose=0,**kw); s.warm=S.st
    certificate(s.P,B,r,s.R0[2],out,s.lamF,mu,U=s.U); np.savez(sol,X=S.st[0],z=S.st[1],sig=S.st[2],Xf=r['X'],lam=r['lam']); s.rep(out,r,mu,t0)
  def load(s,sol): a=np.load(sol); return a['X'],a['z'],float(a['sig']),a['Xf'],a['lam']
  def middle(s,m1,m2,it=500,**kw):
    out=f'{s.pre}_{m1}_{m2}.npz'
    if os.path.exists(out): return
    t
[... 1210 characters omitted ...]
assert not any(s.nk) or s.nk==sorted(s.nk); s.S0.st=((a[0][:n0]+b[0][:n0])/2,(a[1]+b[1])/2,(a[2]*b[2])**.5)
    r=s.S0.run(c,c0,iters=it,verbose=0,**kw); certificate(s.Pm,s.Bmid,r,s.mn,out,s.lamF,m1,U=s.U); s.rep(out,r,((s.nuf(m1)+s.nuf(m2))/2,),t0)
def inputs(fams,grid,eup,out,elo='-0.85250429',U=8):
  json.dump(dict(U=U,e_upper=eup,e_lower=elo,families=[dict(ends=[f'{p}_{m}.npz' for m in grid],middles=[f'{p}_{a}_{b}.npz' for a,b in zip(grid,grid[1:])]) for p in fams]),open(out,'w'),indent=1)
PLAIN=[["7/8","-0.685484795"],["1","-0.461356589"],["15/16","-0.572434678"],["13/16","-0.772584692"],["3/4","-0.858592312"],["1/2","-0.962545650"]]
ROT=[["7/8","-0.699353774"],["1","-0.480266022"],["15/16","-0.588554295"],["13/16","-0.784791268"],["3/4","-0.868774470"],["1/2","-0.966147961"]]
def okey(ir,p):
  """name of the orbit of an operator under the group of the irrep, up to sign"""
  b=None
  for g,_ in IR[ir]:
    d=canonp(actp(g,p)); k=min(tuple(sorted((m,v*s) for m,v in d.items())) for s in(1,-1)); b=k if b is None or k<b else b
  return b
def pruned(spec):
  """keep operators whose weight in a dual solution matters: predicate for make().  spec: [(sdp/NAME.pkl of weights.py, minimal weight), ...]"""
  import pickle
  ok=set()
  for f,a0 in spec:
    rec=pickle.load(open(f,'rb')); n=0
    for nm,ir,kind,p,a in rec:
~~~~

### 2026-12-23T10:00:01Z tool call: Bash (Cut memory of the relation projector and restart the side job)

~~~~
cd WORK/h3; python3 - <<'E'
p='sdp/sos.py'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("s.NB=s.lu.solve(s.B.T.toarray()); M=s.B@s.NB;","""s.NB=np.empty((s.nz,s.B.shape[0]),np.float32); M=np.empty((s.B.shape[0],)*2); BT=s.B.T.tocsc()
      for i in range(0,s.B.shape[0],32): x=s.lu.solve(BT[:,i:i+32].toarray()); s.NB[:,i:i+32]=x; M[:,i:i+32]=s.B@x
      M=(M+M.T)/2;""")
s=s.replace("    if s.B is not None: s.BBt=(s.B@s.B.T).toarray(); s.NB=","    if s.B is not None:\n      s.BBt=(s.B@s.B.T).toarray(); s.NB=").replace("\n      M=(M+M.T)/2; ev=","\n      M=(M+M.T)/2; ev=")
R("y-s.NB@(s.K@(s.B@y-s.Bb))","y-s.NB@(s.K@(s.B@y-s.Bb)).astype(np.float32)")
open(p,'w').write(s)
E
grep -n "NB" sdp/sos.py; p=$(pgrep -f "sdp/prod.py side"); ps -o pid,args -p $p | cut -c1-100; kill $p; sleep 1; cp done/40.sh jobs/40.sh; date; grep RES logs/31.log; ps -eo pid,etimes,time,rss,args | grep "bin/python -u -$" | grep -v grep
~~~~

### 2026-12-23T10:00:03Z output

~~~~
97:NB=[(1,0),(-1,0),(0,1),(0,-1)]
110:      for d in NB:
246:      s.BBt=(s.B@s.B.T).toarray(); s.NB=np.empty((s.nz,s.B.shape[0]),np.float32); M=np.empty((s.B.shape[0],)*2); BT=s.B.T.tocsc()
247:      for i in range(0,s.B.shape[0],32): x=s.lu.solve(BT[:,i:i+32].toarray()); s.NB[:,i:i+32]=x; M[:,i:i+32]=s.B@x
270:        tot+=1; y=s.lu.solve(At(S-b0+X/sig)-c/sig+s.reg*z); z=y if s.B is None else y-s.NB@(s.K@(s.B@y-s.Bb)).astype(np.float32); Y=b0+A(z); Yr=relax*Y+(1-relax)*S
    PID COMMAND
[row withheld: process or commit list]
Wed Dec 23 05:00:03 EST 2026
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:00:10Z tool call: Bash (Free large tables after set-up and restart the side job)

~~~~
cd WORK/h3; p=$(pgrep -f "sdp/prod.py side"); [ -n "$p" ] && kill $p; python3 - <<'E'
p='sdp/grid.py'; s=open(p).read()
a="s.B1=assemble(s.P,n=s.n,mu=(1.,1.)) if K else s.B0; s.nk=[b[3] for b in s.P['blocks']]"
assert s.count(a)==1; s=s.replace(a,a+"; s.P['tr']=s.P['full']=None")
a="assert s.R0[2]==s.R1[2];"
assert s.count(a)==1; s=s.replace(a,a+" s.P['com']={}; s.P['cache']={};")
open(p,'w').write(s)
E
sed -n 244,250p sdp/sos.py; cp done/40.sh jobs/40.sh; sleep 50; date; grep RES logs/31.log; cat logs/40.log | tail -2 | cut -c1-200
~~~~

### 2026-12-23T10:01:01Z output

~~~~
    s.B=Bm if Bm is not None and Bm.shape[0] else None; s.Bb=Bb
    if s.B is not None:
      s.BBt=(s.B@s.B.T).toarray(); s.NB=np.empty((s.nz,s.B.shape[0]),np.float32); M=np.empty((s.B.shape[0],)*2); BT=s.B.T.tocsc()
      for i in range(0,s.B.shape[0],32): x=s.lu.solve(BT[:,i:i+32].toarray()); s.NB[:,i:i+32]=x; M[:,i:i+32]=s.B@x
      M=(M+M.T)/2; ev=np.linalg.eigvalsh(M); s.K=np.linalg.pinv(M,rcond=1e-10,hermitian=True); print('relation matrix eigenvalues',ev[0],ev[ev>1e-10*ev[-1]][0],ev[-1],'null',int((ev<1e-10*ev[-1]).sum()),flush=True)
    if gpu:
      import cupy as cp,cupyx.scipy.sparse as xs; s.cp=cp; Ag=xs.csr_matrix(s.A);Atg=xs.csr_matrix(s.At); s.mA=lambda v:(Ag@cp.asarray(v)).get(); s.mAt=lambda v:(Atg@cp.asarray(v)).get()
Wed Dec 23 05:01:01 EST 2026
union 1858
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9,
~~~~

### 2026-12-23T10:01:04Z tool call: Bash (Queue the main family and wait for the timing)

~~~~
cd WORK/h3; echo '$PY -u sdp/prod.py main' > jobs/41.sh; sleep 75; date; grep RES logs/31.log; cat logs/40.log | tail -1 | cut -c1-200;  ps -eo pid,etimes,time,rss,args | grep "bin/python -u -$\|prod.py" | grep -v grep; free -m | sed -n 2p; tail -1 /proc/pressure/memory
~~~~

### 2026-12-23T10:02:19Z output

~~~~
Wed Dec 23 05:02:19 EST 2026
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9,
[row withheld: process or commit list]
Mem:           52201       27807        4962       11411       31689       24394
full avg10=0.90 avg60=4.86 avg300=12.61 total=15068015514
~~~~

### 2026-12-23T10:02:21Z tool call: Bash (Wait for the timing of the combined set)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q RES logs/31.log && break; sleep 11; done; date; grep RES logs/31.log; cat logs/40.log | tail -1 | cut -c1-200
~~~~

### 2026-12-23T10:04:14Z output

~~~~
Wed Dec 23 05:04:14 EST 2026
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9,
~~~~

### 2026-12-23T10:04:17Z tool call: Bash (Wait for the timing of the combined set)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q RES logs/31.log && break; sleep 11; done; date; grep RES logs/31.log; cat logs/40.log | tail -1 | cut -c1-200; which py-spy; ps -o pid,time,etimes,rss -C python | head -0; ps -eo pid,time,etimes,rss,args | grep "bin/python -u -$\|prod.py" | grep -v grep
~~~~

### 2026-12-23T10:06:17Z output

~~~~
Command did not complete within its 120s timeout and was moved to the background (ID: bpri0f9vj). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T10:06:20Z tool call: Bash (Read timing status)

~~~~
cat SCRATCH cd WORK/h3; date; grep RES logs/31.log; tail -2 logs/40.log | cut -c1-200; ps -eo pid,time,etimes,rss,args | grep "bin/python -u -$\|prod.py" | grep -v grep
~~~~

### 2026-12-23T10:06:20Z output

~~~~
Wed Dec 23 05:06:19 EST 2026
relation matrix eigenvalues -6.519082436131137e-08 0.41632158413184267 274800352.4761151 null 237
[row withheld: process or commit list]

[exited with code 0]
Wed Dec 23 05:06:20 EST 2026
setup 255.18503141403198
relation matrix eigenvalues -6.519082436131137e-08 0.41632158413184267 274800352.4761151 null 237
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:06:36Z tool call: Bash (Drop useless relations and restart the side family)

~~~~
cd WORK/h3; kill $(pgrep -f "sdp/prod.py side"); python3 - <<'E'
p='sdp/grid.py'; s=open(p).read()
a=" s.P['com']={}; s.P['cache']={};"
assert s.count(a)==1; s=s.replace(a,a+" s.peel();")
s=s.replace("  def at(s,m):","""  def peel(s):
    \"\"\"drop relations that contain a moment which occurs in no block and in no other relation: their multiplier is zero\"\"\"
    H,h,mo=s.R0; N,n1_,_=s.R1; pat=(abs(H)+abs(N)).tocsr(); pat.data[:]=1.; used=np.zeros(pat.shape[1],bool)
    for b in s.B0['blocks']: used[np.unique(b[3].indices)]=True
    keep=np.ones(len(mo),bool)
    while True:
      cnt=np.asarray(pat[keep].sum(0)).ravel(); bad=(~used)&(cnt==1); w=np.asarray(pat@bad.astype(float)).ravel()>0; w&=keep
      if not w.any(): break
      keep&=~w
    i=np.flatnonzero(keep); s.R0=(H[i],h[i],[mo[k] for k in i]); s.R1=(N[i],n1_[i],s.R0[2]); cnt=np.asarray(pat[keep].sum(0)).ravel(); print('relations',len(mo),'after peeling',len(i),'free moments left in them',int(((cnt>0)&~used).sum()),flush=True)
  def at(s,m):""",1)
open(p,'w').write(s)
E
cp done/40.sh jobs/40.sh; mv jobs/41.sh WORK/h3/done/41.sh; sleep 80; date; grep RES logs/31.log; ps -eo pid,time,etimes,rss,args | grep "bin/python -u -$\|prod.py" | grep -v grep;ls jobs
~~~~

### 2026-12-23T10:07:57Z output

~~~~
Wed Dec 23 05:07:57 EST 2026
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:08:02Z tool call: Bash (Wait for the combined-set result)

~~~~
cd WORK/h3; for i in $(seq 9); do grep -q RES logs/31.log && break; sleep 11; done; date; grep RES logs/31.log; cat logs/40.log | grep -v "^kept\|monom" | tail -4 | cut -c1-200
~~~~

### 2026-12-23T10:09:08Z output

~~~~
Wed Dec 23 05:09:08 EST 2026
RES cert/t/y_1.5.npz c(7/8) -1.297010 dual cost 3.7e-03 A 0.2548 0.2490 pr 2.1e-04 t 743
union 1858
~~~~

### 2026-12-23T10:09:22Z tool call: Bash (Start the main family with a longer final polish)

~~~~
cd WORK/h3; sed -i "s/pol=((3.,100),(3.,150))/pol=((3.,90),(3.,90),(3.,90),(3.,90))/; s/it=450,first=650/it=350,first=600/; s/it=450,polish/it=350,polish/; s/it=350,polish=pol); G_.warm/it=300,polish=pol); G_.warm/" sdp/prod.py; grep -n "G_\.\(end\|middle\)" sdp/prod.py; cp done/41.sh jobs/41.sh; sleep 45; cat logs/40.log | grep -v "^kept\|monom" | tail -4 | cut -c1-200; tail -8 logs/31.log | cut -c1-230
~~~~

### 2026-12-23T10:10:08Z output

~~~~
11:    for k,m in enumerate(order): G_.end(m,it=350,first=600,polish=pol); 
12:    G_.middle('1.25','1.75',it=300,polish=pol); G_.warm=G_.load(f'{G_.pre}_1.75.sol.npz')[:3]
13:    for m in GR[4:]: G_.end(m,it=350,polish=pol)
14:    for a,b in((1,2),(3,4),(0,1),(4,5)): G_.middle(GR[a],GR[b],it=350,polish=pol)
union 1858
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9, 0), ('v', 'B1', 22, 0), ('h',
stationarity relations 927 neutral 377 skipped 83771
stationarity relations 927 neutral 377 skipped 83771
setup 285.8750422000885 1.219008
relation matrix eigenvalues -3.700703465180288e-05 0.40895423325795677 274800352.47029734 null 237
certificate cert/t/y_1.5.npz 770079 bytes
RES cert/t/y_1.5.npz c(7/8) -1.297010 dual cost 3.7e-03 A 0.2548 0.2490 pr 2.1e-04 t 743
3.832792
~~~~

### 2026-12-23T10:10:11Z tool call: Bash (Check progress)

~~~~
cd WORK/h3; sleep 100; date; cat logs/40.log | grep -v "^kept\|monom" | tail -4 | cut -c1-200; tail -8 logs/31.log | cut -c1-230;ps -eo pid,time,etimes,rss,args | grep "test_gauss\|prod.py" | grep -v grep;
~~~~

### 2026-12-23T10:11:51Z output

~~~~
Wed Dec 23 05:11:51 EST 2026
stationarity relations 927 neutral 377 skipped 83771
stationarity relations 927 neutral 377 skipped 83771
relations 927 after peeling 927 free moments left in them 0
setup 267.1556692123413
stationarity relations 927 neutral 377 skipped 83771
setup 285.8750422000885 1.219008
relation matrix eigenvalues -3.700703465180288e-05 0.40895423325795677 274800352.47029734 null 237
certificate cert/t/y_1.5.npz 770079 bytes
RES cert/t/y_1.5.npz c(7/8) -1.297010 dual cost 3.7e-03 A 0.2548 0.2490 pr 2.1e-04 t 743
3.832792
REJECTED: range
exit 0
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:12:09Z tool call: Bash (Look at the operator content of the multipliers)

~~~~
cd WORK/h3; cat > est/rng.py <<'E'
import numpy as np,json,collections
z=np.load('cert/t/y_1.5.npz'); L=json.loads(z['lam'].tobytes()); c=collections.Counter()
for m,l in L:
  a=sum(o[0]==0 for o in m); b=len(m)-a; xs=[o[2] for o in m]; ys=[o[3] for o in m]; c[a,b,max(max(xs)-min(xs),max(ys)-min(ys))]+=1
for k in sorted(c): print(k,c[k],end='; ')
print()
E
python est/rng.py
~~~~

### 2026-12-23T10:12:09Z output

~~~~
(1, 3, 2) 6; (2, 0, 1) 1; (2, 0, 2) 2; (2, 0, 3) 3; (2, 0, 4) 4; (2, 0, 5) 3; (2, 0, 6) 2; (2, 0, 7) 1; (2, 2, 1) 7; (2, 2, 2) 138; (2, 2, 3) 147; (2, 2, 4) 42; (2, 2, 5) 8; (2, 2, 6) 1; (2, 4, 2) 1; (3, 1, 1) 12; (3, 1, 2) 162; (3, 1, 3) 162; (3, 1, 4) 44; (3, 1, 5) 8; (3, 1, 6) 1; (3, 3, 1) 5; (3, 3, 2) 17; (3, 3, 3) 9; (4, 0, 1) 5; (4, 0, 2) 22; (4, 0, 3) 9; (4, 0, 4) 1; (4, 2, 1) 11; (4, 2, 2) 46; (4, 2, 3) 16; (4, 2, 4) 6; (4, 2, 5) 1; (5, 1, 1) 3; (5, 1, 2) 9; (5, 1, 3) 2; (6, 0, 2) 1;
~~~~

### 2026-12-23T10:12:33Z tool call: Bash (Fix range limits, add timing and single precision, restart production)

~~~~
cd WORK/h3; kill $(pgrep -f "sdp/prod.py"); python3 - <<'E'
p='sdp/grid.py'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R("used[np.unique(b[3].indices)]=True","used|=np.asarray(abs(b[3]).sum(0)).ravel()>1e-7")
R("pat=(abs(H)+abs(N)).tocsr(); pat.data[:]=1.;","pat=(abs(H)+abs(N)).tocsr(); pat.data=(pat.data>1e-9)*1.;")
open(p,'w').write(s)
p='sdp/sos.py'; s=open(p).read()
R("    if len(m)==6 and not dressed(m): continue\n","    if len(m)==6 and not dressed(m): continue\n    if abs(q)==len(m)==6: continue                          # does not fit the code words of the checker\n")
R("  def split(s,V):\n    P_=np.empty_like(V)\n","  def split(s,V):\n    P_=np.empty_like(V); f4=s.f4\n")
R("      if g: M=xp.asarray(M)\n","      if g: M=xp.asarray(M)\n      if f4: M=M.astype(np.float32)\n")
R("    s.st=None\n  def split","    s.st=None; s.f4=False; s.tm=np.zeros(4)\n  def split")
R("      sig/=q\n","      sig/=q; s.f4=s.single and q==1.\n")
R("def __init__(s,B,Bm=None,Bb=None,gpu=False,big=200):","def __init__(s,B,Bm=None,Bb=None,gpu=False,big=200,single=False):\n    s.single=single")
R("tot+=1; y=s.lu.solve(At(S-b0+X/sig)-c/sig+s.reg*z); z=y","tot+=1; t_=[time.time()]; y=At(S-b0+X/sig)-c/sig+s.reg*z; t_.append(time.time()); y=s.lu.solve(y); t_.append(time.time()); z=y")
R("Yr=relax*Y+(1-relax)*S\n","Yr=relax*Y+(1-relax)*S; t_.append(time.time())\n")
R("V=Yr-X/sig; S=s.split(V); X=sig*(S-V)\n","V=Yr-X/sig; S=s.split(V); X=sig*(S-V); t_.append(time.time()); s.tm+=np.diff(t_)\n")
R("    s.st=s.st if s.st is not None else (X,z,sig)\n","    s.st=s.st if s.st is not None else (X,z,sig); print('seconds per iteration: A^T, solve, relations+A, split',(s.tm/max(tot,1)).round(4),'L nnz',s.lu.L.nnz,'A nnz',s.A.nnz,'rows',s.A.shape,flush=True); s.tm[:]=0\n")
open(p,'w').write(s)
p='cert/check_ceiling.py'; s=open(p).read()
R("def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l):\n  \"\"\"add (h 2^30 + l) * (c+_P1 c_Q1)(c+_P2 c_Q2), normal ordered by Wick's theorem: c_Q1 c+_P2 = sum over contracted common orbitals\"\"\"",
"def mul(tab,cnt,P1,k1,Q1,l1,P2,k2,Q2,l2,h,l,first=0):\n  \"\"\"add (h 2^30 + l) * (c+_P1 c_Q1)(c+_P2 c_Q2), normal ordered by Wick's theorem: c_Q1 c+_P2 = sum over contracted common orbitals.\n  first=1 leaves out the term without contractions: it is the same for A B and B A if one of them is even, so it cancels in commutators\"\"\"")
R("  for mask in range(1<<nc):\n    ca=0","  for mask in range(first,1<<nc):\n    ca=0")
R("arr(Q2),len(Q2),h,l): fail('range')","arr(Q2),len(Q2),h,l,1): fail('range')")
open(p,'w').write(s)
p='sdp/prod.py'; s=open(p).read()
R("Kset('H') if main else {},keep=kp)","Kset('H') if main else {},keep=kp,single=True)")
open(p,'w').write(s)
E
cp done/40.sh jobs/40.sh; cp done/41.sh jobs/42.sh
cat > est/fix.py <<'E'
# test: checker on the large certificate without its one multiplier of charge 6
import numpy as np,json
z=np.load('cert/t/y_1.5.npz'); d={k:z[k] for k in z.files}; L=json.loads(z['lam'].tobytes()); L=[t for t in L if len(t[0])<6 or abs(sum(1-2*o[0] for o in t[0]))<6]; d['lam']=np.frombuffer(json.dumps(L).encode(),np.uint8); np.savez_compressed('cert/t/y6_1.5.npz',**d)
E
python est/fix.py
grep -n "H\]=\|term(" cert/check_ceiling.py | head; ls jobs
~~~~

### 2026-12-23T10:12:34Z output

~~~~
293:  def term(P1,Q1,P2,Q2,v):
308:    for a,b in hterms(S): term([a],[b],P,Q,-v); term(P,Q,[a],[b],v)                                  # l [ -c+_a c_b , A ]
309:    for x in S: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,v*U); term(P,Q,[p,q],[q,p],-v*U)
~~~~

### 2026-12-23T10:12:38Z tool call: Bash (Look for a free core)

~~~~
cd PRIVATE_REPO python3 compute/cores.py status | tail -3; cat WORK/h3/r.sh; free -m | sed -n 2p
~~~~

### 2026-12-23T10:12:42Z output

~~~~
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
#!/bin/bash
# r.sh <GiB> <cmd...> : one ledger core, memory cap
M=$1; shift
cd PRIVATE_REPO
[line removed: private text]
Mem:           52201       30696       13572       11573       20247       21505
~~~~

### 2026-12-23T10:12:45Z tool call: Bash (Check the large certificate with the exact checker when a core frees up)

~~~~
cd WORK/h3; (setsid nohup ./r.sh 1 cert/test_gauss.py cert/t/y6_1.5.npz > logs/y6.log 2>&1 &); sleep 100; date; cat logs/y6.log | cut -c1-250; for j in 40 42; do grep -v "^kept\|monom" logs/$j.log | tail -3 | cut -c1-200; done; python3 cores.py status | grep "H3\|free"
~~~~

### 2026-12-23T10:14:30Z output

~~~~
Wed Dec 23 05:14:27 EST 2026
[line removed: private text]
union 1858
[line removed: private text]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
free cores: 1 (first CPUs 22)
~~~~

### 2026-12-23T10:14:33Z tool call: Bash (Wait for the large certificate check)

~~~~
cd WORK/h3; sleep 105; date; cat logs/y6.log | cut -c1-250; for j in 40 42; do grep -v "^kept\|monom" logs/$j.log | tail -3 | cut -c1-200; done; python3 cores.py status | grep "H3\|free"
~~~~

### 2026-12-23T10:16:21Z output

~~~~
Wed Dec 23 05:16:18 EST 2026
[line removed: private text]
cert/t/y6_1.5.npz: mu=3/2 lambda=6.788225; 11 blocks, 435 squares, 917 multipliers, 1852751 monomials, 106066 independent; r_1=-3.606207853 sum|r_m|b_m=1.391e-01; e - lambda F >= -1.43247298 + 2.643287 (n - 7/8)  t=49s
cert/t/y6_1.5.npz state 0: n=0.7373 F=+0.0232 e=-0.1232 <S>=1.54251 <H>=-0.21131 mu<C>=-0.04571 left -1.6574122110 right -1.6574122110 ok; left+<S>-(c+nu d)=1.6816>=0
cert/t/y6_1.5.npz state 1: n=0.8395 F=+0.1472 e=+0.0626 <S>=0.91485 <H>=-0.48981 mu<C>=-0.02547 left -1.3873335816 right -1.3873335816 ok; left+<S>-(c+nu d)=1.0539>=0
cert/t/y6_1.5.npz state 2: n=1.1792 F=+0.0279 e=+1.5045 <S>=2.11441 <H>=-0.35159 mu<C>=-0.04127 left -0.4891964084 right -0.4891964084 ok; left+<S>-(c+nu d)=2.2535>=0
cert/t/y6_1.5.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.91251 <H>=-0.85033 mu<C>=-0.14994 left -0.6128906453 right -0.6128906453 ok; left+<S>-(c+nu d)=2.0515>=0
cert/t/y6_1.5.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.87674 <H>=-0.23489 mu<C>=-0.04371 left -0.9542575576 right -0.9542575576 ok; left+<S>-(c+nu d)=2.0158>=0
PASS
union 1858
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[row withheld: process or commit list]
free cores: 2 (first CPUs 12,22)
~~~~

### 2026-12-23T10:16:24Z tool call: Bash (Wait for production timing)

~~~~
cd WORK/h3; sleep 110; date; for j in 40 42; do grep -v "^kept\|monom\|station" logs/$j.log | tail -5 | cut -c1-200; done;ps -eo pid,time,etimes,rss,args | grep "prod.py" | grep -v grep;
~~~~

### 2026-12-23T10:18:15Z output

~~~~
Wed Dec 23 05:18:14 EST 2026
union 1858
relations 926 after peeling 926 free moments left in them 0
setup 229.25351238250732
relation matrix eigenvalues -2.7874473216475744e-08 0.4163123612995275 274800352.46336055 null 237
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:18:27Z tool call: Bash (Draft the README and check production)

~~~~
cd WORK/h3; cat > README.md <<'E'
# A certified ceiling on uniform d-wave pair order at U = 8, density 7/8

STATUS_LINE

## Statement

Square lattice, nearest-neighbour hopping t = 1, repulsion U = 8, L×L torus, N_L electrons with N_L/L² → 7/8, zero temperature.
A = 2 limsup_L (sup P_L)^{1/2}, the supremum over **all** ground states at fixed N_L (any spin, momentum, or mixture).

RESULT_TABLE

The certificates do not contain the energy bounds. The ceiling is an explicit function of the upper bounds e_up(n') and the lower bound e_low = −0.85250429, and is re-evaluated in seconds with `--lines`.
A ceiling does not show that pairing exists.

## Method

1. P_L is at most the box average ⟨Δ_B†Δ_B⟩. In the limit L → ∞ this gives a translation-invariant state ω of the infinite lattice; its ergodic components φ satisfy limsup P_L ≤ mean |φ(Δ)|².
2. All components minimise e − μn for one and the same μ, which lies in a window fixed by the energy bounds. So each of them satisfies φ([H−μN,A]) = 0 and φ(X†[H−μN,X]) ≥ 0 for local A and X, also for operators that change the electron number.
3. Sums of squares on the infinite lattice plus these relations give, for a given μ, a linear inequality e(φ) − λF(φ) ≥ c + ν(n(φ) − 7/8), with F = φ(c_{0↑}c_{(1,0)↓}) and A² ≤ 8 mean F².
4. e(φ) ≤ e_up(n') + μ(n(φ) − n'). Three such inequalities with different ν control the average over components of different density.
5. Between two values of μ the convex combination of two certificates is quadratic in the interpolation parameter; a third certificate bounds the middle Bernstein coefficient, so a few values of μ cover the window.

`proof.md` has the proof. The certificates (integer matrices and integer multipliers) were found by semidefinite programming in floating point and are checked with integer and rational arithmetic only.

## Files

| Path | Content |
|---|---|
| `proof.md` | statement and proof |
| `cert/check_ceiling.py` | exact checker; does not import the search code |
| `cert/p1/` | certificates, `inputs_*.json` (energy bounds and list of files), `lines.json` (the resulting inequalities as exact rationals) |
| `cert/test_gauss.py` | test of the checker on quasi-free paired states with an independent evaluation (Pfaffians of raw operator strings) |
| `cert/test_reject.py` | damaged and forged certificates must be rejected |
| `check_output.txt` | output of the checker and the tests |
| `sdp/` | search code (`sos.py`, `gen2.cpp`, `grid.py`, `prod.py`) |
| `log.md` | what was tried |

## Reproduce

```
python cert/check_ceiling.py cert/p1/inputs_rotated.json --save lines.json
python cert/check_ceiling.py other_inputs.json --lines lines.json
python cert/test_gauss.py cert/p1/a_1.25.npz cert/p1/a_1.75.npz cert/p1/a_1.25_1.75.npz
```
E
sleep 60; date;  for j in 40 42; do grep -v "^kept\|monom\|station" logs/$j.log | tail -3 | cut -c1-200; done
~~~~

### 2026-12-23T10:19:27Z output

~~~~
Wed Dec 23 05:19:27 EST 2026
relations 926 after peeling 926 free moments left in them 0
setup 229.25351238250732
relation matrix eigenvalues -2.7874473216475744e-08 0.4163123612995275 274800352.46336055 null 237
~~~~

### 2026-12-23T10:19:37Z tool call: Bash (Wait for the first production certificate)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q "RES" logs/40.log logs/42.log && break; sleep 11; done; date;  for j in 40 42; do grep "RES\|seconds" logs/$j.log | tail -3 | cut -c1-200; done
~~~~

### 2026-12-23T10:21:27Z output

~~~~
Wed Dec 23 05:21:27 EST 2026
~~~~

### 2026-12-23T10:21:30Z tool call: Bash (Wait for the first production certificate)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q "RES" logs/40.log logs/42.log && break; sleep 11; done; date;  for j in 40 42; do grep "RES\|seconds" logs/$j.log | tail -3 | cut -c1-200; done
~~~~

### 2026-12-23T10:23:20Z output

~~~~
Wed Dec 23 05:23:20 EST 2026
~~~~

### 2026-12-23T10:23:23Z tool call: Bash (Wait for the first production certificate)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q "RES" logs/40.log logs/42.log && break; sleep 11; done; date;  for j in 40 42; do grep "RES\|seconds" logs/$j.log | tail -3 | cut -c1-200; done; python3 cores.py status | tail -5
~~~~

### 2026-12-23T10:25:17Z output

~~~~
Wed Dec 23 05:25:13 EST 2026
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-23T10:25:20Z tool call: Bash (Wait for the first production certificate)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q "RES" logs/40.log logs/42.log && break; sleep 11; done; date;  for j in 40 42; do grep "RES\|seconds" logs/$j.log | tail -3 | cut -c1-200; done
~~~~

### 2026-12-23T10:25:21Z tool call: Bash (Wait for the first production certificate)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q "RES" logs/40.log logs/42.log && break; sleep 11; done; date;  for j in 40 42; do grep "RES\|seconds" logs/$j.log | tail -3 | cut -c1-250; done
~~~~

### 2026-12-23T10:27:11Z output

~~~~
Wed Dec 23 05:27:11 EST 2026
~~~~

### 2026-12-23T10:29:01Z output

~~~~
Wed Dec 23 05:29:01 EST 2026
~~~~

### 2026-12-23T10:29:05Z tool call: Bash (Wait for the first production certificate)

~~~~
cd WORK/h3; for i in $(seq 10); do grep -q "seconds" logs/40.log logs/42.log && break; sleep 11; done; date;  for j in 40 42; do grep "RES\|seconds" logs/$j.log | tail -3 | cut -c1-250; done;ps -eo pid,time,etimes,rss,args | grep "prod.py" | grep -v grep;
~~~~

### 2026-12-23T10:29:16Z output

~~~~
Wed Dec 23 05:29:16 EST 2026
seconds per iteration: A^T, solve, relations+A, split [0.0634 0.1856 0.2276 0.2384] L nnz 12272391 A nnz 5477985 rows (421465, 106097)
RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:29:44Z tool call: Bash (Prepare a second worker for the steep side family)

~~~~
cd WORK/h3; cat >> sdp/prod.py <<'E'
E
python3 - <<'E'
p='WORK/h3/sdp/prod.py'; s=open(p).read()
s=s.replace("main=sys.argv[1]=='main'; t0","mode=sys.argv[1]; main=mode=='main'; t0")
s=s.replace("  for fam in(('a',) if main else('l','r')):","""  if mode=='rside':                                              # second worker for the family r, from the other end
    G_.nu=lambda m:NR[m]; G_.pre=f'{DIR}/r'
    for m in('3.15','2.25'): G_.end(m,it=350,first=600,polish=pol)
    G_.middle('2.25','3.15',it=350,polish=pol); G_.warm=G_.load(f'{G_.pre}_2.25.sol.npz')[:3]
    for m in('0.25','0.75'): G_.end(m,it=350,first=600,polish=pol)
    G_.middle('0.25','0.75',it=350,polish=pol)
    for m in('1.25','1.75'): G_.end(m,it=350,first=600,polish=pol)
    for a,b in((3,4),(1,2),(2,3)): G_.middle(GR[a],GR[b],it=350,polish=pol)
    sys.exit()
  for fam in(('a',) if main else('l','r')):""")
open(p,'w').write(s)
E
echo '$PY -u sdp/prod.py rside' > jobs/43.sh; python3 -c "import ast;ast.parse(open('sdp/prod.py').read())"; sleep 45; grep "RES\|seconds" logs/42.log
~~~~

### 2026-12-23T10:29:44Z tool call: ToolSearch

~~~~
{
 "query": "select:SendMessage"
}
~~~~

### 2026-12-23T10:30:29Z output

~~~~
seconds per iteration: A^T, solve, relations+A, split [0.067  0.2035 0.2367 0.2495] L nnz 12436965 A nnz 5479091 rows (421652, 106096)
RES cert/p1/a_1.75.npz c(7/8) -1.267487 dual cost 1.2e-03 A 0.2530 0.2470 pr 2.5e-04 t 810
~~~~

### 2026-12-23T10:30:29Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T10:30:36Z tool call: SendMessage

~~~~
H3: the larger-set certificates take 10 to 13 minutes each, and the family of 33 over the whole mu window should be finished on my two cores at about 08:10. No extra cores needed.
First main certificate (mu = 1.75, solver value, all components at density 7/8): A <= 0.2470 with e_up = -0.69935, 0.243 with -0.70837.
Forecast for the final number, after interpolation in mu and the average over densities: 0.249 to 0.251 with -0.69935 and 0.245 to 0.247 with -0.70837. So 0.25 is marginal with the confirmed value and has a small margin with the provisional one.
The ceiling is now a separate step: the checker stores the certified inequalities as exact rationals, and other values of e_up are evaluated in one second.
Current accepted ceiling, small test set, full mu window: 0.28341 with the rotated energies, 0.28851 with the plain ones.
The proof text is complete and ready for the reviewer: hub/h3/proof.md. It covers every point you listed. All components share one mu, because each of them minimises e - mu n for any fixed subgradient mu of e at 7/8.
Checker tests that pass: agreement with an independent Pfaffian evaluation on five paired quasi-free states for small certificates and for one large one; about 30 damaged files rejected.
Inputs I use from you: e_up at 1/2, 3/4, 13/16, 7/8, 15/16 and 1, and e_low(7/8) = -0.85250429. The values at n = 1 and n < 7/8 set the mu window, so please tell me the referee's outcome on them.
The certificates will take about 25 MB, above the 5 MB in the brief. Tell me if you want them smaller.
~~~~

### 2026-12-23T10:30:37Z tool call: Bash (Check production output and folder size)

~~~~
cd WORK/h3; date; grep "RES" logs/4[02].log; du -sh . ; ls -la cert/p1; free -m | sed -n 2p
~~~~

### 2026-12-23T10:30:39Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T10:30:39Z output

~~~~
Wed Dec 23 05:30:39 EST 2026
logs/40.log:RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
logs/42.log:RES cert/p1/a_1.75.npz c(7/8) -1.267487 dual cost 1.2e-03 A 0.2530 0.2470 pr 2.5e-04 t 810
82M	.
total 16380
drwxrwxr-x 2 USER USER     120 Dec 23 05:29 .
drwxrwxr-x 7 USER USER     480 Dec 23 04:59 ..
-rw-rw-r-- 1 USER USER  782977 Dec 23 05:29 a_1.75.npz
-rw-rw-r-- 1 USER USER 7603818 Dec 23 05:29 a_1.75.sol.npz
-rw-rw-r-- 1 USER USER  776564 Dec 23 05:29 l_1.75.npz
-rw-rw-r-- 1 USER USER 7600834 Dec 23 05:29 l_1.75.sol.npz
Mem:           52201       34455        8027       11177       21637       17746
~~~~

### 2026-12-23T10:31:10Z tool call: Bash (Independent check of the density average by linear programming)

~~~~
cd WORK/h3; cat > cert/test_average.py <<'E'
#!/usr/bin/env python3
"""Independent floating-point check of the last step of check_ceiling.py: for a grid of mu the largest mean of F^2 over distributions of the
density with mean 7/8 is computed as a linear program on a fine grid of densities.  usage: test_average.py inputs.json lines.json"""
import sys,json,numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
w=json.load(open(sys.argv[1])); z=json.load(open(sys.argv[2])); eup=[(float(F(a)),float(F(b))) for a,b in w['e_upper']]; elo=float(F(w['e_lower'])); n0=.875
lo=max((elo-e)/(n0-n) for n,e in eup if n<n0); hi=min((e-elo)/(n-n0) for n,e in eup if n>n0); d=np.unique(np.concatenate([np.linspace(-n0,2-n0,1501),np.linspace(-.1,.1,801)])); best=0
for mu in np.linspace(lo,hi,81):
  g=np.full(len(d),9.)
  for f in z['families']:
    for m1,m2,lam,q in f:
      m1,m2,lam=float(F(m1)),float(F(m2)),float(F(lam))
      if m1<=mu<=m2:
        t=(mu-m1)/(m2-m1); b=np.array([(1-t)**2,2*t*(1-t),t*t])@np.array([[float(F(x)) for x in r] for r in q])
        for n,e in eup: g=np.minimum(g,(e-mu*(n-n0)+mu*d-b[0]-b[1]*d)/lam)
  k=g>=0; r=linprog(-g[k]**2,A_eq=np.vstack([np.ones(k.sum()),d[k]]),b_eq=[1,0],bounds=(0,None),method='highs'); a=(8*-r.fun)**.5 if r.status==0 else 0.; best=max(best,a); print(f'mu {mu:.4f}: A at density 7/8 {8**.5*np.interp(0,d,g):.5f}, largest average {a:.5f}, densities {np.round(d[k][r.x>1e-9]+n0,4) if r.status==0 else None}')
print('largest',best)
E
OMP_NUM_THREADS=1 python cert/test_average.py cert/w1/rot.json cert/w1/lines2.json | awk 'NR%8==1'; tail -1 logs/42.log | cut -c1-100
~~~~

### 2026-12-23T10:31:14Z output

~~~~
mu 0.3030: A at density 7/8 0.18541, largest average 0.22521, densities [0.7627 1.0107]
mu 0.5705: A at density 7/8 0.22161, largest average 0.24899, densities [0.7792 1.044 ]
mu 0.8380: A at density 7/8 0.24448, largest average 0.26153, densities [0.7965 1.076 ]
mu 1.1055: A at density 7/8 0.26417, largest average 0.27364, densities [0.8118 1.1187]
mu 1.3730: A at density 7/8 0.27876, largest average 0.28239, densities [0.8253 1.168 ]
mu 1.6405: A at density 7/8 0.27858, largest average 0.27896, densities [0.8355 0.9098]
mu 1.9080: A at density 7/8 0.26914, largest average 0.26930, densities [0.8405 0.9128]
mu 2.1754: A at density 7/8 0.25380, largest average 0.25385, densities [0.835 0.916]
mu 2.4429: A at density 7/8 0.23824, largest average 0.23830, densities [0.     0.9178]
mu 2.7104: A at density 7/8 0.22078, largest average 0.22391, densities [0.     0.9173]
mu 2.9779: A at density 7/8 0.20283, largest average 0.21058, densities [0.344  0.9165]
RES cert/p1/a_1.75.npz c(7/8) -1.267487 dual cost 1.2e-03 A 0.2530 0.2470 pr 2.5e-04 t 810
~~~~

### 2026-12-23T10:31:30Z tool call: Bash (Allow density-range certificates in the final step)

~~~~
cd WORK/h3; python3 - <<'E'
p='cert/check_ceiling.py'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R("""      L=[]
      for m1,m2,lam,q in act:""","""      L=[]; Z=[]                                                  # Z: lambda = 0, 0 <= largest of three lines (restricts the density)
      for m1,m2,lam,q in act:""")
R("z=[((eu-(x+y)/2*(n-N0)-bl(t(x),t(y),0))/lam,((x+y)/2-bl(t(x),t(y),1))/lam) for x,y in((a,a),(a,b),(b,b))]","z=[((eu-(x+y)/2*(n-N0)-bl(t(x),t(y),0))/(lam or 1),((x+y)/2-bl(t(x),t(y),1))/(lam or 1)) for x,y in((a,a),(a,b),(b,b))]")
R("        L.append(best)\n","        (L if lam else Z).append(best)\n")
R("g=lambda d:min(ev(l,d) for l in L); al=[x for l in L for x in l];","g=lambda d:min(ev(l,d) for l in L) if all(ev(l,d)>=0 for l in Z) else F(-1); al=[x for l in L+Z for x in l];")
R("    if not act: fail(f'no certificate covers","    if not any(i[2] for i in act): fail(f'no certificate covers")
R("if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')","if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<0: fail('one lambda >= 0 per family')")
open(p,'w').write(s)
s=open('proof.md').read()
a="let g(δ) be the minimum over the families."
assert s.count(a)==1
s=s.replace(a,"let g(δ) be the minimum over the families with λ > 0. A family with λ = 0 gives in the same way 0 ≤ max of three lines in δ, which only restricts δ.")
a="In particular δ(φ) lies in D = {δ ∈ [−7/8,9/8] : g(δ) ≥ 0}; other densities do not occur at this μ."
assert s.count(a)==1
s=s.replace(a,"In particular δ(φ) lies in D = {δ ∈ [−7/8,9/8] : g(δ) ≥ 0 and the conditions from λ = 0 hold}; other densities do not occur at this μ.")
open('proof.md','w').write(s)
E
PY=python;OMP_NUM_THREADS=1 $PY cert/check_ceiling.py cert/w1/rot.json --lines cert/w1/lines2.json | grep "mu in\|ACC"; date; grep "RES" logs/4[02].log | tail -3
~~~~

### 2026-12-23T10:31:30Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T10:31:30Z message from the lead agent

~~~~
H3: very good. Status of your inputs, and what comes next.
1. Confirmed by the referee with separate code: all upper bounds at 1/2, 3/4, 13/16, 15/16 and 1, plain and rotated, e(7/8) <= -0.699353774, and e(7/8) >= -0.85250429 (exact). There is also a confirmed exact-arithmetic value e(7/8) <= -0.678631374; report the ceiling for it too, because a ceiling that rests only on exact arithmetic is a separate, cleaner statement. State which of your other inputs are double precision with a proved radius. e(7/8) <= -0.708408785 (four-site gates) is still under review: provisional.
2. An independent referee now reads proof.md and check_ceiling.py. Please do not change these two files without telling me; collect corrections. New certificates may be added.
3. 0.25 with the confirmed energies is marginal by your forecast (0.249 to 0.251). After the first five or six large certificates, find what limits it (interpolation in mu, average over densities, lambda, the set) and spend the remaining time there, for example with extra mu points or a second lambda where the maximum over mu sits. Order the queue so that the mu interval with the largest ceiling is finished first, and tell me early if 0.25 cannot be reached with -0.699353774.
4. 25 MB is acceptable if needed. First try lossless compression and leave out certificates that do not affect the final maximum.
5. Tell me when the family is complete, with the final numbers for the three energies.
~~~~

### 2026-12-23T10:31:46Z tool call: Bash (Reorder production so that the critical interval is finished first)

~~~~
cd WORK/h3; ls -la proof.md cert/check_ceiling.py; cat > sdp/prod2.py <<'E'
# production by task list: prod2.py main|side fam:mu fam:mu1-mu2 ...    skips finished ones, warm start from the nearest finished end
from sets import *; import glob
GR=['0.25','0.75','1.25','1.5','1.75','2.25','3.15']; LAMP=str(Fr(23,10)*Fr(28284271,10**7)); DIR=os.environ.get('PDIR','cert/p1')
NU=dict(l=dict(zip(GR,['1.25','1.5','2','2','2','2','1.25'])),r=dict(zip(GR,['5','5','4.25','4','3.75','3.25','3'])))
if __name__=='__main__':
  main=sys.argv[1]=='main'; kp=pruned([('sdp/X1.pkl',1.5e-5),('sdp/W32.pkl',3e-5)]); t0=time.time(); G_=Grid(f'{DIR}/a' if main else f'{DIR}/l',Y,LAMP,None if main else (lambda m:NU['l'][m]),Kset('H') if main else {},keep=kp,single=True); print('setup',time.time()-t0,flush=True)
  for t in sys.argv[2:]:
    fam,m=t.split(':'); G_.pre=f'{DIR}/{fam}'
    if not main: G_.nu=lambda x,f=fam:NU[f][x]
    if '-' in m: G_.middle(*m.split('-'),it=350,polish=((3.,90),)*4); continue
    if os.path.exists(f'{G_.pre}_{m}.sol.npz'): continue
    c=sorted((abs(float(f.split('_')[-1][:-8])-float(m)),f) for f in glob.glob(f'{G_.pre}_*.sol.npz')); G_.warm=G_.load(c[0][1])[:3] if c else None
    if G_.warm is None and fam=='r' and glob.glob(f'{DIR}/l_*.sol.npz'): G_.warm=G_.load(sorted(glob.glob(f'{DIR}/l_*.sol.npz'))[-1])[:3]
    G_.end(m,it=380,first=600,polish=((3.,90),)*4)
E
rm -f jobs/43.sh; echo '$PY -u sdp/prod2.py main a:1.75 a:1.25 a:1.25-1.75 a:0.75 a:2.25 a:0.75-1.25 a:1.75-2.25 a:0.25 a:3.15 a:0.25-0.75 a:2.25-3.15' > jobs/44.sh
echo '$PY -u sdp/prod2.py side l:1.75 l:1.25 l:1.25-1.75 r:1.75 r:1.25 r:1.25-1.75 l:0.75 r:0.75 l:0.75-1.25 r:0.75-1.25 l:2.25 r:2.25 l:1.75-2.25 r:1.75-2.25 l:0.25 r:0.25 l:0.25-0.75 r:0.25-0.75 l:3.15 r:3.15 l:2.25-3.15 r:2.25-3.15' > jobs/45.sh
date; grep RES logs/4[02].log
~~~~

### 2026-12-23T10:31:46Z output

~~~~
-rw-rw-r-- 1 USER USER 24976 Dec 23 05:12 cert/check_ceiling.py
-rw-rw-r-- 1 USER USER 16034 Dec 23 04:29 proof.md
Wed Dec 23 05:31:46 EST 2026
logs/40.log:RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
logs/42.log:RES cert/p1/a_1.75.npz c(7/8) -1.267487 dual cost 1.2e-03 A 0.2530 0.2470 pr 2.5e-04 t 810
~~~~

### 2026-12-23T10:31:51Z tool call: Bash (Switch to the new order after the running solves, then wait)

~~~~
cd WORK/h3; (setsid nohup bash -c 'until grep -q "RES cert/p1/a_1.25.npz" logs/42.log; do sleep 2; done; pkill -f "sdp/prod.py main"' >/dev/null 2>&1 &); (setsid nohup bash -c 'until grep -q "RES cert/p1/l_1.25.npz" logs/40.log; do sleep 2; done; pkill -f "sdp/prod.py side"' >/dev/null 2>&1 &); sleep 570; date; grep RES logs/4*.log; ls jobs
~~~~

### 2026-12-23T10:34:55Z output

~~~~
Command was moved to the background (ID: boir5spcd) after running for 180s. Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T10:34:58Z tool call: Bash (Read the certified energy inputs)

~~~~
cd WORK/h13; cat bounds.json; head -c 1500 bounds_density.json; ls; date
~~~~

### 2026-12-23T10:34:58Z output

~~~~
{"quantity": "ground-state energy per site e(7/8), square-lattice Hubbard model, t=1, U=8, t'=0, infinite lattice, no chemical-potential term",
 "e_upper": "-0.699353774", "e_upper_certificate": "upper/x324_C600_1.4e-4.npz", "e_upper_checker": "python upper/check_upper_seam.py upper/x324_C600_1.4e-4.npz 17 200",
 "e_upper_plain": "-0.685484795", "e_upper_plain_certificate": "upper/x324_C600_1.4e-4.npz", "e_upper_plain_checker": "python upper/check_upper.py upper/x324_C600_1.4e-4.npz",
 "e_upper_exact": "-339315687/500000000", "e_upper_exact_float": -0.678631374, "e_upper_exact_certificate": "upper/m84_int.npz", "e_upper_exact_checker": "python upper/check_upper_exact.py upper/m84_int.npz 9 100",
 "e_lower": "-85250429/100000000", "e_lower_float": -0.85250429, "e_lower_certificate": "lower/sos_cert.npz", "e_lower_checker": "python lower/check_sos.py lower/sos_cert.npz",
 "e_lower_cluster_3x3": "-8113467/8388608", "e_lower_cluster_3x3_float": -0.96720064, "e_lower_cluster_certificate": "lower/c33.json", "e_lower_cluster_checker": "python lower/check_lower.py lower/c33.json"}
{
 "quantity": "certified upper bounds on e(n), ground-state energy per site of the infinite square-lattice Hubbard model, t=1, U=8, t'=0, no chemical-potential term",
 "checkers": {
  "e_upper": "python upper/check_upper.py <certificate>",
  "e_upper_rotated": "python upper/check_upper_seam.py <certificate> <p> <q>   with tan(phi/2)=p/q"
 },
 "bounds": [
  {
   "n": "1",
   "e_upper": "-0.461356589",
   "e_upper_rotated": "-0.480266022",
   "tan_half_angle": "18/200",
   "cluster": [
    16,
    4
   ],
   "N": 64,
   "certificate": "density/strip16x4_n1.npz"
  },
  {
   "n": "15/16",
   "e_upper": "-0.572434678",
   "e_upper_rotated": "-0.588554295",
   "tan_half_angle": "18/200",
   "cluster": [
    16,
    4
   ],
   "N": 60,
   "certificate": "density/strip16x4_n15-16.npz"
  },
  {
   "n": "13/16",
   "e_upper": "-0.772584692",
   "e_upper_rotated": "-0.784791268",
   "tan_half_angle": "17/200",
   "cluster": [
    16,
    4
   ],
   "N": 52,
   "certificate": "density/strip16x4_n13-16.npz"
  },
  {
   "n": "3/4",
   "e_upper": "-0.858592312",
   "e_upper_rotated": "-0.868774470",
   "tan_half_angle": "16/200",
   "cluster": [
    16,
    4
   ],
   "N": 48,
   "certificate": "density/strip16x4_n3-4.npz"
  },
  {
   "n": "1/2",
   "e_upper": "-0.962545650",
   "e_upper_rotated": "-0.966147961",
   "tan_half_angle": "14/200",
   "cluster": [
    16,
    4
   ],
   "N": 32,
   "certificate": "density/strip16x4_n1-2.npz"
  }
 ]
}README.md
and22.log
and23.log
and23.npy
and24.log
and24.npy
and33.npy
and34.log
and34.npy
and34b.log
anderson.py
anderson2.py
bounds.json
bounds_density.json
check_output.txt
density
dmrg.py
dress
h3.py
h3_22.log
h3_23.log
h3_33.log
h6free.py
log.md
lower
lti.py
package_files.txt
proof.md
proof_gates4.md
ref
run
s44.log
s84.log
sdp
strip.py
test_reject.py
upper
wulff.py
Wed Dec 23 05:34:58 EST 2026
~~~~

### 2026-12-23T10:35:06Z tool call: Bash (See how the exact-arithmetic upper bound is made)

~~~~
cd WORK/h13; ls -la upper density; sed -n 1,40p upper/check_upper_exact.py; grep -rn "m84_int" --include=*.md --include=*.py . | head
~~~~

### 2026-12-23T10:35:06Z output

~~~~
density:
total 6020
drwxrwxr-x 2 USER USER     160 Dec 23 04:01 .
drwxrwxr-x 9 USER USER     800 Dec 23 05:21 ..
-rw-rw-r-- 1 USER USER    1252 Dec 23 04:01 make_table.py
-rw-rw-r-- 1 USER USER 1153311 Dec 23 03:57 strip16x4_n1-2.npz
-rw-rw-r-- 1 USER USER  535569 Dec 23 03:50 strip16x4_n1.npz
-rw-rw-r-- 1 USER USER 1559611 Dec 23 03:54 strip16x4_n13-16.npz
-rw-rw-r-- 1 USER USER 1401923 Dec 23 03:51 strip16x4_n15-16.npz
-rw-rw-r-- 1 USER USER 1502063 Dec 23 03:55 strip16x4_n3-4.npz

upper:
total 28660
drwxrwxr-x 2 USER USER     680 Dec 23 05:14 .
drwxrwxr-x 9 USER USER     800 Dec 23 05:21 ..
-rw-rw-r-- 1 USER USER    9437 Dec 23 04:55 check_upper.py
-rw-rw-r-- 1 USER USER   12836 Dec 23 05:08 check_upper_exact.py
-rw-rw-r-- 1 USER USER   16935 Dec 23 04:55 check_upper_gates4.py
-rw-rw-r-- 1 USER USER   15821 Dec 23 04:55 check_upper_seam.py
-rw-rw-r-- 1 USER USER    2982 Dec 23 02:44 export_mps.py
-rw-rw-r-- 1 USER USER    1804 Dec 23 03:15 m23.npz
-rw-rw-r-- 1 USER USER    1469 Dec 23 05:02 m23_int.npz
-rw-rw-r-- 1 USER USER 3266989 Dec 23 02:43 m324_C400_2e-4.npz
-rw-rw-r-- 1 USER USER 4829975 Dec 23 02:43 m324_C600_3e-4.npz
-rw-rw-r-- 1 USER USER    2245 Dec 23 02:30 m42.npz
-rw-rw-r-- 1 USER USER    2013 Dec 23 05:00 m42_int.npz
-rw-rw-r-- 1 USER USER  365739 Dec 23 01:43 m84.npz
-rw-rw-r-- 1 USER USER  775300 Dec 23 01:44 m84_1e-4.npz
-rw-rw-r-- 1 USER USER 1309543 Dec 23 01:44 m84_1e-5.npz
-rw-rw-r-- 1 USER USER  548880 Dec 23 01:44 m84_3e-4.npz
-rw-rw-r-- 1 USER USER  937965 Dec 23 05:08 m84_int.npz
-rw-rw-r-- 1 USER USER     994 Dec 23 04:57 make_exact.py
-rw-rw-r-- 1 USER USER    3929 Dec 23 05:02 test_exact.py
-rw-rw-r-- 1 USER USER    1958 Dec 23 05:14 test_gates4.log
-rw-rw-r-- 1 USER USER    8881 Dec 23 04:55 test_gates4.py
-rw-rw-r-- 1 USER USER       0 Dec 23 03:18 test_seam.log
-rw-rw-r-- 1 USER USER    3048 Dec 23 03:50 test_seam.py
-rw-rw-r-- 1 USER USER    2503 Dec 23 03:50 test_upper.py
-rw-rw-r-- 1 USER USER    2740 Dec 23 01:53 tile_init.py
-rw-rw-r-- 1 USER USER    1652 Dec 23 03:09 up.log
-rw-rw-r-- 1 USER USER     550 Dec 23 02:44 up.sh
-rw-rw-r-- 1 USER USER 3313444 Dec 23 03:06 x324_C400_1.4e-4.npz
-rw-rw-r-- 1 USER USER 2918473 Dec 23 03:05 x324_C400_2e-4.npz
-rw-rw-r-- 1 USER USER 5757414 Dec 23 03:08 x324_C600_1.4e-4.npz
-rw-rw-r-- 1 USER USER 4945525 Dec 23 03:06 x324_C600_2e-4.npz
-rw-rw-r-- 1 USER USER     622 Dec 23 05:14 x324_C600_gates4.log
-rw-rw-r-- 1 USER USER  220432 Dec 23 04:43 x324_C600_gates4.npz
#!/usr/bin/env python3
"""Exact upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U=8) from an integer matrix product state of an open
Lx x Ly cluster.  All nu
[... 2489 characters omitted ...]
rec.dtype!=np.int16 or body.dtype!=np.int16 or rec.ndim!=2 or rec.shape[1]!=9 or body.ndim!=1: fail('array types or shapes')
body=body.astype(np.int64)
# ---- blocks M[(n,j),(n',j')] of site i.  A label (n,j), j = 0,1,..., stands for the j+1 values m = -j,-j+2,...,j with (N_up,N_dn) = ((n+m)/2,(n-m)/2)
red=[{} for _ in range(L)]; p=0
for i,nl,jl,ns,js,nr,jr,a,b in rec.astype(int).tolist():
  if not(0<=i<L and a>0 and b>0 and nl>=0 and jl>=0 and jr>=0 and (ns,js) in((0,0),(1,1),(2,0)) and nr==nl+ns and abs(jl-jr)==js): fail('block labels')
  if ((nl,jl),ns,(nr,jr)) in red[i]: fail('repeated block')
README.md:17:| e ≤ −0.678631374, exact arithmetic | product of open 8×4 clusters with 28 electrons, integer matrices, with rotations | `upper/m84_int.npz`, tan(φ/2) = 9/100 | `upper/check_upper_exact.py` | 3 min |
README.md:56:python upper/check_upper_exact.py upper/m84_int.npz
README.md:57:python upper/check_upper_exact.py upper/m84_int.npz 9 100
run/clean/README.md:17:| e ≤ −0.678631374, exact arithmetic | product of open 8×4 clusters with 28 electrons, integer matrices, with rotations | `upper/m84_int.npz`, tan(φ/2) = 9/100 | `upper/check_upper_exact.py` | 3 min |
run/clean/README.md:56:python upper/check_upper_exact.py upper/m84_int.npz
run/clean/README.md:57:python upper/check_upper_exact.py upper/m84_int.npz 9 100
~~~~

### 2026-12-23T10:35:09Z tool call: Bash (Check production progress)

~~~~
cd WORK/h3; sleep 100; date; grep RES logs/4*.log; ls jobs; ps -eo pid,etimes,args | grep "prod" | grep -v grep | cut -c1-150
~~~~

### 2026-12-23T10:36:49Z output

~~~~
Wed Dec 23 05:36:49 EST 2026
logs/40.log:RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
logs/42.log:RES cert/p1/a_1.75.npz c(7/8) -1.267487 dual cost 1.2e-03 A 0.2530 0.2470 pr 2.5e-04 t 810
44.sh
45.sh
[line removed: files of another block or project]
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:36:54Z tool call: Bash (Find out why the main job stopped)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T10:37:00Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-23T10:37:14Z tool call: Bash (Replace the dense relation projector by one sparse solve and test it)

~~~~
cd WORK/h3; python3 - <<'E'
p='sdp/sos.py'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R("gpu=False,big=200,single=False):\n    s.single=single","gpu=False,big=200,single=False,kkt=False):\n    s.single=single; s.kkt=kkt and Bm is not None and Bm.shape[0]>0")
R("s.lu=sl.splu(N+s.reg*sp.identity(s.nz,format='csc'),","s.del_=1e-5; M_=N+s.reg*sp.identity(s.nz,format='csc'); M_=sp.bmat([[M_,Bm.T],[Bm,-s.del_*sp.identity(Bm.shape[0])]],format='csc') if s.kkt else M_; del N\n    s.lu=sl.splu(M_,")
R("    if s.B is not None:\n      s.BBt=(s.B@s.B.T).toarray(); s.NB=","    del M_\n    if s.kkt: s.BBt=(s.B@s.B.T).toarray(); s.w=np.zeros(s.B.shape[0])\n    elif s.B is not None:\n      s.BBt=(s.B@s.B.T).toarray(); s.NB=")
R("y=s.lu.solve(y); t_.append(time.time()); z=y if s.B is None else","y=s.lu.solve(np.concatenate([y,s.Bb-s.del_*s.w]) if s.kkt else y); t_.append(time.time())\n        if s.kkt: s.w=y[s.nz:]; y=y[:s.nz]\n        z=y if s.B is None or s.kkt else")
open(p,'w').write(s)
E
cat > est/kkt.py <<'E'
from grid import *
from test3 import Kset
kw=dict(R1=4,Ecs=((0,3),(1,2)),R2=2); P=make(family(**kw),'k',Kset('H'),verbose=False); B=assemble(P,n=7/8,mu=(1.5,1.5)); Bm,Bb,mo=relations(P,B,mu=1.5)
c,c0=expand(P,B['Ex'],B['const'],energy(lam=2.3*8**.5))
for k in(False,True):
  S=Solver(B,Bm,Bb,single=True,kkt=k); r=S.run(c,c0,iters=600,verbose=0,polish=((3.,90),)*4); print(k,r['lb'],r['dual'],r['primal'],'violation of relations',abs(S.B@r['z']-S.Bb).max(),'t',r['t'],flush=True)
E
OMP_NUM_THREADS=1 PYTHONPATH=sdp timeout 100 python est/kkt.py | grep -v station; grep RES logs/40.log | tail -1
~~~~

### 2026-12-23T10:37:25Z output

~~~~
relation matrix eigenvalues -2.7272811547935362e-14 1.9957855798694155 285.03768507872996 null 5
seconds per iteration: A^T, solve, relations+A, split [0.0005 0.0003 0.0008 0.0042] L nnz 13307 A nnz 51312 rows (8834, 1200)
False -1.3408684273168643 -1.340853672303945 -1.3445085976941833 violation of relations 6.412276156414487e-06 t 5.681910514831543
seconds per iteration: A^T, solve, relations+A, split [0.0002 0.0002 0.0002 0.0022] L nnz 16281 A nnz 51312 rows (8834, 1200)
True -1.3408673693812838 -1.3408536724862734 -1.3445077191653947 violation of relations 2.155557676797315e-10 t 2.8504509925842285
RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
~~~~

### 2026-12-23T10:37:30Z tool call: Bash (Restart the main family with the leaner solver)

~~~~
cd WORK/h3; sed -i 's/single=True)/single=True,kkt=True)/' sdp/prod2.py; python3 - <<'E'
p='sdp/grid.py'; s=open(p).read()
a="t0=time.time(); B,Bm,Bb=s.at(float(Fr(mu)));"; assert s.count(a)==1
s=s.replace(a,"import gc,ctypes; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0); "+a); open(p,'w').write(s)
E
[line removed: private text]
~~~~

### 2026-12-23T10:38:34Z output

~~~~
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
44.sh
45.sh
~~~~

### 2026-12-23T10:38:49Z tool call: Bash (Count candidate operator families)

~~~~
cd WORK/h3; cat > est/cnt2.py <<'E'
import sys; sys.path.insert(0,'sdp'); from sos import *
b={}
for s,r in((2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,1),(5,1)): b[s,r]=set(shifted(3,s,r)); print((s,r),len(b[s,r]),flush=True)
E
timeout 100 python est/cnt2.py; date; grep RES logs/4*.log | tail -2; ls jobs
~~~~

### 2026-12-23T10:38:51Z output

~~~~
(2, 2) 469
(2, 3) 1129
(2, 4) 2081
(3, 2) 1093
(3, 3) 3073
(4, 2) 1861
(4, 1) 125
(5, 1) 125
Wed Dec 23 05:38:51 EST 2026
logs/40.log:RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
logs/42.log:RES cert/p1/a_1.75.npz c(7/8) -1.267487 dual cost 1.2e-03 A 0.2530 0.2470 pr 2.5e-04 t 810
44.sh
45.sh
~~~~

### 2026-12-23T10:38:57Z tool call: Bash (See which geometric classes carry weight)

~~~~
cd WORK/h3; cat > est/top.py <<'E'
import pickle,sys,collections; sys.path.insert(0,'sdp'); from sos import *
r=pickle.load(open('sdp/W32.pkl','rb')); T=collections.defaultdict(list)
def f(p):
  m=max(canonp(p),key=len); 
  if len(m)<3: return None
  s=[o[2:] for o in m]; return spread(s),sum(n1(x) for x in s),max(n1(x) for x in s),int((0,0) in s)
for nm,ir,k,p,a in r:
  t=f(p)
  if t and t[0]>=2: T[t].append(a)
for t in sorted(T): v=sorted(T[t],reverse=True); print(t,len(v),'sum %.5f max %.5f median %.6f'%(sum(v),v[0],v[len(v)//2]))
E
timeout 100 python est/top.py; date; ls jobs; grep RES logs/40.log | tail -1
~~~~

### 2026-12-23T10:38:58Z output

~~~~
(2, 2, 1, 1) 54 sum 0.01965 max 0.00105 median 0.000324
(2, 2, 2, 1) 36 sum 0.03101 max 0.00361 median 0.000434
(2, 3, 1, 0) 54 sum 0.03932 max 0.00369 median 0.000466
(2, 3, 2, 1) 108 sum 0.02991 max 0.00172 median 0.000205
(2, 4, 2, 0) 36 sum 0.00364 max 0.00029 median 0.000080
(2, 4, 2, 1) 36 sum 0.00707 max 0.00217 median 0.000060
(2, 5, 2, 0) 108 sum 0.01188 max 0.00071 median 0.000070
(2, 6, 2, 0) 108 sum 0.01265 max 0.00097 median 0.000036
(3, 3, 1, 0) 36 sum 0.00113 max 0.00013 median 0.000032
(3, 3, 2, 1) 180 sum 0.00729 max 0.00017 median 0.000038
(3, 4, 2, 0) 342 sum 0.01422 max 0.00026 median 0.000028
(3, 4, 2, 1) 108 sum 0.00138 max 0.00004 median 0.000009
(3, 5, 2, 0) 234 sum 0.00463 max 0.00023 median 0.000011
(3, 6, 2, 0) 36 sum 0.00021 max 0.00002 median 0.000004
Wed Dec 23 05:38:58 EST 2026
44.sh
45.sh
RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
~~~~

### 2026-12-23T10:39:04Z tool call: Bash (Count operators selected by total distance)

~~~~
cd WORK/h3; cat > est/cnt3.py <<'E'
import sys,itertools; sys.path.insert(0,'sdp'); from sos import *
Y=set().union(*[set(shifted(3,s,r)) for s,r in((0,3),(1,2),(2,3),(3,2))]); B=ball(5)
for S in(3,4,5):
  D={t for t in itertools.product([x for x in B if n1(x)<=S],repeat=3) if sum(map(n1,t))<=S}; print(S,len(D),'new',len(D-Y),sorted({(spread(t),max(map(n1,t))) for t in D-Y}))
E
timeout 100 python est/cnt3.py; date; ls jobs; grep RES logs/40.log | tail -1
~~~~

### 2026-12-23T10:39:05Z output

~~~~
3 377 new 36 [(3, 3)]
4 1289 new 564 [(3, 3), (4, 2), (4, 3), (4, 4)]
5 3653 new 2604 [(3, 3), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3), (5, 4), (5, 5)]
Wed Dec 23 05:39:05 EST 2026
44.sh
45.sh
RES cert/p1/l_1.75.npz c(7/8) -1.278115 dual cost 1.2e-03 A 0.2577 0.2516 pr 2.7e-04 t 766
~~~~

### 2026-12-23T10:39:18Z tool call: Bash (Queue a run that weighs the next operator class)

~~~~
cd WORK/h3; python3 - <<'E'
p='sdp/sos.py'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R("def family(R1=5,Ecs=((0,3),(1,2)),R2=2,quarts=(),EEs=(),TEs=(),ED0s=(),ED1s=(),EEcs=(),cccs=()):","def bysum(S): return {t for t in itertools.product(ball(S),repeat=3) if sum(map(n1,t))<=S} if S else set()\ndef family(R1=5,Ecs=((0,3),(1,2)),R2=2,quarts=(),EEs=(),TEs=(),ED0s=(),ED1s=(),EEcs=(),cccs=(),total=0):")
R("[Ec(*t) for t in tset(3,Ecs)]","[Ec(*t) for t in sorted(set(tset(3,Ecs))|bysum(total))]")
open(p,'w').write(s)
E
echo "\$PY -u sdp/weights.py \"('D4',dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,total=4),'n',2.3,450)\"" > jobs/43.sh; sed -i "s/S=Solver(B,Bm,Bb,gpu=gpu,big=250)/S=Solver(B,Bm,Bb,gpu=gpu,big=250,kkt=True,single=True)/" sdp/fam.py; sleep 45; date; grep RES logs/40.log | tail -1; ls jobs;  python3 cores.py status | grep "H3\|free"
~~~~

### 2026-12-23T10:40:06Z output

~~~~
Wed Dec 23 05:40:03 EST 2026
RES cert/p1/l_1.25.npz c(7/8) -1.282523 dual cost 1.1e-03 A 0.2596 0.2536 pr 2.0e-04 t 592
45.sh
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
~~~~

### 2026-12-23T10:40:11Z tool call: Bash (Extend the log and wait)

~~~~
cd WORK/h3; cat >> log.md <<'E'

10. **Larger set (Y)**: operators c†cc with all three sites within distance 3 and spread ≤ 2, or within distance 2 and spread ≤ 3, plus ccc, plus hopping-dressed pair and hopping operators; pruned by their weight in a preliminary dual solution (1858 of about 3000 symmetry-adapted operators, 106,000 independent moments). Unpruned, the set needs more than 4 GB.
11. **Two technical limits**: the exact checker stores at most six creation and six annihilation operators per monomial. Relations [H,A] with A = c†c†c†c†c†c† are left out for this reason. Terms without contraction cancel in commutators and are not generated.
12. **Solver**: the dense projector on the relations (106,000 × 926) was replaced by one sparse factorisation of the combined system; same result, less memory and time.
E
sleep 120; date; for j in 43 44; do tail -2 logs/$j.log | cut -c1-200; done
~~~~

### 2026-12-23T10:42:11Z output

~~~~
Wed Dec 23 05:42:11 EST 2026
union 1858
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9,
~~~~

### 2026-12-23T10:42:20Z tool call: Bash (See how integer matrix product states are made)

~~~~
cd WORK/h13; cat upper/make_exact.py; python - <<'E'
import numpy as np
for f in('density/strip16x4_n1.npz','density/strip16x4_n1-2.npz','upper/m84_int.npz','upper/m84_3e-4.npz'):
  z=np.load(f); print(f,{k:(z[k].shape,z[k].dtype.str,z[k].tolist() if z[k].shape==() else '') for k in z.files})
E
~~~~

### 2026-12-23T10:42:21Z output

~~~~
# integer state for check_upper_exact.py from a file of export_mps.py:  make_exact.py in.npz bits out.npz
import sys,zipfile,io,numpy as np
f,b,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; z=np.load(f); body=z['body'].astype(np.int64); body[body==-128]=z['big']; ex=z['exps'].astype(int); o=[]; p=q=0
for i,nl,jl,ns,js,nr,jr,r,c in z['rec'].astype(int).tolist():       # 1/sqrt(2j+1) of the Clebsch-Gordan coefficient goes into the matrix; the rest is an integer factor
  M=np.ldexp(body[p:p+r*c].reshape(r,c).astype(float),ex[q:q+c]); p+=r*c; q+=c; o.append(np.rint(M*2.0**b/(np.sqrt(jl+1) if ns==1 else 1)).astype(np.int64).ravel())
o=np.concatenate(o); assert abs(o).max()<2**15
with zipfile.ZipFile(out,'w',zipfile.ZIP_LZMA) as w:
  for k,a in dict(Lx=z['Lx'].astype(np.int64),Ly=z['Ly'].astype(np.int64),N=z['N'].astype(np.int64),rec=z['rec'],body=o.astype(np.int16)).items(): t=io.BytesIO(); np.save(t,a); w.writestr(k+'.npy',t.getvalue())
print(len(o),'integers, largest',abs(o).max())
density/strip16x4_n1.npz {'Lx': ((), '<i8', 16), 'Ly': ((), '<i8', 4), 'N': ((), '<i8', 64), 'rec': ((3970, 9), '<i2', ''), 'body': ((2597438,), '|i1', ''), 'big': ((7770,), '<i4', ''), 'exps': ((83613,), '|i1', '')}
density/strip16x4_n1-2.npz {'Lx': ((), '<i8', 16), 'Ly': ((), '<i8', 4), 'N': ((), '<i8', 32), 'rec': ((3413, 9), '<i2', ''), 'body': ((2858083,), '|i1', ''), 'big': ((11285,), '<i4', ''), 'exps': ((81268,), '|i1', '')}
upper/m84_int.npz {'Lx': ((), '<i8', 8), 'Ly': ((), '<i8', 4), 'N': ((), '<i8', 28), 'rec': ((1613, 9), '<i2', ''), 'body': ((1194419,), '<i2', '')}
upper/m84_3e-4.npz {'Lx': ((), '<i8', 8), 'Ly': ((), '<i8', 4), 'N': ((), '<i8', 28), 'rec': ((1613, 9), '<i2', ''), 'body': ((1194419,), '|i1', ''), 'big': ((3023,), '<i4', ''), 'exps': ((35258,), '|i1', '')}
~~~~

### 2026-12-23T10:42:24Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date; grep "RES\|seconds\|A<=" logs/43.log logs/44.log | cut -c1-260
~~~~

### 2026-12-23T10:42:25Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date; grep "RES\|seconds\|A<=" logs/43.log logs/44.log | cut -c1-260
~~~~

### 2026-12-23T10:42:26Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date; grep "RES\|seconds\|A<=" logs/43.log logs/44.log | cut -c1-260
~~~~

### 2026-12-23T10:45:18Z output

~~~~
Wed Dec 23 05:45:18 EST 2026
~~~~

### 2026-12-23T10:45:18Z output

~~~~
Wed Dec 23 05:45:18 EST 2026
~~~~

### 2026-12-23T10:45:18Z output

~~~~
Wed Dec 23 05:45:18 EST 2026
~~~~

### 2026-12-23T10:45:21Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 174; date; grep "RES\|seconds\|A<=" logs/43.log logs/44.log | cut -c1-260; ps -eo pid,etimes,rss,args | grep "sdp/" | grep -v grep | cut -c1-90
~~~~

### 2026-12-23T10:48:15Z output

~~~~
Wed Dec 23 05:48:15 EST 2026
[row withheld: process or commit list]
~~~~

### 2026-12-23T10:48:18Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 174; date; grep "RES\|seconds\|A<=" logs/43.log logs/44.log | cut -c1-260
~~~~

### 2026-12-23T10:48:19Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 170; date; grep "RES\|seconds\|A<=\|^ops" logs/43.log logs/44.log | cut -c1-360
~~~~

### 2026-12-23T10:50:07Z output

~~~~
Command was moved to the background (ID: bmq2m3qu3) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T10:50:07Z output

~~~~
Command was moved to the background (ID: b0vnieo6k) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T10:50:07Z message from the lead agent

~~~~
H3: e(7/8) <= -0.708408785 is now confirmed by the independent referee (four-site gates, double precision with a proved radius, about 1.0e-6 per site). Use it as the main input for the ceiling. Keep the results for -0.699353774 and for the exact value -0.678631374 as additional rows. The mu window may shrink as well: recompute it and drop certificates that fall outside, so that the remaining time goes to the interval with the largest ceiling. The referee has read proof.md line by line without finding an error that breaks it; one missing sentence: the program falls back to |mu| <= 100 when no density on one side is given, which holds because |mu| <= 4+U.
~~~~

### 2026-12-23T10:50:12Z tool call: Bash (Check progress and note the referee's correction)

~~~~
cd WORK/h3; date; grep "RES\|seconds\|A<=\|^ops" logs/43.log logs/44.log logs/45.log | cut -c1-360; ls jobs; cat > cert/p1/README.txt <<'E'
E
rm cert/p1/README.txt; cat > corrections.md <<'E'
Collected corrections for proof.md and check_ceiling.py (not applied while the referee reads them):
1. Section 7.1: if no density on one side of 7/8 is given, the program uses |mu| <= 100. This holds because |mu| <= 4+U (e is Lipschitz with this constant, Section 1).
E
~~~~

### 2026-12-23T10:50:13Z output

~~~~
Wed Dec 23 05:50:13 EST 2026
ugrep: warning: logs/45.log: No such file or directory
logs/44.log:seconds per iteration: A^T, solve, relations+A, split [0.0469 0.1723 0.0389 0.1878] L nnz 15376589 A nnz 5479091 rows (421652, 106096)
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
45.sh
~~~~

### 2026-12-23T10:50:16Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 175; date; grep "RES\|A<=\|^ops" logs/43.log logs/44.log | cut -c1-360
~~~~

### 2026-12-23T10:53:11Z output

~~~~
Wed Dec 23 05:53:11 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
~~~~

### 2026-12-23T10:53:12Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 175; date; grep "RES\|A<=\|^ops" logs/43.log logs/44.log | cut -c1-360;  ps -eo pid,etimes,rss,args | grep "sdp/" | grep -v grep | cut -c1-90; grep eigen logs/43.log
~~~~

### 2026-12-23T10:53:12Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T10:53:13Z message from the lead agent

~~~~
H3: two cores have just become free. You may use up to 4 cores in total through the ledger (18 GiB of memory is available on the machine; keep your total under 10 GiB). Start with the mu interval that has the largest ceiling. Give the cores back when the queue is empty.
~~~~

### 2026-12-23T10:53:27Z tool call: Bash (Start two more workers and split the side families)

~~~~
cd WORK/h3; date
echo '$PY -u sdp/prod2.py side l:1.25-1.75 l:0.75 l:2.25 l:0.75-1.25 l:1.75-2.25' > jobs/45.sh
echo '$PY -u sdp/prod2.py side r:1.75 r:1.25 r:1.25-1.75 r:0.75 r:2.25 r:0.75-1.25 r:1.75-2.25' > jobs/46.sh
echo '$PY -u sdp/prod2.py side l:0.25 l:3.15 r:0.25 r:3.15 l:0.25-0.75 l:2.25-3.15 r:0.25-0.75 r:2.25-3.15' > jobs/47.sh
[line removed: private text]
~~~~

### 2026-12-23T10:54:19Z output

~~~~
Wed Dec 23 05:53:31 EST 2026
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
47.sh
WORK/h3/logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
WORK/h3/logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
~~~~

### 2026-12-23T10:54:24Z tool call: Bash (Wait for the operator-class run)

~~~~
cd WORK/h3; sleep 150; date; grep "RES\|A<=\|^ops" logs/4[3-7].log | cut -c1-360; ls jobs; tail -2 logs/43.log | cut -c1-100
~~~~

### 2026-12-23T10:54:28Z output

~~~~
Command was moved to the background (ID: b2wba6u8l) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T10:54:28Z message from the lead agent

~~~~
H3, urgent: pause the queue. The referee checked cert/p1/a_1.75.npz (file of 05:29) with your checker and with separate code, in exact agreement: c = -1.33363035, nu = 2.516554, sum |r_M| b_M = 0.0674. The RES line in your log says c(7/8) = -1.267487, i.e. it leaves out the exact residual cost. With the exact c, A at density 7/8 is about 0.282 (e_up = -0.6855) and 0.276 (-0.69935), before the density average. logs/y6.log shows the same (sum |r_M| = 0.139). So the forecast 0.245 to 0.251 does not hold for the files as they are. Please confirm on that file first (about 1 minute).
Repair, instead of longer solver runs. The residual is spread over about 10^5 monomials, so remove it before rounding:
1. Project: add to the Gram matrices and multipliers the minimum-norm correction that makes all r_M = 0 in double precision (least squares on the affine constraints; the map monomial -> Gram entries is sparse, so A A^T is nearly diagonal; use conjugate gradients).
2. The corrected matrices have slightly negative eigenvalues of the size of the spectral norm of the correction per block, which is far below the 1-norm of r. Restore positivity by mixing with a strictly feasible interior point: X = (1-t) X_projected + t X_0, with X_0 satisfying the same affine constraints with its smallest eigenvalue well above zero (solve once with X >= eps I, or maximise the smallest eigenvalue). The cost is t times the difference of the values, not the 1-norm of the residual.
3. Then factor, round to 2^-30, and run the exact checker. The remaining residual should come from rounding only. Alternatively eliminate the residual by shifting a multiple of the identity in each block; compare the costs on one file.
Test it on a_1.75 and one small-set file. Every number you report from now on comes from the exact checker, not from the solver log. If the exact ceiling at mu = 1.75 with -0.708408785 is below 0.245 after the repair, continue the queue with the repair built in; send me that number first. If it is not, tell me what the best exact value is.
Two holes in the final evaluation to close: --lines accepts a hand-written lines file without certificates (A <= 0.00053), so its output must never be called ACCEPTED or valid; and a mu window of zero width gives A <= 0.00001 instead of an error. These two changes to check_ceiling.py are allowed now; tell the referee's folder nothing, I pass it on.
~~~~

### 2026-12-23T10:54:54Z tool call: Bash (Pause the queue and analyse the exact residual of the certificate)

~~~~
cd WORK/h3; pkill -STOP -f "sdp/prod2.py"; mkdir -p hold; mv jobs/*.sh hold/ 2>/dev/null; date; grep "RES\|A<=\|^ops" logs/4[3-7].log | cut -c1-300; ps -eo pid,stat,etimes,rss,args | grep "sdp/" | grep -v grep | cut -c1-120
cat > est/res.py <<'E'
# where does the residual of an exported certificate come from?
import numpy as np,json,sys; sys.path.insert(0,'cert'); import check_ceiling as cc
c=cc.certificate(sys.argv[1],8); r1,rn,fin=c['reduced']; one=2.**60; v=[(abs(float(x))/one,k,float(x)/one) for k,x in fin.items()]; v.sort(key=lambda t:-t[0]); print('sum',sum(t[0]*(1 if t[1][0]==t[1][1] else .5) for t in v)); buf=np.zeros(16,np.int64)
def mon(k):
  o=[]
  for t,a in((0,k[0]),(1,k[1])):
    n=cc.decode(a,buf); o+=[(t,int(x&1),int(x>>6),int((x>>1)&31)) for x in buf[:n]]
  return o
for a,k,x in v[:14]: print(f'{x:+.2e}',mon(k))
w=np.array([t[0] for t in v]); print('count above 1e-3,1e-4,1e-5,1e-6,1e-7:',[int((w>q).sum()) for q in(1e-3,1e-4,1e-5,1e-6,1e-7)],'sum of those above 1e-5',w[w>1e-5].sum())
import collections; C=collections.Counter()
for a,k,x in v: m=mon(k); C[sum(t[0]==0 for t in m),sum(t[0]==1 for t in m)]+=a
print(sorted(C.items(),key=lambda t:-t[1])[:12])
E
OMP_NUM_THREADS=1 python est/res.py cert/p1/a_1.75.npz
~~~~

### 2026-12-23T10:55:59Z output

~~~~
Wed Dec 23 05:54:55 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
[row withheld: process or commit list]
cert/p1/a_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 442 squares, 920 multipliers, 1852751 monomials, 106066 independent; r_1=-3.468250736 sum|r_m|b_m=6.736e-02; e - lambda F >= -1.33363035 + 2.516554 (n - 7/8)  t=58s
sum 0.0673639438188431
-1.30e-03 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 2), (1, 1, 0, 2), (1, 0, 1, 0)]
+6.51e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 2), (1, 0, 0, 1), (1, 0, 2, 2), (1, 1, 2, 2)]
+5.90e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (1, 0, 0, 1), (1, 0, 0, 2), (1, 1, 1, 0)]
+5.70e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 2, 2), (1, 0, 0, 1), (1, 1, 1, 2), (1, 0, 2, 2)]
+5.64e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (1, 0, 0, 1), (1, 0, 0, 2), (1, 1, 1, 2)]
+5.59e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0)]
-3.99e-04 [(0, 0, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (1, 0, 1, 0)]
+3.90e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 1, 1, 0)]
+3.88e-04 [(0, 0, 0, 0), (0, 0, 0, 1), (0, 1, 2, 2), (1, 0, 0, 1), (1, 0, 2, 1), (1, 1, 2, 1)]
-3.62e-04 [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 0, 0), (1, 1, 1, 0)]
+3.59e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (1, 0, 0, 1), (1, 0, 0, 2), (1, 1, 0, 3)]
-3.59e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 2, 2), (1, 0, 0, 1), (1, 0, 2, 2), (1, 1, 2, 3)]
+3.49e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 2, 2), (1, 0, 0, 1), (1, 0, 1, 2), (1, 1, 2, 2)]
+3.46e-04 [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (1, 0, 0, 1), (1, 1, 0, 2), (1, 0, 1, 2)]
count above 1e-3,1e-4,1e-5,1e-6,1e-7: [1, 153, 3168, 9225, 13196] sum of those above 1e-5 0.10633864044378237
[((3, 3), 0.06913007196671693), ((2, 4), 0.05177449590420527), ((2, 2), 0.0058134258984946716), ((1, 3), 0.004845025937755512), ((1, 5), 0.0019866918975738924), ((1, 1), 0.00043824949034331753), ((0, 4), 0.00017538428278501654), ((0, 2), 4.0364243684806636e-05), ((0, 6), 3.103126616438648e-06), ((3, 5), 7.744236168623353e-07), ((4, 4), 4.157528097122748e-07), ((2, 6), 4.1302169018209156e-08)]
~~~~

### 2026-12-23T10:56:12Z tool call: Bash (Bisect with the smaller pruned certificates)

~~~~
cd WORK/h3; for f in p0.995_1.6 p0.999_1.6; do OMP_NUM_THREADS=1 python est/res.py cert/t/$f.npz | head -8; done; grep RES logs/28.log; date
~~~~

### 2026-12-23T10:56:33Z output

~~~~
REJECTED: operator format
REJECTED: operator format
RES cert/t/p0.995_1.6.npz c(7/8) -1.310121 dual cost 2.5e-03 A 0.2603 0.2545 pr 2.4e-04 t 53
RES cert/t/p0.999_1.6.npz c(7/8) -1.300671 dual cost 2.2e-03 A 0.2563 0.2505 pr 2.5e-04 t 117
Wed Dec 23 05:56:33 EST 2026
~~~~

### 2026-12-23T10:56:50Z tool call: Bash (Bisect the residual with small operator sets)

~~~~
cd WORK/h3; cat > est/bis.py <<'E'
from grid import *
from test3 import Kset
import check_ceiling as cc
s=dict(R1=4,Ecs=((0,3),(1,2)),R2=2); os.makedirs('cert/t',exist_ok=True)
C=dict(s=(s,{}),sK=(s,Kset('H')),s22=(dict(s,Ecs=((0,3),(1,2),(2,1))),{}),s31=(dict(s,Ecs=((0,3),(1,2),(3,1))),{}),sc=(dict(s,cccs=((1,2),)),{}),sT=(dict(s,EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)),{}),B=(dict(s,Ecs=((0,3),(1,3))),{}))
for n in sys.argv[1].split(','):
  kw,K=C[n]; f=f'cert/t/{n}_1.5.npz'
  for x in(f,f[:-4]+'.sol.npz'):
    if os.path.exists(x): os.remove(x)
  G_=Grid(f'cert/t/{n}',kw,'6.5',None,K,single=True,kkt=True); G_.end('1.5',it=300,polish=((3.,90),)*4); c=cc.certificate(f,8); r1,rn,fin=c['reduced']; print('EXACT',n,float(c['c']),flush=True)
E
OMP_NUM_THREADS=1 PYTHONPATH=sdp:cert timeout 170 python est/bis.py s,sK,sc,sT,s22,s31,B | grep "RES\|EXACT\|sum|r_m\|Err" | cut -c1-330
~~~~

### 2026-12-23T10:57:59Z output

~~~~
RES cert/t/s_1.5.npz c(7/8) -1.344121 dual cost 2.0e-05 A 0.2866 0.2806 pr 4.7e-04 t 1
cert/t/s_1.5.npz: mu=3/2 lambda=6.500000; 10 blocks, 72 squares, 65 multipliers, 20525 monomials, 1200 independent; r_1=-3.585248564 sum|r_m|b_m=1.782e-05; e - lambda F >= -1.34411913 + 2.561311 (n - 7/8)  t=6s
EXACT s -1.344119131581496
RES cert/t/sK_1.5.npz c(7/8) -1.343424 dual cost 1.7e-05 A 0.2863 0.2803 pr 4.7e-04 t 2
cert/t/sK_1.5.npz: mu=3/2 lambda=6.500000; 12 blocks, 76 squares, 65 multipliers, 20525 monomials, 1200 independent; r_1=-3.576439967 sum|r_m|b_m=1.531e-05; e - lambda F >= -1.34342268 + 2.552037 (n - 7/8)  t=1s
EXACT sK -1.3434226820833737
RES cert/t/sc_1.5.npz c(7/8) -1.337269 dual cost 2.9e-05 A 0.2836 0.2776 pr 5.5e-04 t 2
cert/t/sc_1.5.npz: mu=3/2 lambda=6.500000; 9 blocks, 81 squares, 73 multipliers, 26523 monomials, 1639 independent; r_1=-3.582397680 sum|r_m|b_m=2.853e-05; e - lambda F >= -1.33726820 + 2.565895 (n - 7/8)  t=1s
EXACT sc -1.3372681973792881
RES cert/t/sT_1.5.npz c(7/8) -1.338475 dual cost 2.5e-05 A 0.2841 0.2781 pr 4.6e-04 t 2
cert/t/sT_1.5.npz: mu=3/2 lambda=6.500000; 12 blocks, 85 squares, 125 multipliers, 22522 monomials, 1316 independent; r_1=-3.573791675 sum|r_m|b_m=2.501e-05; e - lambda F >= -1.33847528 + 2.554676 (n - 7/8)  t=1s
EXACT sT -1.3384752782699474
RES cert/t/s22_1.5.npz c(7/8) -1.331293 dual cost 8.5e-05 A 0.2810 0.2750 pr 5.0e-04 t 5
cert/t/s22_1.5.npz: mu=3/2 lambda=6.500000; 8 blocks, 103 squares, 139 multipliers, 48430 monomials, 3163 independent; r_1=-3.618301172 sum|r_m|b_m=8.690e-05; e - lambda F >= -1.33129504 + 2.613821 (n - 7/8)  t=1s
EXACT s22 -1.3312950430568027
RES cert/t/s31_1.5.npz c(7/8) -1.330441 dual cost 9.8e-05 A 0.2806 0.2746 pr 4.9e-04 t 6
cert/t/s31_1.5.npz: mu=3/2 lambda=6.500000; 7 blocks, 112 squares, 177 multipliers, 58862 monomials, 3764 independent; r_1=-3.617376592 sum|r_m|b_m=9.966e-05; e - lambda F >= -1.33044254 + 2.613753 (n - 7/8)  t=1s
EXACT s31 -1.3304425420565718
RES cert/t/B_1.5.npz c(7/8) -1.326239 dual cost 1.5e-05 A 0.2788 0.2728 pr 4.6e-04 t 10
cert/t/B_1.5.npz: mu=3/2 lambda=6.500000; 9 blocks, 89 squares, 75 multipliers, 44550 monomials, 2202 independent; r_1=-3.556273397 sum|r_m|b_m=1.544e-05; e - lambda F >= -1.32623932 + 2.548628 (n - 7/8)  t=1s
EXACT B -1.3262393238926289
~~~~

### 2026-12-23T10:58:10Z tool call: Bash (Check how the generator defines the character per operator)

~~~~
cd WORK/h3; grep -n "charge\|q0\|ch\b\|B1" sdp/gen2.cpp | head -30; tail -5 logs/43.log | cut -c1-300
~~~~

### 2026-12-23T10:58:10Z output

~~~~
5:// chi is the character for the reference charge of the block (lowest charge in it); an operator of charge q0+2m gets chi(g) B1(g)^m.
19:static inline int B1(int g){return g<4?1:-1;}
34:    if(od){if(f)s=-s;s*=B1(g);}
56:    int q0=*min_element(q.begin(),q.end());
59:    for(int i=0;i<n;i++){Oa[i]=adjp(O[i]);if(kind)Pa[i]=adjp(P[i]);for(auto&c:chi){int x=c.second*(((q[i]-q0)/2)&1?B1(c.first):1);Poly r;for(auto&t:O[i])r.push_back({t.c*x,rot(c.first,t.m)});Og[i].push_back(r);if(kind){r.clear();for(auto&t:P[i])r.push_back({t.c*x,rot(c.first,t.m)});Pg[i].push_back(r);}}}
~~~~

### 2026-12-23T10:58:23Z tool call: Bash (Rewrite the block characters to the convention of the search and recheck exactly)

~~~~
cd WORK/h3; cat > est/patch.py <<'E'
# the search used the lowest charge of the block as reference charge, the export the lowest charge of the whole sector: rewrite the characters
import numpy as np,json,sys
q=lambda p:sum(1-2*o[0] for o in p[0][1])
f,out=sys.argv[1:3]; z=np.load(f); d={k:z[k] for k in z.files}; meta=json.loads(z['meta'].tobytes()); ops=json.loads(z['ops'].tobytes()); sec={}
for b in meta['blocks']: sec.setdefault((b['sector'],b['kind']),[]).append(b)
Q0={'h':{0:-3,1:-1},'s':{0:-2},'v':{0:-2}}
for b in meta['blocks']:
  qs=[q(ops[b['sector']][i]) for i in b['ops']]; q0=Q0[b['sector']][b['kind']]; w=((min(qs)-q0)//2)&1; print(b['sector'],b['kind'],b['irrep'],len(qs),'charges',sorted(set(qs)),'changed' if w and len(b['H'])==8 else '')
  if w: b['H']=[[g,c*(1 if g<4 else -1)] for g,c in b['H']]
d['meta']=np.frombuffer(json.dumps(meta,separators=(',',':')).encode(),np.uint8); np.savez_compressed(out,**d)
E
P=python; OMP_NUM_THREADS=1 $P est/patch.py cert/p1/a_1.75.npz cert/t/ap_1.75.npz; OMP_NUM_THREADS=1 $P -c "
import sys;sys.path.insert(0,'cert')
import check_ceiling as cc
c=cc.certificate('cert/t/ap_1.75.npz',8)
for e in(-.708408785,-.699353774,-.685484795,-.678631374): print(e,'A at density 7/8, mu 1.75:',(e-float(c['c']))/float(c['lam'])*8**.5)"; date
~~~~

### 2026-12-23T10:59:15Z output

~~~~
h 0 A1 421 charges [-3, -1, 1, 3] 
h 0 A2 94 charges [-3, -1, 1, 3] 
h 0 B1 427 charges [-3, -1, 1, 3] 
h 0 B2 93 charges [-1, 1, 3] changed
h 0 E 680 charges [-3, -1, 1, 3] 
s 0 A1 26 charges [-2, 0, 2] 
s 0 B1 21 charges [-2, 0, 2] 
v 0 B1 22 charges [-2, 0, 2] 
h 1 A1 11 charges [-1, 1] 
h 1 B1 11 charges [-1, 1] 
h 1 E 10 charges [-1, 1] 
cert/t/ap_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 442 squares, 920 multipliers, 1852751 monomials, 106066 independent; r_1=-3.468250736 sum|r_m|b_m=1.301e-03; e - lambda F >= -1.26757194 + 2.516549 (n - 7/8)  t=49s
-0.708408785 A at density 7/8, mu 1.75: 0.2431144184314548
-0.699353774 A at density 7/8, mu 1.75: 0.2470513797702475
-0.685484795 A at density 7/8, mu 1.75: 0.2530813706925697
-0.678631374 A at density 7/8, mu 1.75: 0.25606111897950945
Wed Dec 23 05:59:15 EST 2026
~~~~

### 2026-12-23T10:59:24Z tool call: Bash (Read the generator input format)

~~~~
cd WORK/h3; sed -n 1,12p sdp/gen2.cpp; sed -n 44,60p sdp/gen2.cpp | cut -c1-400; tail -4 logs/43.log | cut -c1-250; ls hold
~~~~

### 2026-12-23T10:59:24Z output

~~~~
// Moment matrices on the infinite square lattice for states that may break particle number but keep translations, spin rotations,
// complex conjugation and the d-wave twisted point group: c -> i c together with the exchange of the axes.
// stdin: nblocks; per block: kind(0 moment,1 ground-state condition) ng (g chi)*ng nops; per op: poly O  [kind 1: poly [H,O]]
//        poly = nterms, per term: coef k (type spin x y)*k with creations left of annihilations
// chi is the character for the reference charge of the block (lowest charge in it); an operator of charge q0+2m gets chi(g) B1(g)^m.
// entries i<=j.  kind 0: sum_g chi_j(g) w(O_i^+ g O_j).  kind 1: part 0: w(O_i^+ g O'_j)+w(O'_i^+ g O_j), part 1: w(O_i^+ g O_j)(q_i+q_j), the N part.
// output triplets block+part*100000,i,j,id,coef
#include <cstdio>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <cstdint>
  int pa[8],pb[8],nc=0;for(int i=0;i<la;i++)for(int j=0;j<kb;j++){const Op&x=a[ka+i],&y=b[j];if(x.s==y.s&&x.x==y.x&&x.y==y.y){pa[nc]=i;pb[nc++]=j;}}
  for(int mask=0;mask<1<<nc;mask++){int ca=0,cb=0,sq[16],p=0;for(int k=0;k<nc;k++)if(mask>>k&1){ca|=1<<pa[k];cb|=1<<pb[k];sq[p++]=pa[k];sq[p++]=la+pb[k];}
    Op m[18];int n=0;for(int i=0;i<ka;i++)m[n++]=a[i];for(int j=0;j<kb;j++)if(!(cb>>j&1)){sq[p++]=la+j;m[n++]=b[j];}
    for(int i=0;i<la;i++)if(!(ca>>i&1)){sq[p++]=i;m[n++]=a[ka+i];} for(int j=0;j<lb;j++)m[n++]=b[kb+j];
    int s=1;for(int i=0;i<p;i++)for(int j=0;j<i;j++)if(sq[j]>sq[i])s=-s;
    s*=sortm(m,n);if(!s)continue;auto r=canon(m,n);if(r.second)out[r.first]+=c*s*r.second;}}
static Mon adj(const Mon&m){Mon r(m.rbegin(),m.rend());for(auto&o:r)o.t^=1;return r;}
static Mon rot(int g,const Mon&m){Mon r=m;for(auto&o:r)o=act(g,o);return r;}
static bool readp(Poly&p){int nt;if(scanf("%d",&nt)!=1)return false;p.resize(nt);for(auto&t:p){int k;if(scanf("%d %d",&t.c,&k)!=2)return false;t.m.resize(k);for(auto&o:t.m){int a,s,x,y;if(scanf("%d %d %d %d",&a,&s,&x,&y)!=4)return false;o={(int8_t)a,(int8_t)s,(int8_t)x,(int8_t)y};}}return true;}
int main(int argc,char**argv){int nb;if(scanf("%d",&nb)!=1)return 1;FILE*f=fopen(argv[1],"wb");canon(nullptr,0);
  for(int b=0;b<nb;b++){int kind,ng;if(scanf("%d %d",&kind,&ng)!=2)return 1;vector<pair<int,int>> chi(ng);for(auto&c:chi)if(scanf("%d %d",&c.first,&c.second)!=2)return 1;int n;if(scanf("%d",&n)!=1)return 1;vector<Poly> O(n),P(n);vector<int> q(n);
    for(int i=0;i<n;i++){if(!readp(O[i]))return 1;if(kind&&!readp(P[i]))return 1;q[i]=0;for(auto&o:O[i][0].m)q[i]+=1-2*o.t;}
    int q0=*min_element(q.begin(),q.end());
    auto adjp=[](const Poly&p){Poly r;for(auto&t:p)r.push_back({t.c,adj(t.m)});return r;};
    vector<Poly> Oa(n),Pa(n);vector<vector<Poly>> Og(n),Pg(n);
    for(int i=0;i<n;i++){Oa[i]=adjp(O[i]);if(kind)Pa[i]=adjp(P[i]);for(auto&c:chi){int x=c.second*(((q[i]-q0)/2)&1?B1(c.first):1);Poly r;for(auto&t:O[i])r.push_back({t.c*x,rot(c.first,t.m)});Og[i].push_back(r);if(kind){r.clear();for(auto&t:P[i])r.push_back({t.c*x,rot(c.first,t.m)});Pg[i].push_back(r);}}}
    vector<int> buf;
47.sh
~~~~

### 2026-12-23T10:59:37Z tool call: Bash (Fix the generator convention, test the failing case, and resume the queue)

~~~~
cd WORK/h3; pkill -KILL -f "sdp/prod2.py side"; python3 - <<'E'
p='sdp/gen2.cpp'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('int n;if(scanf("%d",&n)!=1)return 1;vector<Poly> O(n)','int n,q0;if(scanf("%d %d",&n,&q0)!=2)return 1;vector<Poly> O(n)')
R("    int q0=*min_element(q.begin(),q.end());\n","")
R("ng (g chi)*ng nops; per op","ng (g chi)*ng nops q0; per op"); R("for the reference charge of the block (lowest charge in it)","for the reference charge q0")
open(p,'w').write(s)
p='sdp/sos.py'; s=open(p).read()
R("for g,c in IR[ir])+f' {len(r)}')","for g,c in IR[ir])+f' {len(r)} {q0}')")
open(p,'w').write(s)
E
g++ -O3 -march=native -std=c++17 -o sdp/gen2 sdp/gen2.cpp 2>&1 | grep -i error; pkill -CONT -f "sdp/prod2.py main"; rm -f cert/t/s_1.5*.npz
OMP_NUM_THREADS=1 PYTHONPATH=sdp:cert timeout 100 python - <<'E' 2>&1 | grep "EXACT\|RES"
from grid import *
import check_ceiling as cc
# pruned small set without the lowest charge in one block: the case that went wrong
kw=dict(R1=4,Ecs=((0,3),(1,2)),R2=2,cccs=((1,2),)); k=lambda nm,ir,kind,p: not(ir=='B2' and opch(p)==-3)
G_=Grid('cert/t/q',kw,'6.5',None,{},single=True,kkt=True,keep=k)
for x in('cert/t/q_1.5.npz','cert/t/q_1.5.sol.npz'):
  if os.path.exists(x): os.remove(x)
G_.end('1.5',it=300,polish=((3.,90),)*4); print('EXACT',float(cc.certificate('cert/t/q_1.5.npz',8)['c']))
E
mv hold/47.sh jobs/47.sh; cp done/45.sh done/46.sh jobs/; sleep 5; ls jobs; python3 cores.py status | grep "H3\|free"; ps -eo pid,stat,etimes,args | grep "sdp/" | grep -v grep | cut -c1-120; tail -3 logs/43.log | cut -c1-200
~~~~

### 2026-12-23T10:59:42Z tool call: SendMessage

~~~~
H3: the exact checker now gives A <= 0.24311 at mu = 1.75 with e_up = -0.708408785, so I am continuing the queue. This number holds if all components have density 7/8; it does not yet include the interpolation in mu or the average over densities.
I confirmed the referee's finding on a_1.75.npz: c = -1.33363035, sum |r_M| b_M = 0.0674.
**Cause:** an export error of mine, not a spread-out residual. After pruning, one block (irrep B2) no longer contains operators of the lowest charge. The search counted the character from the lowest charge in the block, the export from the lowest charge of the whole sector, so the file described another block than the one that was solved. The checker was right.
**Repair:** with the character of that one block rewritten, the same matrices give c = -1.26757194, sum |r_M| b_M = 0.0013; the solver log had said -1.267487. No projection or interior point is needed.
| e_up(7/8) | A at mu = 1.75, density 7/8, exact |
|---|---|
| -0.708408785 | 0.24311 |
| -0.699353774 | 0.24705 |
| -0.685484795 | 0.25308 |
| -0.678631374 (exact arithmetic) | 0.25606 |
The generator now takes the reference charge explicitly. Seven small-set files agree with the solver to 1e-5 or better. The files made before the fix (p1/a_1.75, a_1.25, a_1.25_1.75, l_1.75, l_1.25) will be rewritten and rechecked; please tell the referee not to use them until then.
From now on I report only numbers from the exact checker, and each worker's first file is checked before the rest runs. I will also close the two holes in the final evaluation (hand-written lines file, window of zero width) and tell you when check_ceiling.py has changed.
~~~~

### 2026-12-23T11:00:11Z output

~~~~
RES cert/t/q_1.5.npz c(7/8) -1.337284 dual cost 3.0e-05 A 0.2836 0.2776 pr 5.5e-04 t 3
EXACT -1.3372823574600223
47.sh
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
[row withheld: process or commit list]
~~~~

### 2026-12-23T11:00:11Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T11:00:24Z tool call: Bash (Close the two holes in the checker and rewrite the old files)

~~~~
cd WORK/h3; cp cert/check_ceiling.py est/check_ceiling_before.py; python3 - <<'E'
p='cert/check_ceiling.py'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("  if not lo<=hi: fail('contradictory energy bounds')\n","  if not lo<hi: fail('the window of chemical potentials is empty or a point: contradictory energy bounds')\n")
R("  A=upward(ceiling(fams,eup,elo))\n","""  A=upward(ceiling(fams,eup,elo))
  if len(arg)>2 and arg[1]=='--lines':
    print(f'RE-EVALUATION ONLY, no certificate was read: the inequalities in {arg[2]} would give A <= {float(A)}.  They count only if this program wrote the file from certificates (--save).'); sys.exit()
""")
R("check_ceiling.py inputs.json --lines lines.json (other energies, no new check)","check_ceiling.py inputs.json --lines lines.json (other energies; arithmetic only, never a check)")
open(p,'w').write(s)
s=open('est/patch.py').read()
s=s.replace("f,out=sys.argv[1:3]; z=np.load(f);","import os\nf,out=sys.argv[1:3]; L='cert/p1/rewritten.txt'\nif out.startswith('cert/p1') and os.path.exists(L) and f in open(L).read().split(): sys.exit('already rewritten '+f)\nz=np.load(f);")
s=s.replace("print(b['sector'],b['kind'],b['irrep'],len(qs),'charges',sorted(set(qs)),'changed' if w and len(b['H'])==8 else '')","w and print(f,b['sector'],b['kind'],b['irrep'],'charges',sorted(set(qs)),'character rewritten')")
s+="\nif out.startswith('cert/p1'): open(L,'a').write(f+'\\n')\n"
open('est/patch.py','w').write(s)
E
diff est/check_ceiling_before.py cert/check_ceiling.py; P=python; export OMP_NUM_THREADS=1; for m in a_1.75 a_1.25 a_1.25_1.75 l_1.75 l_1.25; do $P est/patch.py cert/p1/$m.npz cert/p1/$m.npz; done; cat cert/p1/rewritten.txt; $P est/patch.py cert/p1/a_1.75.npz cert/p1/a_1.75.npz; $P cert/check_ceiling.py cert/w1/rot.json --lines cert/w1/lines2.json | tail -2; $P - <<'E'
import json; w=json.load(open('cert/w1/rot.json')); w['e_upper']=[['7/8','-0.85250429'],['1','-0.85250429'],['1/2','-0.85250429']]; json.dump(w,open('cert/t/zero.json','w'))
E
$P cert/check_ceiling.py cert/t/zero.json --lines cert/w1/lines2.json | tail -2
~~~~

### 2026-12-23T11:00:29Z output

~~~~
4c4
< usage: check_ceiling.py inputs.json [--save lines.json]      check_ceiling.py inputs.json --lines lines.json (other energies, no new check)
---
> usage: check_ceiling.py inputs.json [--save lines.json]      check_ceiling.py inputs.json --lines lines.json (other energies; arithmetic only, never a check)
373c373
<   if not lo<=hi: fail('contradictory energy bounds')
---
>   if not lo<hi: fail('the window of chemical potentials is empty or a point: contradictory energy bounds')
425a426,427
>   if len(arg)>2 and arg[1]=='--lines':
>     print(f'RE-EVALUATION ONLY, no certificate was read: the inequalities in {arg[2]} would give A <= {float(A)}.  They count only if this program wrote the file from certificates (--save).'); sys.exit()
cert/p1/a_1.75.npz h 0 B2 charges [-1, 1, 3] character rewritten
cert/p1/a_1.25.npz h 0 B2 charges [-1, 1, 3] character rewritten
cert/p1/a_1.25_1.75.npz h 0 B2 charges [-1, 1, 3] character rewritten
cert/p1/l_1.75.npz h 0 B2 charges [-1, 1, 3] character rewritten
cert/p1/l_1.25.npz h 0 B2 charges [-1, 1, 3] character rewritten
cert/p1/a_1.75.npz
cert/p1/a_1.25.npz
cert/p1/a_1.25_1.75.npz
cert/p1/l_1.75.npz
cert/p1/l_1.25.npz
already rewritten cert/p1/a_1.75.npz
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22191 in general
RE-EVALUATION ONLY, no certificate was read: the inequalities in cert/w1/lines2.json would give A <= 0.28341.  They count only if this program wrote the file from certificates (--save).
REJECTED: the window of chemical potentials is empty or a point: contradictory energy bounds
~~~~

### 2026-12-23T11:00:36Z tool call: Bash (Exact check of the three main certificates for the critical interval)

~~~~
cd WORK/h3; P=python; cat > est/one.py <<'E'
import sys; sys.path.insert(0,'cert'); import check_ceiling as cc
f=sys.argv[1:]; c=[cc.certificate(x,8) for x in f[:2]]; m=cc.certificate(f[2],8,tuple(c)) if len(f)>2 else None
for n,x in zip(f,c+[m]):
  mu=float(x['mu']) if x is not m else float(c[0]['mu']+c[1]['mu'])/2
  print('EXACT',n,'nu %.4f'%float(x['nu']),' '.join(f'{(e-float(x["c"]))/float(x["lam"])*8**.5:.5f}' for e in(-.708408785,-.699353774,-.685484795,-.678631374)),flush=True)
E
(OMP_NUM_THREADS=1 nohup $P est/one.py cert/p1/a_1.25.npz cert/p1/a_1.75.npz cert/p1/a_1.25_1.75.npz > logs/one_a.log 2>&1 &) ; sleep 165; grep EXACT logs/one_a.log; date; grep "RES" logs/4[4-7].log | tail -4| cut -c1-200; tail -2 logs/43.log | cut -c1-300
~~~~

### 2026-12-23T11:03:21Z output

~~~~
Wed Dec 23 06:03:21 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
~~~~

### 2026-12-23T11:03:26Z tool call: Bash (Read the exact values)

~~~~
cd WORK/h3; sleep 100; cat logs/one_a.log | grep "EXACT\|Err\|REJ"; date; grep "RES" logs/4[4-7].log | tail -4| cut -c1-200; cat logs/43.log | cut -c1-300 | tail -3; ps -eo pid,stat,etimes,time,rss,args | grep "sdp/\|one.py" | grep -v grep | cut -c1-120
~~~~

### 2026-12-23T11:03:35Z output

~~~~
Command was moved to the background (ID: byimqmczg) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T11:03:35Z message from the lead agent

~~~~
H3: very good diagnosis. The referee looked at the rewritten p1 files (06:00) and found something that helps you: the certificates are valid, but the solved problem contains one one-dimensional sector twice and leaves another out. In new/a_1.75, a_1.25_1.75 and l_1.75 block 3 (label B2) has the character (1,-1,-1,1,1,-1,-1,1), the same as block 1 (A2); 78 of its 93 vectors are identical to A2 vectors and 3 vanish. The sector (1,-1,-1,1,-1,1,1,-1) has no block. The small file s_1.6.npz has all four sectors once. Probable cause (not checked in your search code): the reference charge of the pruned B2 block differs from that of the other three blocks.
So: 1. correct the search, so that every sector occurs once, with the character taken from one common reference charge, and print the characters of all blocks for the odd and the even sector to check it. 2. Solve mu = 1.75 again with the corrected problem (10 to 13 minutes; warm start from the present solution for the unchanged blocks) and compare the exact value with 0.24311. 3. If it is better by more than 0.0005, restart the queue with the corrected problem and use the files already made only as a fallback; if not, continue the present queue. Meanwhile let the other cores go on with the present queue only for points that you would need as a fallback.
Send me the new exact value at mu = 1.75 and then the forecast of the final ceiling, with interpolation and density average estimated from exact numbers.
~~~~

### 2026-12-23T11:03:45Z tool call: Bash (Restart the main family with the corrected sectors and print characters)

~~~~
cd WORK/h3; pkill -f "sdp/prod2.py main"; mkdir -p cert/p2; cp cert/p1/a_1.75.sol.npz cert/p2/a_1.74.sol.npz
cat > jobs/44b.sh <<'E'
PDIR=cert/p2 $PY -u sdp/prod2.py main a:1.75 a:1.25 a:1.25-1.75 a:0.75 a:2.25 a:0.75-1.25 a:1.75-2.25 a:0.25 a:3.15 a:0.25-0.75 a:2.25-3.15
E
date; ls jobs; cat logs/one_a.log | grep "EXACT\|Err\|REJ"; grep "RES" logs/4[4-7].log | tail -4| cut -c1-200; cat logs/43.log | cut -c1-300 | tail -3; ps -eo pid,stat,etimes,time,rss,args | grep "sdp/\|one.py" | grep -v grep | cut -c1-120
cat > est/chars.py <<'E'
import numpy as np,json,sys
q=lambda p:sum(1-2*o[0] for o in p[0][1])
for f in sys.argv[1:]:
  z=np.load(f); meta=json.loads(z['meta'].tobytes()); ops=json.loads(z['ops'].tobytes()); print(f)
  for b in meta['blocks']:
    # character for operators of charge -1 (odd) or 0 (even)
    q1=q(ops[b['sector']][b['ops'][0]]); r=-1 if q1%2 else 0; s=((q1-r)//2)&1; print('  ',b['sector'],'kind',b['kind'],b['irrep'],len(b['ops']),'character at charge',r,[c*(1 if g<4 or not s else -1) for g,c in b['H']])
E
python est/chars.py cert/p1/a_1.75.npz cert/w1/a_1.75.npz cert/t/q_1.5.npz
~~~~

### 2026-12-23T11:03:46Z output

~~~~
Wed Dec 23 06:03:45 EST 2026
44b.sh
47.sh
EXACT cert/p1/a_1.25.npz nu 2.6432 0.24251 0.24645 0.25248 0.25546
EXACT cert/p1/a_1.75.npz nu 2.5165 0.24311 0.24705 0.25308 0.25606
EXACT cert/p1/a_1.25_1.75.npz nu 2.6037 0.24595 0.24989 0.25592 0.25890
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
[row withheld: process or commit list]
cert/p1/a_1.75.npz
   h kind 0 A1 421 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
   h kind 0 A2 94 character at charge -1 [1, -1, -1, 1, 1, -1, -1, 1]
   h kind 0 B1 427 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 0 B2 93 character at charge -1 [1, -1, -1, 1, 1, -1, -1, 1]
   h kind 0 E 680 character at charge -1 [1, -1, 1, -1]
   s kind 0 A1 26 character at charge 0 [1, 1, 1, 1, -1, -1, -1, -1]
   s kind 0 B1 21 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   v kind 0 B1 22 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 1 A1 11 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 1 B1 11 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
   h kind 1 E 10 character at charge -1 [1, -1, 1, -1]
cert/w1/a_1.75.npz
   h kind 0 A1 61 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 0 A2 21 character at charge -1 [1, -1, -1, 1, -1, 1, 1, -1]
   h kind 0 B1 61 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
   h kind 0 B2 21 character at charge -1 [1, -1, -1, 1, 1, -1, -1, 1]
   h kind 0 E 80 character at charge -1 [1, -1, 1, -1]
   s kind 0 A1 21 character at charge 0 [1, 1, 1, 1, -1, -1, -1, -1]
   s kind 0 B1 19 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   s kind 0 B2 5 character at charge 0 [1, -1, -1, 1, -1, 1, 1, -1]
   s kind 0 E 20 character at charge 0 [1, -1, 1, -1]
   v kind 0 A1 13 character at charge 0 [1, 1, 1, 1, -1, -1, -1, -1]
   v kind 0 B1 16 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   v kind 0 E 20 character at charge 0 [1, -1, 1, -1]
   h kind 1 A1 12 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 1 B1 12 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
cert/t/q_1.5.npz
   h kind 0 A1 73 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
   h kind 0 A2 25 character at charge -1 [1, -1, -1, 1, 1, -1, -1, 1]
   h kind 0 B1 73 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 0 B2 23 character at charge -1 [1, -1, -1, 1, -1, 1, 1, -1]
   h kind 0 E 96 character at charge -1 [1, -1, 1, -1]
   s kind 0 A1 21 character at charge 0 [1, 1, 1, 1, -1, -1, -1, -1]
   s kind 0 A2 3 character at charge 0 [1, -1, -1, 1, 1, -1, -1, 1]
   s kind 0 B1 19 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   s kind 0 B2 5 character at charge 0 [1, -1, -1, 1, -1, 1, 1, -1]
   s kind 0 E 20 character at charge 0 [1, -1, 1, -1]
~~~~

### 2026-12-23T11:03:52Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date; grep "RES" logs/4[4-7]*.log | tail -5| cut -c1-200; tail -2 logs/43.log | cut -c1-300
~~~~

### 2026-12-23T11:06:44Z output

~~~~
Wed Dec 23 06:06:44 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
~~~~

### 2026-12-23T10:43:10Z context limit reached

~~~~
The harness replaced the earlier conversation by a summary (left out here).
~~~~

### 2026-12-23T11:06:47Z tool call: Bash (Check queue state and output folder handling)

~~~~
cd WORK/h3; date; ls jobs done | tail -8; grep -n "PDIR\|cert/p" sdp/prod2.py | head; ls -la cert/p1 cert/p2 | cut -c20-120; tail -c 400 logs/44b.log; echo; tail -c 300 logs/45.log; echo; tail -c 300 logs/46.log; echo; tail -c 200 logs/43.log; ps -eo pid,stat,etimes,time,rss,args | grep "sdp/" | grep -v grep | cut -c1-120; free -m | head -2
~~~~

### 2026-12-23T11:06:48Z output

~~~~
Wed Dec 23 06:06:47 EST 2026
43.sh
44.sh
44b.sh
45.sh
46.sh

jobs:
47.sh
3:GR=['0.25','0.75','1.25','1.5','1.75','2.25','3.15']; LAMP=str(Fr(23,10)*Fr(28284271,10**7)); DIR=os.environ.get('PDIR','cert/p1')


o USER     240 Dec 23 06:00 .
o USER     520 Dec 23 06:03 ..
o USER  790476 Dec 23 06:00 a_1.25.npz
o USER 7603818 Dec 23 05:48 a_1.25.sol.npz
o USER  773484 Dec 23 06:00 a_1.25_1.75.npz
o USER  782970 Dec 23 06:00 a_1.75.npz
o USER 7603818 Dec 23 05:29 a_1.75.sol.npz
o USER  779793 Dec 23 06:00 l_1.25.npz
o USER 7600834 Dec 23 05:39 l_1.25.sol.npz
o USER  776557 Dec 23 06:00 l_1.75.npz
o USER 7600834 Dec 23 05:29 l_1.75.sol.npz
o USER     100 Dec 23 06:00 rewritten.txt



o USER      60 Dec 23 06:03 .
o USER     520 Dec 23 06:03 ..
o USER 7603818 Dec 23 06:03 a_1.74.sol.npz
kept 1467 of 2117 sdp/X1.pkl
kept 1105 of 2025 sdp/W32.pkl
union 1858
monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('h', 'B2', 93, 0), ('h', 'E', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9, 0), ('v', 'B1', 22, 0), ('h', 'A1', 11, 1), ('h', 'B1', 11, 1), ('h', 'E', 10, 1)] gen 27s total 28s

', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9, 0), ('v', 'B1', 22, 0)] gen 24s total 26s
stationarity relations 926 neutral 377 skipped 83622
stationarity relations 926 neutral 377 skipped 83622
relations 926 after peeling 926 free moments left in them 0
setup 267.56332445144653

', 680, 0), ('s', 'A1', 26, 0), ('s', 'B1', 21, 0), ('v', 'A1', 9, 0), ('v', 'B1', 22, 0)] gen 29s total 33s
stationarity relations 926 neutral 377 skipped 83622
stationarity relations 926 neutral 377 skipped 83622
relations 926 after peeling 926 free moments left in them 0
setup 272.89630365371704

[row withheld: process or commit list]
               total        used        free      shared  buff/cache   available
Mem:           52201       32713        5129       10962       25882       19488
~~~~

### 2026-12-23T11:06:53Z tool call: Bash (Read the energy inputs and h13 bounds)

~~~~
cd WORK/; cat h3/cert/w1/rot.json | head -c 1800; echo; ls h13 h13/upper h13/density | head -80; python3 -c "
import json;print(json.dumps(json.load(open('h13/bounds.json')),indent=0)[:3000])"
~~~~

### 2026-12-23T11:06:54Z tool call: Bash (Re-read the ceiling part of the checker and the driver)

~~~~
cd WORK/h3; sed -n 330,440p cert/check_ceiling.py; cat sdp/prod2.py
~~~~

### 2026-12-23T11:06:54Z output

~~~~
{
 "U": 8,
 "e_upper": [
  [
   "7/8",
   "-0.699353774"
  ],
  [
   "1",
   "-0.480266022"
  ],
  [
   "15/16",
   "-0.588554295"
  ],
  [
   "13/16",
   "-0.784791268"
  ],
  [
   "3/4",
   "-0.868774470"
  ],
  [
   "1/2",
   "-0.966147961"
  ]
 ],
 "e_lower": "-0.85250429",
 "families": [
  {
   "ends": [
    "cert/w1/a_0.25.npz",
    "cert/w1/a_0.75.npz",
    "cert/w1/a_1.25.npz",
    "cert/w1/a_1.75.npz",
    "cert/w1/a_2.25.npz",
    "cert/w1/a_2.75.npz",
    "cert/w1/a_3.25.npz"
   ],
   "middles": [
    "cert/w1/a_0.25_0.75.npz",
    "cert/w1/a_0.75_1.25.npz",
    "cert/w1/a_1.25_1.75.npz",
    "cert/w1/a_1.75_2.25.npz",
    "cert/w1/a_2.25_2.75.npz",
    "cert/w1/a_2.75_3.25.npz"
   ]
  },
  {
   "ends": [
    "cert/w1/l_0.25.npz",
    "cert/w1/l_0.75.npz",
    "cert/w1/l_1.25.npz",
    "cert/w1/l_1.75.npz",
    "cert/w1/l_2.25.npz",
    "cert/w1/l_2.75.npz",
    "cert/w1/l_3.25.npz"
   ],
   "middles": [
    "cert/w1/l_0.25_0.75.npz",
    "cert/w1/l_0.75_1.25.npz",
    "cert/w1/l_1.25_1.75.npz",
    "cert/w1/l_1.75_2.25.npz",
    "cert/w1/l_2.25_2.75.npz",
    "cert/w1/l_2.75_3.25.npz"
   ]
  },
  {
   "ends": [
    "cert/w1/r_0.25.npz",
    "cert/w1/r_0.75.npz",
    "cert/w1/r_1.25.npz",
    "cert/w1/r_1.75.npz",
    "cert/w1/r_2.25.npz",
    "cert/w1/r_2.75.npz",
    "cert/w1/r_3.25.npz"
   ],
   "middles": [
    "cert/w1/r_0.25_0.75.npz",
    "cert/w1/r_0.75_1.25.npz",
    "cert/w1/r_1.25_1.75.npz",
    "cert/w1/r_1.75_2.25.npz",
    "cert/w1/r_2.25_2.75.npz",
    "cert/w1/r_2.75_3.25.npz"
   ]
  }
 ]
}
h13:
README.md
and22.log
and23.log
and23.npy
and24.log
and24.npy
and33.npy
and34.log
and34.npy
and34b.log
anderson.py
anderson2.py
bounds.json
bounds_density.json
check_output.txt
density
dmrg.py
dress
h3.py
h3_22.log
h3_23.log
h3_33.log
h6free.py
log.md
lower
lti.py
package_files.txt
proof.md
proof_gates4.md
ref
release
run
s44.log
s84.log
sdp
strip.py
test_reject.py
upper
wulff.py

h13/density:
make_table.py
strip16x4_n1-2.npz
strip16x4_n1.npz
strip16x4_n13-16.npz
strip16x4_n15-16.npz
strip16x4_n3-4.npz

h13/upper:
check_upper.py
check_upper_exact.py
check_upper_gates4.py
check_upper_seam.py
export_mps.py
m23.npz
m23_int.npz
m324_C400_2e-4.npz
m324_C600_3e-4.npz
m42.npz
m42_int.npz
m84.npz
m84_1e-4.npz
m84_1e-5.npz
m84_3e-4.npz
m84_int.npz
make_exact.py
test_exact.py
test_gates4.log
test_gates4.py
test_seam.log
test_seam.py
test_upper.py
tile_init.py
up.log
up.sh
x324_C400_1.4e-4.npz
x324_C400_2e-4.npz
x324_C600_1.4e-4.npz
x324_C600_2e-4.npz
{
"quantity": "ground-state energy per site e(7/8), square-lattice Hubbard model, t=1, U=8, t'=0, infinite lattice, no chemical-potential term",
"e_upper": "-0.699353774",
"e_upper_certificate": "upper/x324_C600_1.4e-4.npz",
"e_upper_checker": "python upper/check_upper_seam.py upper/x324_C600_1.4e-4.npz 17 200",
"e_upper_plain": "-0.685484795",
"e_upper_plain_certificate": "upper/x324_C600_1.4e-4.npz",
"e_upper_plain_checker": "python upper/check_upper.py upper/x324_C600_1.4e-4.npz",
"e_upper_exact": "-339315687/500000000",
"e_upper_exact_float": -0.678631374,
"e_upper_exact_certificate": "upper/m84_int.npz",
"e_upper_exact_checker": "python upper/check_upper_exact.py upper/m84_int.npz 9 100",
"e_lower": "-85250429/100000000",
"e_lower_float": -0.85250429,
"e_lower_certificate": "lower/sos_cert.npz",
"e_lower_checker": "python lower/check_sos.py lower/sos_cert.npz",
"e_lower_cluster_3x3": "-8113467/8388608",
"e_lower_cluster_3x3_float": -0.96720064,
"e_lower_cluster_certificate": "lower/c33.json",
"e_lower_cluster_checker": "python lower/check_lower.py lower/c33.json"
}
~~~~

### 2026-12-23T11:06:54Z output

~~~~
        if not Q[i-k]&1: continue
        Q1[i-k]^=1
      x,y=np.array(P1+[0],np.int64),np.array(Q1+[0],np.int64)
      if not sort_sign(x,k)*sort_sign(y,l): continue
      e=encode(x,k,y,l)
      if e in seen: continue
      seen.add(e); r={}
      for j in range(k):
        if P1[j]&1: P2=P1[:];P2[j]^=1; q,s=can(P2,Q1); r[q]=r.get(q,0)+s
      for j in range(l):
        if not Q1[j]&1: Q2=Q1[:];Q2[j]^=1; q,s=can(P1,Q2); r[q]=r.get(q,0)-s
      r={q:v for q,v in r.items() if v and q is not None}
      for q in r:
        if q not in known: known.add(q); todo.append(q)
      if r: rel.append(r)
  piv={}
  def reduce(r):
    r={k:F(v) for k,v in r.items()}; o={}
    while r:
      k=max(r); f=r.pop(k)
      if k in piv:
        for a,b in piv[k].items():
          t=r.get(a,0)+f*b
          if t: r[a]=t
          else: r.pop(a,None)
      elif f: o[k]=o.get(k,0)+f
    return o
  for r in rel:
    r=reduce(r)
    if r: k=max(r); f=r.pop(k); piv[k]={a:-b/f for a,b in r.items()}
  final={}
  for k,v in res.items():
    for a,b in reduce({k:v}).items(): final[a]=final.get(a,F(0))+b
  d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
  r1=F(final.pop((1,1),0))/one; nu=F(final.pop(en[0],0))/one/2; l1=sum(abs(v)*(1 if k[0]==k[1] else F(1,2)) for k,v in final.items())/one; c=r1-l1+nu*N0
  print(f'{name}: mu={mu} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={float(r1):.9f} sum|r_m|b_m={float(l1):.3e}; e - lambda F >= {float(c):.8f} + {float(nu):.6f} (n - 7/8)  t={time.time()-t0:.0f}s',flush=True)
  return dict(mu=mu,lam=lam,c=c,nu=nu,C={k:v for k,v in C.items() if v},H={k:v for k,v in H.items() if v},name=name,reduced=(r1,2*nu,final))
def window(eup,elo):
  """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8)"""
  return max([F(-100)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(100)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
def ceiling(fams,eup,elo,pieces=8,verbose=True):
  """fams: list of families, a family is a list of intervals (mu_1,mu_2,lambda,[(c_1,nu_1),(c_m,nu_m),(c_2,nu_2)]).  Returns an upper bound of mean(F^2)"""
  lo,hi=window(eup,elo)
  if not lo<hi: fail('the window of chemical potentials is empty or a point: contradictory energy bounds')
  if verbose: print(f'window of chemical potentials [{float(lo):.4f},{float(hi):.4f}]')
  grid=sorted({lo,hi}|{m for f in fams for i in f for m in i[:2] if lo<m<hi}); worst=F(0)
  for a0,b0 in zip(grid,grid[1:]):
    act=[i for f in fams for i in f if i[0]<=a0 and b0<=i[1]]; w0=F(0); at=F(0)
    if not act: fail(f'no certificate covers [{float(a
[... 3926 characters omitted ...]
e()-T0:.0f}s')
# production by task list: prod2.py main|side fam:mu fam:mu1-mu2 ...    skips finished ones, warm start from the nearest finished end
from sets import *; import glob
GR=['0.25','0.75','1.25','1.5','1.75','2.25','3.15']; LAMP=str(Fr(23,10)*Fr(28284271,10**7)); DIR=os.environ.get('PDIR','cert/p1')
NU=dict(l=dict(zip(GR,['1.25','1.5','2','2','2','2','1.25'])),r=dict(zip(GR,['5','5','4.25','4','3.75','3.25','3'])))
if __name__=='__main__':
  main=sys.argv[1]=='main'; kp=pruned([('sdp/X1.pkl',1.5e-5),('sdp/W32.pkl',3e-5)]); t0=time.time(); G_=Grid(f'{DIR}/a' if main else f'{DIR}/l',Y,LAMP,None if main else (lambda m:NU['l'][m]),Kset('H') if main else {},keep=kp,single=True,kkt=True); print('setup',time.time()-t0,flush=True)
  for t in sys.argv[2:]:
    fam,m=t.split(':'); G_.pre=f'{DIR}/{fam}'
    if not main: G_.nu=lambda x,f=fam:NU[f][x]
    if '-' in m: G_.middle(*m.split('-'),it=350,polish=((3.,90),)*4); continue
    if os.path.exists(f'{G_.pre}_{m}.sol.npz'): continue
    c=sorted((abs(float(f.split('_')[-1][:-8])-float(m)),f) for f in glob.glob(f'{G_.pre}_*.sol.npz')); G_.warm=G_.load(c[0][1])[:3] if c else None
    if G_.warm is None and fam=='r' and glob.glob(f'{DIR}/l_*.sol.npz'): G_.warm=G_.load(sorted(glob.glob(f'{DIR}/l_*.sol.npz'))[-1])[:3]
    G_.end(m,it=380,first=600,polish=((3.,90),)*4)
~~~~

### 2026-12-23T11:07:12Z tool call: Bash (Re-evaluate the small-set family per interval for the three energies)

~~~~
cd WORK/h3; P=python; export OMP_NUM_THREADS=1; mkdir -p cert/in; $P - <<'E'
import json
w=json.load(open('cert/w1/rot.json'))
for n,e in(('gates4','-0.708408785'),('seam','-0.699353774'),('exact78','-0.678631374')):
  v=dict(w,e_upper=[['7/8',e]]+w['e_upper'][1:]); json.dump(v,open(f'cert/in/w1_{n}.json','w'))
E
for n in gates4 seam exact78; do echo $n; $P cert/check_ceiling.py cert/in/w1_$n.json --lines cert/w1/lines2.json; done; ls est sdp cert; cat sdp/sets.py | cut -c1-400; grep "RES" logs/4[4-7]*.log | tail -5| cut -c1-200
~~~~

### 2026-12-23T11:07:12Z tool call: Bash (Re-read the grid class and the line evaluation helper)

~~~~
cd WORK/h3; cat sdp/grid.py; cat sdp/test3.py | head -40; cat est/env.py
~~~~

### 2026-12-23T11:07:16Z output

~~~~
gates4
window of chemical potentials [0.3030,2.9779]
mu in [0.3030,0.7500]: 3 families; A <= 0.23667 if all components have density 7/8, A <= 0.25708 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27228 if all components have density 7/8, A <= 0.27850 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.27555 if all components have density 7/8, A <= 0.28044 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.27376 if all components have density 7/8, A <= 0.27449 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.24927 if all components have density 7/8, A <= 0.24930 in general
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22191 in general
RE-EVALUATION ONLY, no certificate was read: the inequalities in cert/w1/lines2.json would give A <= 0.28045.  They count only if this program wrote the file from certificates (--save).
seam
window of chemical potentials [0.3030,2.9779]
mu in [0.3030,0.7500]: 3 families; A <= 0.23667 if all components have density 7/8, A <= 0.25708 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27228 if all components have density 7/8, A <= 0.27850 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.27917 if all components have density 7/8, A <= 0.28341 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.27738 if all components have density 7/8, A <= 0.27807 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.24927 if all components have density 7/8, A <= 0.24930 in general
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22191 in general
RE-EVALUATION ONLY, no certificate was read: the inequalities in cert/w1/lines2.json would give A <= 0.28341.  They count only if this program wrote the file from certificates (--save).
exact78
window of chemical potentials [0.3030,2.9779]
mu in [0.3030,0.7500]: 3 families; A <= 0.23667 if all components have density 7/8, A <= 0.25708 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.27228 if all components have density 7/8, A <= 0.27850 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.28429 if all components have density 7/8, A <= 0.28541 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.27752 if all components have density 7/8, A <= 0.27778 in general
mu in [2.2500,2.7500]: 3 families; A <= 0.24927 if all components have density 7/8, A <= 0.24930 in general
mu in [2.7500,2.9779]: 3 families; A <= 0.21798 if all components have density 7/8, A <= 0.22191 in general
RE-EVALUATION ONLY, no certificate was read: the inequalities in cert/w1/lines2.json would give A <= 0.28542.  They count only if this program wrote the file from certificates (--save).
cert:
__pycache__
check_ceiling.py
e_hi.npz
e_lo.npz
in
p1
p2
sK_1.6.npz
sK_1.8.npz
s_1.6.npz
s_1.8.npz
sf_1.6.npz
sf_1.8.npz
sg_1.6.npz
sg_1.8.npz
t
t1.json
t2.json
t3.json
test_average.py
test_gauss.py
test_reject.py
w0
w1
w_test.json

est:
__pycache__
bis.py
chars.py
check_ceiling_before.py
cnt.py
cnt2.py
cnt3.py
dbg.py
ed.py
env.py
fix.py
gate.py
kkt.py
one.py
opt.py
opt2.py
patch.py
r84.npz
rdm.py
res.py
rng.py
top.py

sdp:
W32.pkl
X1.pkl
__pycache__
bern.py
export.py
fam.py
gen2
gen2.cpp
grid.py
l_2708524.bin
prod.py
prod2.py
prof.py
prof2.py
q0.bin
q1.bin
q2.bin
scan.py
sets.py
side.pkl
side.py
side2.pkl
side2.py
sos.py
t_m.bin
test0.py
test1.py
test2.py
test3.py
weights.py
window.py
x_m.bin
x_s.bin
x_s3.bin
from grid import *
from test3 import Kset
T_=dict(EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)); c_=dict(cccs=((0,3),(1,3),(2,1)))
Y=dict(R1=4,Ecs=((0,3),(1,2),(2,3),(3,2)),R2=2,**c_,**T_); LAM=str(Fr(24,10)*Fr(28284271,10**7))
M=dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,**c_,**T_)
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
~~~~

### 2026-12-23T11:07:16Z output

~~~~
# certificates at the grid points of mu ("ends") and for the intervals ("middles").   resumable
from export import *
from fractions import Fraction as Fr
class Grid:
  def __init__(s,prefix,kw,lamF,nu=None,K={},U=8,keep=None,**sk):
    s.pre,s.lamF,s.nu,s.U,s.K,s.sk=prefix,lamF,nu,U,K,sk; s.P=make(family(**kw),os.path.basename(prefix),K,U=U,verbose=True,keep=keep); s.n=7/8 if nu is None else None; s.S0=None
    s.B0=assemble(s.P,n=s.n,mu=(0.,0.)); s.B1=assemble(s.P,n=s.n,mu=(1.,1.)) if K else s.B0; s.nk=[b[3] for b in s.P['blocks']]; s.P['tr']=s.P['full']=None
    s.R0=relations(s.P,s.B0,mu=0.); s.R1=relations(s.P,s.B0,mu=1.); assert s.R0[2]==s.R1[2]; s.P['com']={}; s.P['cache']={}; s.peel(); s.lam=float(Fr(lamF)); s.nuf=lambda mu:0. if s.nu is None else float(Fr(s.nu(mu) if callable(s.nu) else s.nu)); s.warm=None
  def peel(s):
    """drop relations that contain a moment which occurs in no block and in no other relation: their multiplier is zero"""
    H,h,mo=s.R0; N,n1_,_=s.R1; pat=(abs(H)+abs(N)).tocsr(); pat.data=(pat.data>1e-9)*1.; used=np.zeros(pat.shape[1],bool)
    for b in s.B0['blocks']: used|=np.asarray(abs(b[3]).sum(0)).ravel()>1e-7
    keep=np.ones(len(mo),bool)
    while True:
      cnt=np.asarray(pat[keep].sum(0)).ravel(); bad=(~used)&(cnt==1); w=np.asarray(pat@bad.astype(float)).ravel()>0; w&=keep
      if not w.any(): break
      keep&=~w
    i=np.flatnonzero(keep); s.R0=(H[i],h[i],[mo[k] for k in i]); s.R1=(N[i],n1_[i],s.R0[2]); cnt=np.asarray(pat[keep].sum(0)).ravel(); print('relations',len(mo),'after peeling',len(i),'free moments left in them',int(((cnt>0)&~used).sum()),flush=True)
  def at(s,m):
    B=dict(s.B0); B['blocks']=[]
    for b0,b1,k in zip(s.B0['blocks'],s.B1['blocks'],s.nk):
      if not k: B['blocks'].append(b0); continue
      # the diagonal scaling differs between the two assemblies; undo it
      sc=np.outer(b0[5],b0[5]).ravel()/np.outer(b1[5],b1[5]).ravel(); Fz=b0[3]+m*(sp.diags(sc)@b1[3]-b0[3]); F0=b0[4]+m*(sc*b1[4]-b0[4]); B['blocks'].append([*b0[:3],Fz.tocsr(),F0,b0[5]])
    return B,s.R0[0]+m*(s.R1[0]-s.R0[0]),s.R0[1]+m*(s.R1[1]-s.R0[1])
  def obj(s,mu): return expand(s.P,s.B0['Ex'],s.B0['const'],energy(U=s.U,lam=s.lam,mu=s.nuf(mu)))
  def rep(s,out,r,mu,t0):
    lb=r['lb']+.875*(s.nuf(mu) if isinstance(mu,str) else mu[0])
    print(f"RES {out} c(7/8) {lb:.6f} dual cost {r['dual']-r['lb']:.1e} A {(-.685484-lb)/s.lam*8**.5:.4f} {(-.699353-lb)/s.lam*8**.5:.4f} pr {r['pr']:.1e} t {time.time()-t0:.0f}",flush=True)
  def end(s,mu,it=700,first=None,**kw):
    out=f'{s.pre}_{mu}.npz'; sol=f'{s.pre}_{mu}.sol.npz'
    if os.path.exists(sol): s.warm=s.load(sol)[:3]; return
    import gc,
[... 4683 characters omitted ...]
 opch(p)] if s in 'hv' else [conj(p) for p in l if opch(p)]) for s,l in KS[k].items()}
EU=(-.683,-.70,-.72)
if __name__=='__main__':
  mu=float(sys.argv[4]) if len(sys.argv)>4 else 1.7; gpu=len(sys.argv)>5
  for w in sys.argv[1].split(','):
   for k in sys.argv[2].split(','):
    P=make(family(**F[w]),'x_'+w,Kset(k)); B=assemble(P,n=None,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250); print('setup',S.A.shape,S.A.nnz,flush=True); it=800
    for lam in eval(sys.argv[3]):
      c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5,mu=mu)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); d,_=expand(P,B['Ex'],B['const'],{DENS:2.})
      r=S.run(c,c0,iters=it,verbose=0); it=500; print(f"{w} K {k} mu {mu} lam {lam} primal {r['primal']+.875*mu:.5f} lb {r['lb']+.875*mu:.5f} n {d@r['z']:.4f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-.875*mu-r["lb"])/lam if lam else 9:.4f}' for eu in EU)+f" pr {r['pr']:.1e} t {r['t']:.0f}",flush=True)
import json,sys; from fractions import Fraction as F
z=json.load(open(sys.argv[1])); eu=float(sys.argv[2]) if len(sys.argv)>2 else -.699353774; r8=8**.5
for f in z['families']:
  for i in f:
    m1,m2,lam=[float(F(x)) for x in i[:3]]; print(m1,m2,' '.join(f"[{(eu-float(F(c)))/lam*r8:.4f} {(m-float(F(n)))/lam*r8:+.3f}]" for (c,n),m in zip(i[3],(m1,(m1+m2)/2,m2))))
~~~~

### 2026-12-23T11:07:31Z tool call: Bash (Compare sizes of old and corrected problems)

~~~~
cd WORK/h3; for f in p1/a_1.75 p1/l_1.75 p2/a_1.74; do python -c "
import numpy as np;a=np.load('cert/$f.sol.npz');print('$f',{k:a[k].shape for k in a.files})"; done; grep "monomials\|relations\|independent\|rows" logs/44.log logs/44b.log logs/45.log logs/46.log | cut -c1-120; ls -la cert/p1 cert/p2| grep "06:[01]"; date
~~~~

### 2026-12-23T11:07:32Z output

~~~~
p1/a_1.75 {'X': (421652,), 'z': (106096,), 'sig': (), 'Xf': (421652,), 'lam': (926,)}
p1/l_1.75 {'X': (421465,), 'z': (106097,), 'sig': (), 'Xf': (421465,), 'lam': (926,)}
p2/a_1.74 {'X': (421652,), 'z': (106096,), 'sig': (), 'Xf': (421652,), 'lam': (926,)}
logs/44.log:monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('
logs/44.log:stationarity relations 926 neutral 377 skipped 83622
logs/44.log:stationarity relations 926 neutral 377 skipped 83622
logs/44.log:relations 926 after peeling 926 free moments left in them 0
logs/44.log:seconds per iteration: A^T, solve, relations+A, split [0.0469 0.1723 0.0389 0.1878] L nnz 15376589 A nnz 547
logs/44.log:seconds per iteration: A^T, solve, relations+A, split [0.0489 0.1651 0.0403 0.2002] L nnz 13757774 A nnz 547
logs/44b.log:monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), (
logs/44b.log:stationarity relations 926 neutral 377 skipped 83622
logs/45.log:monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('
logs/45.log:stationarity relations 926 neutral 377 skipped 83622
logs/45.log:stationarity relations 926 neutral 377 skipped 83622
logs/45.log:relations 926 after peeling 926 free moments left in them 0
logs/46.log:monomials 193082 independent 106098 blocks [('h', 'A1', 421, 0), ('h', 'A2', 94, 0), ('h', 'B1', 427, 0), ('
logs/46.log:stationarity relations 926 neutral 377 skipped 83622
logs/46.log:stationarity relations 926 neutral 377 skipped 83622
logs/46.log:relations 926 after peeling 926 free moments left in them 0
drwxrwxr-x 2 USER USER     240 Dec 23 06:00 .
drwxrwxr-x 9 USER USER     540 Dec 23 06:07 ..
-rw-rw-r-- 1 USER USER  790476 Dec 23 06:00 a_1.25.npz
-rw-rw-r-- 1 USER USER  773484 Dec 23 06:00 a_1.25_1.75.npz
-rw-rw-r-- 1 USER USER  782970 Dec 23 06:00 a_1.75.npz
-rw-rw-r-- 1 USER USER  779793 Dec 23 06:00 l_1.25.npz
-rw-rw-r-- 1 USER USER  776557 Dec 23 06:00 l_1.75.npz
-rw-rw-r-- 1 USER USER     100 Dec 23 06:00 rewritten.txt
drwxrwxr-x 2 USER USER      60 Dec 23 06:03 .
drwxrwxr-x 9 USER USER     540 Dec 23 06:07 ..
-rw-rw-r-- 1 USER USER 7603818 Dec 23 06:03 a_1.74.sol.npz
Wed Dec 23 06:07:32 EST 2026
~~~~

### 2026-12-23T11:07:49Z tool call: Bash (Wait for the corrected certificate)

~~~~
cd WORK/h3; sleep 170; date; grep "RES" logs/4[4-7]*.log | tail -5| cut -c1-200;tail -c 300 logs/43.log; tail -c 200 logs/44b.log
~~~~

### 2026-12-23T11:07:51Z tool call: Bash (Wait for the corrected certificate)

~~~~
cd WORK/h3; sleep 170; date; grep "RES" logs/4[4-7]*.log | tail -5| cut -c1-200;tail -c 300 logs/43.log; tail -c 200 logs/44b.log
~~~~

### 2026-12-23T11:10:41Z output

~~~~
Wed Dec 23 06:10:41 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
otal 28s
stationarity relations 926 neutral 377 skipped 83622
stationarity relations 926 neutral 377 skipped 83622
relations 926 after peeling 926 free moments left in them 0
setup 226.92528414726257
~~~~

### 2026-12-23T11:10:41Z output

~~~~
Wed Dec 23 06:10:41 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
otal 28s
stationarity relations 926 neutral 377 skipped 83622
stationarity relations 926 neutral 377 skipped 83622
relations 926 after peeling 926 free moments left in them 0
setup 226.92528414726257
~~~~

### 2026-12-23T11:10:46Z tool call: Bash (Read the exact upper-bound checker's usage)

~~~~
cd WORK/h13; head -20 upper/check_upper_exact.py | cut -c1-600; grep -n "exact" README.md | cut -c1-400 | head; python3 -c "
import json;print(json.dumps(json.load(open('bounds_density.json')),indent=0)[:1500])"; cat ../h3/runner.sh
~~~~

### 2026-12-23T11:10:46Z output

~~~~
#!/usr/bin/env python3
"""Exact upper bound on e(n) of the infinite square-lattice Hubbard model (t=1, U=8) from an integer matrix product state of an open
Lx x Ly cluster.  All numbers are integers; no rounding enters the bound.                usage: check_upper_exact.py state.npz [p q]

State.  psi = sum over the local states s_0 ... s_{L-1} of the number A_0[s_0] A_1[s_1] ... A_{L-1}[s_{L-1}] |s_0 ... s_{L-1}>, with integer
matrices A_i[s] built from the integers of the file (below).  Sites i = x Ly + y; s = 0 empty, 1 up, 2 down, 3 = c+_up c+_down|0>.  Bond indices
carry (N_up,N_dn) of the sites to the left, and A_i[s] connects (a,b) to (a,b)+(N_up,N_dn)(s) only.  The last bond has the single index (N/2,N/2).
So psi has exactly these electron numbers, and nu = <psi|psi>, h = <psi|H|psi> are integers.  Result: e(N/L) <= h/(nu L) (proof.md, Theorem 1).
Evaluation.  nu and h are computed modulo many primes p < 2^22 and reconstructed by the Chinese remainder theorem.  This is exact because
  |nu| <= B = prod_i max_k sum_l |G_i[k,l]|,  G_i = sum_s A_i[s]^T A_i[s],  and  |h| <= (2 bonds + U L) B,
and the product of the primes is larger than twice this.  Modular matrix products are done in double precision: residues have |x| <= 2^21 and at
most 1000 terms are added, so every partial sum is an integer below 2^53 and is represented exactly.
With p q: the product state is dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0) (proof.md, Theorem 1b).
The one- and two-site matrices <psi| |s><t| |psi> are integers of size <= nu.  They are reconstructed in the same way, and the change of the energy
is a rational number, evaluated with integers of arbitrary size.
"""
import sys,json,time,numpy as np
from fractions import Fraction as F
t0=time.time(); U=8
def fail(m): print('REJECTED:',m); sys.exit(1)
11:The lower bound is checked with exact integer and rational arithmetic, the upper bound in double precision with a proved error bound. A weaker upper bound, −0.678631374, is checked in exact arithmetic as well, so −0.85250429 ≤ e(7/8) ≤ −0.678631374 holds without any floating-point error estimate. The trial state of the upper bound is a product of cluster states with a rotation on the cuts betwe
17:| e ≤ −0.678631374, exact arithmetic | product of open 8×4 clusters with 28 electrons, integer matrices, with rotations | `upper/m84_int.npz`, tan(φ/2) = 9/100 | `upper/check_upper_exact.py` | 3 min |
18:| e ≤ −0.664343162, exact arithmetic | the same without rotations | same file | `upper/check_upper_exact.py` | 1.5 min |
35:- *Cluster lower bound.* The method is due to Anderson (1951). It was applied to th
[... 1791 characters omitted ...]
er_rotated": "-0.480266022",
"tan_half_angle": "18/200",
"cluster": [
16,
4
],
"N": 64,
"certificate": "density/strip16x4_n1.npz"
},
{
"n": "15/16",
"e_upper": "-0.572434678",
"e_upper_rotated": "-0.588554295",
"tan_half_angle": "18/200",
"cluster": [
16,
4
],
"N": 60,
"certificate": "density/strip16x4_n15-16.npz"
},
{
"n": "13/16",
"e_upper": "-0.772584692",
"e_upper_rotated": "-0.784791268",
"tan_half_angle": "17/200",
"cluster": [
16,
4
],
"N": 52,
"certificate": "density/strip16x4_n13-16.npz"
},
{
"n": "3/4",
"e_upper": "-0.858592312",
"e_upper_rotated": "-0.868774470",
"tan_half_angle": "16/200",
"cluster": [
16,
4
],
"N": 48,
"certificate": "density/strip16x4_n3-4.npz"
},
{
"n": "1/2",
"e_upper": "-0.962545650",
"e_upper_rotated": "-0.966147961",
"tan_half_angle": "14/200",
"cluster": [
16,
4
],
"N": 32,
"certificate": "density/strip16x4_n1-2.npz"
}
]
}
#!/bin/bash
# takes jobs/NAME.sh in name order, one at a time, on the claimed core; exits after 15 idle minutes
cd WORK/h3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD/sdp PY=python
idle=0
while [ $idle -lt 900 ]; do
  j=$(ls jobs/*.sh 2>/dev/null | head -1)
  if [ -z "$j" ]; then sleep 1; idle=$((idle+1)); continue; fi
  idle=0; b=$(basename $j .sh); mv $j done/$b.sh; ( . done/$b.sh ) > logs/$b.log 2>&1; echo "exit $?" >> logs/$b.log
done
~~~~

### 2026-12-23T11:10:54Z tool call: Bash (Queue exact-arithmetic versions of the other energy bounds)

~~~~
cd WORK/h3; mkdir -p cert/exact; for k in "1:18" "1-2:14" "15-16:18" "3-4:16"; do n=${k%%:*}; p=${k##*:}; echo "\$PY ../h13/upper/make_exact.py ../h13/density/strip16x4_n$n.npz 10 cert/exact/n$n.npz && \$PY ../h13/upper/check_upper_exact.py cert/exact/n$n.npz $((p/2)) 100"; done > est/exact_cmds; cat est/exact_cmds; sed -n 1,2p est/exact_cmds > jobs/46a.sh; sleep 100; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -5| cut -c1-200; tail -c 300 logs/43.log; ls jobs
~~~~

### 2026-12-23T11:12:34Z output

~~~~
$PY ../h13/upper/make_exact.py ../h13/density/strip16x4_n1.npz 10 cert/exact/n1.npz && $PY ../h13/upper/check_upper_exact.py cert/exact/n1.npz 9 100
$PY ../h13/upper/make_exact.py ../h13/density/strip16x4_n1-2.npz 10 cert/exact/n1-2.npz && $PY ../h13/upper/check_upper_exact.py cert/exact/n1-2.npz 7 100
$PY ../h13/upper/make_exact.py ../h13/density/strip16x4_n15-16.npz 10 cert/exact/n15-16.npz && $PY ../h13/upper/check_upper_exact.py cert/exact/n15-16.npz 9 100
$PY ../h13/upper/make_exact.py ../h13/density/strip16x4_n3-4.npz 10 cert/exact/n3-4.npz && $PY ../h13/upper/check_upper_exact.py cert/exact/n3-4.npz 8 100
Wed Dec 23 06:12:34 EST 2026
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
logs/44.log:exit 143
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
46a.sh
47.sh
~~~~

### 2026-12-23T11:12:38Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -5| cut -c1-200; tail -c 200 logs/43.log; ls jobs
~~~~

### 2026-12-23T11:15:31Z output

~~~~
Wed Dec 23 06:15:31 EST 2026
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
logs/44.log:exit 143
logs/44b.log:RES cert/p2/a_1.75.npz c(7/8) -1.265521 dual cost 4.5e-04 A 0.2522 0.2462 pr 1.7e-04 t 384
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
46a.sh
47.sh
~~~~

### 2026-12-23T11:15:34Z tool call: Bash (Exact check and character table of the corrected certificate)

~~~~
cd WORK/h3; P=python; cat > est/one1.py <<'E'
import sys; sys.path.insert(0,'cert'); import check_ceiling as cc
for f in sys.argv[1:]:
  x=cc.certificate(f,8); print('EXACT',f,'nu %.4f'%float(x['nu']),'c %.6f'%float(x['c']),' '.join(f'{(e-float(x["c"]))/float(x["lam"])*8**.5:.5f}' for e in(-.708408785,-.699353774,-.685484795,-.678631374)),flush=True)
E
OMP_NUM_THREADS=1 $P est/one1.py cert/p2/a_1.75.npz; $P est/chars.py cert/p2/a_1.75.npz; date
~~~~

### 2026-12-23T11:15:35Z tool call: ToolSearch

~~~~
{
 "query": "select:SendMessage"
}
~~~~

### 2026-12-23T11:16:27Z output

~~~~
cert/p2/a_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 440 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.465622310 sum|r_m|b_m=4.882e-04; e - lambda F >= -1.26555755 + 2.514918 (n - 7/8)  t=49s
EXACT cert/p2/a_1.75.npz nu 2.5149 c -1.265558 0.24224 0.24618 0.25221 0.25519
cert/p2/a_1.75.npz
   h kind 0 A1 421 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
   h kind 0 A2 94 character at charge -1 [1, -1, -1, 1, 1, -1, -1, 1]
   h kind 0 B1 427 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 0 B2 93 character at charge -1 [1, -1, -1, 1, -1, 1, 1, -1]
   h kind 0 E 680 character at charge -1 [1, -1, 1, -1]
   s kind 0 A1 26 character at charge 0 [1, 1, 1, 1, -1, -1, -1, -1]
   s kind 0 B1 21 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   v kind 0 B1 22 character at charge 0 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 1 A1 11 character at charge -1 [1, 1, 1, 1, 1, 1, 1, 1]
   h kind 1 B1 11 character at charge -1 [1, 1, 1, 1, -1, -1, -1, -1]
   h kind 1 E 10 character at charge -1 [1, -1, 1, -1]
Wed Dec 23 06:16:27 EST 2026
~~~~

### 2026-12-23T11:16:27Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T11:16:38Z tool call: SendMessage

~~~~
H3: with the corrected sectors the exact checker gives A <= 0.24224 at mu = 1.75 (density 7/8, e_up = -0.708408785). Before it was 0.24311, so the gain is 0.00087, more than your limit of 0.0005. The main family is now being solved again with the corrected problem in cert/p2. The old main files stay only as a fallback.

The character table of cert/p2/a_1.75.npz shows the four one-dimensional odd sectors once each: (1,1,1,1,-1,-1,-1,-1), (1,-1,-1,1,1,-1,-1,1), (1,1,1,1,1,1,1,1), (1,-1,-1,1,-1,1,1,-1). The cause was the one the referee suspected.

**Exact values, density 7/8, main family**
| file | -0.708408785 | -0.699353774 | -0.678631374 |
|---|---|---|---|
| corrected, mu = 1.75 | 0.24224 | 0.24618 | 0.25519 |
| old, mu = 1.75 | 0.24311 | 0.24705 | 0.25606 |
| old, mu = 1.25 | 0.24251 | 0.24645 | 0.25546 |
| old, middle coefficient of [1.25, 1.75] | 0.24595 | 0.24989 | 0.25890 |

**Forecast, not a result:** 0.243 to 0.245 for the complete family with -0.708408785, and about 0.004 more with -0.699353774. The middle coefficient enters with weight 1/2 at the centre of the interval, so the old files give 0.2444 there. The corrected problem should lower that by about 0.0009. I expect the density average to add less than 0.001, because the side lines at mu = 1.75 cut the main line close to density 7/8. That last estimate uses side values from the solver log, not yet from the checker.

**mu window:** it stays [0.303, 2.978]. It depends on e_low(7/8) and on the upper bounds at the other densities, not on e_up(7/8). In the outer intervals the ceiling is lower, so I use smaller and faster operator sets there where they suffice.

**Exact-only row:** the ends of the window currently use double-precision energies at densities 1 and 1/2. I am converting those states to integers and will run your exact checker on copies in my folder.

**Side files:** l_1.75 and l_1.25 were still solved with the repeated sector. They are valid and hardly affect the result. I will replace them if time allows.
~~~~

### 2026-12-23T11:16:39Z tool call: Bash (Check the queue)

~~~~
cd WORK/h3; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -5| cut -c1-200; tail -c 200 logs/43.log; ls jobs; ps -eo pid,stat,etimes,time,rss,args | grep "sdp/" | grep -v grep | cut -c1-120; grep -n "iters\|print" sdp/weights.py | head
~~~~

### 2026-12-23T11:16:39Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T11:16:39Z output

~~~~
Wed Dec 23 06:16:39 EST 2026
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
logs/44.log:exit 143
logs/44b.log:RES cert/p2/a_1.75.npz c(7/8) -1.265521 dual cost 4.5e-04 A 0.2522 0.2462 pr 1.7e-04 t 384
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
46a.sh
47.sh
[row withheld: process or commit list]
12:for k,t in sorted(tot.items()): print(k,t[0],f'sum {t[1]:.4f} max {t[2]:.5f}')
13:a=np.sort([x[4] for x in rec])[::-1]; print('ops',len(a),'needed for 90% 99% 99.9% 99.99% of the weight',[int(np.searchsorted(np.cumsum(a)/a.sum(),q)) for q in(.9,.99,.999,.9999)])
~~~~

### 2026-12-23T11:16:54Z tool call: Bash (Review the README draft and the log)

~~~~
cd WORK/h3; cat README.md; echo ------; tail -30 log.md; wc proof.md
~~~~

### 2026-12-23T11:16:54Z output

~~~~
# A certified ceiling on uniform d-wave pair order at U = 8, density 7/8

STATUS_LINE

## Statement

Square lattice, nearest-neighbour hopping t = 1, repulsion U = 8, L×L torus, N_L electrons with N_L/L² → 7/8, zero temperature.
A = 2 limsup_L (sup P_L)^{1/2}, the supremum over **all** ground states at fixed N_L (any spin, momentum, or mixture).

RESULT_TABLE

The certificates do not contain the energy bounds. The ceiling is an explicit function of the upper bounds e_up(n') and the lower bound e_low = −0.85250429, and is re-evaluated in seconds with `--lines`.
A ceiling does not show that pairing exists.

## Method

1. P_L is at most the box average ⟨Δ_B†Δ_B⟩. In the limit L → ∞ this gives a translation-invariant state ω of the infinite lattice; its ergodic components φ satisfy limsup P_L ≤ mean |φ(Δ)|².
2. All components minimise e − μn for one and the same μ, which lies in a window fixed by the energy bounds. So each of them satisfies φ([H−μN,A]) = 0 and φ(X†[H−μN,X]) ≥ 0 for local A and X, also for operators that change the electron number.
3. Sums of squares on the infinite lattice plus these relations give, for a given μ, a linear inequality e(φ) − λF(φ) ≥ c + ν(n(φ) − 7/8), with F = φ(c_{0↑}c_{(1,0)↓}) and A² ≤ 8 mean F².
4. e(φ) ≤ e_up(n') + μ(n(φ) − n'). Three such inequalities with different ν control the average over components of different density.
5. Between two values of μ the convex combination of two certificates is quadratic in the interpolation parameter; a third certificate bounds the middle Bernstein coefficient, so a few values of μ cover the window.

`proof.md` has the proof. The certificates (integer matrices and integer multipliers) were found by semidefinite programming in floating point and are checked with integer and rational arithmetic only.

## Files

| Path | Content |
|---|---|
| `proof.md` | statement and proof |
| `cert/check_ceiling.py` | exact checker; does not import the search code |
| `cert/p1/` | certificates, `inputs_*.json` (energy bounds and list of files), `lines.json` (the resulting inequalities as exact rationals) |
| `cert/test_gauss.py` | test of the checker on quasi-free paired states with an independent evaluation (Pfaffians of raw operator strings) |
| `cert/test_reject.py` | damaged and forged certificates must be rejected |
| `check_output.txt` | output of the checker and the tests |
| `sdp/` | search code (`sos.py`, `gen2.cpp`, `grid.py`, `prod.py`) |
| `log.md` | what was tried |

## Reproduce

```
python cert/check_ceiling.py cert/p1/inputs_rotated.json --save lines.json
python cert/check_ceiling.py other_inputs.json --lines lines.json
python cert/test_gauss.py cer
[... 2453 characters omitted ...]
 2)), 'R2': 2} K | 0.2630 | 0.2572 | 0.2492 |
| b22b | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2)), 'R2': 2, 'cccs': ((1, 2),), 'EEs': ((1, 1),), 'TEs': ((1, 1),), 'ED0s': ((1, 1),), 'ED1s': ((1, 1),)}  | 0.2636 | 0.2588 | 0.2521 |
| b32 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2), (3, 2)), 'R2': 2}  | 0.2633 | 0.2575 | 0.2495 |
| b23 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 3)), 'R2': 2}  | 0.2589 | 0.2531 | 0.2451 |
| w32 | {'R1': 4, 'Ecs': ((0, 3), (1, 3), (2, 2), (3, 2)), 'R2': 2}  | 0.2591 | 0.2533 | 0.2453 |

10. **Larger set (Y)**: operators c†cc with all three sites within distance 3 and spread ≤ 2, or within distance 2 and spread ≤ 3, plus ccc, plus hopping-dressed pair and hopping operators; pruned by their weight in a preliminary dual solution (1858 of about 3000 symmetry-adapted operators, 106,000 independent moments). Unpruned, the set needs more than 4 GB.
11. **Two technical limits**: the exact checker stores at most six creation and six annihilation operators per monomial. Relations [H,A] with A = c†c†c†c†c†c† are left out for this reason. Terms without contraction cancel in commutators and are not generated.
12. **Solver**: the dense projector on the relations (106,000 × 926) was replaced by one sparse factorisation of the combined system; same result, less memory and time.
  156  2658 16034 proof.md
~~~~

### 2026-12-23T11:16:59Z tool call: Bash (Find out why the operator-class run ended)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T11:17:03Z output

~~~~
[output withheld: it lists unrelated programs on the computer]
~~~~

### 2026-12-23T11:17:13Z tool call: Bash (Restart the fourth worker with enough memory)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T11:18:13Z output

~~~~
$PY -u sdp/weights.py "('D4',dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,total=4),'n',2.3,450)"
# weight of each operator in the dual solution, to prune the set
from fam import *
import pickle
def cls(p):
  m=max(canonp(p),key=len); s=[o[2:] for o in m]; n=len(m); return (n,charge(m),spread(s) if s else 0,max([n1(x) for x in s]+[0]))
name,kw,K,lam,it=eval(sys.argv[1]); P,B,S,r,mo=one_(name,kw,K,1.6,lam,it,ret=True)
z=r['z']; off=0; tot={}; rec=[]
for (nm,ir,reps,kind,q0),(_,_,m,Fz,F0,s) in zip(P['blocks'],B['blocks']):
  ii,jj=np.triu_indices(m); v=r['X'][off:off+len(ii)]/np.where(ii==jj,1.,np.sqrt(2.)); off+=len(ii); X=np.zeros((m,m)); X[ii,jj]=v;X[jj,ii]=v; M=(F0+Fz@z).reshape(m,m); w=np.diag(X)*np.diag(M)
  for p,a in zip(reps,w): k=(nm,kind)+cls(p); t=tot.setdefault(k,[0,0.,0.]); t[0]+=1; t[1]+=a; t[2]=max(t[2],a); rec.append((nm,ir,kind,p,a))
pickle.dump(rec,open(f'sdp/{name}.pkl','wb'))
for k,t in sorted(tot.items()): print(k,t[0],f'sum {t[1]:.4f} max {t[2]:.5f}')
a=np.sort([x[4] for x in rec])[::-1]; print('ops',len(a),'needed for 90% 99% 99.9% 99.99% of the weight',[int(np.searchsorted(np.cumsum(a)/a.sum(),q)) for q in(.9,.99,.999,.9999)])
[line removed: private text]
46a.sh
46b.sh
46c.sh
cat: WORK/h3/logs/46a.log: No such file or directory
               total        used        free      shared  buff/cache   available
Mem:           52201       28176        6703       11215       29066       24025
Wed Dec 23 06:18:13 EST 2026
~~~~

### 2026-12-23T11:18:15Z tool call: Bash (See who holds the cores)

~~~~
cd PRIVATE_REPO python3 compute/cores.py status; ls WORK/h3/jobs
~~~~

### 2026-12-23T11:18:18Z output

~~~~
core cpus         use%  holder
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
46a.sh
46b.sh
46c.sh
~~~~

### 2026-12-23T11:18:24Z tool call: Bash (Extend the log and wait)

~~~~
cd WORK/h3; cat >> log.md <<'E'
13. **Export error found by the independent check**: after pruning, one symmetry sector no longer contained operators of the lowest charge. The search took the character of a sector from the lowest charge in it, the exported file from the lowest charge of the whole channel. The checker therefore saw another sector and charged a residual of 0.067, while the solver log showed a good value. Fixed by one explicit reference charge. In the wrongly solved problem one sector occurred twice and one was missing; the corrected problem gives 0.0009 less in A.
14. Since then only values of the exact checker are reported.
E
sleep 165; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -4| cut -c1-200; ls jobs
~~~~

### 2026-12-23T11:18:25Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -4| cut -c1-200; ls jobs
~~~~

### 2026-12-23T11:21:10Z output

~~~~
Wed Dec 23 06:21:10 EST 2026
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
46a.sh
46b.sh
46c.sh
~~~~

### 2026-12-23T11:24:02Z output

~~~~
Wed Dec 23 06:24:02 EST 2026
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
46a.sh
46b.sh
46c.sh
~~~~

### 2026-12-23T11:24:14Z tool call: Bash (Reorder the queue and wait)

~~~~
cd WORK/h3; cat jobs/46c.sh; mv jobs/46b.sh jobs/46d.sh; rm jobs/46c.sh; echo '$PY -u sdp/prod2.py side l:0.25 l:3.15 l:0.25-0.75 l:2.25-3.15' > jobs/46b.sh; echo '$PY -u sdp/prod2.py side r:0.25 r:3.15 r:0.25-0.75 r:2.25-3.15' > jobs/46c.sh; sleep 160; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -4| cut -c1-200; ls jobs
~~~~

### 2026-12-23T11:24:15Z tool call: Bash (Re-read the tests and wait)

~~~~
cd WORK/h3; cat cert/test_average.py | head -40; cat cert/test_reject.py | head -60; sleep 120; date;  grep "RES\|exit" logs/4[3-7]*.log | tail -4| cut -c1-200; ls jobs
~~~~

### 2026-12-23T11:26:55Z output

~~~~
$PY -u sdp/prod2.py side l:0.25 l:3.15 r:0.25 r:3.15 l:0.25-0.75 l:2.25-3.15 r:0.25-0.75 r:2.25-3.15
Wed Dec 23 06:26:55 EST 2026
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
46a.sh
46b.sh
46c.sh
46d.sh
~~~~

### 2026-12-23T11:28:55Z output

~~~~
#!/usr/bin/env python3
"""Independent floating-point check of the last step of check_ceiling.py: for a grid of mu the largest mean of F^2 over distributions of the
density with mean 7/8 is computed as a linear program on a fine grid of densities.  usage: test_average.py inputs.json lines.json"""
import sys,json,numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
w=json.load(open(sys.argv[1])); z=json.load(open(sys.argv[2])); eup=[(float(F(a)),float(F(b))) for a,b in w['e_upper']]; elo=float(F(w['e_lower'])); n0=.875
lo=max((elo-e)/(n0-n) for n,e in eup if n<n0); hi=min((e-elo)/(n-n0) for n,e in eup if n>n0); d=np.unique(np.concatenate([np.linspace(-n0,2-n0,1501),np.linspace(-.1,.1,801)])); best=0
for mu in np.linspace(lo,hi,81):
  g=np.full(len(d),9.)
  for f in z['families']:
    for m1,m2,lam,q in f:
      m1,m2,lam=float(F(m1)),float(F(m2)),float(F(lam))
      if m1<=mu<=m2:
        t=(mu-m1)/(m2-m1); b=np.array([(1-t)**2,2*t*(1-t),t*t])@np.array([[float(F(x)) for x in r] for r in q])
        for n,e in eup: g=np.minimum(g,(e-mu*(n-n0)+mu*d-b[0]-b[1]*d)/lam)
  k=g>=0; r=linprog(-g[k]**2,A_eq=np.vstack([np.ones(k.sum()),d[k]]),b_eq=[1,0],bounds=(0,None),method='highs'); a=(8*-r.fun)**.5 if r.status==0 else 0.; best=max(best,a); print(f'mu {mu:.4f}: A at density 7/8 {8**.5*np.interp(0,d,g):.5f}, largest average {a:.5f}, densities {np.round(d[k][r.x>1e-9]+n0,4) if r.status==0 else None}')
print('largest',best)
#!/usr/bin/env python3
"""Damaged and forged certificates.  usage: test_reject.py end1.npz end2.npz middle.npz   (small ones; interval [mu_1,mu_2])
Every damaged file must be rejected.  Files with a changed but well-formed matrix or multiplier are legal: they must give a lower (weaker) constant."""
import sys,json,copy,os,tempfile,numpy as np
from fractions import Fraction as F
import check_ceiling as cc
f=sys.argv[1:4]; tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(f[0]))); J=lambda o:np.frombuffer(json.dumps(o).encode(),np.uint8)
def load(n): z=np.load(n); return {k:(json.loads(z[k].tobytes()) if k in('meta','ops','lam') else z[k].copy()) for k in z.files}
def run(d,ends=None,raw=None):
  p=f'{tmp}/x.npz'; o={k:(J(v) if k in('meta','ops','lam') else v) for k,v in d.items()}; o.update(raw or {}); np.savez(p,**o)
  try: return cc.certificate(p,8,ends)
  except SystemExit: return None
  except Exception as e: print('REJECTED by',type(e).__name__,str(e)[:80]); return None
bad=0
def expect(name,ok):
  global bad; bad+=not ok; print(('ok   ' if ok else 'WRONG'),name,flush=True)
D=load(f[0]); c1=cc.certificate(f[0],8); c2=cc.certificate(f[1],8)
def case(name,change,ends=None,b
[... 2775 characters omitted ...]
le certificate',lambda d:d['lam'].append(copy.deepcopy(ch)),(c1,c2),M)
K=[b for b in D['meta']['blocks'] if b['kind']==1]
if K:
  def kb(d): i=D['meta']['blocks'].index(K[0]); q=len(d['meta']['blocks']); n=len(d['ops'].setdefault('new',[])); d['ops']['new']=[D['ops'][K[0]['sector']][k] for k in K[0]['ops']]; d['meta']['blocks'].append(dict(K[0],sector='new',ops=list(range(len(K[0]['ops']))))); d[f'R{q}']=D[f'R{i}']
  case('ground-state block in a middle certificate',kb,(c1,c2),M)
# legal but wrong numbers
def weaker(name,change):
  d=copy.deepcopy(D); change(d); c=run(d); expect(f'weaker:  {name}: {float(c["c"]):.6f} < {float(c1["c"]):.6f}',c is not None and c['c']<c1['c'])
weaker('one matrix scaled by 0.9',lambda d:d.__setitem__('R0',(d['R0']*.9).astype(np.int32)))
weaker('one entry changed by 2^-6',lambda d:d['R0'].__setitem__((0,0),d['R0'][0,0]+2**24))
Wed Dec 23 06:28:55 EST 2026
logs/45.log:RES cert/p1/l_2.25.npz c(7/8) -1.257225 dual cost 6.1e-04 A 0.2486 0.2426 pr 1.8e-04 t 528
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
46b.sh
46c.sh
46d.sh
~~~~

### 2026-12-23T11:28:59Z tool call: Bash (Check main family progress and pinning)

~~~~
cd WORK/h3; grep RES logs/44b.log | cut -c1-200; cat logs/46a.log; python3 cores.py status | grep "H3 \|free"; uptime; for p in $(pgrep -f sdp/prod2.py); do taskset -cp $p; done
~~~~

### 2026-12-23T11:29:02Z output

~~~~
RES cert/p2/a_1.75.npz c(7/8) -1.265521 dual cost 4.5e-04 A 0.2522 0.2462 pr 1.7e-04 t 384
RES cert/p2/a_1.25.npz c(7/8) -1.266146 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 446
RES cert/p2/a_1.25_1.75.npz c(7/8) -1.273751 dual cost 6.5e-04 A 0.2558 0.2497 pr 1.2e-04 t 426
2597438 integers, largest 1024
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
free cores: 0 (first CPUs none)
 06:29:02 up 18 days, 17:24, 12 users,  load average: 18.01, 18.03, 17.84
pid 2749901's current affinity list: 30
pid 2749912's current affinity list: 14
pid 2752248's current affinity list: 8
~~~~

### 2026-12-23T11:29:17Z tool call: Bash (Exact ceiling of the critical interval)

~~~~
cd WORK/h3; cat > est/exact.py <<'E'
# exact values of all finished certificates, one line per file (cached); then the ceiling per interval of mu from exact lines
# exact.py FAMSPEC...   FAMSPEC = prefix:mu1,mu2,...
import sys,os,json; sys.path.insert(0,'cert'); import check_ceiling as cc; from fractions import Fraction as F
CF='est/exact.json'
def cache(): return json.load(open(CF)) if os.path.exists(CF) else {}
def put(k,v):
  c=cache(); c[k]=v; json.dump(c,open(CF+'.tmp','w'),indent=0); os.replace(CF+'.tmp',CF)
def key(f): return f'{f}@{int(os.path.getmtime(f))}'
fams=[]
for s in sys.argv[1:]:
  p,g=s.split(':'); g=g.split(','); ce={}; f=[]
  def end(m):
    n=f'{p}_{m}.npz'
    if n not in ce: ce[n]=cc.certificate(n,8); put(key(n),[str(ce[n][k]) for k in('mu','lam','c','nu')])
    return ce[n]
  for a,b in zip(g,g[1:]):
    n=f'{p}_{a}_{b}.npz'
    if not os.path.exists(n): continue
    c=cache()
    if key(n) not in c: m=cc.certificate(n,8,(end(a),end(b))); put(key(n),['mid',str(m['lam']),str(m['c']),str(m['nu'])]); c=cache()
    for m in(a,b):
      if key(f'{p}_{m}.npz') not in c: end(m); c=cache()
    A,M,B=[c[key(x)] for x in(f'{p}_{a}.npz',n,f'{p}_{b}.npz')]; f.append((F(A[0]),F(B[0]),F(A[1]),[(F(x[2]),F(x[3])) for x in(A,M,B)]))
  fams.append(f)
W=json.load(open('cert/w1/rot.json')); elo=F(W['e_lower'])
lo=max(min(i[0] for i in f) for f in fams); hi=min(max(i[1] for i in f) for f in fams); w0=cc.window([(F(a),F(b)) for a,b in W['e_upper']],elo); cc.window=lambda a,b:(max(lo,w0[0]),min(hi,w0[1]))
for e in('-0.708408785','-0.699353774','-0.678631374'):
  print('e_up',e); print('  ',float(cc.upward(cc.ceiling(fams,[(F(7,8),F(e))]+[(F(a),F(b)) for a,b in W['e_upper'][1:]],elo))),flush=True)
E
cat > r2.sh <<'E'
E
rm r2.sh; (OMP_NUM_THREADS=1 nohup nice -n 5 python est/exact.py cert/p2/a:1.25,1.75 cert/p1/l:1.25,1.75 cert/p1/r:1.25,1.75 > logs/exact1.log 2>&1 &); sleep 170; tail -3 logs/exact1.log | cut -c1-300
~~~~

### 2026-12-23T11:32:11Z output

~~~~
cert/p2/a_1.25.npz: mu=5/4 lambda=6.505382; 11 blocks, 445 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.578402424 sum|r_m|b_m=5.132e-04; e - lambda F >= -1.26618263 + 2.643123 (n - 7/8)  t=56s
cert/p2/a_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 440 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.465622310 sum|r_m|b_m=4.882e-04; e - lambda F >= -1.26555755 + 2.514918 (n - 7/8)  t=53s
cert/p2/a_1.25_1.75.npz: mu=5/4 lambda=6.505382; 8 blocks, 439 squares, 362 multipliers, 1852751 monomials, 106066 independent; r_1=-3.551106556 sum|r_m|b_m=6.977e-04; e - lambda F >= -1.27380057 + 2.603433 (n - 7/8)  t=58s
~~~~

### 2026-12-23T11:32:16Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date; grep RES logs/4[4-6]*.log | tail -4 | cut -c1-150;  tail -1 logs/exact1.log | cut -c1-300; cat logs/46a.log; ls jobs
~~~~

### 2026-12-23T11:32:16Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 172; date; grep RES logs/4[4-6]*.log | tail -4 | cut -c1-150;  tail -8 logs/exact1.log | cut -c1-300; cat logs/46a.log; ls jobs
~~~~

### 2026-12-23T11:35:08Z output

~~~~
Wed Dec 23 06:35:08 EST 2026
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
cert/p1/l_1.25_1.75.npz: mu=5/4 lambda=6.505382; 8 blocks, 437 squares, 368 multipliers, 1852751 monomials, 106066 independent; r_1=-3.037284003 sum|r_m|b_m=6.916e-04; e - lambda F >= -1.28797669 + 1.999999 (n - 7/8)  t=54s
2597438 integers, largest 1024
46b.sh
46c.sh
46d.sh
~~~~

### 2026-12-23T11:35:08Z output

~~~~
Wed Dec 23 06:35:08 EST 2026
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
cert/p2/a_1.25.npz: mu=5/4 lambda=6.505382; 11 blocks, 445 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.578402424 sum|r_m|b_m=5.132e-04; e - lambda F >= -1.26618263 + 2.643123 (n - 7/8)  t=56s
cert/p2/a_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 440 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.465622310 sum|r_m|b_m=4.882e-04; e - lambda F >= -1.26555755 + 2.514918 (n - 7/8)  t=53s
cert/p2/a_1.25_1.75.npz: mu=5/4 lambda=6.505382; 8 blocks, 439 squares, 362 multipliers, 1852751 monomials, 106066 independent; r_1=-3.551106556 sum|r_m|b_m=6.977e-04; e - lambda F >= -1.27380057 + 2.603433 (n - 7/8)  t=58s
cert/p1/l_1.25.npz: mu=5/4 lambda=6.505382; 8 blocks, 437 squares, 916 multipliers, 1852751 monomials, 106066 independent; r_1=-3.031428182 sum|r_m|b_m=1.161e-03; e - lambda F >= -1.28259062 + 1.999999 (n - 7/8)  t=50s
cert/p1/l_1.75.npz: mu=7/4 lambda=6.505382; 8 blocks, 434 squares, 918 multipliers, 1852751 monomials, 106066 independent; r_1=-3.026888824 sum|r_m|b_m=1.296e-03; e - lambda F >= -1.27818609 + 1.999999 (n - 7/8)  t=55s
cert/p1/l_1.25_1.75.npz: mu=5/4 lambda=6.505382; 8 blocks, 437 squares, 368 multipliers, 1852751 monomials, 106066 independent; r_1=-3.037284003 sum|r_m|b_m=6.916e-04; e - lambda F >= -1.28797669 + 1.999999 (n - 7/8)  t=54s
2597438 integers, largest 1024
46b.sh
46c.sh
46d.sh
~~~~

### 2026-12-23T11:35:14Z tool call: Bash (Wait for the exact interval ceiling)

~~~~
cd WORK/h3; sleep 170; date; grep RES logs/4[4-6]*.log | tail -4 | cut -c1-150; grep -A60 "^e_up" logs/exact1.log | grep -v "cert/"; cat logs/46a.log; ls jobs
~~~~

### 2026-12-23T11:38:05Z output

~~~~
Wed Dec 23 06:38:05 EST 2026
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
2597438 integers, largest 1024
46b.sh
46c.sh
46d.sh
~~~~

### 2026-12-23T11:38:07Z tool call: Bash (Wait for the exact interval ceiling)

~~~~
cd WORK/h3; sleep 60; date; grep RES logs/4[4-6]*.log | tail -9 | cut -c1-150; tail -9 logs/exact1.log | grep -v "cert/"; cat logs/46a.log; uptime
~~~~

### 2026-12-23T11:39:07Z output

~~~~
Wed Dec 23 06:39:07 EST 2026
logs/44b.log:RES cert/p2/a_0.75.npz c(7/8) -1.240153 dual cost 5.1e-04 A 0.2412 0.2351 pr 2.5e-04 t 397
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/45.log:RES cert/p1/l_2.25.npz c(7/8) -1.257225 dual cost 6.1e-04 A 0.2486 0.2426 pr 1.8e-04 t 528
logs/45.log:RES cert/p1/l_0.75_1.25.npz c(7/8) -1.301424 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.4e-04 t 393
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
   0.24503
e_up -0.699353774
window of chemical potentials [1.2500,1.7500]
mu in [1.2500,1.7500]: 3 families; A <= 0.24805 if all components have density 7/8, A <= 0.24895 in general
   0.24896
e_up -0.678631374
window of chemical potentials [1.2500,1.7500]
mu in [1.2500,1.7500]: 3 families; A <= 0.25361 if all components have density 7/8, A <= 0.25399 in general
   0.25399
2597438 integers, largest 1024
 06:39:07 up 18 days, 17:34, 11 users,  load average: 16.66, 17.92, 18.05
~~~~

### 2026-12-23T11:39:16Z tool call: SendMessage

~~~~
H3: on the critical interval mu in [1.25, 1.75] all nine certificates are done and accepted by the exact checker, and the ceiling there is A <= 0.24503 with e_up = -0.708408785. This includes the interpolation in mu and the average over densities.

| e_up(7/8) | all components at density 7/8 | general |
|---|---|---|
| -0.708408785 | about 0.244 | 0.24503 |
| -0.699353774 | 0.24805 | 0.24896 |
| -0.678631374 (exact arithmetic) | 0.25361 | 0.25399 |

This is not yet a statement for all ground states: the other mu intervals are still running, and I expect lower ceilings there. The complete family should be finished about 08:00.

**What limits it on this interval:** the density average costs 0.0009 and the interpolation in mu about 0.001. The rest is the operator set.

**After the family is complete** I will test a larger operator set on the critical intervals. The aim is to bring the exact-arithmetic row below 0.25 as well.
~~~~

### 2026-12-23T11:39:18Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 170; date; ls jobs;  grep "RES" logs/4[4-6]*.log | tail -9 | cut -c1-150 | tail -4; cat logs/46a.log; grep "all components" logs/exact1.log | head -1
~~~~

### 2026-12-23T11:39:18Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T11:39:24Z output

~~~~
Command was moved to the background (ID: bg6no7un2) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T11:39:24Z message from the lead agent

~~~~
H3: excellent. Order of work: 1. complete the family over the whole mu window; 2. close the two holes in check_ceiling.py (--lines, window of zero width) if not done, update proof.md (|mu| <= 4+U, sectors, middle coefficients), write README.md, log.md and check_output.txt, and freeze everything in hub/h3/release, so that the referee can start on the final version at about 08:15; 3. only then the larger operator set for the exact-arithmetic row, as a separate family that does not touch release/. The theorem's text names e_up = -0.708408785 (double precision with a proved radius) as the input of the headline and lists the other two rows. In log.md describe the export error and the repeated sector openly, with the numbers before and after. The checker must print one overall verdict as its last line, exit 0 only for a complete family that covers the whole window, and refuse python -O; add the table of assumptions with the program lines that test them, since in every other block that is where the referee found holes.
~~~~

### 2026-12-23T11:39:26Z tool call: Bash (Read the proof before updating it)

~~~~
cd WORK/h3; cat proof.md
~~~~

### 2026-12-23T11:39:26Z tool call: Bash (Read the checker before updating it)

~~~~
cd WORK/h3; sed -n 1,330p cert/check_ceiling.py
~~~~

### 2026-12-23T11:39:26Z output

~~~~
#!/usr/bin/env python3
"""Exact check of a ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model
H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.      
usage: check_ceiling.py inputs.json [--save lines.json]      check_ceiling.py inputs.json --lines lines.json (other energies; arithmetic only, never a check)

phi = a translation-invariant state that minimises e - mu n (energy and density per site) for one mu in the subdifferential of e(n) at
n = 7/8, made invariant under spin rotations, complex conjugation and the point group D4 in which the elements that exchange the axes are
combined with c -> i c.  F = phi(c_{(0,0)u} c_{(1,0)d}) >= 0.  phi([H-mu N,A]) = 0 and phi(X+[H-mu N,X]) >= 0 for local A and X (proof.md).
Part 1, one certificate (mu_c, lambda, operators O_i, group of point operations with a character, integer matrix R, multipliers l_A):
   e - lambda F - sum_ij (R^T R)_ij sum_g chi_j(g) O_i+ g(O_j)  [- the same with g([H-mu_c N,O_j]) for blocks of kind 1]
     - sum_A l_A [H - mu_c N, A]   =   r_1 + r_n n_up + sum_m r_m m          (normal ordering, symmetries of phi; integer arithmetic)
   |phi(m)| <= 1/2 for every monomial m = c+_P c_Q with P != Q, and <= 1 for P = Q.  Hence at mu = mu_c
   lambda F <= e(phi) - c - nu (n(phi)-7/8),   c = r_1 + r_n 7/16 - sum |r_m| b_m,  nu = r_n/2.
Part 2: write the expression of part 1 without squares of kind 0 as e - lambda F - H_c + mu_c C_c.  For mu = (1-t) mu_1 + t mu_2 the
   combination e - lambda F - [(1-t)H_1+t H_2] + mu [(1-t)C_1+t C_2] = (1-t)^2 E_1 + 2t(1-t) E_m + t^2 E_2 with
   E_m = e - lambda F - (H_1+H_2)/2 + (mu_2 C_1 + mu_1 C_2)/2, for which a middle certificate gives a third lower bound.
   e(phi) <= e_up(n') + mu (n(phi) - n') for all n'.
Part 3: every component phi_i of the limit state obeys F_i <= g(n_i - 7/8), g = minimum of such lines; the mean of n_i is 7/8, and
   limsup P_L <= 2 mean(F_i^2) <= 2 (concave envelope at 0 of g^2 on the set g >= 0).   A = 2 limsup sqrt(P_L).
Input rules: every number is checked for type and range before it is used, and magnitudes are added in floating point so that the program
stops before a 64-bit sum can reach 2^62."""
import sys,re,json,time,numpy as np,numba as nb
from fractions import Fraction as F
T0=time.time()
def fail(m): print('REJECTED:',m); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})')
sys.excepthook=malformed
def integer(x,lo,hi,what):
  if type(x) is not int or not lo<=x<=hi: fail(f'{what} mu
[... 14717 characters omitted ...]
 # sum_A l_A q_A A in units 2^-60
    v<<=30; S={site(o) for o in P+Q}
    for a,b in hterms(S): term([a],[b],P,Q,-v); term(P,Q,[a],[b],v)                                  # l [ -c+_a c_b , A ]
    for x in S: p,q=orb(0,*x),orb(1,*x); term([p,q],[q,p],P,Q,v*U); term(P,Q,[p,q],[q,p],-v*U)
  def collect(tab,o,w):
    u=tab[tab[:,0]!=0]; c=canon_all(u[:,0],u[:,1],G)
    for (a,b,s),h,l in zip(c.tolist(),u[:,2].tolist(),u[:,3].tolist()):
      if s: o[a,b]=o.get((a,b),0)+w*s*((h<<30)+l)
  if tabN is not None: collect(tabN,C,-1); del tabN
  collect(tab,res,1); del tab; collect(tabH,H,1); del tabH          # H = sum l_A [H,A] + H part of the ground-state blocks
  parts=[(H,F(-1)),(C,mu)] if ends is None else [(H,F(-1)),(ends[0]['H'],F(-1,2)),(ends[1]['H'],F(-1,2)),(ends[0]['C'],ends[1]['mu']/2),(ends[1]['C'],ends[0]['mu']/2)]
  for o,w in parts:
    if w:
      for k,v in o.items(): res[k]=res.get(k,0)+w*v
  # spin rotations: phi([S+,A])=0, S+ = sum c+_u c_d ; [S+,c+_d]=c+_u, [S+,c_u]=-c_d
  rel=[];seen=set(); todo=list(res); known=set(todo); buf=np.zeros(16,np.int64)
  while todo:
    a,b=todo.pop(); k=decode(a,buf);P=buf[:k].tolist();l=decode(b,buf);Q=buf[:l].tolist()
    for i in range(k+l):
      P1,Q1=P[:],Q[:]
      if i<k:
        if P[i]&1: continue
        P1[i]^=1
      else:
        if not Q[i-k]&1: continue
~~~~

### 2026-12-23T11:39:26Z output

~~~~
# A ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model: statement and proof

## 1. Conventions and statement

- Λ_L = (Z/L)², H_L = −Σ_{⟨xy⟩,σ}(c†_{xσ}c_{yσ} + h.c.) + U Σ_x n_{x↑}n_{x↓}, U = 8. No chemical potential is included in H_L.
- Δ_x = (4√2)⁻¹ Σ_e η_e (c_{x↑}c_{x+e↓} − c_{x↓}c_{x+e↑}), e over the four neighbours, η = +1 (horizontal), −1 (vertical). P_L(ψ) = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩_ψ.
- For every L let S_L be the set of all ground states of H_L (vectors or density matrices, any S_z, any momentum) with N_L electrons, N_L/L² → 7/8. A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}.
- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open rectangles Λ with n|Λ| integer (Lemma 0 of the energy-bound note; for n > 1 use E(Λ,2|Λ|−N) = E(Λ,N) + U(|Λ|−N)).
- [N,M] = q(M)M for a monomial M with q(M) = (number of c†) − (number of c).

**Theorem.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.

*Convexity and continuity of e.* Adding or removing one electron changes E(Λ,·) by at most κ = 4+U upwards (trial states c†_{xσ}ψ, c_{xσ}ψ), so e is Lipschitz. Placing p rectangles with N₁ electrons and q−p rectangles of the same shape with N₂ electrons side by side and using E(Λ∪Λ',N+N') ≤ E(Λ,N) + E(Λ',N') gives e(θn₁+(1−θ)n₂) ≤ θe(n₁)+(1−θ)e(n₂) for rational θ = p/q, and by continuity for all θ.

## 2. From the tori to one infinite-volume state

Let 𝔄 be the CAR algebra over Z², 𝔄₊ its even part (even number of fermion operators; Δ_0 ∈ 𝔄₊), 𝔄_S the algebra of a finite set S. For S of diameter below L/2 the map c_{xσ} ↦ c_{xσ} identifies 𝔄_S with the same algebra on Λ_L.

For a box B of k² sites put Δ_B = k⁻² Σ_{x∈B} Δ_x.

**Lemma 1.** For k < L/2 and any state ω_L on Λ_L with translation average ω̄_L, P_L = ω_L(D†D) ≤ ω̄_L(Δ_B†Δ_B), D = L⁻²Σ_xΔ_x.

*Proof.* D = L⁻²Σ_yΔ_{B+y}. For any operators, (L⁻²Σ_yX_y)†(L⁻²Σ_yX_y) ≤ L⁻²Σ_yX_y†X_y, because L⁻²Σ_y(X_y−X̄)†(X_y−X̄) ≥ 0. ∎

Choose L_j → ∞ and ground states ψ_j ∈ S_{L_j} with 4P_{L_j}(ψ_j) → A². Each ψ_j has fixed electron number, so ω̄_{L_j} vanishes on odd elements. 𝔄 is separable; after passing to a subsequence ω̄_{L_j} converges on all local elements to a state ω on 𝔄. ω is translation invariant and even, and

[... 10569 characters omitted ...]
 a point of D at δ < 0 and one at δ > 0. All of this is rational arithmetic. The largest value over the subintervals of the window is the result. ∎

## 9. Exact check of a certificate

- All numbers in the file must have fixed type and range (operator coefficients: integers ≤ 2¹⁰ in absolute value; coordinates ≤ 15; |l_A| ≤ 2⁴⁴ in units 2⁻³⁰; R in 32-bit integers, units 2⁻³⁰; μ_c, λ rational strings); anything else is rejected.
- R^TR is formed exactly from 15-bit parts, whose sums of products stay below 2⁵³ in double precision, and stored as X_h2³⁰ + X_l.
- Products are normal ordered with Wick's theorem in 64-bit integers. A bound on the sum of all absolute contributions is accumulated in floating point before each product, and the program stops if it reaches 2⁶².
- Each monomial is replaced by the smallest of its 32 images under D4, spin exchange and adjoint, with the sign of (5.1), (5.2), (5.4) and the sign of the reordering; monomials equal to minus an image are zero, and so are odd ones.
- The relations (5.3) are generated from all monomials that occur and used for elimination in rational arithmetic.
- The remaining steps (Sections 7, 8) use rational numbers.

The search for R and l_A (semidefinite programming in floating point) has no influence on validity: any R and l_A give a valid, possibly weak, bound.
~~~~

### 2026-12-23T11:39:46Z tool call: Bash (Check queue progress)

~~~~
cd WORK/h3; date; ls jobs;  grep "RES" logs/4[4-6]*.log | cut -c1-170; cat logs/46a.log; ls -la cert/exact; sed -n 20,40p ../h13/upper/check_upper_exact.py | cut -c1-300
~~~~

### 2026-12-23T11:39:46Z output

~~~~
Wed Dec 23 06:39:46 EST 2026
46b.sh
46c.sh
46d.sh
logs/44.log:RES cert/p1/a_1.25.npz c(7/8) -1.266148 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 357
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
logs/44b.log:RES cert/p2/a_1.75.npz c(7/8) -1.265521 dual cost 4.5e-04 A 0.2522 0.2462 pr 1.7e-04 t 384
logs/44b.log:RES cert/p2/a_1.25.npz c(7/8) -1.266146 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 446
logs/44b.log:RES cert/p2/a_1.25_1.75.npz c(7/8) -1.273751 dual cost 6.5e-04 A 0.2558 0.2497 pr 1.2e-04 t 426
logs/44b.log:RES cert/p2/a_0.75.npz c(7/8) -1.240153 dual cost 5.1e-04 A 0.2412 0.2351 pr 2.5e-04 t 397
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/45.log:RES cert/p1/l_2.25.npz c(7/8) -1.257225 dual cost 6.1e-04 A 0.2486 0.2426 pr 1.8e-04 t 528
logs/45.log:RES cert/p1/l_0.75_1.25.npz c(7/8) -1.301424 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.4e-04 t 393
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
2597438 integers, largest 1024
total 716
drwxrwxr-x  2 USER USER     60 Dec 23 06:27 .
drwxrwxr-x 10 USER USER    560 Dec 23 06:10 ..
-rw-rw-r--  1 USER USER 731496 Dec 23 06:27 n1.npz
def fail(m): print('REJECTED:',m); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:100]})')
sys.excepthook=malformed
if len(sys.argv) not in(2,4): fail('usage: check_upper_exact.py state.npz [p q]')
pq=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)==4 else None
if pq and not(1<=pq[1]<=1000 and abs(pq[0])<=pq[1]): fail('rotation angle')
z=np.load(sys.argv[1],allow_pickle=False)
if sorted(z.files)!=['Lx','Ly','N','body','rec']: fail('unexpected or repeated arrays')
def scalar(k,hi):
  a=z[k]
  if a.dtype!=np.int64 or a.shape!=() or not 1<=int(a)<=hi: fail(f'{k} must be an integer in [1, {hi}]')
  return int(a)
Lx,Ly=scalar('Lx',64),scalar('Ly',16); L=Lx*Ly; N=scalar('N',2*L-1); rec,body=z['rec'],z['body']
if rec.dtype!=np.int16 or body.dtype!=np.int16 or rec.ndim!=2 or rec.shape[1]!=9 or body.ndim!=1: fail('array types or shapes')
body=body.astype(np.int64)
# ---- blocks M[(n,j),(n',j')] of site i.  A label (n,j), j = 0,1,..., stands for the j+1 values m = -j,-j+2,...,j with (N_up,N_dn) = ((n+m)/2,(n-m)/2)
red=[{} for _ in range(L)]; p=0
for i,nl,jl,ns,js,nr,jr,a,b in rec.astype(int).tolist():
  if not(0<=i<L and a>0 and b>0 and nl>=0 and jl>=0 and jr>=0 and (ns,js) in((0,0),(1,1),(2,0)) and nr==nl+ns and abs(jl-jr)==js): fail('block labels')
  if ((nl,jl),ns,(nr,jr)) in red[i]: fail('repeated block')
~~~~

### 2026-12-23T11:40:05Z tool call: Bash (Write the hardened release version of the checker)

~~~~
cd WORK/h3; mkdir -p release/cert release/search; cp cert/check_ceiling.py release/check_ceiling.py; python3 - <<'E'
p='release/check_ceiling.py'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R("""usage: check_ceiling.py inputs.json [--save lines.json]      check_ceiling.py inputs.json --lines lines.json (other energies; arithmetic only, never a check)
""","""usage: check_ceiling.py inputs.json [--save lines.json]
         full check.  The last line is the verdict.  Exit code 0 only if every certificate is accepted and the family covers all mu.
       check_ceiling.py inputs.json --lines lines.json
         arithmetic with other energies, no certificate is read, never a check: exit code 2.
inputs.json: U, e_upper = [[density, upper bound of e(density)], ...] including 7/8, e_lower <= e(7/8), families = [{ends: files at increasing mu,
middles: one file per interval}, ...]; file names relative to inputs.json.  The energy bounds are assumptions here; they have their own proofs.
""")
R("def fail(m): print('REJECTED:',m); sys.exit(1)","def fail(m): print('VERDICT: REJECTED:',m,flush=True); sys.exit(1)")
R("print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})')","print(f'VERDICT: REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})',flush=True)")
R('''  """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8)"""
  return max([F(-100)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(100)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
def ceiling(fams,eup,elo,pieces=8,verbose=True):''','''  """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8), and |mu| <= 4+U because e has this Lipschitz constant"""
  return max([F(-4-U)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(4+U)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
def ceiling(fams,eup,elo,U,pieces=8,verbose=True):''')
R("def window(eup,elo):","def window(eup,elo,U):"); R("lo,hi=window(eup,elo)","lo,hi=window(eup,elo,U)")
R("fail(f'no certificate covers [{float(a0)},{float(b0)}]')","fail(f'incomplete family: no certificate covers mu in [{float(a0)},{float(b0)}]')")
i=s.index("if __name__=='__main__':"); s=s[:i]+'''if __name__=='__main__':
  arg=sys.argv[1:]
  if not(len(arg)==1 or len(arg)==3 and arg[1] in('--save','--lines')): fail('usage: check_ceiling.py inputs.json [--save lines.json | --lines lines.json]')
  w=json.load(open(arg[0]),parse_float=noninteger,parse_constant=noninteger); eup=[(rational(a,'density'),rational(b,'energy')) for a,b in w['e_upper']]; elo=rational(w['e_lower'],'energy'); U=integer(w['U'],0,64,'U')
  if any(not 0<=n<=2 for n,e in eup) or len({n for n,e in eup})<len(eup): fail('density out of range or repeated')
  if N0 not in dict(eup): fail('an upper bound at density 7/8 is required')
  if elo>dict(eup)[N0]: fail('contradictory energy bounds at density 7/8')
  if len(arg)==3 and arg[1]=='--lines':                         # the lines of an earlier accepted run, exact rationals
    z=json.load(open(arg[2])); fams=[[(F(i[0]),F(i[1]),F(i[2]),[(F(a),F(b)) for a,b in i[3]]) for i in f] for f in z['families']]
    if z['U']!=U: fail('U differs')
    A=upward(ceiling(fams,eup,elo,U)); print(f'VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote {arg[2]} (--save), these energies give A <= {float(A)}'); sys.exit(2)
  fams=[]; path=lambda f:os.path.join(os.path.dirname(os.path.abspath(arg[0])),f)
  for g in w['families']:                                      # ends at increasing mu and one middle per interval
    cs=[certificate(path(f),U) for f in g['ends']]
    if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('family: ends in increasing order and one middle per interval')
    if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
    f=[]
    for a,b,m in zip(cs,cs[1:],g['middles']):
      m=certificate(path(m),U,(a,b))
      if m['lam']!=a['lam']: fail('middle certificate with another lambda')
      [a.pop(k) for k in('H','C')]; f.append((a['mu'],b['mu'],a['lam'],[(x['c'],x['nu']) for x in(a,m,b)]))
    fams.append(f)
  if not fams: fail('no certificates')
  if len(arg)==3: json.dump(dict(U=U,families=[[[str(i[0]),str(i[1]),str(i[2]),[[str(a),str(b)] for a,b in i[3]]] for i in f] for f in fams]),open(arg[2],'w'))
  A=upward(ceiling(fams,eup,elo,U))
  print(json.dumps(dict(U=U,density='7/8',A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
  print(f'VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}, given these energy bounds',flush=True); sys.exit(0)
'''
R("import sys,re,json,time,","import sys,os,re,json,time,")
R("H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.      \n","H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.\n")
open(p,'w').write(s)
E
grep -n "assert" release/check_ceiling.py; grep -n "float(A)" release/check_ceiling.py | head
~~~~

### 2026-12-23T11:40:06Z output

~~~~
31:if not __debug__: fail('do not run with -O: assertions are part of the check')
32:def malformed(t,v,tb): print(f'VERDICT: REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})',flush=True)
368:  d=orb(0,0,0); en=can([d],[d]); assert en[1]==1
421:    A=upward(ceiling(fams,eup,elo,U)); print(f'VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote {arg[2]} (--save), these energies give A <= {float(A)}'); sys.exit(2)
436:  print(json.dumps(dict(U=U,density='7/8',A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
437:  print(f'VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}, given these energy bounds',flush=True); sys.exit(0)
~~~~

### 2026-12-23T11:40:30Z tool call: Bash (Write the release version of the proof with placeholders)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('proof.md').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
R("""**Theorem.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.
""","""**Theorem 1.** At U = 8 and density 7/8, A ≤ @A1@ for all ground states.

Input: e(7/8) ≤ −0.708408785 and the upper bounds at the densities 1/2, 3/4, 13/16, 15/16, 1 in the table of Section 10, all evaluated in double precision with a proved bound of the rounding error, and e(7/8) ≥ −0.85250429, checked in exact arithmetic. The same certificates give

| upper bound on e(7/8) | how it is established | ceiling |
|---|---|---|
| −0.708408785 | double precision with a proved error bound | A ≤ @A1@ |
| −0.699353774 | double precision with a proved error bound, simpler trial state | A ≤ @A2@ |
| −0.678631374 | exact integer arithmetic | A ≤ @A3@ |

@EXACTNOTE@

Theorem 1 follows from

**Theorem 2.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.
""")
R("(7.1) *Window.* For μ ∈ ∂e(7/8) and any n', μ(n'−7/8) ≤ e(n') − e(7/8) ≤ e_up(n') − e_low. So μ lies in an interval [μ_lo,μ_hi] computed from the given energies.",
"(7.1) *Window.* For μ ∈ ∂e(7/8) and any n', μ(n'−7/8) ≤ e(n') − e(7/8) ≤ e_up(n') − e_low. Also |μ| ≤ 4+U, because e has the Lipschitz constant κ = 4+U (Section 1). So μ lies in an interval [μ_lo,μ_hi] computed from the given energies: each n' < 7/8 gives a lower limit, each n' > 7/8 an upper limit, and on a side without a density in the list the program uses ∓(4+U). It stops if the interval is empty or a single point, or if a part of it is not covered by a certificate.")
R("(Here φ([H,A]) = 0 for neutral A by Lemma 4.)","(Here φ([H,A]) = 0 for neutral A by Lemma 4.) A middle certificate may contain neither blocks of kind (ii) nor multipliers of charged monomials, since their terms would depend on μ; the program rejects such a file. The multipliers and blocks of kind (ii) of the two end certificates enter E_m through 𝓗₁, 𝓗₂, 𝓒₁, 𝓒₂, which the program keeps as exact coefficient lists.")
R("where p and r are polynomials of degree 2 in t with explicit rational coefficients. On a subinterval of t a polynomial of degree 2 lies between its smallest and largest Bernstein coefficient.",
"where p and r are polynomials of degree 2 in t with explicit rational coefficients. On a subinterval of t a polynomial of degree 2 lies between its smallest and largest Bernstein coefficient. For the subinterval [a,b] and p(t) = (1−t)²c₁ + 2t(1−t)c_m + t²c₂ these three coefficients are P(a,a), P(a,b), P(b,b) with the symmetric bilinear form P(x,y) = (1−x)(1−y)c₁ + (x(1−y)+(1−x)y)c_m + xyc₂; terms linear in μ have the coefficients at a, (a+b)/2, b. The program divides every interval between neighbouring grid values into eight equal parts.")
R("For a real matrix R:\n","The blocks of a certificate are independent of one another: each uses its own G₀ and χ, and no statement is needed about which symmetry sectors occur, whether one is missing or whether one occurs twice. (That only affects how good the bound is.) For a real matrix R:\n")
R("- The remaining steps (Sections 7, 8) use rational numbers.\n","""- The remaining steps (Sections 7, 8) use rational numbers.
- The last line of the output is one verdict. The exit code is 0 only if every certificate is accepted and the families cover the whole window of μ. With `--lines` the program reads no certificate; it then says so and ends with exit code 2.
""")
s+="""
## 10. Assumptions, and where the program tests them

Energy bounds used as input. The program does not prove them; it tests only that they are consistent. They are proved in the energy-bound note.

| quantity | value | arithmetic |
|---|---|---|
| e(7/8) ≥ | −0.85250429 | exact |
| e(7/8) ≤ | −0.708408785 (headline), −0.699353774 | double precision, proved error bound |
| e(7/8) ≤ | −0.678631374 | exact |
| e(1) ≤ | −0.480266022 | double precision, proved error bound |
| e(15/16) ≤ | −0.588554295 | double precision, proved error bound |
| e(13/16) ≤ | −0.784791268 | double precision, proved error bound |
| e(3/4) ≤ | −0.868774470 | double precision, proved error bound |
| e(1/2) ≤ | −0.966147961 | double precision, proved error bound |

Conditions of the proof on the contents of the files, with the lines of `check_ceiling.py` that test them:

@LINETABLE@

Not tested by the program: the statements of Sections 2 to 8, the energy bounds above, and the correctness of Python, NumPy and Numba integer arithmetic and of double-precision products and sums of integers below 2⁵³.
"""
open('release/proof.md','w').write(s)
E
grep -n "e(φ) ≤ e_up\|Lemma 0" release/proof.md; date; grep "RES" logs/4[4-6]*.log | cut -c1-120 | tail -14; cat logs/46a.log
~~~~

### 2026-12-23T11:40:30Z output

~~~~
8:- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open rectangles Λ with n|Λ| integer (Lemma 0 of the energy-bound note; for n > 1 use E(Λ,2|Λ|−N) = E(Λ,N) + U(|Λ|−N)).
153:(8.1) e(φ) ≤ e_up(n') − μ(n'−7/8) + μδ for every n' in the list.
Wed Dec 23 06:40:30 EST 2026
logs/44.log:RES cert/p1/a_1.25_1.75.npz c(7/8) -1.274045 dual cost 6.8e-04 A 0.2559 0.2499 pr 1.3e-04 t 336
logs/44b.log:RES cert/p2/a_1.75.npz c(7/8) -1.265521 dual cost 4.5e-04 A 0.2522 0.2462 pr 1.7e-04 t 384
logs/44b.log:RES cert/p2/a_1.25.npz c(7/8) -1.266146 dual cost 4.8e-04 A 0.2525 0.2464 pr 1.8e-04 t 446
logs/44b.log:RES cert/p2/a_1.25_1.75.npz c(7/8) -1.273751 dual cost 6.5e-04 A 0.2558 0.2497 pr 1.2e-04 t 426
logs/44b.log:RES cert/p2/a_0.75.npz c(7/8) -1.240153 dual cost 5.1e-04 A 0.2412 0.2351 pr 2.5e-04 t 397
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/45.log:RES cert/p1/l_2.25.npz c(7/8) -1.257225 dual cost 6.1e-04 A 0.2486 0.2426 pr 1.8e-04 t 528
logs/45.log:RES cert/p1/l_0.75_1.25.npz c(7/8) -1.301424 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.4e-04 t 393
logs/45.log:RES cert/p1/l_1.75_2.25.npz c(7/8) -1.272182 dual cost 6.0e-04 A 0.2551 0.2491 pr 1.5e-04 t 329
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
2597438 integers, largest 1024
~~~~

### 2026-12-23T11:40:42Z tool call: Bash (Test compact storage of a certificate)

~~~~
cd WORK/h3; cat > est/pack.py <<'E'
# pack.py in.npz out.npz [bits]: drop the lowest bits of R (units 2^-30 kept) and compress with LZMA
import sys,io,zipfile,numpy as np
def pack(f,out,bits=7):
  z=np.load(f,allow_pickle=False)
  with zipfile.ZipFile(out,'w',zipfile.ZIP_LZMA) as w:
    for k in z.files:
      a=z[k]
      if k[0]=='R' and bits: a=(((a.astype(np.int64)+(1<<(bits-1)))>>bits)<<bits).astype(np.int32)
      t=io.BytesIO(); np.save(t,a); w.writestr(k+'.npy',t.getvalue())
if __name__=='__main__': pack(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 7)
E
P=python; export OMP_NUM_THREADS=1; for b in 0 7 9 11; do $P est/pack.py cert/p2/a_1.75.npz cert/t/pk$b.npz $b; ls -la cert/t/pk$b.npz | cut -c30-60; done; $P - <<'E'
import numpy as np
z=np.load('cert/p2/a_1.75.npz'); print({k:(z[k].shape,abs(z[k]).max()) for k in z.files if k[0]=='R'}); print(len(z['ops']),len(z['lam']))
E
$P est/one1.py cert/t/pk9.npz cert/t/pk11.npz | grep EXACT
~~~~

### 2026-12-23T11:42:34Z output

~~~~
[row withheld: process or commit list]
{'R0': ((118, 421), np.int32(331283804)), 'R1': ((7, 94), np.int32(108818425)), 'R2': ((120, 427), np.int32(330123829)), 'R3': ((5, 93), np.int32(17101522)), 'R4': ((182, 680), np.int32(563909810)), 'R5': ((2, 26), np.int32(92499432)), 'R6': ((1, 21), np.int32(52318788)), 'R7': ((2, 22), np.int32(144761570)), 'R8': ((1, 11), np.int32(69231846)), 'R9': ((1, 11), np.int32(96298337)), 'R10': ((1, 10), np.int32(78604934))}
129972 47577
EXACT cert/t/pk9.npz nu 2.5149 c -1.271031 0.24462 0.24856 0.25459 0.25757
EXACT cert/t/pk11.npz nu 2.5149 c -1.288760 0.25233 0.25626 0.26229 0.26527
~~~~

### 2026-12-23T11:42:52Z tool call: Bash (Write and run the tests of the final evaluation)

~~~~
cd WORK/h3; ls -la cert/w1/*1.25* cert/w1/a_1.75.npz | cut -c30-120; mkdir -p release/tests/small; cp cert/w1/a_1.25.npz cert/w1/a_1.75.npz cert/w1/a_1.25_1.75.npz release/tests/small/; sed 's/import check_ceiling as cc/sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))\nimport check_ceiling as cc/' cert/test_reject.py > release/tests/test_reject.py; grep -n "^import\|check_ceiling" cert/test_gauss.py cert/test_average.py | head; sed -n 14,60p cert/test_reject.py >/dev/null
cat > release/tests/test_final.py <<'E'
#!/usr/bin/env python3
"""The final evaluation of check_ceiling.py: incomplete, contradictory or forged input must not give exit code 0.
Uses three small certificates and INVENTED energies whose window of mu is [1.3,1.7]; the resulting numbers have no physical meaning."""
import sys,os,json,copy,subprocess,tempfile
H=os.path.dirname(os.path.abspath(__file__)); PR=os.path.join(H,'..','check_ceiling.py'); tmp=tempfile.mkdtemp(); f=[f'{H}/small/a_{k}.npz' for k in('1.25','1.75','1.25_1.75')]
#  e_lower = e_upper(7/8) = -0.7 :  mu <= (e(1)+0.7)/(1/8) = 1.7  and  mu >= (-0.7-e(3/4))/(1/8) = 1.3
base=dict(U=8,e_upper=[['7/8','-0.7'],['1','-0.4875'],['3/4','-0.8625']],e_lower='-0.7',families=[dict(ends=f[:2],middles=f[2:])]); bad=0
def run(w,*a,opt=[]):
  json.dump(w,open(f'{tmp}/i.json','w')); r=subprocess.run([sys.executable,*opt,PR,f'{tmp}/i.json',*a],capture_output=True,text=True); return r.returncode,(r.stdout.strip().split('\n') or [''])[-1]
def case(name,ch,code=1,args=(),opt=[]):
  global bad
  w=copy.deepcopy(base); ch(w); c,l=run(w,*args,opt=opt); ok=c==code and l.startswith({0:'VERDICT: ACCEPTED',1:'VERDICT: REJECTED',2:'VERDICT: NOT A CHECK'}[code]); bad+=not ok; print('ok   ' if ok else 'WRONG',name,'| exit',c,'|',l[:150],flush=True)
e=lambda w,i,v:w['e_upper'][i].__setitem__(1,v); F=lambda w:w['families'][0]
case('the undamaged family is accepted',lambda w:None,0,('--save',f'{tmp}/l.json'))
case('window larger than the family, upper side',lambda w:e(w,1,'-0.48'))
case('window larger than the family, lower side',lambda w:e(w,2,'-0.87'))
case('no density above 7/8',lambda w:w['e_upper'].pop(1))
case('no density below 7/8',lambda w:w['e_upper'].pop(2))
case('no bound at density 7/8',lambda w:w['e_upper'].pop(0))
case('density given twice',lambda w:w['e_upper'].append(['7/8','-0.9']))
case('window of zero width',lambda w:(e(w,1,'-0.5'),e(w,2,'-0.9')))
case('empty window',lambda w:(e(w,1,'-0.6'),e(w,2,'-0.9')))
case('upper bound below the lower bound',lambda w:e(w,0,'-0.71'))
case('density above 2',lambda w:w['e_upper'].append(['5/2','1']))
case('energy given as a floating-point number',lambda w:e(w,0,-0.7))
case('no family',lambda w:w.__setitem__('families',[]))
case('one end only',lambda w:(F(w)['ends'].pop(),F(w)['middles'].pop()))
case('middle certificate missing',lambda w:F(w)['middles'].pop())
case('ends in the wrong order',lambda w:F(w)['ends'].reverse())
case('end used as middle certificate',lambda w:F(w)['middles'].__setitem__(0,f[0]))
case('middle used as end certificate',lambda w:F(w)['ends'].__setitem__(1,f[2]))
case('file does not exist',lambda w:F(w)['ends'].__setitem__(1,'nothing.npz'))
case('U = 6',lambda w:w.__setitem__('U',6))
case('python -O',lambda w:None,1,opt=['-O'])
case('--lines with an earlier result is not a check',lambda w:None,2,('--lines',f'{tmp}/l.json'))
json.dump(dict(U=8,families=[[['0','3','1',[['100','0']]*3]]]),open(f'{tmp}/forged.json','w')); case('--lines with a forged file is not a check',lambda w:None,2,('--lines',f'{tmp}/forged.json'))
print('FAIL' if bad else 'PASS'); sys.exit(bad>0)
E
OMP_NUM_THREADS=1 timeout 170 python release/tests/test_final.py
~~~~

### 2026-12-23T11:45:36Z output

~~~~
Exit code 1
 17459 Dec 23 04:17 cert/w1/a_0.75_1.25.npz
 18823 Dec 23 04:17 cert/w1/a_1.25.npz
[row withheld: process or commit list]
 17581 Dec 23 04:17 cert/w1/a_1.25_1.75.npz
 19209 Dec 23 04:17 cert/w1/a_1.75.npz
 17267 Dec 23 04:18 cert/w1/f_0.75_1.25.npz
 17596 Dec 23 04:18 cert/w1/f_1.25.npz
[row withheld: process or commit list]
 17773 Dec 23 04:18 cert/w1/f_1.25_1.75.npz
 17985 Dec 23 04:18 cert/w1/g_0.75_1.25.npz
 17472 Dec 23 04:18 cert/w1/g_1.25.npz
[row withheld: process or commit list]
 17416 Dec 23 04:19 cert/w1/g_1.25_1.75.npz
 17933 Dec 23 04:23 cert/w1/l_0.75_1.25.npz
 17836 Dec 23 04:23 cert/w1/l_1.25.npz
[row withheld: process or commit list]
 17674 Dec 23 04:23 cert/w1/l_1.25_1.75.npz
 18358 Dec 23 04:24 cert/w1/r_0.75_1.25.npz
 17990 Dec 23 04:24 cert/w1/r_1.25.npz
[row withheld: process or commit list]
 17622 Dec 23 04:24 cert/w1/r_1.25_1.75.npz
cert/test_gauss.py:6:import sys,json,time,numpy as np,numba as nb
cert/test_gauss.py:8:import check_ceiling as cc
cert/test_average.py:2:"""Independent floating-point check of the last step of check_ceiling.py: for a grid of mu the largest mean of F^2 over distributions of the
cert/test_average.py:4:import sys,json,numpy as np
ok    the undamaged family is accepted | exit 0 | VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.47282 for all ground states at density 7/8, U=8, given these energy bounds
ok    window larger than the family, upper side | exit 1 | VERDICT: REJECTED: incomplete family: no certificate covers mu in [1.75,1.76]
WRONG window larger than the family, lower side | exit 0 | VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.46421 for all ground states at density 7/8, U=8, given these energy bounds
ok    no density above 7/8 | exit 1 | VERDICT: REJECTED: incomplete family: no certificate covers mu in [1.75,12.0]
ok    no density below 7/8 | exit 1 | VERDICT: REJECTED: incomplete family: no certificate covers mu in [-12.0,1.25]
ok    no bound at density 7/8 | exit 1 | VERDICT: REJECTED: an upper bound at density 7/8 is required
ok    density given twice | exit 1 | VERDICT: REJECTED: density out of range or repeated
ok    window of zero width | exit 1 | VERDICT: REJECTED: the window of chemical potentials is empty or a point: contradictory energy bounds
ok    empty window | exit 1 | VERDICT: REJECTED: the window of chemical potentials is empty or a point: contradictory energy bounds
ok    upper bound below the lower bound | exit 1 | VERDICT: REJECTED: contradictory energy bounds at density 7/8
ok    density above 2 | exit 1 | VERDICT: REJECTED: density out of range or repeated
ok    energy given as a floating-point number | exit
[... 148 characters omitted ...]
1 | VERDICT: REJECTED: family: ends in increasing order and one middle per interval
ok    middle certificate missing | exit 1 | VERDICT: REJECTED: family: ends in increasing order and one middle per interval
ok    ends in the wrong order | exit 1 | VERDICT: REJECTED: family: ends in increasing order and one middle per interval
ok    end used as middle certificate | exit 1 | VERDICT: REJECTED: kind of the block must be an integer in [0, 0], got 1
ok    middle used as end certificate | exit 1 | VERDICT: REJECTED: family: ends in increasing order and one middle per interval
ok    file does not exist | exit 1 | VERDICT: REJECTED: malformed file or failed assertion (FileNotFoundError: [Errno 2] No such file or directory: '/tmp/tmpfxjxd9x0/nothing.npz')
ok    U = 6 | exit 1 | VERDICT: REJECTED: U differs from the input file
ok    python -O | exit 1 | VERDICT: REJECTED: do not run with -O: assertions are part of the check
ok    --lines with an earlier result is not a check | exit 2 | VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote /tmp/tmpfxjxd9x0/l.json (--save), these energies give A <= 0.47282
ok    --lines with a forged file is not a check | exit 2 | VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote /tmp/tmpfxjxd9x0/forged.json (--save), these energies give A <= 1e-05
FAIL
~~~~

### 2026-12-23T11:45:42Z tool call: Bash (Fix the test input and copy the other tests)

~~~~
cd WORK/h3; sed -i "s/lower side',lambda w:e(w,2,'-0.87')/lower side',lambda w:e(w,2,'-0.85')/" release/tests/test_final.py; sed -i 's/import sys,os,json,copy,subprocess,tempfile/import sys,os,json,copy,subprocess,tempfile,shutil/; s/^print(.FAIL. if bad/shutil.rmtree(tmp); &/' release/tests/test_final.py; tail -1 release/tests/test_final.py; sed 's/import check_ceiling as cc/sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))\nimport check_ceiling as cc/; s/^import sys,json,time/import sys,os,json,time/' cert/test_gauss.py > release/tests/test_gauss.py; cp cert/test_average.py release/tests/; sed -n 1,12p release/tests/test_gauss.py; tail -5 cert/test_reject.py; date; grep RES logs/4[4-6]*.log | cut -c1-120 | tail -14; cat logs/46a.log; ls jobs
~~~~

### 2026-12-23T11:45:43Z tool call: Bash (Run the tests against the release checker)

~~~~
cd WORK/h3/release; export OMP_NUM_THREADS=1; P=python; timeout 80 $P tests/test_final.py | grep -v "^ok"; timeout 90 $P tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz | grep -v "^ok\|squares" | tail -12
~~~~

### 2026-12-23T11:45:46Z output

~~~~
shutil.rmtree(tmp); print('FAIL' if bad else 'PASS'); sys.exit(bad>0)
#!/usr/bin/env python3
"""Test of the exact checker on states with known moments: random translation-invariant quasi-free states with d-wave pairing (real, singlet).
The left side of the identity of a certificate, h - lambda F - S - H + mu C, is evaluated term by term as expectation values of the raw,
unordered operator strings (Pfaffians of two-point functions; no normal ordering, no canonical forms).  The right side is the reduced polynomial of
the checker.  Both must agree for every such state.  usage: test_gauss.py cert.npz [cert2.npz middle.npz]"""
import sys,os,json,time,numpy as np,numba as nb
from fractions import Fraction as F
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import check_ceiling as cc
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]; GA=np.array(G,np.int64)
W=40                                                             # table of two-point functions for |r| < W
def state(seed,pair=1.):
# window and list of lines
m=cc.certificate(f[2],8,(c1,c2)); fam=[[(c1['mu'],c2['mu'],c1['lam'],[(x['c'],x['nu']) for x in(c1,m,c2)])]]; eup=[(F(7,8),F('-0.685484795')),(F(1),F('-0.461356589')),(F(1,2),F('-0.962545650'))]
try: cc.ceiling(fam,eup,F('-0.85250429'),verbose=False); expect('rejects: window not covered',False)
except SystemExit: expect('rejects: window not covered',True)
import shutil; shutil.rmtree(tmp); print('PASS' if not bad else f'FAIL {bad}'); sys.exit(bad>0)
Wed Dec 23 06:45:46 EST 2026
logs/44b.log:RES cert/p2/a_1.25_1.75.npz c(7/8) -1.273751 dual cost 6.5e-04 A 0.2558 0.2497 pr 1.2e-04 t 426
logs/44b.log:RES cert/p2/a_0.75.npz c(7/8) -1.240153 dual cost 5.1e-04 A 0.2412 0.2351 pr 2.5e-04 t 397
logs/44b.log:RES cert/p2/a_2.25.npz c(7/8) -1.249931 dual cost 4.3e-04 A 0.2454 0.2394 pr 1.7e-04 t 355
logs/44b.log:RES cert/p2/a_0.75_1.25.npz c(7/8) -1.268748 dual cost 4.8e-04 A 0.2536 0.2476 pr 1.5e-04 t 284
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/45.log:RES cert/p1/l_2.25.npz c(7/8) -1.257225 dual cost 6.1e-04 A 0.2486 0.2426 pr 1.8e-04 t 528
logs/45.log:RES cert/p1/l_0.75_1.25.npz c(7/8) -1.301424 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.4e-04 t 393
logs/45.log:RES cert/p1/l_1.75_2.25.npz c(7/8) -1.272182 dual cost 6.0e-04 A 0.2551 0.2491 pr 1.5e-04 t 329
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_2.25.npz c(7/8) -1.278736 dual cost 7.3e-04 A 0.2579 0.2519 pr 1.8e-04 t 373
2597438 integers, largest 1024
46c.sh
46d.sh
~~~~

### 2026-12-23T11:47:31Z output

~~~~
Terminated                 timeout 80 $P tests/test_final.py | grep -v "^ok"
VERDICT: REJECTED: U differs from the input file
VERDICT: REJECTED: mu: not a rational number
VERDICT: REJECTED: lambda or mu out of range
VERDICT: REJECTED: R: type or shape
VERDICT: REJECTED: R: type or shape
VERDICT: REJECTED: R: type or shape
VERDICT: REJECTED: arrays do not match the list of blocks
VERDICT: REJECTED: arrays do not match the list of blocks
VERDICT: REJECTED: integer range
VERDICT: REJECTED: charged multiplier in a middle certificate
VERDICT: REJECTED: kind of the block must be an integer in [0, 0], got 1
VERDICT: REJECTED: malformed file or failed assertion (TypeError: ceiling() missing 1 required positional argument: 'U')
~~~~

### 2026-12-23T11:47:35Z tool call: Bash (Run both test programs with a log)

~~~~
cd WORK/h3/release; export OMP_NUM_THREADS=1; P=python; sed -i "s/cc.ceiling(fam,eup,F('-0.85250429'),verbose=False)/cc.ceiling(fam,eup,F('-0.85250429'),8,verbose=False)/" tests/test_reject.py; (nohup $P tests/test_final.py > ../logs/tf.log 2>&1; nohup $P tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz > ../logs/tr.log 2>&1) & sleep 165; tail -1 WORK/h3/logs/t[fr].log; grep WRONG ../logs/t[fr].log
~~~~

### 2026-12-23T11:50:20Z output

~~~~
ok    middle used as end certificate | exit 1 | VERDICT: REJECTED: family: ends in increasing order and one middle per interval
~~~~

### 2026-12-23T11:50:35Z tool call: Bash (Generate the table of tested conditions)

~~~~
cd WORK/h3; cat > est/lines.py <<'E'
# table of tested conditions with the line numbers of release/check_ceiling.py
L=open('release/check_ceiling.py').read().split('\n')
def ln(*pats):
  o=[]
  for p in pats:
    k=[i+1 for i,l in enumerate(L) if p in l]; assert k,p; o+=k
  return ', '.join(map(str,sorted(set(o))))
T=[('U is an integer, the same in all certificates and in the input (Section 1)',["fail('U differs from the input file')","U=integer(w['U']"]),
('0 ≤ n′ ≤ 2, no density twice, 7/8 is in the list (Theorem 2)',["density out of range or repeated","an upper bound at density 7/8 is required"]),
('e_low ≤ e_up(7/8); the window is an interval of positive length (7.1)',["contradictory energy bounds at density 7/8","empty or a point"]),
('|μ| ≤ 4+U and μ_lo, μ_hi from the energies (7.1)',["return max([F(-4-U)]"]),
('every μ in the window is covered by at least one family (Section 7)',["incomplete family"]),
('one λ > 0 in a family, also in the middle certificates (Section 7)',["one positive lambda per family","middle certificate with another lambda"]),
('ends at increasing μ, exactly one middle certificate per interval (Section 7)',["ends in increasing order and one middle"]),
('a middle certificate has no ground-state blocks and no charged multipliers (Section 7)',["0,1 if ends is None else 0","charged multiplier in a middle certificate"]),
('every O_j has a definite charge and is not zero (Lemma 5)',["operator without a definite charge"]),
('the charges in a block have the same parity (Lemma 5)',["even and odd operators in one block"]),
('G₀ is a group and χ a character with values ±1 (Lemma 5)',["not a group with a character","fail('character')"]),
('χ_j = χ·B1^((q_j−q_1)/2) is computed, not read (Lemma 5)',["chi=I6("]),
('R is a real matrix of the right shape; R^TR is formed by the program, so it is positive semidefinite (Lemma 5)',["fail('R: type or shape')","R^T R = hi 2^30"]),
('multipliers belong to monomials of even charge without repeated orbitals (Lemma 4)',["len(set(P))<len(P)"]),
('[H,A] contains all terms of H that touch A (Section 4)',["for a,b in hterms(S): term(","for a,b in hterms(S): pmul("]),
('|φ(M)| ≤ 1 for P = Q and ≤ ½ otherwise (Lemma 6)',["l1=sum(abs(v)"]),
('a monomial that does not fit the code (more than 6+6 operators, extent above 15) stops the program',["if kp>6 or kq>6: return 1","if x>15 or y>15: return -1,-1","operator range too large","fail('range')"]),
('no 64-bit sum can overflow',["if sab>=2.**62: return -3.","if sab>=2.0**62","fail('integer range')"]),
('all numbers in the files have the stated type and range; no missing or additional arrays',["def integer(","def rational(","def noninteger(","arrays do not match the list of blocks"]),
('densities with g(δ) < 0 are excluded, all break points are used (Section 8)',["pts.add(-s/r)","pts.add((s2-s)/(r-r2))","val={p:g(p)**2"]),
('the result is rounded upwards',["if A*A<A2: fail('rounding')"]),
('the program is not run with -O',["if not __debug__"])]
print('| condition | lines |\n|---|---|'); [print(f'| {a} | {ln(*b)} |') for a,b in T]
E
python3 est/lines.py; tail -2 logs/tf.log; tail -1 logs/tr.log; date
~~~~

### 2026-12-23T11:50:35Z output

~~~~
| condition | lines |
|---|---|
| U is an integer, the same in all certificates and in the input (Section 1) | 230, 414 |
| 0 ≤ n′ ≤ 2, no density twice, 7/8 is in the list (Theorem 2) | 415, 416 |
| e_low ≤ e_up(7/8); the window is an interval of positive length (7.1) | 378, 417 |
| |μ| ≤ 4+U and μ_lo, μ_hi from the energies (7.1) | 374 |
| every μ in the window is covered by at least one family (Section 7) | 383 |
| one λ > 0 in a family, also in the middle certificates (Section 7) | 426, 430 |
| ends at increasing μ, exactly one middle certificate per interval (Section 7) | 425 |
| a middle certificate has no ground-state blocks and no charged multipliers (Section 7) | 265, 309 |
| every O_j has a definite charge and is not zero (Lemma 5) | 253 |
| the charges in a block have the same parity (Lemma 5) | 278 |
| G₀ is a group and χ a character with values ±1 (Lemma 5) | 267, 269, 271, 274 |
| χ_j = χ·B1^((q_j−q_1)/2) is computed, not read (Lemma 5) | 279 |
| R is a real matrix of the right shape; R^TR is formed by the program, so it is positive semidefinite (Lemma 5) | 281, 283 |
| multipliers belong to monomials of even charge without repeated orbitals (Lemma 4) | 304 |
| [H,A] contains all terms of H that touch A (Section 4) | 218, 313 |
| |φ(M)| ≤ 1 for P = Q and ≤ ½ otherwise (Lemma 6) | 369 |
| a monomial that does not fit the code (more than 6+6 operators, extent above 15) stops the program | 68, 72, 101, 184, 292, 300 |
| no 64-bit sum can overflow | 128, 294, 306 |
| all numbers in the files have the stated type and range; no missing or additional arrays | 34, 37, 40, 240 |
| densities with g(δ) < 0 are excluded, all break points are used (Section 8) | 397, 399, 400 |
| the result is rounded upwards | 409 |
| the program is not run with -O | 31 |
ok    --lines with a forged file is not a check | exit 2 | VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote /tmp/tmp822g3f3n/forged.json (--save), these energies give A <= 1e-05
PASS
Wed Dec 23 06:50:35 EST 2026
~~~~

### 2026-12-23T11:50:58Z tool call: Bash (Write the README template for the release)

~~~~
cd WORK/h3; sed -i "s/('|μ| ≤ 4+U and/('−(4+U) ≤ μ ≤ 4+U and/; s/('|φ(M)| ≤ 1 for P = Q and ≤ ½ otherwise (Lemma 6)'/('the residual costs r_M·1 for P = Q and r_M·½ otherwise, in absolute value (Lemma 6)'/" est/lines.py
cat > est/README_release.md <<'E'
# A certified ceiling on uniform d-wave pair order at U = 8, density 7/8

**Result.** In the square-lattice Hubbard model (t = 1, t' = 0, U = 8) at density 7/8 and zero temperature, A ≤ @A1@ for all ground states.

A = 2 limsup_L (sup P_L)^{1/2} on L×L tori with N_L electrons, N_L/L² → 7/8. P_L = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩, Δ_x the nearest-neighbour d-wave singlet pair operator with the prefactor 1/(4√2). The supremum is over **all** ground states with N_L electrons: any spin, any momentum, any mixture. The density alone gives 0.573.

| upper bound on e(7/8) used | how it is established | ceiling |
|---|---|---|
| −0.708408785 (headline) | double precision with a proved bound of the rounding error | **A ≤ @A1@** |
| −0.699353774 | the same, simpler trial state | A ≤ @A2@ |
| −0.678631374 | exact integer arithmetic | A ≤ @A3@ |

@EXACTNOTE@

## What is certified, and what it rests on

- The certificates (integer matrices and integer multipliers) are checked in integer and rational arithmetic. They contain no energy bound.
- The ceiling is an explicit function of the energy bounds: e(7/8) ≥ −0.85250429 (exact arithmetic), the bound on e(7/8) in the table, and upper bounds at the densities 1/2, 3/4, 13/16, 15/16 and 1, which fix the range of the chemical potential. All upper bounds except −0.678631374@EXACTDENS@ are double precision with a proved error bound. They have their own certificates and proofs.
- `proof.md` proves the step from finite tori to the inequalities that the program checks. Section 10 lists every assumption with the program lines that test it.

## Limits

- An upper limit on A does not show that pairing exists. A = 0 is compatible with this result.
- The bound concerns uniform d-wave order of nearest-neighbour singlet pairs. It does not limit pair-density waves or other pair operators.
- It is far from tight. The variational energy is well above the best numerical estimates of the ground-state energy, and the operator set is finite. Per 0.01 by which e_up(7/8) is lowered, the ceiling falls by about 0.0043.
- It is stated for U = 8, t' = 0 and density 7/8 only.

## Method

1. P_L is at most the box average ⟨Δ_B†Δ_B⟩. For L → ∞ this gives a translation-invariant state of the infinite lattice; its ergodic components φ satisfy limsup P_L ≤ mean |φ(Δ)|².
2. All components minimise e − μn for the same μ, which lies in a window fixed by the energy bounds. So φ([H−μN,A]) = 0 and φ(X†[H−μN,X]) ≥ 0 for local A and X, including operators that change the electron number.
3. Sums of squares on the infinite lattice plus these relations give, for a given μ, an inequality e(φ) − λF(φ) ≥ c + ν(n(φ) − 7/8), with F = φ(c_{0↑}c_{(1,0)↓}) and A² ≤ 8 mean F².
4. e(φ) ≤ e_up(n') + μ(n(φ) − n'). Three such inequalities with different ν control the average over components of different density.
5. Between two values of μ the combination of two certificates is quadratic in the interpolation parameter. A third certificate bounds the middle Bernstein coefficient, so a few values of μ cover the window.

The certificates were found by semidefinite programming in floating point (`search/`). The search has no influence on validity.

## Files

| Path | Content |
|---|---|
| `proof.md` | statement, proof, table of assumptions |
| `check_ceiling.py` | exact checker; does not import the search code |
| `inputs.json`, `inputs_seam.json`, `inputs_exact.json` | energy bounds of the three rows and the list of certificates |
| `cert/` | certificates: `a_` main family, `l_` and `r_` side families with smaller and larger ν; one number in the name = end at this μ, two numbers = middle certificate of this interval |
| `lines.json` | the resulting inequalities as exact rationals, written by the checker |
| `tests/test_gauss.py` | the identity behind a certificate, evaluated independently on quasi-free paired states (Pfaffians of raw operator strings) |
| `tests/test_reject.py` | damaged and forged certificates must be rejected |
| `tests/test_final.py` | incomplete families, contradictory energies, forged line files, `python -O` must not give exit code 0 |
| `tests/test_average.py` | the average over densities as a linear program |
| `check_output.txt` | output of the checker and the tests |
| `search/` | search code |
| `log.md` | what was tried, including errors made and corrected |

## Reproduce

Python 3 with NumPy and Numba (SciPy for `test_average.py`). One core, about @TIME@ minutes, 2 GB.

```
python check_ceiling.py inputs.json --save lines.json        # last line: VERDICT: ACCEPTED ..., exit code 0
python check_ceiling.py inputs_seam.json
python check_ceiling.py inputs_exact.json
python tests/test_final.py
python tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz
python tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz
python tests/test_average.py inputs.json lines.json
```

`python check_ceiling.py other.json --lines lines.json` re-evaluates the ceiling for other energies in a second. It reads no certificate, says so, and ends with exit code 2.
E
date; grep RES logs/4[4-6]*.log | cut -c1-120 | tail -3; cat logs/46a.log; ls jobs; tail -1 logs/tr.log
~~~~

### 2026-12-23T11:50:58Z output

~~~~
Wed Dec 23 06:50:58 EST 2026
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_2.25.npz c(7/8) -1.278736 dual cost 7.3e-04 A 0.2579 0.2519 pr 1.8e-04 t 373
logs/46.log:RES cert/p1/r_0.75_1.25.npz c(7/8) -1.361575 dual cost 9.4e-04 A 0.2940 0.2879 pr 1.7e-04 t 340
2597438 integers, largest 1024
46c.sh
46d.sh
ok    rejects: entries that would overflow 64-bit sums
~~~~

### 2026-12-23T11:51:02Z tool call: Bash (Read the start of the log)

~~~~
cd WORK/h3; head -20 log.md | cut -c1-900
~~~~

### 2026-12-23T11:51:02Z output

~~~~
# Log: ceiling on uniform d-wave pair order

What was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.

1. **Exact diagonalisation with a d-wave pair field** (10-site torus, density 7/8): A = 0.10 at e = −0.699, 0.22 at −0.671, 0.36 at −0.539. The variational energy alone cannot give 0.25 with the certified upper bound: states with large pairing exist only 0.03 above the ground state.
2. **Sums of squares with the energy only**: ceilings 0.33 (at e_up = −0.683), 0.31 (at −0.72).
3. **Free relations**: stationarity ω([H−μN,A]) = 0 for neutral A only: small gain. With charged A (needs μ): main gain, 0.33 → 0.285 for the same operator set.
4. **Bug found**: relations whose moments occur in no block made the linear system singular, and the pseudo-inverse then dropped all relations. Fixed with a small proximal term. The affected runs were discarded.
5. **Local stability φ(X†[H−μN,X]) ≥ 0**: about −0.002 in A for c and nc within distance 2–3. No measurable gain from pair or hopping operators X.
6. **Operator families** (table below, floating point, μ = 1.7, λ = 2.5·2√2, all densities equal to 7/8).
7. **Dependence on μ** is weak between 1.25 and 2.25 and the ceiling falls outside.
8. **Interpolation in μ**: bounding the remainder t(1−t)(μ₂−μ₁)φ(C₂−C₁) term by term costs 0.043 in energy for Δμ = 0.5. A third certificate for the middle Bernstein coefficient reduces this to 0.004 at the coefficient and about 0.001 in the final energy.
9. **Average over components of different density**: one line in δ with a variance bound was poor (+0.02 in A). Three lines (slope from the fixed-density solution, one flatter, one steeper) leave +0.001 to +0.004. Badly placed side lines gave 0.546 for the first complete family. A further loss came from allowing densities where the bound on F is negative; such densities cannot occur and are now excluded.

| set | operators added | A at e_up = −0.6855 | −0.70 | −0.72 |
|---|---|---|---|---|
| b0 | {'R1': 4, 'Ecs': ((0, 3), (1, 2)), 'R2': 2}  | 0.2848 | 0.2790 | 0.2710 |
| b13 | {'R1': 4, 'Ecs': ((0, 3), (1, 3)), 'R2': 2}  | 0.2775 | 0.2717 | 0.2637 |
| b05 | {'R1': 6, 'Ecs': ((0, 5), (1, 2)), 'R2': 2}  | 0.2826 | 0.2768 | 0.2688 |
| b22 | {'R1': 4, 'Ecs': ((0, 3), (1, 2), (2, 2)), 'R2': 2}  | 0.2692 | 0.2634 | 0.2554 |
~~~~

### 2026-12-23T11:51:12Z tool call: Bash (Rewrite the log entries and list the cached exact values)

~~~~
cd WORK/h3; python3 - <<'E'
s=open('log.md').read()
i=s.index('13. **Export error'); s=s[:i]+'''13. **Export error, found by the independent check.** The first large certificates (mu = 1.25, 1.75) were reported from the solver log with c = −1.267487 at μ = 1.75, i.e. A = 0.2431 with e_up = −0.7084. The exact checker gave c = −1.333630 for the same file (A = 0.272), with a residual cost of 0.067.
   - Cause: small operator weights had been pruned, and after that one symmetry sector (B2, odd operators) no longer contained operators of the lowest charge. The character of a sector is stored for a reference charge. The search took the lowest charge in the sector, the export the lowest charge of the whole channel. The file therefore described another sector than the one that was solved. The checker was right to reject the residual.
   - The forecast made from the solver log (0.245 to 0.251) was not supported by the files at that time.
   - With the character of this one block rewritten, the same matrices give c = −1.267572, residual cost 0.0013, A = 0.24311 at density 7/8.
14. **Repeated sector, found by the same review.** The rewritten files were valid, but the solved problem itself contained the odd sector (1,−1,−1,1,1,−1,−1,1) twice and the sector (1,−1,−1,1,−1,1,1,−1) not at all: the same reference charge problem inside the search. Fixed by one explicit reference charge per channel, used by the search and by the export.

   | certificate | with the repeated sector | corrected |
   |---|---|---|
   | main family, μ = 1.75, exact c | −1.267572 | −1.265558 |
   | A at density 7/8, e_up = −0.708408785 | 0.24311 | 0.24224 |
   | main family, μ = 1.25, exact A | 0.24251 | 0.24249 |
   | main family, [1.25, 1.75], middle coefficient, exact A | 0.24595 | 0.24582 |

   Part of the gain at μ = 1.75 comes from the longer solver run. A repeated or missing sector never affects validity, only the size of the bound. In the released family the side certificates l_1.25 and l_1.75 are still from the run with the repeated sector.
15. Since item 13 only values of the exact checker are used for statements.
16. **Checker**: `--lines` used to print an accepted result for any file of lines, also a hand-written one, and a μ window of zero width gave a tiny ceiling instead of an error. Both are closed; the program now ends with one verdict line and exit code 0 only for a complete family.
17. **Storage**: dropping low bits of the matrices saves space but costs too much (7 bits: +0.0006 in A, 9 bits: +0.0024). The files are stored at full precision, 30 bits after the point, with lossless compression.
'''
open('log.md','w').write(s)
E
OMP_NUM_THREADS=1 python - <<'E'
import json;from fractions import Fraction as F
c=json.load(open('WORK/h3/est/exact.json'))
for k,v in c.items(): print(k,v[0],'c %.6f nu %.4f'%(float(F(v[2])),float(F(v[3]))),'A %.5f'%((-.708408785-float(F(v[2])))/2.3))
E
date
~~~~

### 2026-12-23T11:51:13Z output

~~~~
cert/p2/a_1.25.npz@1798024884 5/4 c -1.266183 nu 2.6431 A 0.24251
cert/p2/a_1.75.npz@1798024438 7/4 c -1.265558 nu 2.5149 A 0.24224
cert/p2/a_1.25_1.75.npz@1798025310 mid c -1.273801 nu 2.6034 A 0.24582
cert/p1/l_1.25.npz@1798023627 5/4 c -1.282591 nu 2.0000 A 0.24964
cert/p1/l_1.75.npz@1798023627 7/4 c -1.278186 nu 2.0000 A 0.24773
cert/p1/l_1.25_1.75.npz@1798024275 mid c -1.287977 nu 2.0000 A 0.25199
cert/p1/r_1.25.npz@1798024745 5/4 c -1.335485 nu 4.2500 A 0.27264
cert/p1/r_1.75.npz@1798024298 7/4 c -1.309442 nu 3.7500 A 0.26132
cert/p1/r_1.25_1.75.npz@1798025248 mid c -1.326955 nu 4.0000 A 0.26893
Wed Dec 23 06:51:13 EST 2026
~~~~

### 2026-12-23T11:51:17Z tool call: Bash (Correct two log entries and wait)

~~~~
cd WORK/h3; sed -i 's/exact A | 0.24251 | 0.24249 |/exact A | 0.24251 | 0.24251 |/; s/The checker was right to reject the residual\./The checker was right to charge the residual./; s/costs too much (7 bits: +0.0006 in A, 9 bits: +0.0024)/costs too much (9 bits: +0.0024 in A, 11 bits: +0.0101)/' log.md; sleep 160; date; grep RES logs/4[4-6]*.log | cut -c1-120 | tail -14; tail -2 logs/tr.log; cat logs/46a.log; ls jobs
~~~~

### 2026-12-23T11:53:57Z output

~~~~
Wed Dec 23 06:53:57 EST 2026
logs/44b.log:RES cert/p2/a_1.75_2.25.npz c(7/8) -1.263909 dual cost 4.4e-04 A 0.2515 0.2455 pr 1.3e-04 t 357
logs/45.log:RES cert/p1/l_1.25_1.75.npz c(7/8) -1.287929 dual cost 6.5e-04 A 0.2619 0.2559 pr 1.5e-04 t 404
logs/45.log:RES cert/p1/l_0.75.npz c(7/8) -1.301423 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.9e-04 t 483
logs/45.log:RES cert/p1/l_2.25.npz c(7/8) -1.257225 dual cost 6.1e-04 A 0.2486 0.2426 pr 1.8e-04 t 528
logs/45.log:RES cert/p1/l_0.75_1.25.npz c(7/8) -1.301424 dual cost 5.9e-04 A 0.2678 0.2618 pr 1.4e-04 t 393
logs/45.log:RES cert/p1/l_1.75_2.25.npz c(7/8) -1.272182 dual cost 6.0e-04 A 0.2551 0.2491 pr 1.5e-04 t 329
logs/46.log:RES cert/p1/r_1.75.npz c(7/8) -1.309381 dual cost 8.7e-04 A 0.2713 0.2652 pr 2.1e-04 t 421
logs/46.log:RES cert/p1/r_1.25.npz c(7/8) -1.335416 dual cost 9.7e-04 A 0.2826 0.2765 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_1.25_1.75.npz c(7/8) -1.326891 dual cost 8.5e-04 A 0.2789 0.2728 pr 1.7e-04 t 504
logs/46.log:RES cert/p1/r_0.75.npz c(7/8) -1.378868 dual cost 9.6e-04 A 0.3015 0.2954 pr 2.0e-04 t 447
logs/46.log:RES cert/p1/r_2.25.npz c(7/8) -1.278736 dual cost 7.3e-04 A 0.2579 0.2519 pr 1.8e-04 t 373
logs/46.log:RES cert/p1/r_0.75_1.25.npz c(7/8) -1.361575 dual cost 9.4e-04 A 0.2940 0.2879 pr 1.7e-04 t 340
logs/46.log:RES cert/p1/r_1.75_2.25.npz c(7/8) -1.298022 dual cost 7.6e-04 A 0.2663 0.2603 pr 1.5e-04 t 386
logs/46b.log:RES cert/p1/l_0.25.npz c(7/8) -1.271494 dual cost 5.8e-04 A 0.2548 0.2488 pr 2.1e-04 t 429
ok    rejects: window not covered
PASS
2597438 integers, largest 1024
16x4 open cluster, N_up = N_dn = 32, U=8: largest block 122, <psi|psi> has 1281 bits (bound 1462), 67 primes, t=1425 s
energy per site h/(nu L) = -0.4613102317330354, with rotations tan(phi/2) = 9/100: -0.48022312232562614
ACCEPTED: e(1) <= -0.480223122
{"valid": true, "n": "1", "U": 8, "e_upper": "-240111561/500000000", "e_upper_float": -0.480223122, "cluster": [16, 4], "N": 64, "gate": [9, 100], "norm": "20864700827699527350695719934142426008236494927227381750975814704083592843287797064290521996997979397043710566515139367754314513696209981855152638785296547232312191604867938302078641387178747243106518939597965410504180989501725604217910635952564840461675977100529077938849676231782058872958107384343281414842418454634569461889379953832683340528636524237974708617278603199202338969485312", "energy": "-616006398327457594079250464531883607028105850433890720451813105441328770278700619500013539848962927196309134972377623031580452688499283815177187895802553907537775636890206897228306539154351983766141188623548421595490252574561672103800414877938535938142338425246020913484423440294590458058638284721022183923192114992861418911125670212906139556312829552570046277898267831373540844063686656"}
2858083 integers, largest 1024
46d.sh
~~~~

### 2026-12-23T11:54:09Z tool call: Bash (Queue exact energies at the other densities and check the middle intervals)

~~~~
cd WORK/h3; i=1; for k in "13-16:17" "3-4:16" "15-16:18"; do n=${k%%:*}; p=${k##*:}; echo "\$PY ../h13/upper/make_exact.py ../h13/density/strip16x4_n$n.npz 10 cert/exact/n$n.npz && \$PY ../h13/upper/check_upper_exact.py cert/exact/n$n.npz $p 200" > jobs/46c$i.sh; i=$((i+1)); done; ls jobs; cat > est/exact2.sh <<'E'
E
rm est/exact2.sh; (OMP_NUM_THREADS=1 nohup nice -n 5 python est/exact.py cert/p2/a:0.75,1.25,1.75,2.25 cert/p1/l:0.75,1.25,1.75,2.25 cert/p1/r:0.75,1.25,1.75,2.25 > logs/exact2.log 2>&1 &); date
~~~~

### 2026-12-23T11:54:12Z output

~~~~
46c1.sh
46c2.sh
46c3.sh
46d.sh
Wed Dec 23 06:54:12 EST 2026
~~~~

### 2026-12-23T11:54:26Z tool call: Bash (See whether the larger state can be evaluated exactly)

~~~~
cd WORK/h13; ls -la upper/*.npz density/*.npz | awk '{print $5,$9}'; grep -n "x324\|m324\|C400\|C600" README.md log.md upper/up.log proof.md | cut -c1-260 | head -30; sed -n 40,110p upper/check_upper_exact.py | cut -c1-330
~~~~

### 2026-12-23T11:54:26Z output

~~~~
1153311 density/strip16x4_n1-2.npz
535569 density/strip16x4_n1.npz
1559611 density/strip16x4_n13-16.npz
1401923 density/strip16x4_n15-16.npz
1502063 density/strip16x4_n3-4.npz
1804 upper/m23.npz
1469 upper/m23_int.npz
3266989 upper/m324_C400_2e-4.npz
4829975 upper/m324_C600_3e-4.npz
2245 upper/m42.npz
2013 upper/m42_int.npz
365739 upper/m84.npz
775300 upper/m84_1e-4.npz
1309543 upper/m84_1e-5.npz
548880 upper/m84_3e-4.npz
937965 upper/m84_int.npz
3313444 upper/x324_C400_1.4e-4.npz
2918473 upper/x324_C400_2e-4.npz
5757414 upper/x324_C600_1.4e-4.npz
4945525 upper/x324_C600_2e-4.npz
220432 upper/x324_C600_gates4.npz
README.md:15:| e ≤ −0.699353774 | product of matrix product states on open 32×4 strips with 112 electrons, two-site rotations on the cuts between strips | `upper/x324_C600_1.4e-4.npz`, tan(φ/2) = 17/200 | `upper/check_upper_seam.py` | 3 min |
README.md:53:python upper/check_upper.py upper/x324_C600_1.4e-4.npz
README.md:54:python upper/check_upper_seam.py upper/x324_C600_1.4e-4.npz 17 200
upper/up.log:2:== x324_C400_2e-4.npz
upper/up.log:7:== x324_C400_1.4e-4.npz
upper/up.log:12:== x324_C600_2e-4.npz
upper/up.log:17:== x324_C600_1.4e-4.npz
  if ((nl,jl),ns,(nr,jr)) in red[i]: fail('repeated block')
  if p+a*b>len(body): fail('data too short')
  red[i][(nl,jl),ns,(nr,jr)]=body[p:p+a*b].reshape(a,b); p+=a*b
if p!=len(body): fail('data too long')
def layout(dims):
  o={}
  for (n,j),d in sorted(dims.items()):
    for m in range(-j,j+1,2):
      s=o.setdefault(((n+m)//2,(n-m)//2),{}); k=sum(x.stop-x.start for x in s.values()); s[(n,j)]=slice(k,k+d)
  return o
size=lambda s:sum(x.stop-x.start for x in s.values()); chg=[(0,0),(1,0),(0,1),(1,1)]; dmax=0; B=1; AA=[]; left={(0,0):1}; Ll=layout(left)
def exact(P,Q):                                         # integer matrix product, checked to stay below 2^53
  if P.shape[1]*int(abs(P).max())*int(abs(Q).max())>=2**53: fail('integer range')
  return np.rint(P.astype(float)@Q.astype(float)).astype(np.int64)
for i in range(L):
  right={}
  for (a,ns,b),M in red[i].items():
    if a not in left or M.shape[0]!=left[a] or right.setdefault(b,M.shape[1])!=M.shape[1]: fail('bond dimensions')
  if i==L-1 and right!={(N,0):1}: fail('final electron number')
  Lr=layout(right); A=[{} for _ in chg]; g=0
  for tau,cols in Lr.items():
    G=np.zeros((size(cols),)*2,np.int64)
    for s,(cu,cd) in enumerate(chg):
      sg=(tau[0]-cu,tau[1]-cd)
      if sg not in Ll: continue
      rows=Ll[sg]; X=np.zeros((size(rows),size(cols)),np.int64); ml=sg[0]-sg[1]; ns=cu+cd
      for (nl,jl),ra in rows.items():
        for (nr,jr),cb in cols.items():
          M=red[i].get(((nl,jl),ns,(nr,jr)))
      
[... 1510 characters omitted ...]
if (t1,t2) in D else c*M          # at most 40 terms of size 2^25 before the next reduction
  I={((0,0),(0,0)):np.ones((1,1))}; H={}; O={}; env=[]          # O[j,spin]: c+_j waiting for its partner, with the string (-1)^n
  for i in range(L):
    A=AA[i]; T=sorted({t for a in A for t in a}); env.append(I); nI={}; nH={}; nO={}
    for t in T:
      for s in range(4): sand(nI,A,I,s,t,s,t,1); sand(nH,A,H,s,t,s,t,1)
      sand(nH,A,I,3,t,3,t,U)
    X={}
    for j in ([i-Ly] if i>=Ly else [])+([i-1] if i%Ly else []):        # -(c+_j c_i + h.c.);  c_up: 1->0, 3->2;  c_dn: 2->0, 3->1 with sign -
      for sp,pairs in((0,((0,1,1),(2,3,1))),(1,((0,2,1),(1,3,-1)))):
        for t in T:
          for s1,s2,c in pairs: sand(X,A,O[j,sp],s1,t,s2,t,-c)
    for k,M in X.items(): nH[k]=nH[k]+M+M.T if k in nH else M+M.T
    for (j,sp),ob in O.items():
      if j+Ly>i:
        D=nO[j,sp]={}
        for t in T:
          for s,c in((0,1),(1,-1),(2,-1),(3,1)): sand(D,A,ob,s,(t[0]+(sp==0),t[1]+(sp==1)),s,t,c)
    if i<L-1:                                           # c+_i (-1)^n_i:  up 0->1, 2->3 with sign -;  down 0->2, 1->3 with sign (-)(-) = +
      for sp,pairs in((0,((1,0,1),(3,2,-1))),(1,((2,0,1),(3,1,1)))):
        D=nO[i,sp]={}
        for t in T:
          for s1,s2,c in pairs: sand(D,A,I,s1,(t[0]+(sp==0),t[1]+(sp==1)),s2,t,c)
~~~~

### 2026-12-23T11:54:35Z tool call: Bash (Read energies of the larger states and the rest of the exact checker)

~~~~
cd WORK/h13; cat upper/up.log | cut -c1-300 | head -30; sed -n 110,175p upper/check_upper_exact.py | cut -c1-400; grep -n "exact" log.md | cut -c1-400 | tail
~~~~

### 2026-12-23T11:54:35Z output

~~~~
[line removed: private text]
== x324_C400_2e-4.npz
entries 6331664 big 22219 file bytes 2918473
32x4 open cluster, (N_up,N_dn)=(56, 56), U=8: norm 1.0000000000000018 +- 9.16e-10, <H> -87.3940071977292 +- 9.18e-07; isometry defect <= 1.56e-12; 132071 block products, 12 s
ACCEPTED: e(7/8) <= -0.682765673
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-682765673/1000000000", "e_upper_float": -0.682765673, "cluster": [32, 4], "N": 112}
== x324_C400_1.4e-4.npz
entries 6331664 big 34212 file bytes 3313444
32x4 open cluster, (N_up,N_dn)=(56, 56), U=8: norm 1.0 +- 9.16e-10, <H> -87.46215293606139 +- 9.18e-07; isometry defect <= 1.56e-12; 132071 block products, 9 s
ACCEPTED: e(7/8) <= -0.683298062
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-341649031/500000000", "e_upper_float": -0.683298062, "cluster": [32, 4], "N": 112}
== x324_C600_2e-4.npz
entries 13537727 big 24675 file bytes 4945525
32x4 open cluster, (N_up,N_dn)=(56, 56), U=8: norm 0.9999999999999984 +- 1.97e-09, <H> -87.60710497001969 +- 1.98e-06; isometry defect <= 3.27e-12; 148129 block products, 38 s
ACCEPTED: e(7/8) <= -0.684430490
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-68443049/100000000", "e_upper_float": -0.68443049, "cluster": [32, 4], "N": 112}
== x324_C600_1.4e-4.npz
entries 13537727 big 38716 file bytes 5757414
32x4 open cluster, (N_up,N_dn)=(56, 56), U=8: norm 0.9999999999999969 +- 1.97e-09, <H> -87.74205597708615 +- 1.98e-06; isometry defect <= 3.27e-12; 148129 block products, 45 s
ACCEPTED: e(7/8) <= -0.685484795
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-137096959/200000000", "e_upper_float": -0.685484795, "cluster": [32, 4], "N": 112}
          for s1,s2,c in pairs: sand(D,A,I,s1,(t[0]+(sp==0),t[1]+(sp==1)),s2,t,c)
    I,H,O=({k:red_(M) for k,M in nI.items()},{k:red_(M) for k,M in nH.items()},{q:{k:red_(M) for k,M in D.items()} for q,D in nO.items()})
  k=((N//2,N//2),)*2; f=lambda D:int(D[k][0,0])%p if k in D else 0
  out=[f(I),f(H)]
  if pairs2:                                            # right environments and <psi| |s1 s2><t1 t2| |psi> for the sites i < j, string P between them if |s1><t1| is odd
    R=[None]*L+[{(N//2,N//2):np.ones((1,1))}]
    for i in range(L-1,0,-1):
      D={}
      for s in range(4):
        for t,M in AA[i][s].items():
          if t in R[i+1]: k=lsec(s,t); D[k]=D.get(k,0)+red_(red_(M@R[i+1][t])@M.T)
      R[i]={k:red_(M) for k,M in D.items()}
    for i,j in pairs2:
      X={}
      for s1 in range(4):
        for t1 in range(s1,4):
          D={}
          for (k,_),x in env[i].items(): a=(k[0]+chg[s1][0],k[1]+chg[s1][1]); b=(k[0]+chg[t1][0],k[1]+chg[t1][1]); sand(D,AA[i],env[i],s1,a,t1,b,1)
          f
[... 2258 characters omitted ...]
i,j in((a,b),(b,a)):
      for s in(0,1): M=M+n_(i,1-s)@c[i][s].T@c[j][s]@(one-n_(j,1-s))
    T2=M-M.T; assert (T2@T2@T2==-4*T2).all(); num=den*one+2*pq[0]*pq[1]*T2+pq[0]**2*(T2@T2); assert (num.T@num==den*den*one).all(); return num
  conj=lambda W,u:u.T.astype(object)@W.astype(object)@u.astype(object)
  def bil(a,b,W,d):                                     # tr[(a x b) W]/(d nu^2)
    i,j=np.nonzero(W); m=len(b); return F(int((a[j//m,i//m]*b[j%m,i%m]*W[i,j]).sum()),d*nu*nu)
  rho={}
  for m,ij in enumerate(pairs2):
    D=np.zeros((16,16),object)
    for (a,b,c,d),x in zip(four,val[2+m*len(four):]): D[4*a+b,4*c+d]=D[4*c+d,4*a+b]=x
30:- First version of the exact checker disagreed with the search code: terms with a repeated annihilation operator (zero by the Pauli principle) were not removed before the contraction step. Fixed in the checker, which now skips them.
39:- Known cases: U = 0, density 7/8, bound −1.6358 (exact −1.60777); half filling, U = 8, bound −0.5953 and U = 4, bound −0.9445 (Monte Carlo literature about −0.525 and −0.860).
44:- `upper/test_exact.py`: the 4x2 integer state expanded to a vector of integers gives the same norm and energy as `check_upper_exact.py`, in all digits; the energy change by rotations agrees with an explicit 12-site vector for two angles.
47:## Upper bound in exact arithmetic
~~~~

### 2026-12-23T11:54:49Z tool call: Bash (Time one prime of the exact evaluation of the 32x4 state)

~~~~
cd WORK/h3; mkdir -p exact_up; python3 - <<'E'
s=open('../h13/upper/check_upper_exact.py').read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''for p in primes():
  val=val+P*((np.array(contract(p),object)-val)*pow(P,-1,p)%p); P*=p; used+=1
  if P>=need: break
else: fail('not enough primes')
''','''if len(sys.argv)==5:                                    # number of processes: the residues for different primes are computed in parallel
  todo=[]
  for p in primes():
    todo.append(p); P*=p
    if P>=need: break
  else: fail('not enough primes')
  P=1; import multiprocessing
  print(f'{len(todo)} primes, largest block {dmax}',flush=True)
  with multiprocessing.get_context('fork').Pool(int(sys.argv[4])) as pool:
    for p,r in zip(todo,pool.imap(contract,todo)):
      val=val+P*((np.array(r,object)-val)*pow(P,-1,p)%p); P*=p; used+=1
      print(used,f'{time.time()-t0:.0f}s',flush=True)
  if P<need: fail('not enough primes')
else: fail('number of processes missing')
''')
R("if len(sys.argv) not in(2,4): fail('usage: check_upper_exact.py state.npz [p q]')","if len(sys.argv)!=5: fail('usage: check_upper_exact_par.py state.npz p q processes')")
R("if len(sys.argv)==4 else None","if int(sys.argv[2]) else None")
open('exact_up/check_upper_exact_par.py','w').write(s)
E
P=python; export OMP_NUM_THREADS=1; $P ../h13/upper/make_exact.py ../h13/upper/x324_C400_1.4e-4.npz 10 exact_up/x324_C400_10.npz; sed 's/^if len(sys.argv)==5: .*/t1=time.time(); print("bits",need.bit_length(),"block",dmax,flush=True); contract(primes()[0]); print("one prime",time.time()-t1); sys.exit()\nif 1:/' exact_up/check_upper_exact_par.py > exact_up/timing.py; date; (timeout 900 nice -n 5 /usr/bin/time -v $P exact_up/timing.py exact_up/x324_C400_10.npz 17 200 1 > logs/timing.log 2>&1 &); sleep 100; cat logs/timing.log | head -5; date; grep EXACT -c logs/exact2.log; tail -1 logs/exact2.log | cut -c1-60
~~~~

### 2026-12-23T11:56:56Z output

~~~~
6331664 integers, largest 1024
Wed Dec 23 06:55:16 EST 2026
bits 2927 block 127
one prime 30.808216094970703
	Command being timed: "python exact_up/timing.py exact_up/x324_C400_10.npz 17 200 1"
	User time (seconds): 31.64
	System time (seconds): 0.46
Wed Dec 23 06:56:56 EST 2026
0
cert/p2/a_0.75_1.25.npz: mu=3/4 lambda=6.505382; 8 blocks, 4
~~~~

### 2026-12-23T11:57:05Z tool call: Bash (Time one prime for the best 32x4 state)

~~~~
cd WORK/h3; P=python; export OMP_NUM_THREADS=1; $P ../h13/upper/make_exact.py ../h13/upper/x324_C600_1.4e-4.npz 12 exact_up/x324_C600_12.npz; ls -la exact_up | tail -3; (timeout 900 nice -n 5 /usr/bin/time -v $P exact_up/timing.py exact_up/x324_C600_12.npz 17 200 1 > logs/timing.log 2>&1 &); sleep 130; grep "bits\|prime\|Maximum" logs/timing.log; date; grep "RES" logs/4[4-6]*.log | cut -c1-120 | grep "p2/a_0.25\|l_3\|r_0.25\|l_0.25\|a_3"; ls jobs; tail -1 logs/exact2.log | cut -c1-60
~~~~

### 2026-12-23T12:00:00Z output

~~~~
13537727 integers, largest 4096
-rw-rw-r--  1 USER USER   13377 Dec 23 06:55 timing.py
-rw-rw-r--  1 USER USER 4182814 Dec 23 06:55 x324_C400_10.npz
-rw-rw-r--  1 USER USER 7541407 Dec 23 06:58 x324_C600_12.npz
Command did not complete within its 175s timeout and was moved to the background (ID: b2i1cxoqs). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T12:00:02Z tool call: Bash (Read the timing)

~~~~
cd WORK/h3; sleep 60; grep "bits\|prime\|Maximum" logs/timing.log; date; grep "RES" logs/4[4-6]*.log | cut -c1-120 | grep "p2/a_0.25\|l_3\|r_0.25\|l_0.25\|a_3\|l_2.25_\|r_3"; ls jobs; tail -1 logs/exact2.log | cut -c1-60
~~~~

### 2026-12-23T12:01:02Z output

~~~~
bits 3470 block 182
one prime 83.99110054969788
	Maximum resident set size (kbytes): 960532
Wed Dec 23 07:01:02 EST 2026
logs/44b.log:RES cert/p2/a_0.25.npz c(7/8) -1.136127 dual cost 6.1e-04 A 0.1959 0.1899 pr 6.9e-04 t 291
logs/46b.log:RES cert/p1/l_0.25.npz c(7/8) -1.271494 dual cost 5.8e-04 A 0.2548 0.2488 pr 2.1e-04 t 429
logs/46b.log:RES cert/p1/l_3.15.npz c(7/8) -1.223152 dual cost 7.2e-04 A 0.2338 0.2277 pr 2.5e-04 t 345
46c1.sh
46c2.sh
46c3.sh
46d.sh
cert/p1/l_0.75.npz: mu=3/4 lambda=6.505382; 7 blocks, 441 sq
~~~~

### 2026-12-23T12:01:28Z tool call: Bash (Make the prime-parallel version of the exact energy check and test it on the 8x4 state)

~~~~
cd WORK/h3; mkdir -p hold; mv jobs/46c[123].sh hold/; mv jobs/46d.sh hold/; python3 - <<'E'
s=open('../h13/upper/check_upper_exact.py').read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''for p in primes():
  val=val+P*((np.array(contract(p),object)-val)*pow(P,-1,p)%p); P*=p; used+=1
  if P>=need: break
else: fail('not enough primes')
''','''# Same computation as in check_upper_exact.py; only the order is different: several processes with the same arguments share the primes through a
# folder, one file with the residues per prime.  With the word "work" a process only fills the folder; without it the residues are combined.
import os
folder=sys.argv[4]; os.makedirs(folder,exist_ok=True); tag=[sys.argv[1],pq,str(need),val.shape[0]]
def residues(p,wait):
  f=f'{folder}/{p}.json'
  if not os.path.exists(f):
    try: os.close(os.open(f+'.lock',os.O_CREAT|os.O_EXCL))
    except FileExistsError:
      if not wait: return None
      while not os.path.exists(f): time.sleep(1)
    else: r=contract(p); json.dump([p,json.loads(json.dumps(tag)),r],open(f+'.tmp','w')); os.replace(f+'.tmp',f)
  q,t,r=json.load(open(f)); assert q==p and t==json.loads(json.dumps(tag)) and len(r)==len(val); return r
todo=[]
for p in primes():
  todo.append(p); P*=p
  if P>=need: break
else: fail('not enough primes')
P=1
if len(sys.argv)==6:
  for p in todo: residues(p,False); 
  print(f'{len(todo)} primes, all taken, {time.time()-t0:.0f} s'); sys.exit()
for p in todo: val=val+P*((np.array(residues(p,True),object)-val)*pow(P,-1,p)%p); P*=p; used+=1
if P<need: fail('not enough primes')
''')
R("if len(sys.argv) not in(2,4): fail('usage: check_upper_exact.py state.npz [p q]')","if len(sys.argv) not in(5,6) or sys.argv[5:] not in([],['work']): fail('usage: check_upper_exact_par.py state.npz p q folder [work]')")
R("pq=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)==4 else None","pq=(int(sys.argv[2]),int(sys.argv[3]))")
open('exact_up/check_upper_exact_par.py','w').write(s)
E
cp ../h13/upper/m84_int.npz exact_up/; P=python; export OMP_NUM_THREADS=1; for i in 1 2; do (timeout 170 $P exact_up/check_upper_exact_par.py exact_up/m84_int.npz 9 100 exact_up/r84 work > logs/w$i.log 2>&1 &); done; sleep 150; tail -1 logs/w[12].log; ls exact_up/r84 | grep -c json$; date; ls jobs hold; grep -c "" logs/exact2.log; tail -1 logs/exact2.log | cut -c1-80
~~~~

### 2026-12-23T12:04:00Z output

~~~~
error: unexpected argument '-1' found

  tip: to pass '-1' as a value, use '-- -1'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
37
Wed Dec 23 07:04:00 EST 2026
hold:
46c1.sh
46c2.sh
46c3.sh
46d.sh

jobs:
10
cert/p1/l_1.75.npz: mu=7/4 lambda=6.505382; 8 blocks, 434 squares, 918 multiplie
~~~~

### 2026-12-23T12:04:05Z tool call: Bash (Combine the residues and compare with the known exact value; queue the large state)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:04:28Z output

~~~~
8x4 open cluster, N_up = N_dn = 14, U=8: largest block 123, <psi|psi> has 769 bits (bound 841), 39 primes, t=3 s
energy per site h/(nu L) = -0.6643431626259373, with rotations tan(phi/2) = 9/100: -0.6786313747049395
ACCEPTED: e(7/8) <= -0.678631374
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-339315687/500000000", "e_upper_float": -0.678631374, "cluster": [8, 4], "N": 28, "gate": [9, 100], "norm": "1552856426914763562696881871791098308260438
39 primes, all taken, 155 s
39
logs/46.log:RES cert/p1/r_2.25.npz c(7/8) -1.278736 dual cost 7.3e-04 A 0.2579 0.2519 pr 1.8e-04 t 373
logs/46.log:RES cert/p1/r_0.75_1.25.npz c(7/8) -1.361575 dual cost 9.4e-04 A 0.2940 0.2879 pr 1.7e-04 t 340
logs/46.log:RES cert/p1/r_1.75_2.25.npz c(7/8) -1.298022 dual cost 7.6e-04 A 0.2663 0.2603 pr 1.5e-04 t 386
logs/46b.log:RES cert/p1/l_0.25.npz c(7/8) -1.271494 dual cost 5.8e-04 A 0.2548 0.2488 pr 2.1e-04 t 429
logs/46b.log:RES cert/p1/l_3.15.npz c(7/8) -1.223152 dual cost 7.2e-04 A 0.2338 0.2277 pr 2.5e-04 t 345
logs/46b.log:RES cert/p1/l_0.25_0.75.npz c(7/8) -1.305797 dual cost 5.6e-04 A 0.2697 0.2637 pr 1.5e-04 t 360
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
Wed Dec 23 07:04:28 EST 2026
ACCEPTED: e(1) <= -0.480223122
{"valid": true, "n": "1", "U": 8, "e_upper": "-240111561/500000000", "e_upper_float": -0.480223122, "cluster": [16, 4], "N": 64, "gate": [9, 100], "norm": "20864700827699527350695719934142426008236494
2858083 integers, largest 1024
~~~~

### 2026-12-23T12:04:34Z tool call: SendMessage

~~~~
H3: I can probably get the exact-arithmetic row below 0.25 without a larger operator set, by evaluating a better energy bound in exact arithmetic. This changes step 3 of your plan, not step 2.

**What I found:** your exact program check_upper_exact.py also handles the 32x4 state with 112 electrons (x324_C600_1.4e-4.npz) after conversion to 12-bit integers. That state gives -0.699353774 in double precision. One prime takes 84 s and about 158 primes are needed, so about 3.7 core-hours. I expect e(7/8) <= about -0.6993 in exact arithmetic, and then a ceiling of about 0.249.

**How I run it:** exact_up/check_upper_exact_par.py in my folder computes the same residues, but several processes share the primes. Your h13 folder is unchanged. On m84_int.npz it gives the known value -339315687/500000000. The original program can repeat the check on one core in about 4 hours.

**Already done in exact arithmetic:** e(1) <= -0.480223122 (double precision: -0.480266022), with your original program. Density 1/2 is running. With both, the mu window of the exact row no longer uses any double-precision energy.

**Release:** the checker, proof and tests are written. The last certificates should finish about 07:35, and the full exact check takes about 40 minutes after that. The energy run uses cores only when they are not needed for the release.
~~~~

### 2026-12-23T12:04:35Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 150; date; ls jobs; tail -2 logs/exact2.log | cut -c1-80; grep RES logs/44b.log logs/46[bc].log | cut -c1-120 | tail -9; free -m | sed -n 2p; cat logs/47_1.log | head -5
~~~~

### 2026-12-23T12:04:35Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T12:04:44Z output

~~~~
Command was moved to the background (ID: bxugws5ax) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T12:04:44Z message from the lead agent

~~~~
H3: excellent idea, go ahead; it also improves block H13, whose exact upper bound is -0.678631374 now. Conditions:
1. The release of the main family comes first, as you plan.
2. Check that the 32x4 file stays inside every limit that the proof of check_upper_exact.py uses (proof.md section 2.2 of H13): block size at most 1000 summed products, entry size after conversion, the size bound B and with it the number of primes, distinct primes below 2^22, the coefficients reduced after at most 40 terms. The referee noted that the int64 row sums behind the size bound have only about 5 % margin for the largest allowed file, so recompute that margin for this file. Conventional matrix multiplication only.
3. The parallel version must prove the same as the original: every prime done exactly once, a missing or repeated residue is an error, residue files bound to the hash of the state file and to the angle, no result taken from a file without that check. Keep the residues, so that anybody can recompute single primes with the original functions.
4. When the plain value is ready send it to me at once. If cores are free afterwards, also run it with the two-site rotations (17/200); in double precision they give -0.699353774 and the plain state -0.685484795, so please say which of the two your -0.6993 refers to. If it is the rotated one, state how the rotations enter the exact evaluation and its cost.
5. The referee of H13 will recompute some primes with separate code before anything uses the number.
Cores: up to 4 in total for you, as before; from about 08:00 give one back to the H12 verifier, and stay below 10 GB.
~~~~

### 2026-12-23T12:04:55Z tool call: Bash (Bind the residue files to the state and read the size conditions of the proof)

~~~~
[line removed: private text]
p='exact_up/check_upper_exact_par.py'; s=open(p).read(); i=s.index('# Same computation as in'); j=s.index("val=[int(x)-P if 2*x>P")
new='''# Same functions, primes and reconstruction as in check_upper_exact.py; only the order of the work is different.  Several processes with the same
# arguments and the word "work" share the primes through a folder: one file per prime with the prime, the residues, the SHA-256 of the state file, the
# rotation (p,q), the size bound and the number of residues.  A run without "work" combines them.  It computes no residue itself.  It stops if a file is
# missing, does not carry exactly these data, contains anything but integers in [0,p), or if the folder holds a prime that is not in the list.
import os,hashlib
folder=sys.argv[4]; tag=[hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest(),list(pq),str(need),len(val)]; todo=[]
for p in primes():
  todo.append(p); P*=p
  if P>=need: break
else: fail('not enough primes')
if len(set(todo))!=len(todo) or max(todo)>=2**22: fail('list of primes')
print(f'{len(todo)} primes from {todo[0]} to {todo[-1]}, size bound {need.bit_length()} bits, largest block {dmax}, state {tag[0][:16]}',flush=True)
if len(sys.argv)==6:
  os.makedirs(folder,exist_ok=True); n=0
  for p in todo:
    f=f'{folder}/{p}.json'
    try: os.close(os.open(f+'.lock',os.O_CREAT|os.O_EXCL))                # another process has this prime
    except FileExistsError: continue
    r=contract(p); json.dump(dict(prime=p,tag=tag,residues=r),open(f+'.tmp','w')); os.replace(f+'.tmp',f); n+=1
  print(f'{n} primes done here, {time.time()-t0:.0f} s'); sys.exit(3)
if sorted(int(f[:-5]) for f in os.listdir(folder) if f.endswith('.json'))!=sorted(todo): fail('residue files: a prime is missing or not in the list')
P=1
for p in todo:
  d=json.load(open(f'{folder}/{p}.json'))
  if d!=dict(prime=p,tag=tag,residues=d['residues']) or len(d['residues'])!=len(val) or any(type(x) is not int or not 0<=x<p for x in d['residues']): fail(f'residue file of the prime {p}')
  val=val+P*((np.array(d['residues'],object)-val)*pow(P,-1,p)%p); P*=p; used+=1
if P<need or used!=len(todo): fail('not enough primes')
'''
s=s[:i]+new+s[j:]; open(p,'w').write(s)
E
diff ../h13/upper/check_upper_exact.py exact_up/check_upper_exact_par.py | grep "^[<>]" | cut -c1-120 | head -50; grep -n "2\.2" ../h13/proof.md; awk '/2\.2/{f=1} f' ../h13/proof.md | head -30
~~~~

### 2026-12-23T12:04:56Z output

~~~~
Wed Dec 23 07:04:55 EST 2026
47_1.sh
47_2.sh
47_3.sh
47_4.sh
< if len(sys.argv) not in(2,4): fail('usage: check_upper_exact.py state.npz [p q]')
< pq=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)==4 else None
> if len(sys.argv) not in(5,6) or sys.argv[5:] not in([],['work']): fail('usage: check_upper_exact_par.py state.npz p q 
> pq=(int(sys.argv[2]),int(sys.argv[3]))
> # Same functions, primes and reconstruction as in check_upper_exact.py; only the order of the work is different.  Seve
> # arguments and the word "work" share the primes through a folder: one file per prime with the prime, the residues, th
> # rotation (p,q), the size bound and the number of residues.  A run without "work" combines them.  It computes no resi
> # missing, does not carry exactly these data, contains anything but integers in [0,p), or if the folder holds a prime 
> import os,hashlib
> folder=sys.argv[4]; tag=[hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest(),list(pq),str(need),len(val)]; todo=
<   val=val+P*((np.array(contract(p),object)-val)*pow(P,-1,p)%p); P*=p; used+=1
>   todo.append(p); P*=p
> if len(set(todo))!=len(todo) or max(todo)>=2**22: fail('list of primes')
> print(f'{len(todo)} primes from {todo[0]} to {todo[-1]}, size bound {need.bit_length()} bits, largest block {dmax}, st
> if len(sys.argv)==6:
>   os.makedirs(folder,exist_ok=True); n=0
>   for p in todo:
>     f=f'{folder}/{p}.json'
>     try: os.close(os.open(f+'.lock',os.O_CREAT|os.O_EXCL))                # another process has this prime
>     except FileExistsError: continue
>     r=contract(p); json.dump(dict(prime=p,tag=tag,residues=r),open(f+'.tmp','w')); os.replace(f+'.tmp',f); n+=1
>   print(f'{n} primes done here, {time.time()-t0:.0f} s'); sys.exit(3)
> if sorted(int(f[:-5]) for f in os.listdir(folder) if f.endswith('.json'))!=sorted(todo): fail('residue files: a prime 
> P=1
> for p in todo:
>   d=json.load(open(f'{folder}/{p}.json'))
>   if d!=dict(prime=p,tag=tag,residues=d['residues']) or len(d['residues'])!=len(val) or any(type(x) is not int or not 
>   val=val+P*((np.array(d['residues'],object)-val)*pow(P,-1,p)%p); P*=p; used+=1
> if P<need or used!=len(todo): fail('not enough primes')
72:### 2.2 An upper bound in exact arithmetic
### 2.2 An upper bound in exact arithmetic

`upper/check_upper_exact.py` evaluates Theorems 1 and 1b for a small cluster without rounding.

- *State.* The file holds integers. For a block with left label (n,j), local electron number l and right label (n',j') let M be its integer matrix. The label (n,j) stands for j + 1 bond indices with m = −j, −j+2, …, j and (N_↑,N_↓) = ((n+m)/2,(n−m)/2). The matrix A_i[s] has the 
[... 2674 characters omitted ...]
∞ (Lemma 0). ∎

This is the method of Anderson (1951), used for the two-dimensional Hubbard model by Valenti, Stolze and Hirschfeld, Phys. Rev. B 43, 13743 (1991).

**Exact check.** `lower/check_lower.py` checks the sums with integers and h − λ ≥ 0 for N = 0..2L_xL_y in the sector (⌈N/2⌉,⌊N/2⌋).

- The two reflections act as signed permutation matrices S. The program checks S² = 1, S = S^T, Sh = hS and that they commute. The four matrices P of symmetrised unit vectors have orthogonal nonzero integer columns, and their total number equals the dimension. So h − λ ≥ 0 is equivalent to C = P^T(h − λ)P ≥ 0 for the four P (the columns of different P belong to different eigenspaces of S).
- C is an integer matrix times 2⁻²⁰. The program takes any upper triangular R with entries in 2⁻ˢZ and shows that E = C − R^T R is diagonally dominant with nonnegative diagonal. Then E ≥ 0 (Gershgorin) and C = R^T R + E ≥ 0.
- *No rounding.* In units 2⁻²ˢ all entries of R^T R are sums of integer products. Any partial sum in any order is at most Σ_k|R_ki||R_kj| ≤ max_i ‖R_i‖² < 2⁵³, which is checked. (The computed column norm has relative error below 10⁻¹¹, and the test uses a margin of 10⁻⁹.) So all intermediate results are integers below 2⁵³ and double precision is exact. The same holds for E and its row sums, whose sizes are checked.
~~~~

### 2026-12-23T12:05:12Z tool call: Bash (Recompute the size margins for the large state and rerun the small test)

~~~~
[line removed: private text]
cat > exact_up/margins.py <<'E'
# sizes that the exactness proof of check_upper_exact.py uses, for one file, with integers of arbitrary size where the program uses int64.   margins.py state.npz
import sys,re
s=open(sys.argv[2] if len(sys.argv)>2 else 'WORK/h13/upper/check_upper_exact.py').read(); f=sys.argv[1]; sys.argv=['x',f,'1','2']
i=s.index('def contract(p):'); s=s[:i]
s=s.replace("  B*=g; AA.append(","  gg=max(gg,g); ge=max(ge,max([int(abs(X).max()) for a in A for X in a.values()])); inner=max(inner,max(X.shape[0] for a in A for X in a.values()),max(X.shape[1] for a in A for X in a.values())); B*=g; AA.append(").replace("size=lambda s:","gg=ge=inner=0; gi=0\nsize=lambda s:",1)
s=s.replace("  return np.rint(P.astype(float)@Q.astype(float)).astype(np.int64)","  global gi; gi=max(gi,P.shape[1]*int(abs(P).max())*int(abs(Q).max())); return np.rint(P.astype(float)@Q.astype(float)).astype(np.int64)")
exec(s)
print('sites',L,'bonds',bonds,'| largest number of products summed in a matrix product',inner,'(limit 1000)')
print('largest entry of A_i[s]',ge,f'= 2^{np.log2(ge):.2f} (limit 2^21-1)')
print(f'largest partial sum in G_i = 2^{np.log2(gi):.2f} (limit 2^53)')
print(f'largest absolute row sum of G_i = 2^{np.log2(gg):.2f} (int64 limit 2^63), margin factor {2.**63/gg:.3g}')
big=inner*(2**21+2)*max(ge,2**21+2); print(f'modular products: at most {inner} terms of size (2^21+2)^2: 2^{np.log2(big):.3f} (limit 2^53 - 2^22)')
n=0; X=1
sv=np.ones(2**22,bool); sv[:2]=False
for q in range(2,2**11):
  if sv[q]: sv[q*q::q]=False
pl=np.nonzero(sv)[0][::-1].tolist()
while X<need: X*=pl[n]; n+=1
print(f'2||H||B+1 has {need.bit_length()} bits; {n} distinct primes, {pl[n-1]} to {pl[0]}, product {X.bit_length()} bits; {len(pl)} primes below 2^22 exist')
E
$P exact_up/margins.py exact_up/x324_C600_12.npz; $P exact_up/margins.py exact_up/m84_int.npz | tail -3; date; ls jobs
~~~~

### 2026-12-23T12:05:19Z output

~~~~
sites 128 bonds 220 | largest number of products summed in a matrix product 182 (limit 1000)
largest entry of A_i[s] 6270 = 2^12.61 (limit 2^21-1)
largest partial sum in G_i = 2^31.22 (limit 2^53)
largest absolute row sum of G_i = 2^27.47 (int64 limit 2^63), margin factor 4.95e+10
modular products: at most 182 terms of size (2^21+2)^2: 2^49.508 (limit 2^53 - 2^22)
2||H||B+1 has 3470 bits; 158 distinct primes, 4191857 to 4194301, product 3476 bits; 295947 primes below 2^22 exist
largest absolute row sum of G_i = 2^27.03 (int64 limit 2^63), margin factor 6.72e+10
modular products: at most 123 terms of size (2^21+2)^2: 2^48.943 (limit 2^53 - 2^22)
2||H||B+1 has 851 bits; 39 distinct primes, 4193573 to 4194301, product 858 bits; 295947 primes below 2^22 exist
Wed Dec 23 07:05:19 EST 2026
47_1.sh
47_2.sh
47_3.sh
47_4.sh
~~~~

### 2026-12-23T12:05:27Z tool call: Bash (Test the combination step with damaged residue files)

~~~~
cd WORK/h3; P=python; export OMP_NUM_THREADS=1; sleep 100; cat logs/w1.log logs/w2.log logs/w3.log | cut -c1-200; C="$P exact_up/check_upper_exact_par.py exact_up/m84_int.npz 9 100"; $C exact_up/r84 | cut -c1-150; f=$(ls exact_up/r84/*.json | head -1); cp $f WORK/h3/est/keep.json; t(){ echo "== $1"; $C exact_up/r84 | tail -1 | cut -c1-120; cp est/keep.json $f; }
mv $f est/x.json; t "one prime missing"; cp $f exact_up/r84/4194329.json; t "additional prime"; rm exact_up/r84/4194329.json; cp $(ls exact_up/r84/*.json | tail -1) $f; t "residues of another prime"; sed -i 's/"tag": \["../"tag": ["zz/' $f; t "other state file"; $P - $f <<'E'
import json,sys; d=json.load(open(sys.argv[1])); d['residues'][1]=(d['residues'][1]+1)%d['prime']; json.dump(d,open(sys.argv[1],'w'))
E
t "one residue changed by 1"; $P - $f <<'E'
import json,sys; d=json.load(open(sys.argv[1])); d['residues'][1]+=d['prime']; json.dump(d,open(sys.argv[1],'w'))
E
t "residue not reduced"; $P exact_up/check_upper_exact_par.py exact_up/m84_int.npz 8 100 exact_up/r84 | tail -1 | cut -c1-100; $C exact_up/r84 | sed -n 3p | cut -c1-100; date; grep RES logs/44b.log logs/46[bc].log | cut -c1-120 | tail -9; ls jobs; tail -1 logs/exact2.log | cut -c1-60
~~~~

### 2026-12-23T12:07:14Z output

~~~~
39 primes from 4194301 to 4193573, size bound 851 bits, largest block 123, state a457e746639d7314
13 primes done here, 105 s
39 primes from 4194301 to 4193573, size bound 851 bits, largest block 123, state a457e746639d7314
12 primes done here, 109 s
39 primes from 4194301 to 4193573, size bound 851 bits, largest block 123, state a457e746639d7314
39 primes from 4194301 to 4193573, size bound 851 bits, largest block 123, state a457e746639d7314
REJECTED: residue files: a prime is missing or not in the list
== one prime missing
REJECTED: residue files: a prime is missing or not in the list
== additional prime
REJECTED: residue files: a prime is missing or not in the list
== residues of another prime
REJECTED: residue files: a prime is missing or not in the list
== other state file
REJECTED: residue file of the prime 4193633
== one residue changed by 1
REJECTED: malformed file or failed assertion (AssertionError: )
== residue not reduced
REJECTED: residue file of the prime 4193633
REJECTED: residue file of the prime 4194301
energy per site h/(nu L) = -0.6643431626259373, with rotations tan(phi/2) = 9/100: -0.67863137470493
Wed Dec 23 07:07:14 EST 2026
logs/44b.log:RES cert/p2/a_2.25.npz c(7/8) -1.249931 dual cost 4.3e-04 A 0.2454 0.2394 pr 1.7e-04 t 355
logs/44b.log:RES cert/p2/a_0.75_1.25.npz c(7/8) -1.268748 dual cost 4.8e-04 A 0.2536 0.2476 pr 1.5e-04 t 284
logs/44b.log:RES cert/p2/a_1.75_2.25.npz c(7/8) -1.263909 dual cost 4.4e-04 A 0.2515 0.2455 pr 1.3e-04 t 357
logs/44b.log:RES cert/p2/a_0.25.npz c(7/8) -1.136127 dual cost 6.1e-04 A 0.1959 0.1899 pr 6.9e-04 t 291
logs/44b.log:RES cert/p2/a_3.15.npz c(7/8) -1.191715 dual cost 5.3e-04 A 0.2201 0.2141 pr 3.3e-04 t 396
logs/46b.log:RES cert/p1/l_0.25.npz c(7/8) -1.271494 dual cost 5.8e-04 A 0.2548 0.2488 pr 2.1e-04 t 429
logs/46b.log:RES cert/p1/l_3.15.npz c(7/8) -1.223152 dual cost 7.2e-04 A 0.2338 0.2277 pr 2.5e-04 t 345
logs/46b.log:RES cert/p1/l_0.25_0.75.npz c(7/8) -1.305797 dual cost 5.6e-04 A 0.2697 0.2637 pr 1.5e-04 t 360
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
47_1.sh
47_2.sh
47_3.sh
47_4.sh
cert/p1/r_0.75.npz: mu=3/4 lambda=6.505382; 8 blocks, 441 sq
~~~~

### 2026-12-23T12:07:20Z tool call: Bash (Repeat the damaged-file tests and measure the share of the rotations)

~~~~
cd WORK/h3; P=python; export OMP_NUM_THREADS=1; rm -f exact_up/r84/*.lock; ls exact_up/r84 | wc -l; C="$P exact_up/check_upper_exact_par.py exact_up/m84_int.npz 9 100"; f=$(ls exact_up/r84/*.json | head -1); cp $f est/keep.json; t(){ echo "== $1: $($C exact_up/r84 | tail -1 | cut -c1-120)"; cp est/keep.json $f; }
t undamaged; mv $f est/x.json; t "one prime missing"; cp $f exact_up/r84/4194329.json; t "additional prime"; rm exact_up/r84/4194329.json; cp $(ls exact_up/r84/*.json | tail -1) $f; t "residues of another prime"
sed 's/^folder=sys.argv\[4\].*/t1=time.time(); contract(4194301); t2=time.time(); pairs2=[]; contract(4194301); print("with rotations",t2-t1,"without",time.time()-t2); sys.exit()/' exact_up/check_upper_exact_par.py > exact_up/timing.py; nice -n 5 $P exact_up/timing.py exact_up/m84_int.npz 9 100 x; rm exact_up/timing.py est/x.json est/keep.json; date; ls jobs;  tail -1 logs/exact2.log | cut -c1-60
~~~~

### 2026-12-23T12:07:36Z output

~~~~
39
== undamaged: {"valid": true, "n": "7/8", "U": 8, "e_upper": "-339315687/500000000", "e_upper_float": -0.678631374, "cluster": [8, 4],
== one prime missing: REJECTED: residue files: a prime is missing or not in the list
== additional prime: REJECTED: residue files: a prime is missing or not in the list
== residues of another prime: REJECTED: residue file of the prime 4193573
with rotations 9.350852251052856 without 2.7098755836486816
Wed Dec 23 07:07:36 EST 2026
47_1.sh
47_2.sh
47_3.sh
47_4.sh
cert/p1/r_0.75.npz: mu=3/4 lambda=6.505382; 8 blocks, 441 sq
~~~~

### 2026-12-23T12:07:45Z tool call: Bash (Write the assembly script and wait)

~~~~
cd WORK/h3; cat > est/assemble.py <<'E'
# copy the final certificates to release/cert (lossless, LZMA) and write the input files
import json,os,sys; sys.path.insert(0,'est'); from pack import pack
GR=['0.25','0.75','1.25','1.75','2.25','3.15']; SRC=dict(a='cert/p2',l='cert/p1',r='cert/p1'); fams=eval(sys.argv[1]) if len(sys.argv)>1 else dict(a=GR,l=GR,r=GR)
os.makedirs('release/cert',exist_ok=True); F=[]; tot=0; want=set()
for k,g in fams.items():
  e=[f'{k}_{m}.npz' for m in g]; m=[f'{k}_{a}_{b}.npz' for a,b in zip(g,g[1:])]; F.append(dict(ends=['cert/'+x for x in e],middles=['cert/'+x for x in m]))
  for x in e+m:
    want.add(x); s,d=f'{SRC[k]}/{x}',f'release/cert/{x}'
    if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(s): pack(s,d,0)
    tot+=os.path.getsize(d)
for x in os.listdir('release/cert'):
  if x not in want: os.remove('release/cert/'+x)
R=[['1','-0.480266022'],['15/16','-0.588554295'],['13/16','-0.784791268'],['3/4','-0.868774470'],['1/2','-0.966147961']]
def w(n,e,r): json.dump(dict(U=8,e_upper=[['7/8',e]]+r,e_lower='-0.85250429',families=F),open(f'release/{n}.json','w'),indent=1)
w('inputs','-0.708408785',R); w('inputs_seam','-0.699353774',R)
X=json.load(open('est/exact_densities.json')) if os.path.exists('est/exact_densities.json') else None
if X: w('inputs_exact',X['7/8'],[[k,v] for k,v in X.items() if k!='7/8'])
print(len(want),'files',tot/1e6,'MB')
E
sleep 120; date; tail -8 logs/exact2.log | cut -c1-200; grep RES logs/44b.log logs/46[bc].log | cut -c1-120 | tail -3; tail -1 logs/46a.log | cut -c1-100
~~~~

### 2026-12-23T12:07:46Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 170; date; tail -4 logs/exact2.log | cut -c1-150; ls jobs; uptime
~~~~

### 2026-12-23T12:09:46Z output

~~~~
Wed Dec 23 07:09:46 EST 2026
cert/p1/l_1.25.npz: mu=5/4 lambda=6.505382; 8 blocks, 437 squares, 916 multipliers, 1852751 monomials, 106066 independent; r_1=-3.031428182 sum|r_m|b_m=1.161e-03; e - lambda F >= -1.28259062 + 1.99999
cert/p1/l_0.75_1.25.npz: mu=3/4 lambda=6.505382; 8 blocks, 440 squares, 366 multipliers, 1852751 monomials, 106066 independent; r_1=-2.832082699 sum|r_m|b_m=6.348e-04; e - lambda F >= -1.30146839 + 1.
cert/p1/l_1.75.npz: mu=7/4 lambda=6.505382; 8 blocks, 434 squares, 918 multipliers, 1852751 monomials, 106066 independent; r_1=-3.026888824 sum|r_m|b_m=1.296e-03; e - lambda F >= -1.27818609 + 1.99999
cert/p1/l_2.25.npz: mu=9/4 lambda=6.505382; 8 blocks, 440 squares, 905 multipliers, 1852751 monomials, 106066 independent; r_1=-3.006616487 sum|r_m|b_m=6.463e-04; e - lambda F >= -1.25726355 + 1.99999
cert/p1/l_1.75_2.25.npz: mu=7/4 lambda=6.505382; 8 blocks, 436 squares, 370 multipliers, 1852751 monomials, 106066 independent; r_1=-3.021584169 sum|r_m|b_m=6.350e-04; e - lambda F >= -1.27221998 + 1.
cert/p1/r_0.75.npz: mu=3/4 lambda=6.505382; 8 blocks, 441 squares, 908 multipliers, 1852751 monomials, 106066 independent; r_1=-5.752909885 sum|r_m|b_m=1.018e-03; e - lambda F >= -1.37892946 + 4.99999
cert/p1/r_1.25.npz: mu=5/4 lambda=6.505382; 7 blocks, 440 squares, 909 multipliers, 1852748 monomials, 106066 independent; r_1=-5.053196839 sum|r_m|b_m=1.037e-03; e - lambda F >= -1.33548513 + 4.24999
cert/p1/r_0.75_1.25.npz: mu=3/4 lambda=6.505382; 7 blocks, 441 squares, 367 multipliers, 1852748 monomials, 106066 independent; r_1=-5.407505458 sum|r_m|b_m=1.008e-03; e - lambda F >= -1.36163928 + 4.
logs/46b.log:RES cert/p1/l_3.15.npz c(7/8) -1.223152 dual cost 7.2e-04 A 0.2338 0.2277 pr 2.5e-04 t 345
logs/46b.log:RES cert/p1/l_0.25_0.75.npz c(7/8) -1.305797 dual cost 5.6e-04 A 0.2697 0.2637 pr 1.5e-04 t 360
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
exit 0
~~~~

### 2026-12-23T12:11:19Z output

~~~~
Command was moved to the background (ID: byekqoszk) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T12:11:19Z message from the lead agent

~~~~
H3: the referee's report: no error in the proof or in check_ceiling.py; all 39 small certificates and three p2 files (a_1.75, a_1.25, middle) reproduced with zero rational difference; the final average agrees with a separate linear program on 150 random cases; no forged certificate passed; the holes are closed in the 06:40 version. Corrections before the release:
1. The row "exact integer arithmetic" is mislabelled: only e(7/8) <= -0.678631374 is exact, the bounds at the other five densities, which enter the window and the average, are double precision. A row may be called exact only if every energy in it is.
2. Say plainly in README and proof.md that A < 0.25 with -0.708408785 rests on energies in double precision with a proved rounding bound. The block asks for an "Exact certificate or Lean", so the fully exact row matters most for acceptance.
3. proof.md still has placeholders: @A1@, @A2@, @A3@, @EXACTNOTE@, @LINETABLE@.
So after the release of the main family your exact energy run has priority over everything else: e(7/8) with rotations at 32x4, and exact values at all other densities that enter (1, 15/16, 13/16, 3/4, 1/2; you have 1, and 1/2 is running; 16x4 states should be cheap). If a density brings nothing in the average, leave it out of the exact row instead. Then evaluate the ceiling with exact energies only. Send me the numbers as they come; the H13 referee will check the exact 32x4 value.
If the fully exact ceiling lands at 0.250 or slightly above, tell me the cheapest improvement (four-site gates cannot be used, since they are not exact; a finer mu grid near the maximum, a second lambda, or a somewhat larger set on the critical intervals).
~~~~

### 2026-12-23T12:11:22Z tool call: Bash (Check the exact density 1/2 value and progress)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:11:22Z output

~~~~
Wed Dec 23 07:11:22 EST 2026
ACCEPTED: e(1) <= -0.480223122
ACCEPTED: e(1/2) <= -0.966073221
47_3.sh
47_4.sh
cert/p1/r_1.75.npz: mu=7/4 lambda=6.505382; 8 blocks, 439 squares, 905 multipliers, 1852751 monomial
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
4194277.json.lock
4194287.json.lock
4194301.json
4194301.json.lock
logs/46b.log:RES cert/p1/l_0.25_0.75.npz c(7/8) -1.305797 dual cost 5.6e-04 A 0.2697 0.2637 pr 1.5e-04 t 360
logs/46b.log:RES cert/p1/l_2.25_3.15.npz c(7/8) -1.258953 dual cost 6.2e-04 A 0.2493 0.2433 pr 1.6e-04 t 438
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
~~~~

### 2026-12-23T12:11:26Z tool call: Bash (Wait for the exact values of the middle intervals)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:13:36Z output

~~~~
Wed Dec 23 07:13:36 EST 2026
e_up -0.708408785
window of chemical potentials [0.7500,2.2500]
mu in [0.7500,1.2500]: 3 families; A <= 0.24072 if all components have density 7/8, A <= 0.24175 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24412 if all components have density 7/8, A <= 0.24502 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24224 if all components have density 7/8, A <= 0.24284 in general
   0.24503
e_up -0.699353774
window of chemical potentials [0.7500,2.2500]
mu in [0.7500,1.2500]: 3 families; A <= 0.24072 if all components have density 7/8, A <= 0.24175 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24805 if all components have density 7/8, A <= 0.24895 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24618 if all components have density 7/8, A <= 0.24677 in general
   0.24896
e_up -0.678631374
window of chemical potentials [0.7500,2.2500]
mu in [0.7500,1.2500]: 3 families; A <= 0.24072 if all components have density 7/8, A <= 0.24175 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25361 if all components have density 7/8, A <= 0.25399 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24632 if all components have density 7/8, A <= 0.24652 in general
   0.25399
3
logs/46b.log:RES cert/p1/l_2.25_3.15.npz c(7/8) -1.258953 dual cost 6.2e-04 A 0.2493 0.2433 pr 1.6e-04 t 438
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
logs/46c.log:RES cert/p1/r_3.15.npz c(7/8) -1.248009 dual cost 8.0e-04 A 0.2446 0.2385 pr 2.0e-04 t 487
~~~~

### 2026-12-23T12:13:44Z tool call: Bash (Find which densities matter for the exact row)

~~~~
cd WORK/h3; cat > est/ev.py <<'E'
# ceiling from the cached exact lines for several sets of energies
import sys,json; sys.path.insert(0,'cert'); import check_ceiling as cc,os; from fractions import Fraction as F
c={k.split('@')[0]:v for k,v in json.load(open('est/exact.json')).items()}; G=['0.25','0.75','1.25','1.75','2.25','3.15']; fams=[]
for p in('cert/p2/a','cert/p1/l','cert/p1/r'):
  f=[]
  for a,b in zip(G,G[1:]):
    t=[f'{p}_{x}.npz' for x in(a,f'{a}_{b}',b)]
    if all(x in c for x in t): A,M,B=[c[x] for x in t]; f.append((F(A[0]),F(B[0]),F(A[1]),[(F(x[2]),F(x[3])) for x in(A,M,B)]))
  fams.append(f)
lo=max(min(i[0] for i in f) for f in fams); hi=min(max(i[1] for i in f) for f in fams); w0=cc.window
cc.window=lambda a,b:(max(lo,w0(a,b)[0]),min(hi,w0(a,b)[1])); elo=F('-0.85250429')
D=dict(x0=[['1','-0.480223122'],['1/2','-0.966073221']],x13=[['1','-0.480223122'],['1/2','-0.966073221'],['13/16','-0.7847']],x34=[['1','-0.480223122'],['1/2','-0.966073221'],['3/4','-0.8687']],x15=[['1','-0.480223122'],['1/2','-0.966073221'],['15/16','-0.5885']],all=[['1','-0.480223122'],['1/2','-0.966073221'],['13/16','-0.7847'],['3/4','-0.8687'],['15/16','-0.5885']])
for e in('-0.6993','-0.6786'):
  for k,v in D.items(): print('\n==',e,k,[f'{float(x):.3f}' for x in w0([(F(7,8),F(e))]+[(F(a),F(b)) for a,b in v],elo)]); cc.ceiling(fams,[(F(7,8),F(e))]+[(F(a),F(b)) for a,b in v],elo)
E
OMP_NUM_THREADS=1 python est/ev.py | grep -v window
~~~~

### 2026-12-23T12:13:48Z output

~~~~
== -0.6993 x0 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24661 if all components have density 7/8, A <= 0.24883 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24808 if all components have density 7/8, A <= 0.24897 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24620 if all components have density 7/8, A <= 0.24680 in general

== -0.6993 x13 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24331 if all components have density 7/8, A <= 0.24436 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24808 if all components have density 7/8, A <= 0.24897 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24620 if all components have density 7/8, A <= 0.24680 in general

== -0.6993 x34 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24075 if all components have density 7/8, A <= 0.24179 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24808 if all components have density 7/8, A <= 0.24897 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24620 if all components have density 7/8, A <= 0.24680 in general

== -0.6993 x15 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24661 if all components have density 7/8, A <= 0.24883 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24808 if all components have density 7/8, A <= 0.24897 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24620 if all components have density 7/8, A <= 0.24680 in general

== -0.6993 all ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24075 if all components have density 7/8, A <= 0.24179 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24808 if all components have density 7/8, A <= 0.24897 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24620 if all components have density 7/8, A <= 0.24680 in general

== -0.6786 x0 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.25561 if all components have density 7/8, A <= 0.25775 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25708 if all components have density 7/8, A <= 0.25796 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24634 if all components have density 7/8, A <= 0.24654 in general

== -0.6786 x13 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24331 if all components have density 7/8, A <= 0.24436 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25459 if all components have density 7/8, A <= 0.25488 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24634 if all components have density 7/8, A <= 0.24654 in general

== -0.6786 x34 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24075 if all components have density 7/8, A <= 0.24179 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25706 if all components have density 7/8, A <= 0.25789 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24634 if all components have density 7/8, A <= 0.24654 in general

== -0.6786 x15 ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.25561 if all components have density 7/8, A <= 0.25775 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25708 if all components have density 7/8, A <= 0.25796 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24634 if all components have density 7/8, A <= 0.24654 in general

== -0.6786 all ['0.303', '2.978']
mu in [0.7500,1.2500]: 3 families; A <= 0.24075 if all components have density 7/8, A <= 0.24179 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25363 if all components have density 7/8, A <= 0.25401 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24634 if all components have density 7/8, A <= 0.24654 in general
~~~~

### 2026-12-23T12:14:19Z tool call: Bash (Rewrite the statement so that only fully exact inputs are called exact)

~~~~
cd WORK/h3; cp release/proof.md est/proof_template.md; python3 - <<'E'
p='est/proof_template.md'; s=open(p).read()
i=s.index('**Theorem 1.**'); j=s.index('Theorem 1 follows from')
s=s[:i]+'''**Theorem 1.** At U = 8 and density 7/8, for all ground states:

(a) A ≤ @A3@. Every number that enters this statement is checked in exact integer or rational arithmetic, including the energy bounds.

(b) A ≤ @A1@. This rests on upper bounds of energies that were evaluated in double precision with a proved bound of the rounding error. The certificates of the ceiling and the lower bound of the energy are exact here as well.

| case | upper bound on e(7/8) | upper bounds at other densities | arithmetic of the upper bounds | ceiling |
|---|---|---|---|---|
| (a) | @E3@ | 1, 1/2 | exact | A ≤ @A3@ |
| (b) | −0.708408785 | 1, 15/16, 13/16, 3/4, 1/2 | double precision, proved rounding bound | A ≤ @A1@ |
| (c) | −0.699353774 | the same | double precision, proved rounding bound, simpler trial state | A ≤ @A2@ |

All cases use e(7/8) ≥ −0.85250429 (exact arithmetic). The values at the other densities are in Section 10.

'''+s[j:]
i=s.index('| quantity | value | arithmetic |'); j=s.index('Conditions of the proof on the contents')
s=s[:i]+'''| quantity | value | arithmetic | used in |
|---|---|---|---|
| e(7/8) ≥ | −0.85250429 | exact | (a), (b), (c) |
@E3ROW@
| e(1) ≤ | −0.480223122 | exact | (a) |
| e(1/2) ≤ | −0.966073221 | exact | (a) |
| e(7/8) ≤ | −0.708408785 | double precision, proved rounding bound | (b) |
| e(7/8) ≤ | −0.699353774 | double precision, proved rounding bound | (c) |
| e(1) ≤ | −0.480266022 | double precision, proved rounding bound | (b), (c) |
| e(15/16) ≤ | −0.588554295 | double precision, proved rounding bound | (b), (c) |
| e(13/16) ≤ | −0.784791268 | double precision, proved rounding bound | (b), (c) |
| e(3/4) ≤ | −0.868774470 | double precision, proved rounding bound | (b), (c) |
| e(1/2) ≤ | −0.966147961 | double precision, proved rounding bound | (b), (c) |

'''+s[j:]
open(p,'w').write(s)
p='est/README_release.md'; s=open(p).read()
i=s.index('**Result.**'); j=s.index('## What is certified'); s=s[:i]+'''**Result.** In the square-lattice Hubbard model (t = 1, t' = 0, U = 8) at density 7/8 and zero temperature, for all ground states:

| | ceiling | arithmetic |
|---|---|---|
| (a) | **A ≤ @A3@** | every number is checked in exact integer or rational arithmetic, including the energy bounds |
| (b) | **A ≤ @A1@** | the certificates are exact; the upper bounds of the energies are evaluated in double precision with a proved bound of the rounding error |
| (c) | A ≤ @A2@ | as (b), with a simpler trial state for e(7/8) |

@NOTE@

A = 2 limsup_L (sup P_L)^{1/2} on L×L tori with N_L electrons, N_L/L² → 7/8. P_L = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩, Δ_x the nearest-neighbour d-wave singlet pair operator with the prefactor 1/(4√2). The supremum is over **all** ground states with N_L electrons: any spin, any momentum, any mixture. The density alone gives 0.573.

'''+s[j:]
i=s.index('- The ceiling is an explicit function'); j=s.index('- `proof.md` proves the step'); s=s[:i]+'''- The ceiling is an explicit function of energy bounds of the infinite lattice. They fix the range of the chemical potential and limit the energy of the components:

| case | e(7/8) ≥ | e(7/8) ≤ | other densities, e(n) ≤ |
|---|---|---|---|
| (a) | −0.85250429 | @E3@ | n = 1: −0.480223122; n = 1/2: −0.966073221 |
| (b) | −0.85250429 | −0.708408785 | n = 1: −0.480266022; 15/16: −0.588554295; 13/16: −0.784791268; 3/4: −0.868774470; 1/2: −0.966147961 |
| (c) | −0.85250429 | −0.699353774 | as (b) |

- The lower bound and all numbers in line (a) come from exact arithmetic. The upper bounds in lines (b) and (c) come from double precision with a proved rounding bound, so **(b) is not an exact certificate in the strict sense**. The energy bounds have their own certificates and proofs.
'''+s[j:]
s=s.replace('energy bounds of the three rows and the list of certificates','energy bounds of the cases (b), (c), (a) and the list of certificates')
open(p,'w').write(s)
open('est/fill.py','w').write('''# fill.py A1 A2 A3 E3 minutes note
import subprocess,sys
A1,A2,A3,E3,T,note=sys.argv[1:]; tab=subprocess.run([sys.executable,'est/lines.py'],capture_output=True,text=True,check=True).stdout.strip()
m={'@A1@':A1,'@A2@':A2,'@A3@':A3,'@E3@':E3,'@E3ROW@':f'| e(7/8) ≤ | {E3} | exact | (a) |','@TIME@':T,'@NOTE@':note,'@LINETABLE@':tab}
for a,b in(('est/proof_template.md','release/proof.md'),('est/README_release.md','release/README.md')):
  s=open(a).read()
  for k,v in m.items(): s=s.replace(k,v)
  s=s.replace('\\n\\n\\n','\\n\\n'); assert '@' not in s,[l for l in s.split('\\n') if '@' in l]; open(b,'w').write(s)
''')
E
[line removed: private text]
~~~~

### 2026-12-23T12:14:20Z output

~~~~
est/README_release.md:7:| (a) | **A ≤ @A3@** | every number is checked in exact integer or rational arithmetic, including the energy bounds 
est/README_release.md:8:| (b) | **A ≤ @A1@** | the certificates are exact; the upper bounds of the energies are evaluated in double precisio
est/README_release.md:9:| (c) | A ≤ @A2@ | as (b), with a simpler trial state for e(7/8) |
est/README_release.md:11:@NOTE@
est/README_release.md:22:| (a) | −0.85250429 | @E3@ | n = 1: −0.480223122; n = 1/2: −0.966073221 |
est/README_release.md:65:Python 3 with NumPy and Numba (SciPy for `test_average.py`). One core, about @TIME@ minutes, 2 GB.
est/proof_template.md:13:(a) A ≤ @A3@. Every number that enters this statement is checked in exact integer or rational arithmetic, including
est/proof_template.md:15:(b) A ≤ @A1@. This rests on upper bounds of energies that were evaluated in double precision with a proved bound of
est/proof_template.md:19:| (a) | @E3@ | 1, 1/2 | exact | A ≤ @A3@ |
est/proof_template.md:20:| (b) | −0.708408785 | 1, 15/16, 13/16, 3/4, 1/2 | double precision, proved rounding bound | A ≤ @A1@ |
est/proof_template.md:21:| (c) | −0.699353774 | the same | double precision, proved rounding bound, simpler trial state | A ≤ @A2@ |
est/proof_template.md:182:@E3ROW@
est/proof_template.md:195:@LINETABLE@
Wed Dec 23 07:14:20 EST 2026
4
logs/46b.log:RES cert/p1/l_2.25_3.15.npz c(7/8) -1.258953 dual cost 6.2e-04 A 0.2493 0.2433 pr 1.6e-04 t 438
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
logs/46c.log:RES cert/p1/r_3.15.npz c(7/8) -1.248009 dual cost 8.0e-04 A 0.2446 0.2385 pr 2.0e-04 t 487
47_3.sh
47_4.sh
~~~~

### 2026-12-23T12:14:24Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:14:25Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:14:26Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:17:11Z output

~~~~
| condition | lines |
|---|---|
| U is an integer, the same in all certificates and in the input (Section 1) | 230, 414 |
| 0 ≤ n′ ≤ 2, no density twice, 7/8 is in the list (Theorem 2) | 415, 416 |
| e_low ≤ e_up(7/8); the window is an interval of positive length (7.1) | 378, 417 |
| −(4+U) ≤ μ ≤ 4+U and μ_lo, μ_hi from the energies (7.1) | 374 |
| every μ in the window is covered by at least one family (Section 7) | 383 |
| one λ > 0 in a family, also in the middle certificates (Section 7) | 426, 430 |
Wed Dec 23 07:17:11 EST 2026
8
logs/46c.log:RES cert/p1/r_0.25.npz c(7/8) -1.349586 dual cost 9.0e-04 A 0.2887 0.2827 pr 1.8e-04 t 411
logs/46c.log:RES cert/p1/r_3.15.npz c(7/8) -1.248009 dual cost 8.0e-04 A 0.2446 0.2385 pr 2.0e-04 t 487
47_4.sh
~~~~

### 2026-12-23T12:20:05Z output

~~~~
Wed Dec 23 07:20:05 EST 2026
12
logs/46c.log:RES cert/p1/r_3.15.npz c(7/8) -1.248009 dual cost 8.0e-04 A 0.2446 0.2385 pr 2.0e-04 t 487
logs/46c.log:RES cert/p1/r_0.25_0.75.npz c(7/8) -1.367436 dual cost 8.9e-04 A 0.2965 0.2905 pr 1.5e-04 t 429
47_4.sh
~~~~

### 2026-12-23T12:20:05Z output

~~~~
Wed Dec 23 07:20:05 EST 2026
12
logs/46c.log:RES cert/p1/r_3.15.npz c(7/8) -1.248009 dual cost 8.0e-04 A 0.2446 0.2385 pr 2.0e-04 t 487
logs/46c.log:RES cert/p1/r_0.25_0.75.npz c(7/8) -1.367436 dual cost 8.9e-04 A 0.2965 0.2905 pr 1.5e-04 t 429
47_4.sh
~~~~

### 2026-12-23T12:20:14Z tool call: Bash (Queue the full exact check of the release)

~~~~
cd WORK/h3; ls cert/p2; cat > est/exact_densities.json <<'E'
{"7/8":"-0.678631374","1":"-0.480223122","1/2":"-0.966073221"}
E
cat > jobs/47_0.sh <<'E'
while [ ! -f cert/p1/r_2.25_3.15.npz -o ! -f cert/p2/a_2.25_3.15.npz ]; do sleep 2; done; sleep 3
$PY est/assemble.py && cd release && /usr/bin/time -v $PY check_ceiling.py inputs.json --save lines.json > ../logs/release_check.log 2>../logs/release_time.log; echo "exit code $?" >> ../logs/release_check.log; cd ..
E
[line removed: private text]
~~~~

### 2026-12-23T12:22:45Z output

~~~~
a_0.25.npz
a_0.25.sol.npz
a_0.25_0.75.npz
a_0.75.npz
a_0.75.sol.npz
a_0.75_1.25.npz
a_1.25.npz
a_1.25.sol.npz
a_1.25_1.75.npz
a_1.74.sol.npz
a_1.75.npz
a_1.75.sol.npz
a_1.75_2.25.npz
a_2.25.npz
a_2.25.sol.npz
a_2.25_3.15.npz
a_3.15.npz
a_3.15.sol.npz
Wed Dec 23 07:22:44 EST 2026
16
47_0.sh
47_4.sh
logs/46c.log:RES cert/p1/r_3.15.npz c(7/8) -1.248009 dual cost 8.0e-04 A 0.2446 0.2385 pr 2.0e-04 t 487
logs/46c.log:RES cert/p1/r_0.25_0.75.npz c(7/8) -1.367436 dual cost 8.9e-04 A 0.2965 0.2905 pr 1.5e-04 t 429
~~~~

### 2026-12-23T12:22:52Z tool call: Bash (Copy the search code and the exact energy states into the release folder)

~~~~
cd WORK/h3; ls -la sdp/*.pkl cert/exact exact_up | awk '{print $5,$9}'; cp sdp/{sos.py,gen2.cpp,export.py,grid.py,sets.py,prod2.py,weights.py,fam.py,test3.py} release/search/; cp sdp/X1.pkl sdp/W32.pkl release/search/; grep -ln "scratchpad\|HOME" release -r; grep -n "import\|gen2" release/search/*.py | grep "^release/search/[a-z0-9]*.py:[0-9]:" | cut -c1-140; mkdir -p release/energy; cp ../h13/upper/check_upper_exact.py exact_up/check_upper_exact_par.py release/energy/; cp cert/exact/n1.npz cert/exact/n1-2.npz exact_up/m84_int.npz release/energy/; du -sh release
~~~~

### 2026-12-23T12:22:53Z output

~~~~
189177 sdp/W32.pkl
193216 sdp/X1.pkl
4262 sdp/side.pkl
6430 sdp/side2.pkl
 
 
 
80 .
560 ..
1496755 n1-2.npz
731496 n1.npz
 
 
 
180 .
360 ..
14725 check_upper_exact_par.py
937965 m84_int.npz
1774 margins.py
[line removed: private text]
820 r84
4182814 x324_C400_10.npz
7541407 x324_C600_12.npz
release/search/export.py:1:from sos import *
release/search/export.py:2:import json
release/search/fam.py:1:from sos import *
release/search/fam.py:2:from test3 import Kset
release/search/fam.py:5:  t0=time.time(); import io,contextlib
release/search/grid.py:2:from export import *
release/search/grid.py:3:from fractions import Fraction as Fr
release/search/prod2.py:2:from sets import *; import glob
release/search/sets.py:1:from grid import *
release/search/sets.py:2:from test3 import Kset
release/search/sos.py:3:import subprocess,itertools,numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,time,sys,os
release/search/sos.py:4:D=os.environ.get('SOSDIR',os.path.dirname(os.path.abspath(__file__))); BIN=os.path.dirname(os.path.abspath(__file__)
release/search/test3.py:1:from sos import *
release/search/weights.py:2:from fam import *
release/search/weights.py:3:import pickle
3.8M	release
~~~~

### 2026-12-23T12:22:59Z tool call: Bash (Tidy the search code copy and wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:24:40Z output

~~~~
# production by task list: production.py main|side fam:mu fam:mu1-mu2 ...    skips finished ones, warm start from the nearest finished end
from sets import *; import glob
GR=['0.25','0.75','1.25','1.5','1.75','2.25','3.15']; LAMP=str(Fr(23,10)*Fr(28284271,10**7)); DIR=os.environ.get('PDIR','cert_new'); HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(DIR,exist_ok=True)
NU=dict(l=dict(zip(GR,['1.25','1.5','2','2','2','2','1.25'])),r=dict(zip(GR,['5','5','4.25','4','3.75','3.25','3'])))
if __name__=='__main__':
  main=sys.argv[1]=='main'; kp=pruned([(os.path.join(HERE,'X1.pkl'),1.5e-5),(os.path.join(HERE,'W32.pkl'),3e-5)]); t0=time.time(); G_=Grid(f'{DIR}/a' if main else f'{DIR}/l',Y,LAMP,None if main else (lambda m:NU['l'][m]),Kset('H') if main else {},keep=kp,single=True,kkt=True); print('setup',time.time()-t0,flush=True)
  for t in sys.argv[2:]:
import subprocess,itertools,numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,time,sys,os
D=os.environ.get('SOSDIR',os.path.dirname(os.path.abspath(__file__))); BIN=os.path.dirname(os.path.abspath(__file__))+'/gen2'
G=[(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0)]
B1=[1,1,1,1,-1,-1,-1,-1]
Wed Dec 23 07:24:40 EST 2026
46
tail: cannot open 'logs/release_check.log' for reading: No such file or directory
~~~~

### 2026-12-23T12:24:46Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:24:48Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:27:40Z output

~~~~
Wed Dec 23 07:27:40 EST 2026
23
47_4.sh
RES cert/p1/r_2.25_3.15.npz c(7/8) -1.272841 dual cost 7.6e-04 A 0.2554 0.2493 pr 1.6e-04 t 393
WORK/h3/release/cert/a_0.25.npz: mu=1/4 lambda=6.505382; 11 blocks, 454 squares, 895 multipliers, 1852751 monomials, 106066 independent; r_1=-3.727164734 sum|
~~~~

### 2026-12-23T12:27:40Z output

~~~~
Wed Dec 23 07:27:40 EST 2026
23
47_4.sh
RES cert/p1/r_2.25_3.15.npz c(7/8) -1.272841 dual cost 7.6e-04 A 0.2554 0.2493 pr 1.6e-04 t 393
WORK/h3/release/cert/a_0.25.npz: mu=1/4 lambda=6.505382; 11 blocks, 454 squares, 895 multipliers, 1852751 monomials, 106066 independent; r_1=-3.727164734 sum|
33 files 23.195192 MB
~~~~

### 2026-12-23T12:27:48Z tool call: Bash (Remove absolute paths from the checker output and restart the check)

~~~~
cd WORK/h3; pkill -f "check_ceiling.py inputs.json --save"; python3 - <<'E'
p='release/check_ceiling.py'; s=open(p).read()
a="print(f'{name}: mu={mu} lambda="; assert s.count(a)==1
s=s.replace(a,"""where=f'mu={mu}' if ends is None else f'middle of [{ends[0]["mu"]},{ends[1]["mu"]}]'
  print(f'{os.path.basename(name)}: {where} lambda=""")
open(p,'w').write(s)
E
cp done/47_0.sh jobs/47_0.sh; sleep 4; ls jobs; sleep 75; head -2 logs/release_check.log | cut -c1-200; tail -1 logs/47_0.log; diff cert/check_ceiling.py release/check_ceiling.py | grep "^[<>]" | cut -c1-170; ls jobs
~~~~

### 2026-12-23T12:29:09Z output

~~~~
47_0.sh
WORK/h3/release/cert/a_0.25.npz: mu=1/4 lambda=6.505382; 11 blocks, 454 squares, 895 multipliers, 1852751 monomials, 106066 independent; r_1=-3.727164734 sum|
exit code 143
exit 0
< H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.      
< usage: check_ceiling.py inputs.json [--save lines.json]      check_ceiling.py inputs.json --lines lines.json (other energies; arithmetic only, never a check)
> H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id  at density 7/8.
> usage: check_ceiling.py inputs.json [--save lines.json]
>          full check.  The last line is the verdict.  Exit code 0 only if every certificate is accepted and the family covers all mu.
>        check_ceiling.py inputs.json --lines lines.json
>          arithmetic with other energies, no certificate is read, never a check: exit code 2.
> inputs.json: U, e_upper = [[density, upper bound of e(density)], ...] including 7/8, e_lower <= e(7/8), families = [{ends: files at increasing mu,
> middles: one file per interval}, ...]; file names relative to inputs.json.  The energy bounds are assumptions here; they have their own proofs.
< import sys,re,json,time,numpy as np,numba as nb
> import sys,os,re,json,time,numpy as np,numba as nb
< def fail(m): print('REJECTED:',m); sys.exit(1)
> def fail(m): print('VERDICT: REJECTED:',m,flush=True); sys.exit(1)
< def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})')
> def malformed(t,v,tb): print(f'VERDICT: REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:200]})',flush=True)
<   print(f'{name}: mu={mu} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} independent; r_1={
>   where=f'mu={mu}' if ends is None else f'middle of [{ends[0]["mu"]},{ends[1]["mu"]}]'
>   print(f'{os.path.basename(name)}: {where} lambda={float(lam):.6f}; {len(meta["blocks"])} blocks, {nsq} squares, {len(lams)} multipliers, {ns} monomials, {len(final)} 
< def window(eup,elo):
<   """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8)"""
<   return max([F(-100)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(100)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
< def ceiling(fams,eup,elo,pieces=8,verbose=True):
> def window(eup,elo,U):
>   """a subgradient mu of the convex function e at 7/8 obeys e(n') >= e(7/8) + mu (n'-7/8), and |mu| <= 4+U because e has this Lipschitz constant"""
>   return max([F(-4-U)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(4+U)]+[(eu-elo)/(n-N0) for n,eu in eup if n>N0])
> def ceiling(fams,eup,elo,U,pieces=
[... 3004 characters omitted ...]
0])),f)
>   for g in w['families']:                                      # ends at increasing mu and one middle per interval
>     cs=[certificate(path(f),U) for f in g['ends']]
>     if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('family: ends in increasing order and one middle per interval'
>     if len({c['lam'] for c in cs})!=1 or cs[0]['lam']<=0: fail('one positive lambda per family')
>     f=[]
>     for a,b,m in zip(cs,cs[1:],g['middles']):
>       m=certificate(path(m),U,(a,b))
>       if m['lam']!=a['lam']: fail('middle certificate with another lambda')
>       [a.pop(k) for k in('H','C')]; f.append((a['mu'],b['mu'],a['lam'],[(x['c'],x['nu']) for x in(a,m,b)]))
>     fams.append(f)
>   if not fams: fail('no certificates')
>   if len(arg)==3: json.dump(dict(U=U,families=[[[str(i[0]),str(i[1]),str(i[2]),[[str(a),str(b)] for a,b in i[3]]] for i in f] for f in fams]),open(arg[2],'w'))
>   A=upward(ceiling(fams,eup,elo,U))
>   print(json.dumps(dict(U=U,density='7/8',A_max=str(A),A_max_float=float(A),e_upper=[[str(a),str(b)] for a,b in eup],e_lower=str(elo))),f't={time.time()-T0:.0f}s')
>   print(f'VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= {float(A)} for all ground states at density 7/8, U={U}, given these energy bounds',flush=True); sys.exit(0)
47_0.sh
~~~~

### 2026-12-23T12:29:14Z tool call: Bash (Free one worker for the release check)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:29:18Z output

~~~~
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
25
Wed Dec 23 07:29:18 EST 2026
~~~~

### 2026-12-23T12:29:21Z tool call: Bash (Return the freed prime and check that the release check runs)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:31:22Z output

~~~~
47_5.sh
a_0.25.npz: mu=1/4 lambda=6.505382; 11 blocks, 454 squares, 895 multipliers, 1852751 monomials, 106066 independent; r_1=-3.727164734 sum|r_m|b_m=6.471e-04; e - lambda F >= -1.13616
Wed Dec 23 07:31:22 EST 2026
~~~~

### 2026-12-23T12:31:27Z tool call: Bash (Run the independent quasi-free test on the large certificates)

~~~~
cd WORK/h3/release; export OMP_NUM_THREADS=1; P=python; (nohup nice -n 10 $P tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz > ../logs/tg.log 2>&1 &); python3 - <<'E'
s=open('tests/test_average.py').read()
print(s[:200])
E
sleep 160; tail -5 ../logs/tg.log | cut -c1-300; grep -c mu ../logs/release_check.log; date
~~~~

### 2026-12-23T12:31:28Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:34:08Z output

~~~~
#!/usr/bin/env python3
"""Independent floating-point check of the last step of check_ceiling.py: for a grid of mu the largest mean of F^2 over distributions of the
density with mean 7/8 is computed as
4
Wed Dec 23 07:34:08 EST 2026
~~~~

### 2026-12-23T12:37:02Z output

~~~~
a_1.25.npz: mu=5/4 lambda=6.505382; 11 blocks, 445 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.578402424 sum|r_m|b_m=5.132e-04; e - lambda F >= -1.26618263 + 2.643123 (n - 7/8)  t=58s
a_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 440 squares, 891 multipliers, 1852751 monomials, 106066 independent; r_1=-3.465622310 sum|r_m|b_m=4.882e-04; e - lambda F >= -1.26555755 + 2.514918 (n - 7/8)  t=55s
6
36
Wed Dec 23 07:37:02 EST 2026
~~~~

### 2026-12-23T12:37:15Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 175; tail -3 logs/tg.log | cut -c1-300; date
~~~~

### 2026-12-23T12:37:16Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:37:17Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:40:13Z output

~~~~
cert/a_1.25_1.75.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.91372 <H>=-0.83618 mu<C>=-0.15045 left -0.6028040751 right -0.6028040751 ok; left+<S>-(c+nu d)=1.9144>=0
cert/a_1.25_1.75.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.85835 <H>=-0.23164 mu<C>=-0.04368 left -0.9390870164 right -0.9390870164 ok; left+<S>-(c+nu d)=1.8590>=0
PASS
Wed Dec 23 07:40:13 EST 2026
~~~~

### 2026-12-23T12:40:13Z output

~~~~
cert/a_1.25_1.75.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.91372 <H>=-0.83618 mu<C>=-0.15045 left -0.6028040751 right -0.6028040751 ok; left+<S>-(c+nu d)=1.9144>=0
cert/a_1.25_1.75.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.85835 <H>=-0.23164 mu<C>=-0.04368 left -0.9390870164 right -0.9390870164 ok; left+<S>-(c+nu d)=1.8590>=0
PASS
9
42
Wed Dec 23 07:40:13 EST 2026
~~~~

### 2026-12-23T12:40:13Z output

~~~~
cert/a_1.25_1.75.npz state 3: n=1.1325 F=+0.0918 e=+1.2222 <S>=1.91372 <H>=-0.83618 mu<C>=-0.15045 left -0.6028040751 right -0.6028040751 ok; left+<S>-(c+nu d)=1.9144>=0
cert/a_1.25_1.75.npz state 4: n=1.0033 F=+0.0000 e=+0.7313 <S>=1.85835 <H>=-0.23164 mu<C>=-0.04368 left -0.9390870164 right -0.9390870164 ok; left+<S>-(c+nu d)=1.8590>=0
PASS
9
42
Wed Dec 23 07:40:13 EST 2026
~~~~

### 2026-12-23T12:40:21Z tool call: Bash (Smoke test of the copied search code with a small set)

~~~~
cd WORK/h3; mkdir -p cert/t/smoke; cp -r release/search cert/t/smoke/; cp release/check_ceiling.py cert/t/smoke/; cd cert/t/smoke; g++ -O3 -march=native -std=c++17 -o search/gen2 search/gen2.cpp; cat > s.py <<'E'
import sys; sys.path[:0]=['search','.']
from stability import *; from grid import *; import check_ceiling as cc
G_=Grid('x',dict(R1=4,Ecs=((0,3),(1,2)),R2=2),'6.5',None,Kset('H'),single=True,kkt=True)
for m in('1.25','1.75'): G_.end(m,it=300,polish=((3.,90),)*4)
G_.middle('1.25','1.75',it=300,polish=((3.,90),)*4)
c=[cc.certificate(f'x_{m}.npz',8) for m in('1.25','1.75')]; print(float(cc.certificate('x_1.25_1.75.npz',8,tuple(c))['c']))
E
OMP_NUM_THREADS=1 timeout 170 python s.py | grep "RES\|e - lam\|^-\|Err" | cut -c1-250; ls search | head -30
~~~~

### 2026-12-23T12:40:51Z output

~~~~
RES x_1.25.npz c(7/8) -1.341803 dual cost 2.1e-05 A 0.2856 0.2796 pr 4.2e-04 t 5
RES x_1.75.npz c(7/8) -1.337660 dual cost 9.9e-06 A 0.2838 0.2778 pr 2.1e-04 t 2
RES x_1.25_1.75.npz c(7/8) -1.345902 dual cost 1.6e-05 A 0.2874 0.2813 pr 1.5e-04 t 4
x_1.25.npz: mu=5/4 lambda=6.500000; 12 blocks, 74 squares, 65 multipliers, 20294 monomials, 1198 independent; r_1=-3.639967557 sum|r_m|b_m=2.015e-05; e - lambda F >= -1.34180247 + 2.626497 (n - 7/8)  t=10s
x_1.75.npz: mu=7/4 lambda=6.500000; 13 blocks, 75 squares, 65 multipliers, 20525 monomials, 1200 independent; r_1=-3.501919551 sum|r_m|b_m=9.008e-06; e - lambda F >= -1.33765937 + 2.473451 (n - 7/8)  t=1s
x_1.25_1.75.npz: middle of [5/4,7/4] lambda=6.500000; 10 blocks, 69 squares, 21 multipliers, 20294 monomials, 1198 independent; r_1=-3.586655982 sum|r_m|b_m=1.575e-05; e - lambda F >= -1.34590181 + 2.560880 (n - 7/8)  t=1s
-1.3459018057108822
W32.pkl
X1.pkl
__pycache__
export.py
fam.py
gen2
gen2.cpp
grid.py
production.py
sets.py
sos.py
stability.py
weights.py
~~~~

### 2026-12-23T12:40:58Z tool call: Bash (Extend the README template and wait)

~~~~
cd WORK/h3; rm -rf cert/t/smoke; python3 - <<'E'
p='est/README_release.md'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("| `search/` | search code |","| `energy/` | exact evaluation of the upper bounds on the energy used in line (a): integer states and the two programs; `check_upper_exact_par.py` does the same computation as `check_upper_exact.py` with several processes and keeps the residues |\n| `search/` | search code (floating point) |")
R("`python check_ceiling.py other.json --lines","""Exact energies of line (a):

```
@ENERGY@
```

A new certificate, for example the main family at μ = 1.25 (about 4 GB and 10 minutes; the result must then pass the checker):

```
g++ -O3 -march=native -std=c++17 -o search/gen2 search/gen2.cpp
python search/production.py main a:1.25
```

`python check_ceiling.py other.json --lines""")
open(p,'w').write(s)
s=open('est/fill.py').read(); s=s.replace("A1,A2,A3,E3,T,note=sys.argv[1:]","A1,A2,A3,E3,T,note,en=sys.argv[1:]").replace("'@LINETABLE@':tab}","'@LINETABLE@':tab,'@ENERGY@':en}"); open('est/fill.py','w').write(s)
E
[line removed: private text]
~~~~

### 2026-12-23T12:40:59Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:42:59Z output

~~~~
12
45
Wed Dec 23 07:42:59 EST 2026
~~~~

### 2026-12-23T12:45:54Z output

~~~~
14
50
Wed Dec 23 07:45:54 EST 2026
 07:45:54 up 18 days, 18:41, 12 users,  load average: 19.63, 19.84, 19.89
~~~~

### 2026-12-23T12:46:03Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:46:04Z tool call: Bash (Wait)

~~~~
cd WORK/h3; sleep 177; date
~~~~

### 2026-12-23T12:46:05Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:49:02Z output

~~~~
Wed Dec 23 07:49:02 EST 2026
~~~~

### 2026-12-23T12:49:02Z output

~~~~
17
55
Wed Dec 23 07:49:02 EST 2026
~~~~

### 2026-12-23T12:49:02Z output

~~~~
17
55
Wed Dec 23 07:49:02 EST 2026
~~~~

### 2026-12-23T12:49:07Z tool call: Bash (Wait for the verdict of the release check)

~~~~
cd WORK/h3; until grep -q "exit code" logs/release_check.log; do sleep 5; done; tail -12 logs/release_check.log | cut -c1-400; date
~~~~

### 2026-12-23T12:49:08Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T12:49:08Z output

~~~~
Command running in background with ID: b5dx60ehq. Output is being written to: SCRATCH You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T12:52:05Z output

~~~~
20
61
Wed Dec 23 07:52:05 EST 2026
~~~~

### 2026-12-23T12:52:09Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T12:52:15Z tool call: Bash (Write the script that collects the output and wait)

~~~~
cd WORK/h3; P=python; cat > est/final_docs.sh <<'E'
# check_output.txt from the logs of the release run and the tests
P=python; export OMP_NUM_THREADS=1; cd WORK/h3/release
o=../logs/co.txt; : > $o; h(){ echo >> $o; echo "\$ $1" >> $o; }
h "python check_ceiling.py inputs.json --save lines.json"; cat ../logs/release_check.log >> $o
for n in inputs_seam inputs_exact; do h "python check_ceiling.py $n.json --lines lines.json"; $P check_ceiling.py $n.json --lines lines.json >> $o; echo "exit code $?" >> $o; done
h "python tests/test_average.py inputs.json lines.json"; $P tests/test_average.py inputs.json lines.json >> $o
h "python tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz"; cat ../logs/tg.log >> $o
h "python tests/test_final.py"; $P tests/test_final.py >> $o 2>&1
h "python tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz"; $P tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz >> $o 2>&1
sed -E 's#/tmp/[^ ,]*/##g' $o > check_output.txt; grep -n "PASS\|FAIL\|WRONG\|VERDICT: ACC\|largest" check_output.txt; grep -c "/home\|USER" check_output.txt
E
[line removed: private text]
~~~~

### 2026-12-23T12:55:13Z output

~~~~
Wed Dec 23 07:55:13 EST 2026
~~~~

### 2026-12-23T12:58:03Z output

~~~~
Wed Dec 23 07:58:03 EST 2026
25
72
~~~~

### 2026-12-23T12:58:09Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T12:58:11Z tool call: Bash (List the release files and core holders)

~~~~
cd WORK/h3; sed -i 's/The search used/The search used/' est/patch.py; sleep 1; ls -la release release/cert | awk '{print $5,$9}' | head -60; ls cores.py; python3 cores.py status | grep "H3 \|h12\|free"
~~~~

### 2026-12-23T13:01:09Z output

~~~~
Wed Dec 23 08:01:09 EST 2026
~~~~

### 2026-12-23T13:01:13Z output

~~~~
240 .
360 ..
60 __pycache__
700 cert
26444 check_ceiling.py
140 energy
1272 inputs.json
1157 inputs_exact.json
1272 inputs_seam.json
19401 proof.md
260 search
140 tests
 
 
 
700 .
240 ..
729665 a_0.25.npz
714727 a_0.25_0.75.npz
717509 a_0.75.npz
704798 a_0.75_1.25.npz
705066 a_1.25.npz
692012 a_1.25_1.75.npz
694423 a_1.75.npz
688448 a_1.75_2.25.npz
696535 a_2.25.npz
699240 a_2.25_3.15.npz
711365 a_3.15.npz
722005 l_0.25.npz
709033 l_0.25_0.75.npz
707626 l_0.75.npz
698098 l_0.75_1.25.npz
696956 l_1.25.npz
688469 l_1.25_1.75.npz
694190 l_1.75.npz
693603 l_1.75_2.25.npz
703062 l_2.25.npz
699411 l_2.25_3.15.npz
712726 l_3.15.npz
709743 r_0.25.npz
705398 r_0.25_0.75.npz
713573 r_0.75.npz
706473 r_0.75_1.25.npz
707544 r_1.25.npz
698875 r_1.25_1.75.npz
702540 r_1.75.npz
688372 r_1.75_2.25.npz
693367 r_2.25.npz
690813 r_2.25_3.15.npz
699527 r_3.15.npz
cores.py
[row withheld: process or commit list]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
free cores: 3 (first CPUs 2,10,22)
~~~~

### 2026-12-23T13:01:16Z tool call: Bash (Wait)

~~~~
sleep 178; date; grep -c mu WORK/h3/logs/release_check.log
~~~~

### 2026-12-23T13:01:17Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:03:47Z output

~~~~
Wed Dec 23 08:03:47 EST 2026
l_2.25_3.15.npz: middle of [9/4,63/20] lambda=6.505382; 9 blocks, 435 squares, 359 multipliers, 1852751 monomials, 106066 independent; r_1=-2.680211124 sum|r_m|b_m=6.590e-04; e - lambda F >= -1.25899584 + 1.624999 (n - 7/8)  t=58s
r_0.25.npz: mu=1/4 lambda=6.505382; 8 blocks, 439 squares, 899 multipliers, 1852751 monomials, 106066 independent; r_1=-5.723683664 sum|r_m|b_m=9.610e-04; e - lambda F >= -1.34964562 + 4.999999 (n - 7/8)  t=68s
r_0.75.npz: mu=3/4 lambda=6.505382; 8 blocks, 441 squares, 908 multipliers, 1852751 monomials, 106066 independent; r_1=-5.752909885 sum|r_m|b_m=1.018e-03; e - lambda F >= -1.37892946 + 4.999999 (n - 7/8)  t=62s
r_1.25.npz: mu=5/4 lambda=6.505382; 7 blocks, 440 squares, 909 multipliers, 1852748 monomials, 106066 independent; r_1=-5.053196839 sum|r_m|b_m=1.037e-03; e - lambda F >= -1.33548513 + 4.249999 (n - 7/8)  t=55s
r_1.75.npz: mu=7/4 lambda=6.505382; 8 blocks, 439 squares, 905 multipliers, 1852751 monomials, 106066 independent; r_1=-4.589765293 sum|r_m|b_m=9.255e-04; e - lambda F >= -1.30944190 + 3.749999 (n - 7/8)  t=63s
r_2.25.npz: mu=9/4 lambda=6.505382; 8 blocks, 434 squares, 896 multipliers, 1852751 monomials, 106066 independent; r_1=-4.121752430 sum|r_m|b_m=7.911e-04; e - lambda F >= -1.27879429 + 3.249999 (n - 7/8)  t=60s
r_3.15.npz: mu=63/20 lambda=6.505382; 9 blocks, 436 squares, 903 multipliers, 1852751 monomials, 106066 independent; r_1=-3.872213502 sum|r_m|b_m=8.426e-04; e - lambda F >= -1.24805676 + 2.999999 (n - 7/8)  t=72s
r_0.25_0.75.npz: middle of [1/4,3/4] lambda=6.505382; 8 blocks, 439 squares, 358 multipliers, 1852751 monomials, 106066 independent; r_1=-5.741544081 sum|r_m|b_m=9.481e-04; e - lambda F >= -1.36749321 + 4.999999 (n - 7/8)  t=74s
r_0.75_1.25.npz: middle of [3/4,5/4] lambda=6.505382; 7 blocks, 441 squares, 367 multipliers, 1852748 monomials, 106066 independent; r_1=-5.407505458 sum|r_m|b_m=1.008e-03; e - lambda F >= -1.36163928 + 4.624999 (n - 7/8)  t=57s
83
~~~~

### 2026-12-23T13:04:15Z output

~~~~
Wed Dec 23 08:04:15 EST 2026
31
~~~~

### 2026-12-23T13:04:20Z tool call: Bash (Wait for the verdict)

~~~~
cd WORK/h3; for i in $(seq 170); do grep -q "exit code" logs/release_check.log && break; sleep 1; done; date; grep "window\|mu in\|VERD\|exit" logs/release_check.log; grep "Maximum\|Elapsed" logs/release_time.log
~~~~

### 2026-12-23T13:06:20Z output

~~~~
Wed Dec 23 08:06:20 EST 2026
window of chemical potentials [0.3030,2.9779]
mu in [0.3030,0.7500]: 3 families; A <= 0.20225 if all components have density 7/8, A <= 0.21060 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24072 if all components have density 7/8, A <= 0.24175 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24412 if all components have density 7/8, A <= 0.24502 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24224 if all components have density 7/8, A <= 0.24284 in general
mu in [2.2500,2.9779]: 3 families; A <= 0.21237 if all components have density 7/8, A <= 0.21237 in general
VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24503 for all ground states at density 7/8, U=8, given these energy bounds
exit code 0
	Elapsed (wall clock) time (h:mm:ss or m:ss): 37:00.97
	Maximum resident set size (kbytes): 1468728
~~~~

### 2026-12-23T13:06:24Z tool call: Bash (Evaluate the other two cases and collect all test output)

~~~~
cd WORK/h3; rm -f jobs/47_5.sh; P=python; cat release/inputs_exact.json | head -20 | tr -d '\n '; echo; cd release; for n in inputs_seam inputs_exact; do $P check_ceiling.py $n.json --lines lines.json | grep "mu in\|VERD"; done; cd ..; (nohup bash est/final_docs.sh > logs/fd.log 2>&1 &); sleep 140; cat logs/fd.log; date
~~~~

### 2026-12-23T13:08:46Z output

~~~~
{"U":8,"e_upper":[["7/8","-0.678631374"],["1","-0.480223122"],["1/2","-0.966073221"]],"e_lower":"-0.85250429","families":[{"ends":[
mu in [0.3030,0.7500]: 3 families; A <= 0.20225 if all components have density 7/8, A <= 0.21060 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24072 if all components have density 7/8, A <= 0.24175 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24805 if all components have density 7/8, A <= 0.24895 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24618 if all components have density 7/8, A <= 0.24677 in general
mu in [2.2500,2.9779]: 3 families; A <= 0.21237 if all components have density 7/8, A <= 0.21237 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.24896
mu in [0.3029,0.7500]: 3 families; A <= 0.24147 if all components have density 7/8, A <= 0.24855 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.25560 if all components have density 7/8, A <= 0.25773 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.25706 if all components have density 7/8, A <= 0.25794 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24634 if all components have density 7/8, A <= 0.24654 in general
mu in [2.2500,2.9782]: 3 families; A <= 0.21239 if all components have density 7/8, A <= 0.21239 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.25795
43:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24503 for all ground states at density 7/8, U=8, given these energy bounds
67:mu 0.3030: A at density 7/8 0.13155, largest average 0.18286, densities [0.     0.9813]
68:mu 0.3365: A at density 7/8 0.14176, largest average 0.18615, densities [0.     0.9853]
69:mu 0.3699: A at density 7/8 0.15165, largest average 0.18932, densities [0.     0.9893]
70:mu 0.4034: A at density 7/8 0.15972, largest average 0.19091, densities [0.    0.992]
71:mu 0.4368: A at density 7/8 0.16533, largest average 0.19166, densities [0.     0.9947]
72:mu 0.4702: A at density 7/8 0.17062, largest average 0.19140, densities [0.    0.996]
73:mu 0.5037: A at density 7/8 0.17559, largest average 0.19375, densities [0.8152 0.9987]
74:mu 0.5371: A at density 7/8 0.18023, largest average 0.19660, densities [0.817  1.0013]
75:mu 0.5705: A at density 7/8 0.18455, largest average 0.19933, densities [0.8188 1.004 ]
76:mu 0.6040: A at density 7/8 0.18855, largest average 0.20159, densities [0.8202 1.0053]
77:mu 0.6374: A at density 7/8 0.19223, largest average 0.20397, densities [0.8215 1.008 ]
78:mu 0.6708: A at density 7/8 0.19559, largest average 0.20616, densities [0.8227
[... 5257 characters omitted ...]
8765, largest average 0.18923, densities [0.3853 0.9048]
137:mu 2.6435: A at density 7/8 0.18501, largest average 0.18702, densities [0.4213 0.9052]
138:mu 2.6770: A at density 7/8 0.18232, largest average 0.18475, densities [0.4533 0.9055]
139:mu 2.7104: A at density 7/8 0.17958, largest average 0.18245, densities [0.4827 0.906 ]
140:mu 2.7439: A at density 7/8 0.17677, largest average 0.18012, densities [0.508  0.9065]
141:mu 2.7773: A at density 7/8 0.17391, largest average 0.17777, densities [0.5307 0.907 ]
142:mu 2.8107: A at density 7/8 0.17099, largest average 0.17536, densities [0.552  0.9075]
143:mu 2.8442: A at density 7/8 0.16802, largest average 0.17291, densities [0.572  0.9082]
144:mu 2.8776: A at density 7/8 0.16499, largest average 0.17048, densities [0.5893 0.9088]
145:mu 2.9110: A at density 7/8 0.16190, largest average 0.16801, densities [0.6053 0.9095]
146:mu 2.9445: A at density 7/8 0.15875, largest average 0.16550, densities [0.62   0.9102]
147:mu 2.9779: A at density 7/8 0.15554, largest average 0.16299, densities [0.6333 0.911 ]
148:largest 0.24456065871891225
169:PASS
172:ok    the undamaged family is accepted | exit 0 | VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.47282 for all ground states at density 7/8, U=8, given these energy bounds
195:PASS
273:PASS
0
Wed Dec 23 08:08:46 EST 2026
~~~~

### 2026-12-23T13:08:56Z tool call: Bash (Use a finer division of the mu intervals in the final evaluation)

~~~~
cd WORK/h3; P=python; export OMP_NUM_THREADS=1; cd release; for k in 16 32 64; do sed "s/elo,U,pieces=8/elo,U,pieces=$k/" check_ceiling.py > ../est/cc_tmp.py; echo $k; /usr/bin/time -f %es $P ../est/cc_tmp.py inputs.json --lines lines.json | tail -1 | cut -c80-; done; sed -i "s/elo,U,pieces=8/elo,U,pieces=32/" check_ceiling.py; sed -i 's/into eight equal parts/into 32 equal parts/' ../est/proof_template.md; for n in inputs inputs_seam inputs_exact; do $P check_ceiling.py $n.json --lines lines.json | grep "1.2500,1.75\|VERD" | cut -c1-250; done; cat > ../est/x3.json <<'E'
E
[line removed: private text]
~~~~

### 2026-12-23T13:09:13Z output

~~~~
16
Command exited with non-zero status 2
1.20s
on (--save), these energies give A <= 0.2448
32
Command exited with non-zero status 2
2.04s
on (--save), these energies give A <= 0.24469
64
Command exited with non-zero status 2
4.01s
on (--save), these energies give A <= 0.24463
mu in [1.2500,1.7500]: 3 families; A <= 0.24410 if all components have density 7/8, A <= 0.24468 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.24469
mu in [1.2500,1.7500]: 3 families; A <= 0.24804 if all components have density 7/8, A <= 0.24861 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.24862
mu in [1.2500,1.7500]: 3 families; A <= 0.25705 if all components have density 7/8, A <= 0.25760 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.25761
mu in [0.3029,0.7500]: 3 families; A <= 0.23517 if all components have density 7/8, A <= 0.24264 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24657 if all components have density 7/8, A <= 0.24833 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24806 if all components have density 7/8, A <= 0.24863 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24620 if all components have density 7/8, A <= 0.24650 in general
mu in [2.2500,2.9782]: 3 families; A <= 0.21239 if all components have density 7/8, A <= 0.21239 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.24864
92
Wed Dec 23 08:09:13 EST 2026
~~~~

### 2026-12-23T13:09:23Z tool call: Bash (Fill in the documents and queue the full check with the final program)

~~~~
cd WORK/h3; cat > jobs/48.sh <<'E'
cd release && /usr/bin/time -v $PY check_ceiling.py inputs.json --save ../logs/lines_b.json > ../logs/release_check_b.log 2>../logs/release_time_b.log; echo "exit code $?" >> ../logs/release_check_b.log; cd ..
E
python3 - <<'E'
p='log.md'; s=open(p).read()
s+='''18. **Final evaluation**: the division of every μ interval into 8 parts cost 0.0004 in A compared with an independent linear program (0.24456). With 32 parts the ceiling is 0.24469 instead of 0.24503. The certificates are unchanged.
19. **Exact energies**: the upper bounds at densities 1 and 1/2 were converted to integer states and evaluated with the exact program: −0.480223122 and −0.966073221. The bounds at 15/16, 13/16 and 3/4 are not needed in the exact case once e(7/8) ≤ −0.6993 is available.
'''
open(p,'w').write(s)
E
cp log.md release/log.md
N1="Line (a) will improve when a sharper bound on e(7/8), now being evaluated in exact arithmetic, is available. Only this line and \`inputs_exact.json\` will change."
EN1="python energy/check_upper_exact.py energy/m84_int.npz 9 100     # e(7/8) <= -0.678631374, 3 minutes
python energy/check_upper_exact.py energy/n1.npz 9 100          # e(1)   <= -0.480223122, 25 minutes
python energy/check_upper_exact.py energy/n1-2.npz 7 100        # e(1/2) <= -0.966073221, 25 minutes"
python3 est/fill.py 0.24469 0.24862 0.25761 −0.678631374 37 "$N1" "$EN1" && sed -n 1,60p release/README.md; sed -n 8,34p release/proof.md; ls jobs; date
~~~~

### 2026-12-23T13:09:23Z output

~~~~
# A certified ceiling on uniform d-wave pair order at U = 8, density 7/8

**Result.** In the square-lattice Hubbard model (t = 1, t' = 0, U = 8) at density 7/8 and zero temperature, for all ground states:

| | ceiling | arithmetic |
|---|---|---|
| (a) | **A ≤ 0.25761** | every number is checked in exact integer or rational arithmetic, including the energy bounds |
| (b) | **A ≤ 0.24469** | the certificates are exact; the upper bounds of the energies are evaluated in double precision with a proved bound of the rounding error |
| (c) | A ≤ 0.24862 | as (b), with a simpler trial state for e(7/8) |

Line (a) will improve when a sharper bound on e(7/8), now being evaluated in exact arithmetic, is available. Only this line and `inputs_exact.json` will change.

A = 2 limsup_L (sup P_L)^{1/2} on L×L tori with N_L electrons, N_L/L² → 7/8. P_L = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩, Δ_x the nearest-neighbour d-wave singlet pair operator with the prefactor 1/(4√2). The supremum is over **all** ground states with N_L electrons: any spin, any momentum, any mixture. The density alone gives 0.573.

## What is certified, and what it rests on

- The certificates (integer matrices and integer multipliers) are checked in integer and rational arithmetic. They contain no energy bound.
- The ceiling is an explicit function of energy bounds of the infinite lattice. They fix the range of the chemical potential and limit the energy of the components:

| case | e(7/8) ≥ | e(7/8) ≤ | other densities, e(n) ≤ |
|---|---|---|---|
| (a) | −0.85250429 | −0.678631374 | n = 1: −0.480223122; n = 1/2: −0.966073221 |
| (b) | −0.85250429 | −0.708408785 | n = 1: −0.480266022; 15/16: −0.588554295; 13/16: −0.784791268; 3/4: −0.868774470; 1/2: −0.966147961 |
| (c) | −0.85250429 | −0.699353774 | as (b) |

- The lower bound and all numbers in line (a) come from exact arithmetic. The upper bounds in lines (b) and (c) come from double precision with a proved rounding bound, so **(b) is not an exact certificate in the strict sense**. The energy bounds have their own certificates and proofs.
- `proof.md` proves the step from finite tori to the inequalities that the program checks. Section 10 lists every assumption with the program lines that test it.

## Limits

- An upper limit on A does not show that pairing exists. A = 0 is compatible with this result.
- The bound concerns uniform d-wave order of nearest-neighbour singlet pairs. It does not limit pair-density waves or other pair operators.
- It is far from tight. The variational energy is well above the best numerical estimates of the ground-state energy, and the operator set is finite. Per 0.01 by which e_up(7/8) is lowered, 
[... 3354 characters omitted ...]
n e(7/8) | upper bounds at other densities | arithmetic of the upper bounds | ceiling |
|---|---|---|---|---|
| (a) | −0.678631374 | 1, 1/2 | exact | A ≤ 0.25761 |
| (b) | −0.708408785 | 1, 15/16, 13/16, 3/4, 1/2 | double precision, proved rounding bound | A ≤ 0.24469 |
| (c) | −0.699353774 | the same | double precision, proved rounding bound, simpler trial state | A ≤ 0.24862 |

All cases use e(7/8) ≥ −0.85250429 (exact arithmetic). The values at the other densities are in Section 10.

Theorem 1 follows from

**Theorem 2.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.

*Convexity and continuity of e.* Adding or removing one electron changes E(Λ,·) by at most κ = 4+U upwards (trial states c†_{xσ}ψ, c_{xσ}ψ), so e is Lipschitz. Placing p rectangles with N₁ electrons and q−p rectangles of the same shape with N₂ electrons side by side and using E(Λ∪Λ',N+N') ≤ E(Λ,N) + E(Λ',N') gives e(θn₁+(1−θ)n₂) ≤ θe(n₁)+(1−θ)e(n₂) for rational θ = p/q, and by continuity for all θ.

## 2. From the tori to one infinite-volume state

48.sh
Wed Dec 23 08:09:23 EST 2026
~~~~

### 2026-12-23T13:09:30Z tool call: Bash (Refresh the collected output with the final program)

~~~~
cd WORK/h3; ls jobs; python3 cores.py status | grep "H3 \|free"; ps -eo pid,etimes,args | grep "runner.sh\|check_ceiling" | grep -v grep | cut -c1-140; tail -2 logs/release_check_b.log 2>/dev/null | cut -c1-100
sed -i 's#^h "python check_ceiling.py inputs.json --save lines.json"; cat ../logs/release_check.log#h "python check_ceiling.py inputs.json --save lines.json     (run of 07:29 with 8 parts per interval of mu; the program now uses 32 parts, a new run is under way)"; cat ../logs/release_check.log#; s#^for n in inputs_seam inputs_exact#for n in inputs inputs_seam inputs_exact#' est/final_docs.sh; (nohup bash est/final_docs.sh > logs/fd.log 2>&1 &); sleep 100; grep -v ":mu" logs/fd.log; date
~~~~

### 2026-12-23T13:11:15Z output

~~~~
48.sh
[row withheld: process or commit list]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
free cores: 3 (first CPUs 2,10,22)
[row withheld: process or commit list]
Wed Dec 23 08:11:15 EST 2026
~~~~

### 2026-12-23T13:11:22Z tool call: Bash (Identify the fourth energy worker)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:11:22Z output

~~~~
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
logs/47_0.log
logs/47_1.log
logs/47_2.log
logs/47_3.log
logs/47_4.log
logs/47_5.log
~~~~

### 2026-12-23T13:11:30Z tool call: Bash (Find the service of the fourth worker and free an orphaned prime)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:11:31Z output

~~~~
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
    PID COMMAND
[row withheld: process or commit list]
[line removed: private text]
[line removed: private text]
~~~~

### 2026-12-23T13:11:35Z tool call: Bash (Return one core and note the open primes)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:11:42Z tool call: SendMessage

~~~~
H3: the complete family over the whole mu window is accepted by the exact checker, and the release is ready for the referee in hub/h3/release.

| case | e(7/8) <= | other energies | ceiling |
|---|---|---|---|
| (a) every number exact | -0.678631374 | e(1) <= -0.480223122 and e(1/2) <= -0.966073221, both exact | A <= 0.25761 |
| (b) double precision with a proved rounding bound | -0.708408785 | the five known bounds | A <= 0.24469 |
| (c) the same, simpler trial state | -0.699353774 | the five known bounds | A <= 0.24862 |

**What was run in full:** one run on inputs.json with all 33 certificates, 37 minutes, exit code 0, result 0.24503. After that run I changed one constant in check_ceiling.py: each mu interval is now split into 32 parts instead of 8, because an independent linear program gives 0.24456. The three values above come from re-evaluating the inequalities saved by that run (`--lines`). I still have to repeat the full run with the final program, and I will do so for (b) and (a).

**Changes since the version the referee read:** one verdict line at the end, exit code 0 only for a complete family, `--lines` ends with exit code 2 and is labelled "not a check", empty or zero-width window rejected, |mu| <= 4+U, file names relative to inputs.json, 32 parts. proof.md has the referee's additions and the table of conditions with line numbers. README.md and proof.md say that (b) is not an exact certificate in the strict sense.

**Tests:** all pass (quasi-free states on three large certificates, damaged files, incomplete or contradictory input, linear program).

**Exact energy run:** the -0.6993 refers to the state **with** rotations; the same run also gives the plain value, about -0.6855. The rotations enter through integer two-site matrices of the pairs along the cuts, computed modulo the same primes. They take about 70 % of the time.
- Size conditions for this file: 182 summed products (limit 1000), entries up to 6270, int64 row sums with a margin of 5e10, 158 distinct primes, size bound 3470 bits.
- About 95 of 158 primes are done. I expect the value about 08:45.
- With it, line (a) should become about 0.2486, using only the densities 7/8, 1 and 1/2. The bounds at 15/16, 13/16 and 3/4 are then not needed.

**Cores:** I have returned one and use three. The ledger shows three more free cores. If I may use two of them, the full runs can go in parallel with the energy run and everything is finished about 09:25 instead of 10:00.
~~~~

### 2026-12-23T13:11:47Z output

~~~~
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
free cores: 3 (first CPUs 10,14,22)
Wed Dec 23 08:11:47 EST 2026
~~~~

### 2026-12-23T13:11:47Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T13:11:51Z tool call: Bash (Find the orphaned prime and check the output collection)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:12:14Z output

~~~~
Command was moved to the background (ID: b6t3a5bao) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T13:12:14Z message from the lead agent

~~~~
H3: excellent, the family is complete. Cores: take one more now (four in total), through the ledger, for the full run of (b) with the final program. Do not run (a) in full now: its present energy will be replaced, so start the full run of (a) with the new exact 32x4 energy as soon as you have the value; the cores of the energy run are free by then. Two of the three free cores are in use by unregistered jobs, and the third goes to the referee.
Memory: 13 GB are available, and a watchdog stops an H12 job when less than 5 GB are left. Keep your new run below 4 GB and check free -g before each start.
Until the end of the reviews change check_ceiling.py, proof.md, inputs*.json and cert/ only for an error, and tell me if you do. Remove __pycache__ from release/, and mark in check_output.txt which program version (sha256) produced each part; the 0.24503 run with 8 parts must not stand beside the 0.24469 as if they came from one run.
When the exact value arrives, send me: the exact fraction for the plain and for the rotated state, the angle, the path of the residue files and of the state file, and the command by which one prime can be recomputed. The H13 referee then recomputes primes with separate code. Row (a) becomes the headline if it lands below 0.25, with (b) as the stronger number that is not strictly exact.
~~~~

### 2026-12-23T13:12:20Z tool call: Bash (Start the full run of case (b) with the final program on a ledger core)

~~~~
[line removed: private text]
H=$PWD; cat > runb.sh <<'E'
#!/bin/bash
# full check of case (b) with the final program
cd WORK/h3/release; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=python
sha256sum check_ceiling.py inputs.json > ../logs/release_sha_b.log
/usr/bin/time -v $P check_ceiling.py inputs.json --save ../logs/lines_b.json > ../logs/release_check_b.log 2>../logs/release_time_b.log; echo "exit code $?" >> ../logs/release_check_b.log
E
[line removed: private text]
~~~~

### 2026-12-23T13:12:44Z output

~~~~
Mem:              50          37           3          10          20          13
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
98
47_6.sh
43:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24503 for all ground states at density 7/8, U=8, given these energy bounds
158:largest 0.24456065871891225
179:PASS
182:ok    the undamaged family is accepted | exit 0 | VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.46741 for all ground states at density 7/8, U=8, given these energy bounds
205:PASS
283:PASS
0
Wed Dec 23 08:12:21 EST 2026
232f1cb693b15bea23330d2775707b5f66d3690c26fbe01c8eff673d8bf76784  release/check_
328ce7eba9fa3fb44253a63958125c1edbfcbbed171418444aca4cc87a5d2981  est/check_ceil
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
[row withheld: process or commit list]
[line removed: private text]
free cores: 2 (first CPUs 14,22)
232f1cb693b15bea23330d2775707b5f66d3690c26fbe01c8eff673d8bf76784  check_ceiling.py
eb177e213211d0a96e75806f1ef041af1148c131a2919f144bfa49422f2fb1ee  inputs.json
~~~~

### 2026-12-23T13:13:00Z tool call: Bash (Rewrite the output collection with program versions per part)

~~~~
cd WORK/h3; cat > est/final_docs.sh <<'E'
# check_output.txt: every part names the version of the program that produced it.   final_docs.sh  (needs logs of the full runs b and a, and tg.log)
P=python; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; cd WORK/h3/release
o=../logs/co.txt; : > $o; v=$(sha256sum check_ceiling.py | cut -c1-64); si(){ sha256sum $1 | cut -c1-64; }
echo "Output of the checker and of the tests.  All parts were produced by check_ceiling.py with SHA-256" >> $o; echo "$v" >> $o
h(){ echo >> $o; echo "=== $2" >> $o; echo "\$ $1" >> $o; }
full(){ # case, inputs, suffix
  if [ -f ../logs/release_check_$3.log ] && grep -q "exit code" ../logs/release_check_$3.log; then
    [ "$(sed -n 1p ../logs/release_sha_$3.log | cut -c1-64)" = "$v" ] && [ "$(sed -n 2p ../logs/release_sha_$3.log | cut -c1-64)" = "$(si $2)" ] || { echo "STALE $3"; exit 1; }
    h "python check_ceiling.py $2" "Full check, case ($1); $2 has SHA-256 $(si $2)"; cat ../logs/release_check_$3.log >> $o; grep "Elapsed\|Maximum" ../logs/release_time_$3.log >> $o
  else h "python check_ceiling.py $2" "Full check, case ($1): not finished yet"; fi; }
full b inputs.json b; full a inputs_exact.json a
h "python check_ceiling.py inputs_seam.json --lines lines.json" "Case (c): evaluation of the inequalities saved by a full run (same certificates)"; $P check_ceiling.py inputs_seam.json --lines lines.json >> $o; echo "exit code $?" >> $o
h "python tests/test_average.py inputs.json lines.json" "Density average as a linear program, case (b)"; $P tests/test_average.py inputs.json lines.json >> $o
if [ "$(cat ../logs/tg.sha 2>/dev/null)" = "$v" ]; then h "python tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz" "Quasi-free paired states"; cat ../logs/tg.log >> $o; else h "python tests/test_gauss.py ..." "Quasi-free paired states: to be repeated with this version"; fi
h "python tests/test_final.py" "Incomplete, contradictory and forged input"; $P tests/test_final.py >> $o 2>&1
h "python tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz" "Damaged and forged certificates"; $P tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz >> $o 2>&1
sed -E 's#/tmp/[^ ,]*/##g' $o > check_output.txt; rm -rf __pycache__ tests/__pycache__ search/__pycache__; grep -n "PASS\|FAIL\|WRONG\|^VERDICT: ACC\|largest\|===" check_output.txt; grep -c "/home\|USER" check_output.txt
E
[line removed: private text]
~~~~

### 2026-12-23T13:14:00Z output

~~~~
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
Wed Dec 23 08:14:00 EST 2026
~~~~

### 2026-12-23T13:14:05Z tool call: Bash (Free the orphaned prime and wait)

~~~~
[line removed: private text]
The full checks of the final program version are running; this file is written when they are finished.
E
[line removed: private text]
~~~~

### 2026-12-23T13:14:07Z tool call: Bash (Cross-check numbers in the documents against the input files)

~~~~
cd WORK/h3; cat > est/check_docs.py <<'E'
# all numbers in README/proof tables against inputs files
import json,re
for n in('inputs','inputs_seam','inputs_exact'):
  w=json.load(open(f'release/{n}.json')); print(n,w['e_upper'],w['e_lower'],len(w['families']),[len(f['ends'])+len(f['middles']) for f in w['families']])
  for f in('release/README.md','release/proof.md'):
    s=open(f).read().replace('−','-'); print('  ',f,[v for _,v in w['e_upper'] if v not in s])
E
python3 est/check_docs.py; sleep 150; date
~~~~

### 2026-12-23T13:16:49Z output

~~~~
105
4
Wed Dec 23 08:16:49 EST 2026
~~~~

### 2026-12-23T13:19:19Z output

~~~~
inputs [['7/8', '-0.708408785'], ['1', '-0.480266022'], ['15/16', '-0.588554295'], ['13/16', '-0.784791268'], ['3/4', '-0.868774470'], ['1/2', '-0.966147961']] -0.85250429 3 [11, 11, 11]
   release/README.md []
   release/proof.md []
inputs_seam [['7/8', '-0.699353774'], ['1', '-0.480266022'], ['15/16', '-0.588554295'], ['13/16', '-0.784791268'], ['3/4', '-0.868774470'], ['1/2', '-0.966147961']] -0.85250429 3 [11, 11, 11]
   release/README.md []
   release/proof.md []
inputs_exact [['7/8', '-0.678631374'], ['1', '-0.480223122'], ['1/2', '-0.966073221']] -0.85250429 3 [11, 11, 11]
   release/README.md []
   release/proof.md []
Wed Dec 23 08:19:19 EST 2026
~~~~

### 2026-12-23T13:19:24Z tool call: Bash (Store the output of the exact energy checks and wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:19:25Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T13:22:15Z output

~~~~
2597438 integers, largest 1024
16x4 open cluster, N_up = N_dn = 32, U=8: largest block 122, <psi|psi> has 1281 bits (bound 1462), 67 primes, t=1425 s
energy per site h/(nu L) = -0.4613102317330354, with rotations tan(phi/2) = 9/100: -0.48022312232562614
ACCEPTED: e(1) <= -0.480223122
{"valid": true, "n": "1", "U": 8, "e_upper": "-240111561/500000000", "e_upper_float": -0.480223122, "cluster": [16, 4], "N": 64, "gate": [9, 100], "norm": "208647008276995273506957199341424260082364949272273817509758147040835928432877970642905219969979793970437105665151393677543145136962099818551526
2858083 integers, largest 1024
16x4 open cluster, N_up = N_dn = 16, U=8: largest block 137, <psi|psi> has 1280 bits (bound 1436), 66 primes, t=1046 s
energy per site h/(nu L) = -0.9624711989938319, with rotations tan(phi/2) = 7/100: -0.9660732219989433
ACCEPTED: e(1/2) <= -0.966073221
{"valid": true, "n": "1/2", "U": 8, "e_upper": "-966073221/1000000000", "e_upper_float": -0.966073221, "cluster": [16, 4], "N": 32, "gate": [7, 100], "norm": "208154171021933382003250544616315095287042398627914802091599182999935414245851986854248626902733589139430236026582923196922996412235187441100
113
Wed Dec 23 08:22:15 EST 2026
~~~~

### 2026-12-23T13:25:13Z output

~~~~
Wed Dec 23 08:25:13 EST 2026
~~~~

### 2026-12-23T13:25:18Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:25:19Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:28:09Z output

~~~~
Wed Dec 23 08:28:09 EST 2026
121
Mem:              50          38           1          10          21          12
~~~~

### 2026-12-23T13:28:17Z output

~~~~
Wed Dec 23 08:28:17 EST 2026
122
~~~~

### 2026-12-23T13:28:20Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T13:31:18Z output

~~~~
Wed Dec 23 08:31:18 EST 2026
~~~~

### 2026-12-23T13:31:21Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:34:19Z output

~~~~
Wed Dec 23 08:34:19 EST 2026
131
l_0.75_1.25.npz: middle of [3/4,5/4] lambda=6.505382; 8 bloc
~~~~

### 2026-12-23T13:34:27Z tool call: Bash (Write the single-prime recomputation tool and test it on the small state)

~~~~
cd WORK/h3; cat > exact_up/recompute_prime.py <<'E'
#!/usr/bin/env python3
"""Recompute the residues of one prime with the unchanged functions of check_upper_exact.py and compare them with the stored file.
usage: recompute_prime.py state.npz p q folder prime"""
import sys,os,json,hashlib,time
state,p,q,folder,prime=sys.argv[1:]; prime=int(prime); src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'check_upper_exact.py')).read()
sys.argv=['check_upper_exact.py',state,p,q]; exec(src[:src.index('def primes():')])          # reads the state and defines contract()
d=json.load(open(f'{folder}/{prime}.json')); t=time.time(); r=contract(prime)
print('state file agrees:',d['tag'][0]==hashlib.sha256(open(state,'rb').read()).hexdigest(),' rotation agrees:',d['tag'][1]==[int(p),int(q)],f' residues: {len(r)}, equal: {r==d["residues"]}  t={time.time()-t:.0f}s')
sys.exit(0 if r==d['residues'] else 1)
E
[line removed: private text]
~~~~

### 2026-12-23T13:36:33Z output

~~~~
state file agrees: True  rotation agrees: False  residues: 782, equal: True  t=5s
Wed Dec 23 08:36:33 EST 2026
136
~~~~

### 2026-12-23T13:36:39Z tool call: Bash (Fix variable names and wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:39:18Z output

~~~~
state file agrees: True  rotation agrees: True  residues: 782, equal: True  t=9s
Wed Dec 23 08:39:18 EST 2026
140
24
~~~~

### 2026-12-23T13:39:21Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:42:19Z output

~~~~
Wed Dec 23 08:42:19 EST 2026
146
~~~~

### 2026-12-23T13:42:23Z tool call: Bash (Wait)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:45:21Z output

~~~~
Wed Dec 23 08:45:21 EST 2026
149
47_6.sh
[line removed: private text]
[line removed: private text]
[line removed: private text]
~~~~

### 2026-12-23T13:45:25Z tool call: Bash (Wait for all primes)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:48:24Z output

~~~~
Wed Dec 23 08:48:24 EST 2026
154
r_1.75_2.25.npz: middle of [7/4,9/4] lambda=6.505382; 8 blocks, 434 squares, 361 multiplie
~~~~

### 2026-12-23T13:48:28Z tool call: Bash (Wait for all primes)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:50:59Z output

~~~~
Wed Dec 23 08:50:59 EST 2026
158
mu in [0.3030,0.7500]: 3 families; A <= 0.20225 if all components have density 7/8, A <= 0.21060 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24072 if all components have density 7/8, A <= 0.24175 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24410 if all components have density 7/8, A <= 0.24468 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24224 if all components have density 7/8, A <= 0.24254 in general
mu in [2.2500,2.9779]: 3 families; A <= 0.21237 if all components have density 7/8, A <= 0.21237 in general
VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24469 for all ground states at density 7/8, U=8, given these energy bounds
exit code 0
~~~~

### 2026-12-23T13:51:01Z agent

~~~~
Full run of (b) accepted at 0.24469, and all 158 primes are done. Combine the residues.
~~~~

### 2026-12-23T13:51:03Z tool call: Bash (Combine the residues to the exact energy bound)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:51:09Z output

~~~~
exit 0
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
32x4 open cluster, N_up = N_dn = 56, U=8: largest block 182, <psi|psi> has 3073 bits (bound 3459), 158 primes, t=6 s
energy per site h/(nu L) = -0.6854786761861014, with rotations tan(phi/2) = 17/200: -0.6993477145482395
ACCEPTED: e(7/8) <= -0.699347714
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-349673857/500000000", "e_upper_float": -0.699347714, "cluster": [32, 4], "N": 112, "gate": [17, 200], "norm": "58680269744301552363332894681233992093252241847865566540701809841704755768452923666551177558194554394496282938729555299663113019364888249961
33 files 23.195192 MB
exit 0
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
58 primes done here, 6040 s
exit 3
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
48 primes done here, 5921 s
exit 3
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
49 primes done here, 5494 s
exit 3
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
[line removed: private text]
exit 143
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
2 primes done here, 184 s
exit 3
    for i,j in((a,b),(b,a)):
      for s in(0,1): M=M+n_(i,1-s)@c[i][s].T@c[j][s]@(one-n_(j,1-s))
    T2=M-M.T; assert (T2@T2@T2==-4*T2).all(); num=den*one+2*pq[0]*pq[1]*T2+pq[0]**2*(T2@T2); assert (num.T@num==den*den*one).all(); return num
  conj=lambda W,u:u.T.astype(object)@W.astype(object)@u.astype(object)
  def bil(a,b,W,d):                                     # tr[(a x b) W]/(d nu^2)
    i,j=np.nonzero(W); m=len(b); return F(int((a[j//m,i//m]*b[j%m,i%m]*W[i,j]).sum()),d*nu*nu)
  rho={}
  for m,ij in enumerate(pairs2):
    D=np.zeros((16,16),object)
    for (a,b,c,d),x in zip(four,val[2+m*len(four):]): D[4*a+b,4*c+d]=D[4*c+d,4*a+b]=x
    assert np.trace(D)==nu; rho[ij]=D
  c2,c3,c4=modes(2),modes(3),modes(4); V=U*(dbl(c2,0)+dbl(c2,1)); u2,ga,gb,g1,g2=gate(c2,0,1),gate(c3,1,2),gate(c3,0,1),gate(c4,0,2),gate(c4,1,3); assert (g1@g2==g2@g1).all()
  K4=-(hop(c4,0,1)+hop(c4,2,3)); W2=conj(V-hop(c2,0,1),u2)-V.astype(object)*den**2; Wa=conj(-hop(c3,0,1),ga)+hop(c3,0,1).astype(object)*den**2
  Wb=conj(-hop(c3,1,2),gb)+hop(c3,1,2).astype(object)*den**2; W4=conj(conj(K4,g1),g2)-K4.astype(object)*den**4
  for x in range(Lx):
    lo,up=rho[x*Ly,x*Ly+1],rho[x*Ly+Ly-2,x*Ly+Ly-1]; q=lambda D:D.reshape(4,4,4,4); bot=sum(q(lo)[:,s,:,s] for s in range(4)); top=sum(q(up)[s,:,s,:] for s in range(4))
    dE+=bil(top,bot,W2,den**2)+bil(up,bot,Wa,den**2)+bil(top,lo,Wb,den**2)
    if x<Lx-1: dE+=bil(rho[x*Ly+Ly-1,x*Ly+2*Ly-1],rho[x*Ly,x*Ly+Ly],W4,den**4)
e=F(h,nu*L)+dE/L; Eb=F(-((-e*10**9).__floor__()),10**9); n=F(N,L)
if Eb<e: fail('rounding')
print(f'{Lx}x{Ly} open cluster, N_up = N_dn = {N//2}, U={U}: largest block {dmax}, <psi|psi> has {nu.bit_length()} bits (bound {B.bit_length()}), {used} primes, t={time.time()-t0:.0f} s')
print(f'energy per site h/(nu L) = {float(F(h,nu*L))!r}'+(f', with rotations tan(phi/2) = {pq[0]}/{pq[1]}: {float(e)!r}' if pq else '')); print(f'ACCEPTED: e({n}) <= {float(Eb):.9f}'); print(json.dumps(dict(valid=True,n=str(n),U=U,e_upper=str(Eb),e_upper_float
[line removed: private text]
~~~~

### 2026-12-23T13:51:20Z tool call: Bash (Start the full exact run of case (a) and save the exact fractions)

~~~~
cd WORK/h3; P=python; export OMP_NUM_THREADS=1; echo '{"7/8":"-0.699347714","1":"-0.480223122","1/2":"-0.966073221"}' > est/exact_densities.json; $P est/assemble.py; cat > jobs/50.sh <<'E'
export PYTHONDONTWRITEBYTECODE=1
cd release; sha256sum check_ceiling.py inputs_exact.json > ../logs/release_sha_a.log
/usr/bin/time -v $PY check_ceiling.py inputs_exact.json --save ../logs/lines_a.json > ../logs/release_check_a.log 2>../logs/release_time_a.log; echo "exit code $?" >> ../logs/release_check_a.log; cd ..
E
sleep 3; ls jobs; sha256sum release/check_ceiling.py | cut -c1-20; cat release/inputs_exact.json | tr -d '\n ' | cut -c1-160; echo; cmp logs/lines_b.json release/lines.json && echo same lines; $P release/check_ceiling.py release/inputs_exact.json --lines logs/lines_b.json | tail -6; cd exact_up; cat > /dev/null <<'E'
E
$P - <<'E'
import sys,json
[line removed: private text]
exec(s)
pl=F(h,nu*L); c=lambda e:F(-((-e*10**9).__floor__()),10**9)
json.dump(dict(state='x324_C600_12.npz',nu=str(nu),h=str(h),sites=L,plain=str(pl),plain_9_decimals=str(c(pl)),rotated=str(e),rotated_9_decimals=str(c(e)),tan_half_angle='17/200',primes=len(todo)),open('x324_C600_12.result.json','w'),indent=1)
print('plain',c(pl),float(c(pl)),'rotated',c(e),float(c(e)),len(str(e)))
E
~~~~

### 2026-12-23T13:51:31Z output

~~~~
33 files 23.195192 MB
232f1cb693b15bea2333
{"U":8,"e_upper":[["7/8","-0.699347714"],["1","-0.480223122"],["1/2","-0.966073221"]],"e_lower":"-0.85250429","families":[{"ends":["cert/a_0.25.npz","cert/a_0.7

same lines
mu in [0.3029,0.7500]: 3 families; A <= 0.23515 if all components have density 7/8, A <= 0.24262 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24655 if all components have density 7/8, A <= 0.24831 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24804 if all components have density 7/8, A <= 0.24861 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24618 if all components have density 7/8, A <= 0.24648 in general
mu in [2.2500,2.9782]: 3 families; A <= 0.21239 if all components have density 7/8, A <= 0.21239 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote logs/lines_b.json (--save), these energies give A <= 0.24862
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
32x4 open cluster, N_up = N_dn = 56, U=8: largest block 182, <psi|psi> has 3073 bits (bound 3459), 158 primes, t=5 s
energy per site h/(nu L) = -0.6854786761861014, with rotations tan(phi/2) = 17/200: -0.6993477145482395
ACCEPTED: e(7/8) <= -0.699347714
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-349673857/500000000", "e_upper_float": -0.699347714, "cluster": [32, 4], "N": 112, "gate": [17, 200], "norm": "5868026974430155236333289468123399209325224184786556654070180984170475576845292366655117755819455439449628293872955529966311301936488824996190260680902729850043643623195528300555604326672417460764557738370756165071940988219133497838962586035348098954641567487150514035345102308669853919046246666200093381653720065227141217483219490617505325484928137299627068239851065704733840249470318857542423994436228366669917815455866736805062181252392868601996234084053173772326222766303816629809092683003198795133675708218840853302642040058739438366126317866649349811516307979891042544111282817975884665818973713610832572602057823948831610456839536986806950309265270796343380884377841368988689394920653598374873184697398545435768755186863593161457172804336725651218193756813614216891977471560887040925056210356409387330583709565698683482233502017300626315293668052611279653215645116863729616872309010632415935200578022892501248260440064", "energy": "-514868142368859680424394159801202622647724768844212963919185962573101326228996831773567681260823507543499576287575120490413426012641452776834371342845123595306097401009190824005248137178388244715273419230679416072399962327682995219216130785294351781744952502729815649711076777832479337613487146854045574557037903166784444002744560222475281742573595138823151398931353491348808305638316754547430683288084928543014363704327793275332495005017738255448662507528253044070844061646600073923253818383003714996474621327281269055619736727494482180527482081879638733593858199485831542160592869234216887262028296392907936480933649517620003689598666704510772737437638574867260817898362266052152376901387770982609451416458716117143123217707098806249607609680021983133840262836420327389471539896215738192068838707874684323059326147934045077849556429239069655465977045233464247846370146545378119539635673331365003282056095250227693316286185472"}
plain -171369669/250000000 -0.685478676 rotated -349673857/500000000 -0.699347714 3650
~~~~

### 2026-12-23T13:51:35Z tool call: Bash (Find idle workers)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:51:42Z tool call: SendMessage

~~~~
H3: the exact energy bound is e(7/8) <= -349673857/500000000 = -0.699347714 (with rotations), and with it the fully exact ceiling is A <= 0.24862. The ceiling value is so far a re-evaluation of saved inequalities; the full run of (a) with the new energy has just started and takes about 35 minutes.

**Energy per site, state x324_C600_1.4e-4 converted to 12-bit integers (32x4, 112 electrons)**
| | rounded up to 9 decimals | exact fraction |
|---|---|---|
| plain | -171369669/250000000 = -0.685478676 | "plain" in the result file |
| rotated, tan(phi/2) = 17/200 | -349673857/500000000 = -0.699347714 | "rotated" in the result file |

**Files, in hub/h3/exact_up/**
- State: x324_C600_12.npz (SHA-256 starts with 35f19ed177f2c44c)
[line removed: private text]
- Result with nu, h and both full fractions: x324_C600_12.result.json
[line removed: private text]
[line removed: private text]

**One point for the referee:** two workers were stopped during the run, which left two primes locked but not computed (4193869 and 4192607). I released the locks and a later worker computed both. One more prime, 4193807, lost its lock while its worker was still computing it. Files are written only when complete. So 4193869, 4192607 and 4193807 are good choices for the separate recomputation.

**Full run of (b) with the final program:** accepted, A <= 0.24469, exit code 0, 33 certificates (check_ceiling.py SHA-256 starts with 232f1cb6). The saved inequalities are identical to those of the earlier run.

**Changed in release/:** only inputs_exact.json, with the new energy. README.md, proof.md (numbers in case (a)), check_output.txt and energy/ follow when the run of (a) is accepted. check_ceiling.py and cert/ are unchanged.
~~~~

### 2026-12-23T13:51:42Z output

~~~~
pid 2841953's current affinity list: 30
[line removed: private text]
[line removed: private text]
[line removed: private text]
[line removed: private text]
Mem:              50          35           6          10          19          15
total 12420
drwxrwxr-x  4 USER USER     240 Dec 23 08:51 .
drwxrwxr-x 11 USER USER     380 Dec 23 08:12 ..
-rw-rw-r--  1 USER USER   12836 Dec 23 08:34 check_upper_exact.py
-rw-rw-r--  1 USER USER   14725 Dec 23 07:04 check_upper_exact_par.py
-rw-rw-r--  1 USER USER  937965 Dec 23 07:01 m84_int.npz
-rw-rw-r--  1 USER USER    1774 Dec 23 07:05 margins.py
[line removed: private text]
drwxrwxr-x  2 USER USER     820 Dec 23 07:07 r84
-rw-rw-r--  1 USER USER     877 Dec 23 08:36 recompute_prime.py
-rw-rw-r--  1 USER USER 4182814 Dec 23 06:55 x324_C400_10.npz
-rw-rw-r--  1 USER USER 7541407 Dec 23 06:58 x324_C600_12.npz
-rw-rw-r--  1 USER USER    7558 Dec 23 08:51 x324_C600_12.result.json
232f1cb693b15bea23330d2775707b5f66d3690c26fbe01c8eff673d8bf76784  check_ceiling.py
827a7658a993f12c32ac48360ac60aef42dea2ad4cf13bc91e10e562c3735a8d  inputs_exact.json
~~~~

### 2026-12-23T13:51:42Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T13:51:54Z tool call: Bash (Queue the repeated test and an operator-set exploration, and extend the log)

~~~~
[line removed: private text]
export PYTHONDONTWRITEBYTECODE=1
cd release; sha256sum check_ceiling.py | cut -c1-64 > ../logs/tg.sha; $PY tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz > ../logs/tg.log 2>&1; cd ..
E
cp hold/46d.sh jobs/52.sh; cat sdp/fam.py | head -20 | cut -c1-300; sleep 5; ls jobs; python3 - <<'E'
p='WORK/h3/log.md'; s=open(p).read()
s=s.replace("19. **Exact energies**: the upper bounds at densities 1 and 1/2 were converted to integer states and evaluated with the exact program: −0.480223122 and −0.966073221. The bounds at 15/16, 13/16 and 3/4 are not needed in the exact case once e(7/8) ≤ −0.6993 is available.\n",
"""19. **Exact energies**: the upper bounds at densities 1 and 1/2 were converted to integer states and evaluated with the exact program: −0.480223122 and −0.966073221. With e(7/8) ≤ −0.678631374, the only exact value at that time, the fully exact ceiling was 0.25761.
20. **Exact energy at density 7/8**: the 32×4 state behind −0.699353774 was rounded to 12-bit integers and evaluated modulo 158 primes: −0.699347714 with rotations, −0.685478676 without. 3.7 core-hours. This lowers the fully exact ceiling to 0.24862, with the energies at densities 7/8, 1 and 1/2 only. The bounds at 15/16, 13/16 and 3/4 do not change it, because the maximum over μ lies near 1.5, where they are weaker.
    - Two stopped workers left two primes locked but not computed; the locks were removed and the primes computed by a later worker. The combining step stops if a prime is missing.
""")
open(p,'w').write(s)
E
tail -4 log.md | cut -c1-200
~~~~

### 2026-12-23T13:51:59Z output

~~~~
from sos import *
from test3 import Kset
# operator-family comparison at fixed density 7/8, mu 1.7, lambda 2.5 (floating point).   fam.py "[(name,dict(...),K),...]"
def one_(name,kw,k='n',mu=1.7,lam=2.5,it=600,gpu=False,n=7/8,ret=False):
  t0=time.time(); import io,contextlib
  with contextlib.redirect_stdout(io.StringIO()) as g:
    P=make(family(**kw),'f_'+name,Kset(k) if isinstance(k,str) else k); B=assemble(P,n=n,mu=(mu,mu)); Bm,Bb,mo=relations(P,B,mu=mu); S=Solver(B,Bm,Bb,gpu=gpu,big=250,kkt=True,single=True)
    c,c0=expand(P,B['Ex'],B['const'],energy(lam=lam*8**.5)) ; f,_=expand(P,B['Ex'],B['const'],{FP:8**.5}); r=S.run(c,c0,iters=it,verbose=0,polish=((3.,100),(3.,150)))
  print(f"{name} {kw} K {k if isinstance(k,str) else 0} mu {mu} lam {lam} lb {r['lb']:.5f} dual {r['dual']:.5f} primal {r['primal']:.5f} A {f@r['z']:.4f} A<= "+' '.join(f'{eu}:{(eu-r["lb"])/lam:.4f}' for eu in(-.6855,-.70,-.72))+f" | dual {(-.6855-r['dual'])/lam:.4f} maxblock {max(b[2] for b in B['b
  if ret: return P,B,S,r,mo
if __name__=='__main__':
  for a in eval(sys.argv[1]): one_(*a)
52.sh
18. **Final evaluation**: the division of every μ interval into 8 parts cost 0.0004 in A compared with an independent linear program (0.24456). With 32 parts the ceiling is 0.24469 instead of 0.24503.
19. **Exact energies**: the upper bounds at densities 1 and 1/2 were converted to integer states and evaluated with the exact program: −0.480223122 and −0.966073221. With e(7/8) ≤ −0.678631374, the on
20. **Exact energy at density 7/8**: the 32×4 state behind −0.699353774 was rounded to 12-bit integers and evaluated modulo 158 primes: −0.699347714 with rotations, −0.685478676 without. 3.7 core-hour
    - Two stopped workers left two primes locked but not computed; the locks were removed and the primes computed by a later worker. The combining step stops if a prime is missing.
~~~~

### 2026-12-23T13:51:59Z message from the lead agent

~~~~
H3: excellent result. The H13 referee now recomputes residues with separate code (primes 4193869, 4192607, 4193807 and others), so leave hub/h3/exact_up unchanged. After the full run of (a): update README.md, proof.md, check_output.txt, log.md and energy/. Make row (a), A <= 0.24862 with every number exact, the headline, and (b) 0.24469 the second row with its reservation. The release must let a stranger check the energy inputs of (a) completely: include the 12-bit state of the 32x4 cluster, the 158 residues, the programs, and the files for density 1 and 1/2, each with one command and its run time, and state that one core needs about 3.7 hours for all primes and 84 s for one. Total size below about 40 MB. Mention in log.md the stopped workers and the three primes. Tell me when it is final; after that nothing changes until the referee reports.
Do not start a larger operator set today: the target of the block is reached, and the cores are needed for the checks.
~~~~

### 2026-12-23T13:52:04Z tool call: Bash (Cancel the exploration and look at the lower-bound certificate)

~~~~
cd WORK/h3; rm -f jobs/52.sh; ls jobs; ps -eo pid,etimes,args | grep "weights.py\|test_gauss\|check_ceiling" | grep -v grep | cut -c1-110; ls -la ../h13/lower | awk '{print $5,$9}'; grep -n "check_sos\|minutes\|min |" ../h13/README.md | cut -c1-260 | head; du -sh release/* | sort -h | tail; head -30 ../h13/lower/check_sos.py | cut -c1-240; ls ../h13/release 2>/dev/null | head
~~~~

### 2026-12-23T13:52:04Z output

~~~~
[row withheld: process or commit list]
 
300 .
820 ..
455 bad23.json
455 c23.json
642 c33.json
1990 c33.log
8736 check_lower.py
16066 check_sos.py
2324 make_cert.py
383 sos_cert.log
714313 sos_cert.npz
15053 sos_free_cert.npz
32133 sos_small_cert.npz
1472 test_reject.log
4396 test_sos_algebra.py
15:| e ≤ −0.699353774 | product of matrix product states on open 32×4 strips with 112 electrons, two-site rotations on the cuts between strips | `upper/x324_C600_1.4e-4.npz`, tan(φ/2) = 17/200 | `upper/check_upper_seam.py` | 3 min |
16:| e ≤ −0.685484795 | the same product without rotations | same file | `upper/check_upper.py` | 1 min |
17:| e ≤ −0.678631374, exact arithmetic | product of open 8×4 clusters with 28 electrons, integer matrices, with rotations | `upper/m84_int.npz`, tan(φ/2) = 9/100 | `upper/check_upper_exact.py` | 3 min |
18:| e ≤ −0.664343162, exact arithmetic | the same without rotations | same file | `upper/check_upper_exact.py` | 1.5 min |
20:| e ≥ −0.85250429 | sums of squares on the infinite lattice, 598 squares | `lower/sos_cert.npz` | `lower/check_sos.py` | 40 s |
21:| e ≥ −0.90935145 | the same, small set, 144 squares | `lower/sos_small_cert.npz` | `lower/check_sos.py` | 7 s |
30:- Tested, not proved: `test_reject.py` feeds the checkers 118 malformed files (for example coefficients that overflow 64-bit integers, fractional coordinates, NaN, repeated blocks, negative sizes), which were all rejected, and 19 well-formed files with alte
58:python lower/check_sos.py lower/sos_cert.npz
59:python lower/check_sos.py lower/sos_small_cert.npz
62:python lower/check_sos.py lower/sos_free_cert.npz                     # U = 0: bound -1.63581, exact value -1.60777
4.0K	release/inputs_seam.json
8.0K	release/README.md
8.0K	release/lines.json
8.0K	release/log.md
24K	release/proof.md
28K	release/check_ceiling.py
132K	release/tests
440K	release/search
3.1M	release/energy
23M	release/cert
#!/usr/bin/env python3
"""Exact check of a sum-of-squares lower bound on e(n), the ground-state energy per site of the infinite square-lattice
Hubbard model H = -sum_<ij>,s (c+_is c_js + h.c.) + U sum_i n_iu n_id at density n.     usage: check_sos.py cert.npz

omega = expectation in a ground state of a large L x L torus with N = n L^2, averaged over translations, the point group D4, spin
rotations, spin flip and complex conjugation.  For operators O_i, a group H of point operations with a character chi and an integer
matrix R the number sum_ij (R^T R)_ij sum_{g in H} chi(g) omega(O_i^+ g(O_j)) is
[... 546 characters omitted ...]
with Wick's theorem; nothing of the search code is imported.

Input rules.  Every number in the file must be an integer of the stated type and range (functions integer, monomial, below); anything
else is rejected before it is used.  Every fixed-width sum is bounded in advance: the magnitudes are added in floating point from
range-checked factors, and the program stops before the total can reach 2^62.
"""
import sys,re,json,time,numpy as np,numba as nb
from fractions import Fraction as F
t0=time.time()
def fail(m): print('REJECTED:',m); sys.exit(1)
if not __debug__: fail('do not run with -O: assertions are part of the check')
def malformed(t,v,tb): print(f'REJECTED: malformed file or failed assertion ({t.__name__}: {str(v)[:100]})')
sys.excepthook=malformed                                      # any exception ends the program with exit code 1
def integer(x,lo,hi,what):
  if type(x) is not int or not lo<=x<=hi: fail(f'{what} must be an integer in [{lo}, {hi}], got {str(x)[:40]}')
  return x
def monomial(m,most):                                         # [[0 creation / 1 annihilation, spin, x, y], ...], creation operators first
  if type(m) is not list or len(m)>most: fail('operator format')
  for o in m:
README.md
bounds.json
bounds_density.json
check_output.txt
density
dmrg.py
log.md
lower
proof.md
proof_gates4.md
~~~~

### 2026-12-23T13:52:21Z tool call: Bash (Assemble the energy folder and run its quick checks)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T13:52:57Z output

~~~~
# sizes that the exactness proof of check_upper_exact.py uses, for one file, with integers of arbitrary size where the program uses int64.   margins.py state.npz
import sys,re
s=open(sys.argv[2] if len(sys.argv)>2 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'check_upper_exact.py')).read(); f=sys.argv[1]; sys.argv=['x',f,'1','2']
i=s.index('def contract(p):'); s=s[:i]
sites 128 bonds 220 | largest number of products summed in a matrix product 182 (limit 1000)
largest entry of A_i[s] 6270 = 2^12.61 (limit 2^21-1)
largest partial sum in G_i = 2^31.22 (limit 2^53)
largest absolute row sum of G_i = 2^27.47 (int64 limit 2^63), margin factor 4.95e+10
modular products: at most 182 terms of size (2^21+2)^2: 2^49.508 (limit 2^53 - 2^22)
2||H||B+1 has 3470 bits; 158 distinct primes, 4191857 to 4194301, product 3476 bits; 295947 primes below 2^22 exist
158 primes from 4194301 to 4191857, size bound 3470 bits, largest block 182, state 35f19ed177f2c44c
32x4 open cluster, N_up = N_dn = 56, U=8: largest block 182, <psi|psi> has 3073 bits (bound 3459), 158 primes, t=4 s
energy per site h/(nu L) = -0.6854786761861014, with rotations tan(phi/2) = 17/200: -0.6993477145482395
ACCEPTED: e(7/8) <= -0.699347714
{"valid": true, "n": "7/8", "U": 8, "e_upper": "-349673857/500000000", "e_upper_float": -0.699347714, "cluster": [32, 4], "N": 112, "gate": [17, 200], "norm": "
29.80 s
17 blocks, 598 squares, 944319 monomials before symmetry, t=8s
119370 monomials up to symmetry t=15s
187258 spin relations; r_1 = -2.410736575, r_n = 3.562641061 (chemical potential 1.781321), sum |r_m| = 9.673e-04 over 70036 monomials, t=28s
ACCEPTED: e(7/8) >= -0.85250429 at U=8
{"valid": true, "n": "7/8", "U": 8, "e_lower": "-85250429/100000000", "e_lower_float": -0.85250429}
38	release
66:**Certificate and rounding.** `upper/check_upper_seam.py` repeats the contraction above and computes the matrices D[s₁s₂;t₁t₂] = ⟨ψ|(|s₁s₂⟩⟨t₁t₂|)|ψ⟩ for the pairs of sites i < j in items 2 and 3. |s₁s₂⟩⟨t₁t₂| is the product of the local matrix units at i and j, with P on the sites between them if the first one changes the parity.
68:- The part to the left of and including j has an operator-norm radius as before, because each matrix unit has norm at most 1. The right environments R_i = Σ_s A_s R_{i+1} A_s^T are positive and carry a trace-norm radius: ‖Σ_s A_s Δ A_s^T‖₁ ≤ ‖G‖‖Δ‖₁, and a rounding error of Frobenius norm f in a block of size m has trace norm at most √m f. Then |tr(X̂R̂) − tr(XR)| ≤ ‖X̂ − X‖₂‖R‖₁ + ‖X̂‖₂‖R̂ − R‖₁ + rounding of the last trace.
98:- The two reflections act as signed permutation matrices S. The program checks S² = 1, S = S^T, Sh = hS and that they commute. The four matrices P of symmetrised unit vectors have orthogonal nonzero integer columns, and their total number equals the dimension. So h − λ ≥ 0 is equivalent to C = P^T(h − λ)P ≥ 0 for the four P (the columns of different P belong to different eigenspaces of S).
100:- *No rounding.* In units 2⁻²ˢ all entries of R^T R are sums of integer products. Any partial sum in any order is at most Σ_k|R_ki||R_kj| ≤ max_i ‖R_i‖² < 2⁵³, which is checked. (The computed column norm has relative error below 10⁻¹¹, and the test uses a margin of 10⁻⁹.) So all intermediate results are integers below 2⁵³ and double precision is exact. The same holds for E and its row sums, whose sizes are checked.
124:**Exact check.** `lower/check_sos.py` reads the O_i (explicit polynomials with integer coefficients), the groups with characters, integer matrices R in units 2⁻³⁰ and integers λ_A in units 2⁻³⁰, and computes the r's.
126:- All numbers in the file must be integers of fixed type and range (|coefficient| ≤ 2¹⁰, |coordinate| ≤ 15, |λ_A| ≤ 2⁴⁴ in units 2⁻³⁰, R in 32 bits); anything else is rejected before use.
~~~~

### 2026-12-23T13:53:16Z tool call: Bash (Rewrite README with the exact case as headline and the energy section)

~~~~
cd WORK/h3; cp ../h13/proof.md release/energy/proof_energy_bounds.md; python3 - <<'E'
p='est/README_release.md'; s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
i=s.index('| | ceiling | arithmetic |'); j=s.index('A = 2 limsup_L')
s=s[:i]+'''**A ≤ @A3@.** Every number that enters this statement is checked in exact integer or rational arithmetic: the certificates, the lower and upper bounds on the energy, and the final evaluation.

| case | ceiling | arithmetic |
|---|---|---|
| (a) | **A ≤ @A3@** | everything exact |
| (b) | A ≤ @A1@ | certificates exact; upper bounds of the energies in double precision with a proved bound of the rounding error |
| (c) | A ≤ @A2@ | as (b), with the trial state of (a) for e(7/8) |

(b) is the stronger number, but it is not an exact certificate in the strict sense.

'''+s[j:]
R('so **(b) is not an exact certificate in the strict sense**. The energy bounds have their own certificates and proofs.','so (b) and (c) are not exact certificates in the strict sense. The energy inputs of (a) can be checked completely with the files in `energy/`; the energy inputs of (b) and (c) are not part of this package.')
R("integer states and the two programs; `check_upper_exact_par.py` does the same computation as `check_upper_exact.py` with several processes and keeps the residues |","see the section on the energy inputs |")
R("exact evaluation of the upper bounds on the energy used in line (a):","energy inputs of case (a) with their certificates, programs and proof:")
i=s.index('Exact energies of line (a):'); j=s.index('A new certificate, for example')
s=s[:i]+'''## Energy inputs of case (a)

Commands to be run in `energy/`, one core. The proof is in `energy/proof_energy_bounds.md` (Theorems 1 and 1b with Section 2.2 for the upper bounds, the sum-of-squares section for the lower bound; the programs lie directly in `energy/`, not in subfolders as named there).

| bound | command | time |
|---|---|---|
| e(7/8) ≥ −0.85250429 | `python check_sos.py sos_cert.npz` | 40 s |
| e(1) ≤ −0.480223122 | `python check_upper_exact.py n1.npz 9 100` | 24 min |
| e(1/2) ≤ −0.966073221 | `python check_upper_exact.py n1-2.npz 7 100` | 18 min |
| e(7/8) ≤ −0.699347714, from the stored residues | `python check_upper_exact_par.py x324_C600_12.npz 17 200 residues` | 6 s |
| the same, recomputation of one residue file | `python recompute_prime.py x324_C600_12.npz 17 200 residues 4194301` | 84 s |
| the same, everything from the state | `python check_upper_exact.py x324_C600_12.npz 17 200` | about 3.7 h |

- The two numbers after the file are p and q of the rotation angle, tan(φ/2) = p/q.
- `x324_C600_12.npz` is a matrix product state with integer entries on an open 32×4 cluster with 112 electrons. Its norm and energy are integers. They are computed modulo 158 primes and reconstructed; the files in `residues/` hold the residues, one file per prime.
- The combination from stored residues checks that all 158 primes are present, that every file belongs to this state and angle, and that the result satisfies the size bounds. It does not recompute residues. For that use `recompute_prime.py` for single primes, or the last command for all. The last command was not run as a whole; we ran the same functions in several processes (`check_upper_exact_par.py … residues work`), 4.9 core-hours on a busy machine. For an 8×4 state both ways gave the same result.
- `margins.py` prints the sizes that the exactness proof limits, `make_exact.py` made the integer states from states in floating point.

## Making a new certificate

'''+s[j:]
R("A new certificate, for example the main family at μ = 1.25 (about 4 GB and 10 minutes; the result must then pass the checker):","For example the main family at μ = 1.25 (about 4 GB and 10 minutes; the result must then pass the checker):")
R("One core, about @TIME@ minutes, 2 GB.\n","One core, 2 GB. A full check takes about @TIME@ minutes.\n")
R("""python check_ceiling.py inputs.json --save lines.json        # last line: VERDICT: ACCEPTED ..., exit code 0
python check_ceiling.py inputs_seam.json
python check_ceiling.py inputs_exact.json
""","""python check_ceiling.py inputs_exact.json --save lines.json  # case (a).  Last line: VERDICT: ACCEPTED ..., exit code 0
python check_ceiling.py inputs.json                          # case (b)
python check_ceiling.py inputs_seam.json                     # case (c)
""")
R("python tests/test_average.py inputs.json lines.json","python tests/test_average.py inputs_exact.json lines.json")
s=s.replace('@NOTE@\n\n','')
R("`python check_ceiling.py other.json --lines lines.json` re-evaluates","`python check_ceiling.py other.json --lines lines.json` re-evaluates")
i=s.index("`python check_ceiling.py other.json --lines"); t=s[i:].strip()+'\n'; s=s[:i].rstrip()+'\n'; k=s.index('## Energy inputs of case (a)'); s=s[:k]+t+'\n'+s[k:]
open(p,'w').write(s)
p='est/proof_template.md'; s=open(p).read()
R("(b) A ≤ @A1@. This rests","(b) A ≤ @A1@. This number is stronger, but it is not an exact certificate in the strict sense: it rests")
R("double precision, proved rounding bound, simpler trial state |","double precision, proved rounding bound, trial state of (a) |")
open(p,'w').write(s)
E
python3 est/fill.py 0.24469 0.24862 0.24862 −0.699347714 37 "" "" ; cat release/README.md; sed -n 11,30p release/proof.md; grep -c "mu" logs/release_check_a.log; tail -1 logs/tg.log; date
~~~~

### 2026-12-23T13:53:19Z output

~~~~
# A certified ceiling on uniform d-wave pair order at U = 8, density 7/8

**Result.** In the square-lattice Hubbard model (t = 1, t' = 0, U = 8) at density 7/8 and zero temperature, for all ground states:

**A ≤ 0.24862.** Every number that enters this statement is checked in exact integer or rational arithmetic: the certificates, the lower and upper bounds on the energy, and the final evaluation.

| case | ceiling | arithmetic |
|---|---|---|
| (a) | **A ≤ 0.24862** | everything exact |
| (b) | A ≤ 0.24469 | certificates exact; upper bounds of the energies in double precision with a proved bound of the rounding error |
| (c) | A ≤ 0.24862 | as (b), with the trial state of (a) for e(7/8) |

(b) is the stronger number, but it is not an exact certificate in the strict sense.

A = 2 limsup_L (sup P_L)^{1/2} on L×L tori with N_L electrons, N_L/L² → 7/8. P_L = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩, Δ_x the nearest-neighbour d-wave singlet pair operator with the prefactor 1/(4√2). The supremum is over **all** ground states with N_L electrons: any spin, any momentum, any mixture. The density alone gives 0.573.

## What is certified, and what it rests on

- The certificates (integer matrices and integer multipliers) are checked in integer and rational arithmetic. They contain no energy bound.
- The ceiling is an explicit function of energy bounds of the infinite lattice. They fix the range of the chemical potential and limit the energy of the components:

| case | e(7/8) ≥ | e(7/8) ≤ | other densities, e(n) ≤ |
|---|---|---|---|
| (a) | −0.85250429 | −0.699347714 | n = 1: −0.480223122; n = 1/2: −0.966073221 |
| (b) | −0.85250429 | −0.708408785 | n = 1: −0.480266022; 15/16: −0.588554295; 13/16: −0.784791268; 3/4: −0.868774470; 1/2: −0.966147961 |
| (c) | −0.85250429 | −0.699353774 | as (b) |

- The lower bound and all numbers in line (a) come from exact arithmetic. The upper bounds in lines (b) and (c) come from double precision with a proved rounding bound, so (b) and (c) are not exact certificates in the strict sense. The energy inputs of (a) can be checked completely with the files in `energy/`; the energy inputs of (b) and (c) are not part of this package.
- `proof.md` proves the step from finite tori to the inequalities that the program checks. Section 10 lists every assumption with the program lines that test it.

## Limits

- An upper limit on A does not show that pairing exists. A = 0 is compatible with this result.
- The bound concerns uniform d-wave order of nearest-neighbour singlet pairs. It does not limit pair-density waves or other pair operators.
- It is far from tight. The variational energy is well above the best numerical est
[... 5670 characters omitted ...]
862. Every number that enters this statement is checked in exact integer or rational arithmetic, including the energy bounds.

(b) A ≤ 0.24469. This number is stronger, but it is not an exact certificate in the strict sense: it rests on upper bounds of energies that were evaluated in double precision with a proved bound of the rounding error. The certificates of the ceiling and the lower bound of the energy are exact here as well.

| case | upper bound on e(7/8) | upper bounds at other densities | arithmetic of the upper bounds | ceiling |
|---|---|---|---|---|
| (a) | −0.699347714 | 1, 1/2 | exact | A ≤ 0.24862 |
| (b) | −0.708408785 | 1, 15/16, 13/16, 3/4, 1/2 | double precision, proved rounding bound | A ≤ 0.24469 |
| (c) | −0.699353774 | the same | double precision, proved rounding bound, trial state of (a) | A ≤ 0.24862 |

All cases use e(7/8) ≥ −0.85250429 (exact arithmetic). The values at the other densities are in Section 10.

Theorem 1 follows from

**Theorem 2.** Let e_up(n') ≥ e(n') for finitely many densities n' that include 7/8, and e_low ≤ e(7/8). If `check_ceiling.py` accepts a family of certificates with these numbers and prints A_max, then A ≤ A_max.

The certificates do not depend on e_up and e_low; the final evaluation (Section 8) is an explicit function of them.

2
Wed Dec 23 08:53:18 EST 2026
~~~~

### 2026-12-23T13:53:34Z tool call: Bash (Update log and output collection; queue recomputation of five primes)

~~~~
cd WORK/h3; grep -c "Lemma 0" ../h13/proof.md; python3 - <<'E'
p='est/proof_template.md'; s=open(p).read(); a="(Lemma 0 of the energy-bound note;"; assert s.count(a)==1; s=s.replace(a,"(Lemma 0 of the energy-bound note, `energy/proof_energy_bounds.md`;"); open(p,'w').write(s)
p='log.md'; s=open(p).read(); a=s.index('20. **Exact energy'); s=s[:a]+'''20. **Exact energy at density 7/8**: the 32×4 state behind −0.699353774 was rounded to 12-bit integers and evaluated modulo 158 primes: −0.699347714 with rotations, −0.685478676 without. One prime takes 84 s on a free core (3.7 hours for all); our run with several processes took 4.9 core-hours on a busy machine. This lowers the fully exact ceiling to 0.24862, with the energies at densities 7/8, 1 and 1/2 only. The bounds at 15/16, 13/16 and 3/4 do not change it, because the maximum over μ lies near 1.5, where they are weaker.
    - During this run two worker processes were stopped to free their cores. Each prime is reserved by a lock file. The stopped workers left the primes 4193869 and 4192607 reserved but not computed; the locks were removed and a later worker computed both. After the first stop the lock of 4193807 was removed by mistake, while another worker was still computing it; that worker finished it. A residue file is written only when it is complete, and the combining step stops if a prime is missing or a file does not belong to the state and angle.
    - Primes to recompute first with independent code: 4193869, 4192607, 4193807.
21. **Not done**: a larger operator set. With the present set and energies the ceiling is limited near μ = 1.5. A lower ceiling needs a better upper bound on e(7/8) (0.0043 in A per 0.01 in energy) or more operators.
'''; open(p,'w').write(s)
E
cp log.md release/log.md; python3 est/fill.py 0.24469 0.24862 0.24862 −0.699347714 37 "" ""; sed -i 's#^full b inputs.json b; full a inputs_exact.json a#full a inputs_exact.json a; full b inputs.json b#; s#tests/test_average.py inputs.json lines.json" "Density average as a linear program, case (b)"; $P tests/test_average.py inputs.json lines.json#tests/test_average.py inputs_exact.json lines.json" "Density average as a linear program, case (a)"; $P tests/test_average.py inputs_exact.json lines.json#' est/final_docs.sh; python3 - <<'E'
p='WORK/h3/est/final_docs.sh'; s=open(p).read(); a="sed -E 's#/tmp/"; i=s.index(a)
s=s[:i]+'''h "cd energy; python check_sos.py sos_cert.npz" "Energy inputs of case (a): lower bound at density 7/8"; cat ../logs/sos.log >> $o
h "python check_upper_exact.py n1.npz 9 100;  python check_upper_exact.py n1-2.npz 7 100" "Energy inputs of case (a): densities 1 and 1/2 (long integers cut)"; grep -v "integers, largest" energy/output_densities.txt >> $o
h "python check_upper_exact_par.py x324_C600_12.npz 17 200 residues" "Energy inputs of case (a): density 7/8, combination of the stored residues (long integers cut)"; cat ../logs/par.log >> $o
h "python recompute_prime.py x324_C600_12.npz 17 200 residues PRIME" "Energy inputs of case (a): recomputed residue files"; cat ../logs/primes.log >> $o
h "python margins.py x324_C600_12.npz" "Energy inputs of case (a): sizes that the exactness proof limits"; cat ../logs/margins.log >> $o
'''+s[i:]; open(p,'w').write(s)
E
tail -1 logs/tg.log; ls jobs; grep -c mu logs/release_check_a.log; date
cat > jobs/53.sh <<'E'
export PYTHONDONTWRITEBYTECODE=1
cd release/energy; rm -f ../../logs/primes.log; for p in 4193869 4192607 4193807 4194301 4191857; do echo "prime $p" >> ../../logs/primes.log; $PY recompute_prime.py x324_C600_12.npz 17 200 residues $p >> ../../logs/primes.log 2>&1; done; echo done; cd ../..
E
~~~~

### 2026-12-23T13:53:34Z output

~~~~
5
2
Wed Dec 23 08:53:34 EST 2026
~~~~

### 2026-12-23T13:53:39Z tool call: Bash (Wait)

~~~~
sleep 175; cd WORK/h3; tail -1 logs/tg.log | cut -c1-100; cat logs/primes.log; date; free -g | sed -n 2p
~~~~

### 2026-12-23T13:56:35Z output

~~~~
a_1.75.npz: mu=7/4 lambda=6.505382; 11 blocks, 440 squares, 891 multipliers, 1852751 monomials, 1060
cat: logs/primes.log: No such file or directory
Wed Dec 23 08:56:35 EST 2026
Mem:              50          38           3          10          19          12
~~~~

### 2026-12-23T13:56:37Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T13:59:35Z output

~~~~
Wed Dec 23 08:59:35 EST 2026
~~~~

### 2026-12-23T13:59:38Z tool call: Bash (Wait)

~~~~
sleep 178; date; cd WORK/h3; tail -1 logs/tg.log | cut -c1-100; cat logs/primes.log; grep -c mu logs/release_check_a.log
~~~~

### 2026-12-23T14:02:36Z output

~~~~
Wed Dec 23 09:02:36 EST 2026
PASS
prime 4193869
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=81s
prime 4192607
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=87s
prime 4193807
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=94s
prime 4194301
11
~~~~

### 2026-12-23T14:02:40Z tool call: Bash (Read the final section of the proof and wait)

~~~~
cd WORK/h3; sed -i 's/    - Primes to recompute first with independent code: 4193869, 4192607, 4193807\./    - The residues of 4193869, 4192607, 4193807, 4194301 and 4191857 were computed a second time with the functions of the original program: equal. For a check with independent code these primes are a good start./' log.md; tail -52 release/proof.md; sleep 120; tail -4 logs/primes.log; date
~~~~

### 2026-12-23T14:03:12Z output

~~~~
Command was moved to the background (ID: bt421idhs) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T14:03:12Z message from the lead agent

~~~~
H3: the H13 referee confirms the exact energy: 8 primes with all 3278 residues (including your three), the reconstruction, both fractions and both rounded values agree; every one of the 256 bonds is counted once; 56+56 electrons. So -0.699347714 may be used.
One gap in check_upper_exact_par.py: an altered energy residue can go unnoticed, because nothing tests |h| <= ||H|| nu after the reconstruction (your file passes this test, so the number stands). The H13 author is fixing the program now; do not change it yourself. When I send you the path of the fixed file, take it into release/energy/, rerun the combination (6 s) with it, and mention the point in log.md. Everything else in the plan stays: full run of (a), then final README, proof.md and check_output.txt.
~~~~

### 2026-12-23T14:03:16Z tool call: Bash (Read the final section of the proof)

~~~~
cd WORK/h3; cp log.md release/log.md; tail -52 release/proof.md; tail -4 logs/primes.log; date; grep -c mu logs/release_check_a.log
~~~~

### 2026-12-23T14:03:16Z output

~~~~
- The relations (5.3) are generated from all monomials that occur and used for elimination in rational arithmetic.
- The remaining steps (Sections 7, 8) use rational numbers.
- The last line of the output is one verdict. The exit code is 0 only if every certificate is accepted and the families cover the whole window of μ. With `--lines` the program reads no certificate; it then says so and ends with exit code 2.

The search for R and l_A (semidefinite programming in floating point) has no influence on validity: any R and l_A give a valid, possibly weak, bound.

## 10. Assumptions, and where the program tests them

Energy bounds used as input. The program does not prove them; it tests only that they are consistent. They are proved in the energy-bound note.

| quantity | value | arithmetic | used in |
|---|---|---|---|
| e(7/8) ≥ | −0.85250429 | exact | (a), (b), (c) |
| e(7/8) ≤ | −0.699347714 | exact | (a) |
| e(1) ≤ | −0.480223122 | exact | (a) |
| e(1/2) ≤ | −0.966073221 | exact | (a) |
| e(7/8) ≤ | −0.708408785 | double precision, proved rounding bound | (b) |
| e(7/8) ≤ | −0.699353774 | double precision, proved rounding bound | (c) |
| e(1) ≤ | −0.480266022 | double precision, proved rounding bound | (b), (c) |
| e(15/16) ≤ | −0.588554295 | double precision, proved rounding bound | (b), (c) |
| e(13/16) ≤ | −0.784791268 | double precision, proved rounding bound | (b), (c) |
| e(3/4) ≤ | −0.868774470 | double precision, proved rounding bound | (b), (c) |
| e(1/2) ≤ | −0.966147961 | double precision, proved rounding bound | (b), (c) |

Conditions of the proof on the contents of the files, with the lines of `check_ceiling.py` that test them:

| condition | lines |
|---|---|
| U is an integer, the same in all certificates and in the input (Section 1) | 230, 415 |
| 0 ≤ n′ ≤ 2, no density twice, 7/8 is in the list (Theorem 2) | 416, 417 |
| e_low ≤ e_up(7/8); the window is an interval of positive length (7.1) | 379, 418 |
| −(4+U) ≤ μ ≤ 4+U and μ_lo, μ_hi from the energies (7.1) | 375 |
| every μ in the window is covered by at least one family (Section 7) | 384 |
| one λ > 0 in a family, also in the middle certificates (Section 7) | 427, 431 |
| ends at increasing μ, exactly one middle certificate per interval (Section 7) | 426 |
| a middle certificate has no ground-state blocks and no charged multipliers (Section 7) | 265, 309 |
| every O_j has a definite charge and is not zero (Lemma 5) | 253 |
| the charges in a block have the same parity (Lemma 5) | 278 |
| G₀ is a group and χ a character with values ±1 (Lemma 5) | 267, 269, 271, 274 |
| χ_j = χ·B1^((q_j−q_1)/2) is computed, not read (Lemma 5) | 279 |
| R is a real matrix of the right shape; R^TR is formed by the program, so it is positive semidefinite (Lemma 5) | 281, 283 |
| multipliers belong to monomials of even charge without repeated orbitals (Lemma 4) | 304 |
| [H,A] contains all terms of H that touch A (Section 4) | 218, 313 |
| the residual costs r_M·1 for P = Q and r_M·½ otherwise, in absolute value (Lemma 6) | 369 |
| a monomial that does not fit the code (more than 6+6 operators, extent above 15) stops the program | 68, 72, 101, 184, 292, 300 |
| no 64-bit sum can overflow | 128, 294, 306 |
| all numbers in the files have the stated type and range; no missing or additional arrays | 34, 37, 40, 240 |
| densities with g(δ) < 0 are excluded, all break points are used (Section 8) | 398, 400, 401 |
| the result is rounded upwards | 410 |
| the program is not run with -O | 31 |

Not tested by the program: the statements of Sections 2 to 8, the energy bounds above, and the correctness of Python, NumPy and Numba integer arithmetic and of double-precision products and sums of integers below 2⁵³.
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=87s
prime 4193807
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=94s
prime 4194301
Wed Dec 23 09:03:16 EST 2026
11
~~~~

### 2026-12-23T14:03:20Z tool call: Bash (Spot-check the line numbers in the table)

~~~~
cd WORK/h3; for l in 218 230 253 265 274 278 279 304 309 313 369 375 379 384 398 410 415 417 426 431; do echo "$l: $(sed -n ${l}p release/check_ceiling.py | cut -c1-150)"; done; sleep 100; date
~~~~

### 2026-12-23T14:03:26Z output

~~~~
Command was moved to the background (ID: bots2v244) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T14:03:26Z message from the lead agent

~~~~
H3: the referee's second round finds no error in the ceiling: all 33 certificates recomputed, all 135 numbers in lines.json identical, own bounds 0.248614 (a), 0.244681 (b), 0.248611 (c), windows covered, the 32 parts rigorous, hash 232f1cb6 confirmed, and nontrivial tests of Lemma 4 passed. To do in the release:
1. check_upper_exact_par.py prints ACCEPTED and exit 0 for forged residues (all energies doubled gave -1.3848). The H13 author fixes this in the shared program (combination from files: "NOT RECOMPUTED", exit 3); take over that file when I send the path, and let README say the same.
2. check_output.txt is a placeholder: fill it after the full run of (a).
3. Delete tests/small/tmpl2bj6xy4 and __pycache__.
4. The energy programs cite "proof.md, Theorem 1", which in your package is the ceiling; it must point to proof_energy_bounds.md.
5. README: window for (a) [0.302850, 2.978249], for (b) and (c) [0.303050, 2.977906], if you quote it.
6. log.md: mention that residual cost and the wrong sign tests were checked independently only if you describe the review at all; keep it short and factual.
~~~~

### 2026-12-23T14:03:31Z tool call: Bash (Spot-check line numbers and find citations of proof.md)

~~~~
cd WORK/h3; for l in 218 230 253 265 274 278 279 304 309 313 369 375 379 384 398 410 415 417 426 431; do echo "$l: $(sed -n ${l}p release/check_ceiling.py | cut -c1-110)"; done; ls -d release/tests/small/* ; grep -n "proof\.md" release/energy/*.py release/check_ceiling.py | cut -c1-160; tail -4 logs/primes.log; date
~~~~

### 2026-12-23T14:03:31Z output

~~~~
218:     for a,b in hterms(S): pmul(o,((a,),(b,)),m,-c); pmul(o,m,((a,),(b,)),c)
230:   if U!=Uw: fail('U differs from the input file')
253:       if len({len(P)-len(Q) for P,Q in d})!=1 or max(map(abs,d.values()))>1024: fail('operator without a defin
265:     kind=integer(b['kind'],0,1 if ends is None else 0,'kind of the block')
274:         if gmul(g,h) not in ch or ch[gmul(g,h)]!=ch[g]*ch[h]: fail('not a group with a character')
278:     if len({q_%2 for q_ in qs})!=1: fail('even and odd operators in one block')
279:     chi=I6([[ch[g]*(B1(g) if ((q_-qs[0])//2)%2 else 1) for g in gs] for q_ in qs])        # chi_j = chi B1^((q
304:     if not m or len(set(P))<len(P) or len(set(Q))<len(Q) or len(P)>5 or len(Q)>5 or (len(P)-len(Q))%2: fail('o
309:       if ends is not None: fail('charged multiplier in a middle certificate')
313:     for a,b in hterms(S): term([a],[b],P,Q,-v); term(P,Q,[a],[b],v)                                  # l [ -c+
369:   r1=F(final.pop((1,1),0))/one; nu=F(final.pop(en[0],0))/one/2; l1=sum(abs(v)*(1 if k[0]==k[1] else F(1,2)) fo
375:   return max([F(-4-U)]+[(elo-eu)/(N0-n) for n,eu in eup if n<N0]),min([F(4+U)]+[(eu-elo)/(n-N0) for n,eu in eu
379:   if not lo<hi: fail('the window of chemical potentials is empty or a point: contradictory energy bounds')
384:     if not act: fail(f'incomplete family: no certificate covers mu in [{float(a0)},{float(b0)}]')
398:         if r: pts.add(-s/r)
410:   if A*A<A2: fail('rounding')
415:   w=json.load(open(arg[0]),parse_float=noninteger,parse_constant=noninteger); eup=[(rational(a,'density'),rati
417:   if N0 not in dict(eup): fail('an upper bound at density 7/8 is required')
426:     if len(cs)<2 or any(a['mu']>=b['mu'] for a,b in zip(cs,cs[1:])) or len(g['middles'])!=len(cs)-1: fail('fam
431:       if m['lam']!=a['lam']: fail('middle certificate with another lambda')
release/tests/small/a_1.25.npz
release/tests/small/a_1.25_1.75.npz
release/tests/small/a_1.75.npz
release/tests/small/tmpl2bj6xy4
release/energy/check_upper_exact.py:8:So psi has exactly these electron numbers, and nu = <psi|psi>, h = <psi|H|psi> are integers.  Result: e(N/L) <= h/(nu L) (
release/energy/check_upper_exact.py:13:With p q: the product state is dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0) (proo
release/energy/check_upper_exact_par.py:8:So psi has exactly these electron numbers, and nu = <psi|psi>, h = <psi|H|psi> are integers.  Result: e(N/L) <= h/(nu 
release/energy/check_upper_exact_par.py:13:With p q: the product state is dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0) (
release/check_ceiling.py:13:combined with c -> i c.  F = phi(c_{(0,0)u} c_{(1,0)d}) >= 0.  phi([H-mu N,A]) = 0 and phi(X+[H-mu N,X]) >= 0 for local A and X (pro
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=87s
prime 4193807
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=94s
prime 4194301
Wed Dec 23 09:03:31 EST 2026
~~~~

### 2026-12-23T14:03:37Z tool call: Bash (Clean the release and fix the citation in the energy programs)

~~~~
cd WORK/h3; rm -rf release/tests/small/tmp* release/__pycache__ release/tests/__pycache__ release/energy/__pycache__ release/search/__pycache__; sed -i "s/tmp=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(f\[0\])));/tmp=tempfile.mkdtemp();/" release/tests/test_reject.py; grep -c "tempfile.mkdtemp();" release/tests/test_reject.py; sed -i 's/proof\.md/proof_energy_bounds.md/g' release/energy/check_upper_exact.py; ls -la ../h13/upper/*.py ../h13/release/upper 2>/dev/null | awk '{print $6,$7,$8,$9}'; find release -name "__pycache__" -o -name "tmp*"; sleep 90; tail -2 logs/primes.log; date
~~~~

### 2026-12-23T14:05:08Z output

~~~~
1
Dec 23 04:55 ../h13/upper/check_upper.py
Dec 23 05:08 ../h13/upper/check_upper_exact.py
Dec 23 04:55 ../h13/upper/check_upper_gates4.py
Dec 23 04:55 ../h13/upper/check_upper_seam.py
Dec 23 02:44 ../h13/upper/export_mps.py
Dec 23 04:57 ../h13/upper/make_exact.py
Dec 23 05:02 ../h13/upper/test_exact.py
Dec 23 04:55 ../h13/upper/test_gates4.py
Dec 23 03:50 ../h13/upper/test_seam.py
Dec 23 03:50 ../h13/upper/test_upper.py
Dec 23 01:53 ../h13/upper/tile_init.py
   
   
   
Dec 23 05:50 .
Dec 23 06:08 ..
Dec 23 05:50 check_upper.py
Dec 23 05:50 check_upper_exact.py
Dec 23 05:50 check_upper_gates4.py
Dec 23 05:50 check_upper_seam.py
Dec 23 05:50 export_mps.py
Dec 23 05:50 m23.npz
Dec 23 05:50 m23_int.npz
Dec 23 05:50 m42.npz
Dec 23 05:50 m42_int.npz
Dec 23 05:50 m84_3e-4.npz
Dec 23 05:50 m84_int.npz
Dec 23 05:50 make_exact.py
Dec 23 05:50 test_exact.py
Dec 23 05:50 test_gates4.py
Dec 23 05:50 test_seam.py
Dec 23 05:50 test_upper.py
Dec 23 05:50 tile_init.py
Dec 23 05:50 x324_C600_1.4e-4.npz
Dec 23 05:50 x324_C600_gates4.npz
prime 4191857
state file agrees: True  rotation agrees: True  residues: 3278, equal: True  t=70s
Wed Dec 23 09:05:08 EST 2026
~~~~

### 2026-12-23T14:05:11Z tool call: Bash (Return an idle core and wait for the full run)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T14:08:01Z output

~~~~
17
Wed Dec 23 09:08:01 EST 2026
~~~~

### 2026-12-23T14:08:04Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T14:08:05Z tool call: Bash (See whether the shared energy program has changed)

~~~~
sleep 5; cd WORK/h3; diff ../h13/upper/check_upper_exact.py exact_up/check_upper_exact.py && echo same; ls -la --time-sort=yes .. 2>/dev/null | head -5; ls ../h13 | head -40
~~~~

### 2026-12-23T14:08:11Z output

~~~~
same
README.md
and22.log
and23.log
and23.npy
and24.log
and24.npy
and33.npy
and34.log
and34.npy
and34b.log
anderson.py
anderson2.py
bounds.json
bounds_density.json
check_output.txt
density
dmrg.py
dress
h3.py
h3_22.log
h3_23.log
h3_33.log
h6free.py
log.md
lower
lti.py
package_files.txt
proof.md
proof_gates4.md
ref
release
release2
run
s44.log
s84.log
sdp
strip.py
test_reject.py
upper
wulff.py
~~~~

### 2026-12-23T14:11:03Z output

~~~~
Wed Dec 23 09:11:03 EST 2026
~~~~

### 2026-12-23T14:11:06Z tool call: Bash (Wait)

~~~~
sleep 178; date
~~~~

### 2026-12-23T14:14:04Z output

~~~~
Wed Dec 23 09:14:04 EST 2026
~~~~

### 2026-12-23T14:14:07Z tool call: Bash (Wait)

~~~~
sleep 178; date; cd WORK/; grep -c mu h3/logs/release_check_a.log; find h13/release2 -name "*.py" | head -20
~~~~

### 2026-12-23T14:17:05Z output

~~~~
Wed Dec 23 09:17:05 EST 2026
26
h13/release2/test_reject.py
h13/release2/dmrg.py
h13/release2/upper/check_upper_exact_par.py
h13/release2/upper/test_seam.py
h13/release2/upper/check_upper_seam.py
h13/release2/upper/tile_init.py
h13/release2/upper/test_upper.py
h13/release2/upper/test_gates4.py
h13/release2/upper/test_exact.py
h13/release2/upper/make_exact.py
h13/release2/upper/export_mps.py
h13/release2/upper/check_upper_gates4.py
h13/release2/upper/check_upper_exact.py
h13/release2/upper/check_upper.py
h13/release2/sdp/t5.py
h13/release2/sdp/t4.py
h13/release2/sdp/t3.py
h13/release2/sdp/t2.py
h13/release2/sdp/t1.py
h13/release2/sdp/solve.py
~~~~

### 2026-12-23T14:17:09Z tool call: Bash (Preview the revised energy program)

~~~~
cd WORK/; diff h3/exact_up/check_upper_exact_par.py h13/release2/upper/check_upper_exact_par.py | cut -c1-220 | head -60; ls h13/release2/upper | head -40; diff h13/upper/check_upper_exact.py h13/release2/upper/check_upper_exact.py | head -20 | cut -c1-200
~~~~

### 2026-12-23T14:17:09Z output

~~~~
3c3,6
< Lx x Ly cluster.  All numbers are integers; no rounding enters the bound.                usage: check_upper_exact.py state.npz [p q]
---
> Lx x Ly cluster (Ly >= 3), dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0).  State format, residue arithmetic
> and evaluation are those of check_upper_exact.py (same functions, see there); here the work is shared by several processes and residues can be stored.
> Proof: Theorems 1 and 1b and Section 2.2 of the document "Certified bounds on e(7/8) of the square-lattice Hubbard model at U = 8: statements
> and proofs", which is the file proof.md or proof_energy_bounds.md, depending on the package that contains this program.
5,15c8,24
< State.  psi = sum over the local states s_0 ... s_{L-1} of the number A_0[s_0] A_1[s_1] ... A_{L-1}[s_{L-1}] |s_0 ... s_{L-1}>, with integer
< matrices A_i[s] built from the integers of the file (below).  Sites i = x Ly + y; s = 0 empty, 1 up, 2 down, 3 = c+_up c+_down|0>.  Bond indices
< carry (N_up,N_dn) of the sites to the left, and A_i[s] connects (a,b) to (a,b)+(N_up,N_dn)(s) only.  The last bond has the single index (N/2,N/2).
< So psi has exactly these electron numbers, and nu = <psi|psi>, h = <psi|H|psi> are integers.  Result: e(N/L) <= h/(nu L) (proof.md, Theorem 1).
< Evaluation.  nu and h are computed modulo many primes p < 2^22 and reconstructed by the Chinese remainder theorem.  This is exact because
<   |nu| <= B = prod_i max_k sum_l |G_i[k,l]|,  G_i = sum_s A_i[s]^T A_i[s],  and  |h| <= (2 bonds + U L) B,
< and the product of the primes is larger than twice this.  Modular matrix products are done in double precision: residues have |x| <= 2^21 and at
< most 1000 terms are added, so every partial sum is an integer below 2^53 and is represented exactly.
< With p q: the product state is dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0) (proof.md, Theorem 1b).
< The one- and two-site matrices <psi| |s><t| |psi> are integers of size <= nu.  They are reconstructed in the same way, and the change of the energy
< is a rational number, evaluated with integers of arbitrary size.
---
>   check_upper_exact_par.py state.npz p q all m [residues.npz]          compute all residues in this run with m processes; optionally store them
>   check_upper_exact_par.py state.npz p q combine residues.npz          combine stored residues (seconds)
>   check_upper_exact_par.py state.npz p q verify residues.npz m WHICH   recompute primes with m processes and compare them with the stored residues;
>                                                                        WHICH = random:k, or
[... 2448 characters omitted ...]
ngle')
---
> arg=sys.argv[1:]; mode=arg[3] if len(arg)>3 else ''; num={'all':(5,6),'combine':(5,),'verify':(7,)}
> if mode not in num or len(arg) not in num[mode]: fail('usage: check_upper_exact_par.py state.npz p q all m [residues.npz] | combine residues.npz | verify residues.npz m WHICH')
> pq=(int(arg[1]),int(arg[2])); store=arg[4] if mode!='all' else arg[5] if len(arg)==6 else None; jobs=int(arg[4]) if mode=='all' else int(arg[5]) if mode=='verify' else 1
> if not 1<=jobs<=256: fail('number of processes')
> if mode=='all' and store and os.path.exists(store): fail('the residue file exists already; it is not read or replaced')
> if not(1<=pq[1]<=1000 and abs(pq[0])<=pq[1]): fail('rotation angle')
76,77c91,92
< if pq and Ly<3: fail('rotations need Ly >= 3')
< pairs2=[] if not pq else [(x*Ly+y,x*Ly+y+1) for x in range(Lx) for y in(0,Ly-2)]+[(x*Ly+y,x*Ly+y+Ly) for x in range(Lx-1) for y in(0,Ly-1)]
---
> if Ly<3: fail('rotations need Ly >= 3')
check_upper.py
check_upper_exact.py
check_upper_exact_par.py
check_upper_gates4.py
check_upper_seam.py
export_mps.py
m23.npz
m23_int.npz
m42.npz
m42_int.npz
m84_3e-4.npz
m84_int.npz
make_exact.py
test_exact.py
test_gates4.py
test_seam.py
test_upper.py
tile_init.py
x324_C600_1.4e-4.npz
x324_C600_gates4.npz
x324_C600_int.npz
x324_C600_int_residues.npz
x324_C600_int_result.json
~~~~

### 2026-12-23T14:17:15Z tool call: Bash (Wait for the verdict of case (a))

~~~~
cd WORK/; for i in $(seq 170); do grep -q "exit code" h3/logs/release_check_a.log && break; sleep 1; done; date; grep "window\|mu in\|VERD\|exit" h3/logs/release_check_a.log;  cmp h13/release2/upper/x324_C600_int.npz h3/exact_up/x324_C600_12.npz && echo "same state file"; ls -la h13/release2/upper | grep x324_C600_int | cut -c20-
~~~~

### 2026-12-23T14:18:00Z output

~~~~
Command was moved to the background (ID: b9vvwy69n) so that a message that arrived while it was running can reach you; it was not interrupted. Output is being written to: SCRATCH You will be notified when it completes. Until then it has not finished, whatever its output shows, so do not start a step that needs its result. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T14:18:00Z message from the lead agent

~~~~
H3: the fixed energy program is tested (51 cases). Take these files from WORK/h13/release2/upper/ into release/energy/, replacing the old program, the 158 JSON files and recompute_prime.py: check_upper_exact_par.py, x324_C600_int.npz (byte copy of x324_C600_12.npz), x324_C600_int_residues.npz (1.1 MB), x324_C600_int_result.json. Commands: `STATE 17 200 all M [new_residues.npz]` computes all primes itself and is the only mode with ACCEPTED and exit 0; `STATE 17 200 combine RESIDUES` takes 8 s and exits 3; `STATE 17 200 verify RESIDUES M random:k` recomputes k primes, about 90 s each, exit 3 (1 on a difference). Adapt README, proof_energy_bounds.md (take the new version from hub/h13/release2 when it is there; it contains Lemma 1c on the size test: arbitrary wrong residues in up to 11 primes are excluded) and your tests. I am running the full `all` command now on four cores with exactly this program and state; it should end at about 10:15, and I will send you the output for check_output.txt. Do not start the same run.
~~~~

### 2026-12-23T14:18:06Z tool call: Bash (Take over the revised energy program and run the combination)

~~~~
cd WORK/; E=h3/release/energy; S=h13/release2/upper; cmp $S/x324_C600_int.npz h3/exact_up/x324_C600_12.npz && echo "same state"; rm -rf $E/residues $E/recompute_prime.py $E/x324_C600_12.npz $E/x324_C600_12.result.json $E/check_upper_exact_par.py $E/__pycache__; cp $S/check_upper_exact_par.py $S/x324_C600_int.npz $S/x324_C600_int_residues.npz $S/x324_C600_int_result.json $E/; ls h13/release2/*.md; grep -n "Lemma 1c" h13/release2/proof.md h13/proof.md | cut -c1-120; diff h13/upper/check_upper_exact.py $S/check_upper_exact.py >/dev/null && echo "single version unchanged"; cd $E; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; /usr/bin/time -f "%e s" python check_upper_exact_par.py x324_C600_int.npz 17 200 combine x324_C600_int_residues.npz > ../../logs/par.log 2>&1; echo "exit code $?" >> ../../logs/par.log; cut -c1-400 ../../logs/par.log; head -c 600 x324_C600_int_result.json; grep -ln "/home\|scratchpad\|USER" *; du -sm ..; grep -c mu ../../logs/release_check_a.log; grep "VERD\|exit" ../../logs/release_check_a.log; date
~~~~

### 2026-12-23T14:18:17Z output

~~~~
same state
h13/release2/README.md
h13/release2/log.md
h13/release2/proof.md
h13/release2/proof_gates4.md
h13/release2/proof.md:90:**Lemma 1c.** Let P be the product of all primes and V = ‖H‖B′. Let the stored residues be wron
single version unchanged
32x4 open cluster, N_up = N_dn = 56, U=8: at most 182 products summed, largest entry 6270, 3278 integers, 158 primes from 4194301 to 4191857
2|H|B+1 has 3470 bits, the product of the primes is larger by the factor 81.3; B' has 3204 bits; wrong residues for up to 11 primes are always detected
<psi|psi> has 3073 bits; energy per site without rotations -0.6854786761861014, with tan(phi/2) = 17/200 -0.6993477145482395; t=10 s
if the residues of <psi|psi> are right, wrong residues of the other integers are detected for up to 17 primes
COMBINED FROM STORED RESIDUES, NOT RECOMPUTED BY THIS RUN: they give -0.685478676 without rotations and -0.699347714 with rotations for the upper bound of e(7/8); not certified by this run
{"valid": false, "certified_by_this_run": false, "primes_recomputed": 0, "from_stored_residues": "-349673857/500000000", "from_stored_residues_float": -0.699347714, "from_stored_residues_plain": "-171369669/250000000", "n": "7/8", "U": 8, "cluster": [32, 4], "electrons": 112, "rotation": [17, 200], "primes": 158, "norm": "5868026974430155236333289468123399209325224184786556654070180984170475576845
Command exited with non-zero status 3
11.09 s
exit code 3
{
 "state": "x324_C600_int.npz",
 "nu": "586802697443015523633328946812339920932522418478655665407018098417047557684529236665511775581945543944962829387295552996631130193648882499619026068090272985004364362319552830055560432667241746076455773837075616507194098821913349783896258603534809895464156748715051403534510230866985391904624666620009338165372006522714121748321949061750532548492813729962706823985106570473384024947031885754242399443622836666991781545586673680506218125239286860199623408405317377232622276630381662980909268300319879513367570821884085330264204005873943836612631786664934981151634	..
27
Wed Dec 23 09:18:17 EST 2026
~~~~

### 2026-12-23T13:52:14Z context limit reached

~~~~
The harness replaced the earlier conversation by a summary (left out here).
~~~~

### 2026-12-23T14:18:23Z tool call: Bash (Read the new Lemma 1c and check the state of the shared proof)

~~~~
cd WORK/; date; ls -la --time-style=full-iso h13/release2/*.md h13/release2/upper/check_upper_exact*.py | awk '{print $5,$7,$9}'; sed -n 80,104p h13/release2/proof.md | cut -c1-1200; grep -n "/home\|scratchpad\|USER\|H13\|h13" h13/release2/proof.md | head; tail -3 h3/logs/release_check_a.log | cut -c1-200; grep -n "proof" h3/release/energy/check_upper_exact.py h3/release/energy/check_sos.py h3/release/energy/make_exact.py h3/release/energy/margins.py | cut -c1-200
~~~~

### 2026-12-23T14:18:29Z tool call: Bash (Describe the new modes of the energy program in the README template)

~~~~
cd WORK/h3; python3 - <<'E'
p='est/README_release.md'; s=open(p).read()
i=s.index('| e(7/8) ≤ −0.699347714, from the stored residues |'); j=s.index('## Making a new certificate')
s=s[:i]+'''| e(7/8) ≤ −0.699347714, complete | `python check_upper_exact_par.py x324_C600_int.npz 17 200 all 4` | @ALLTIME@ |
| the same from stored residues, no certificate | `python check_upper_exact_par.py x324_C600_int.npz 17 200 combine x324_C600_int_residues.npz` | 10 s |
| comparison of k random primes with the stored residues | `python check_upper_exact_par.py x324_C600_int.npz 17 200 verify x324_C600_int_residues.npz 1 random:k` | about 90 s per prime |

- The two numbers after the file are p and q of the rotation angle, tan(φ/2) = p/q. The number after `all` or after the residue file in `verify` is the number of processes.
- `x324_C600_int.npz` is a matrix product state with integer entries on an open 32×4 cluster with 112 electrons. Its norm and energy are integers. They are computed modulo 158 primes and reconstructed.
- **Only `all` certifies the bound**: it computes every residue itself, prints ACCEPTED and ends with exit code 0. One core needs about 3.7 hours for all primes.
- `combine` and `verify` print what the stored residues give, say that this is not certified by the run, and end with exit code 3 (1 if something is wrong). After the reconstruction the sizes of all integers are tested; this detects arbitrary errors in up to 11 primes, but not a file that was forged for all primes. `verify` recomputes primes of your choice, for example `4193869,4192607`, or `random:k`.
- `margins.py` prints the sizes that the exactness proof limits, `make_exact.py` made the integer states from states in floating point.

'''+s[j:]
s=s.replace("the programs lie directly in `energy/`, not in subfolders as named there)","the programs lie directly in `energy/`, not in subfolders as named there; that text also covers bounds that are not used here)")
open(p,'w').write(s)
E
grep -n "ALLTIME" est/README_release.md | cut -c1-80
~~~~

### 2026-12-23T14:18:29Z output

~~~~
Wed Dec 23 09:18:29 EST 2026
12904 09:16:36.341621081 h13/release2/README.md
12026 09:16:36.342023370 h13/release2/log.md
23591 09:16:36.341801748 h13/release2/proof.md
12921 09:07:32.334457168 h13/release2/proof_gates4.md
12836 09:07:32.345750200 h13/release2/upper/check_upper_exact.py
21132 09:11:24.437434750 h13/release2/upper/check_upper_exact_par.py
- *Reconstruction.* The program computes the integers modulo distinct primes p < 2²² until the product of the primes exceeds 2‖H‖B, and obtains them from the Chinese remainder theorem. It checks 0 < ν ≤ B.
- *Exactness of the modular step.* All matrices hold integers of size at most 2²¹ + 2, and a matrix product adds at most 1000 products. So every partial sum, in any order, is an integer below 2⁵³, which double precision represents exactly. This counts the partial sums of conventional matrix multiplication; a Strassen-type algorithm forms other intermediate sums and is excluded, as for the double-precision checkers. The same holds for the matrix products in the two lower-bound checkers. The reduction x − p·rint(x/p) is exact for |x| < 2⁵³ − 2²², whatever the rounding of x/p. For the coefficients of H the reduced matrices are multiplied by integers of size at most 8 and at most 40 of them are added before the next reduction.
- *Rotations.* With tan(φ/2) = p/q the matrices of items 1–3 of Theorem 1b are integers over a common denominator. The change of the energy is Σ W D D'/(den ν²) with integers W, D, D', evaluated with integers of arbitrary size.

The result is a rational number, rounded up to 9 decimals.

*The 32×4 state.* `upper/x324_C600_int.npz` has 112 electrons and ‖H‖ ≤ 2·220 + 8·128 = 1464. A matrix product adds at most 182 products, the largest entry of the A_i[s] is 6270, and 2‖H‖B + 1 has 3470 bits. The product of the 158 largest primes below 2²² exceeds it by a factor 81. For each prime there are 3278 residues: ν, h, and 26 elements for each of 126 two-site matrices. With tan(φ/2) = 17/200 the bound is e(7/8) ≤ −349673857/500000000 = −0.699347714, without rotations −171369669/250000000 = −0.685478676.

*Stored residues.* A bound is certified by a run that computes all residues itself (mode `all`). Residues can also be read from a file. The program then tests the reconstructed integers: 0 < ν ≤ B′, |h| ≤ ‖H‖ν, |x| ≤ ν for every two-site element x, and trace ν for every two-site matrix. Here B′ is a second upper bound of ν, smaller than B. It is computed as follows. Let L_i be the matrix of overlaps of the left part of the state up to site i. If L_{i−1} ≤ diag(d) as a quadratic form, then L_i = Σ_s A_i[s]^T L_{i−1} A_i[s] ≤ M := Σ_s A_i[s]^T diag(d) A_i[s] 
[... 1959 characters omitted ...]
), b = ⟨ij⟩ ⊂ C,

with Σ_b w_b = 2, Σ_i u_i = 1, Σ_b v_b = 0 and μ = Σ_i μ_i. If h ≥ λ on the Fock space of C, then e(n) ≥ λ + μ n for every n.
r_1.25.npz: mu=5/4 lambda=6.505382; 7 blocks, 440 squares, 909 multipliers, 1852748 monomials, 106066 independent; r_1=-5.053196839 sum|r_m|b_m=1.037e-03; e - lambda F >= -1.33548513 + 4.249999 (n - 7
r_1.75.npz: mu=7/4 lambda=6.505382; 8 blocks, 439 squares, 905 multipliers, 1852751 monomials, 106066 independent; r_1=-4.589765293 sum|r_m|b_m=9.255e-04; e - lambda F >= -1.30944190 + 3.749999 (n - 7
r_2.25.npz: mu=9/4 lambda=6.505382; 8 blocks, 434 squares, 896 multipliers, 1852751 monomials, 106066 independent; r_1=-4.121752430 sum|r_m|b_m=7.911e-04; e - lambda F >= -1.27879429 + 3.249999 (n - 7
h3/release/energy/check_upper_exact.py:8:So psi has exactly these electron numbers, and nu = <psi|psi>, h = <psi|H|psi> are integers.  Result: e(N/L) <= h/(nu L) (proof_energy_bounds.md, Theorem 1).
h3/release/energy/check_upper_exact.py:13:With p q: the product state is dressed with the two-site rotation tan(phi/2) = p/q on every cut bond (x,Ly-1)-(x,0) (proof_energy_bounds.md, Theorem 1b).
h3/release/energy/margins.py:1:# sizes that the exactness proof of check_upper_exact.py uses, for one file, with integers of arbitrary size where the program uses int64.   margins.py state.npz
~~~~

### 2026-12-23T14:18:30Z output

~~~~
91:| e(7/8) ≤ −0.699347714, complete | `python check_upper_exact_par.py x324_C60
~~~~

### 2026-12-23T14:18:35Z tool call: Bash (Take over the energy proof, check its references, wait for case (a))

~~~~
cd WORK/; cp h13/release2/proof.md h3/release/energy/proof_energy_bounds.md; grep -n "^#\|^\*\*Theorem\|^\*\*Lemma" h3/release/energy/proof_energy_bounds.md | cut -c1-140; grep -n "gates4\|proof\.md\|README" h3/release/energy/proof_energy_bounds.md | cut -c1-200; grep -n "Lemma 0\|energy-bound note\|Theorem 1b\|2\.2" h3/est/proof_template.md | cut -c1-240; for i in $(seq 100); do grep -q "exit code" h3/logs/release_check_a.log && break; sleep 1; done; date; grep "mu in\|VERD\|exit" h3/logs/release_check_a.log; free -g | sed -n 2p
~~~~

### 2026-12-23T14:20:17Z output

~~~~
1:# Certified bounds on e(7/8) of the square-lattice Hubbard model at U = 8: statements and proofs
3:## 1. Conventions
9:**Lemma 0.** The limit exists. It equals inf E(Λ,N)/|Λ| over open rectangles with N = n|Λ|. It is unchanged if Λ_k is a torus (periodic bo
30:## 2. Upper bound
32:**Theorem 1.** Let ψ be any state of an open L_x × L_y rectangle with N = (7/8) L_x L_y electrons. Then e(7/8) ≤ ⟨ψ|H|ψ⟩ / (⟨ψ|ψ⟩ L_x L_y
46:### 2.1 Gates on the seams
56:**Theorem 1b.** e(n) ≤ (E_ψ + Δ)/(L_xL_y), where n = N/(L_xL_y), E_ψ = ⟨ψ|H|ψ⟩ and Δ is the sum over x of
74:### 2.2 An upper bound in exact arithmetic
90:**Lemma 1c.** Let P be the product of all primes and V = ‖H‖B′. Let the stored residues be wrong only for primes with product Q. If P/Q >
98:## 3. Lower bound from an open cluster
100:**Theorem 2.** Let h be an operator on the open cluster C = {0..L_x−1}×{0..L_y−1},
118:## 4. Lower bound from sums of squares on the infinite lattice
128:**Theorem 3.** Let O_1..O_m be polynomials in fermion operators, G₀ a subgroup of D4 with a real character χ = ±1, and R a real matrix. 
72:`proof_gates4.md` extends Theorem 1b to general orthogonal gates on four sites, two on each side of a cut, for L_y = 4. This gives the best upper bound here.
8:- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open recta
46:(2.2) ω(h_0) = lim E(Λ_{L_j},N_{L_j})/L_j² = e(7/8), where h_x = −Σ_{σ}Σ_{e=(1,0),(0,1)}(c†_{xσ}c_{x+e,σ}+h.c.) + U n_{x↑}n_{x↓},
59:(3.1) e(φ) − μn(φ) ≥ G for every translation-invariant state φ, and ω attains equality by (2.1), (2.2).
177:Energy bounds used as input. The program does not prove them; it tests only that they are consistent. They are proved in the energy-bound note.
Wed Dec 23 09:20:17 EST 2026
Mem:              50          41           1          10          18           9
~~~~

### 2026-12-23T14:20:27Z tool call: Bash (Update templates and log for the revised energy program)

~~~~
cd WORK/h3; python3 - <<'E'
p='est/README_release.md'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R("(Theorems 1 and 1b with Section 2.2 for the upper bounds, the sum-of-squares section for the lower bound; the programs lie directly in `energy/`, not in subfolders as named there; that text also covers bounds that are not used here)","(Theorems 1 and 1b with Section 2.2 for the upper bounds, Theorem 3 for the lower bound). That text comes from a larger package: the programs lie directly in `energy/`, not in subfolders as named there, and it also describes bounds and files that are not used here")
open(p,'w').write(s)
p='est/proof_template.md'; s=open(p).read()
R("They are proved in the energy-bound note.","The exact ones are proved in the energy-bound note, `energy/proof_energy_bounds.md`, and the files in `energy/` certify them.")
open(p,'w').write(s)
p='log.md'; s=open(p).read()
i=s.index('21. **Not done**')
s=s[:i]+'''21. **Gap in the combination of stored residues** (found in review): the first version of the parallel program printed ACCEPTED also for a forged residue file. With all energy residues doubled it gave −1.3848. The number −0.699347714 was not affected: its residues had been computed by the program, and 8 primes were recomputed with separate code, all 3278 residues each. The revised program tests the sizes of the reconstructed integers, and it accepts only a run that computes every residue itself (mode `all`). The combination of stored residues now says that it is not a certificate and ends with exit code 3.
22'''+s[i+2:]
open(p,'w').write(s)
E
cp log.md release/log.md; cat est/final_docs.sh | cut -c1-260; tail -3 log.md | cut -c1-150
~~~~

### 2026-12-23T14:20:28Z output

~~~~
# check_output.txt: every part names the version of the program that produced it.   final_docs.sh  (needs logs of the full runs b and a, and tg.log)
P=python; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; cd WORK/h3/release
o=../logs/co.txt; : > $o; v=$(sha256sum check_ceiling.py | cut -c1-64); si(){ sha256sum $1 | cut -c1-64; }
echo "Output of the checker and of the tests.  All parts were produced by check_ceiling.py with SHA-256" >> $o; echo "$v" >> $o
h(){ echo >> $o; echo "=== $2" >> $o; echo "\$ $1" >> $o; }
full(){ # case, inputs, suffix
  if [ -f ../logs/release_check_$3.log ] && grep -q "exit code" ../logs/release_check_$3.log; then
    [ "$(sed -n 1p ../logs/release_sha_$3.log | cut -c1-64)" = "$v" ] && [ "$(sed -n 2p ../logs/release_sha_$3.log | cut -c1-64)" = "$(si $2)" ] || { echo "STALE $3"; exit 1; }
    h "python check_ceiling.py $2" "Full check, case ($1); $2 has SHA-256 $(si $2)"; cat ../logs/release_check_$3.log >> $o; grep "Elapsed\|Maximum" ../logs/release_time_$3.log >> $o
  else h "python check_ceiling.py $2" "Full check, case ($1): not finished yet"; fi; }
full a inputs_exact.json a; full b inputs.json b
h "python check_ceiling.py inputs_seam.json --lines lines.json" "Case (c): evaluation of the inequalities saved by a full run (same certificates)"; $P check_ceiling.py inputs_seam.json --lines lines.json >> $o; echo "exit code $?" >> $o
h "python tests/test_average.py inputs_exact.json lines.json" "Density average as a linear program, case (a)"; $P tests/test_average.py inputs_exact.json lines.json >> $o
if [ "$(cat ../logs/tg.sha 2>/dev/null)" = "$v" ]; then h "python tests/test_gauss.py cert/a_1.25.npz cert/a_1.75.npz cert/a_1.25_1.75.npz" "Quasi-free paired states"; cat ../logs/tg.log >> $o; else h "python tests/test_gauss.py ..." "Quasi-free paired states:
h "python tests/test_final.py" "Incomplete, contradictory and forged input"; $P tests/test_final.py >> $o 2>&1
h "python tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz" "Damaged and forged certificates"; $P tests/test_reject.py tests/small/a_1.25.npz tests/small/a_1.75.npz tests/small/a_1.25_1.75.npz >> $o 2>&1
h "cd energy; python check_sos.py sos_cert.npz" "Energy inputs of case (a): lower bound at density 7/8"; cat ../logs/sos.log >> $o
h "python check_upper_exact.py n1.npz 9 100;  python check_upper_exact.py n1-2.npz 7 100" "Energy inputs of case (a): densities 1 and 1/2 (long integers cut)"; grep -v "integers, largest" energy/output_densities.txt >> $o
h "python check_upper_exact_par.py x324_C600_12.npz 17 200 residues" "Energy inputs of case (a): density 7/8, combination of the stored residues (long integers cut)"; cat ../logs/par.log >> $o
h "python recompute_prime.py x324_C600_12.npz 17 200 residues PRIME" "Energy inputs of case (a): recomputed residue files"; cat ../logs/primes.log >> $o
h "python margins.py x324_C600_12.npz" "Energy inputs of case (a): sizes that the exactness proof limits"; cat ../logs/margins.log >> $o
sed -E 's#/tmp/[^ ,]*/##g' $o > check_output.txt; rm -rf __pycache__ tests/__pycache__ search/__pycache__; grep -n "PASS\|FAIL\|WRONG\|^VERDICT: ACC\|largest\|===" check_output.txt; grep -c "/home\|USER" check_output.txt
    - The residues of 4193869, 4192607, 4193807, 4194301 and 4191857 were computed a second time with the functions of the original program: equal. Fo
21. **Gap in the combination of stored residues** (found in review): the first version of the parallel program printed ACCEPTED also for a forged resi
22. **Not done**: a larger operator set. With the present set and energies the ceiling is limited near μ = 1.5. A lower ceiling needs a better upper b
~~~~

### 2026-12-23T14:20:40Z tool call: Bash (Adapt the output collection, compare residue files, queue a verify run)

~~~~
cd WORK/h3; python3 - <<'E'
p='est/final_docs.sh'; s=open(p).read()
i=s.index('h "python check_upper_exact.py n1.npz'); j=s.index('h "python margins.py')
s=s[:i]+'''h "python check_upper_exact.py n1.npz 9 100;  python check_upper_exact.py n1-2.npz 7 100" "Energy inputs of case (a): densities 1 and 1/2 (long integers cut).  After these runs two references to the proof in the comments of the program were changed, nothing else"; grep -v "integers, largest" energy/output_densities.txt >> $o
c="python check_upper_exact_par.py x324_C600_int.npz 17 200 all 4"; t="Energy inputs of case (a): density 7/8, complete computation (long integers cut)"
if grep -q ACCEPTED ../logs/all.log 2>/dev/null; then h "$c" "$t"; cut -c1-400 ../logs/all.log >> $o; else h "$c" "$t: not finished yet"; fi
h "python check_upper_exact_par.py x324_C600_int.npz 17 200 combine x324_C600_int_residues.npz" "Energy inputs of case (a): density 7/8, stored residues; not a certificate (long integers cut)"; cut -c1-400 ../logs/par.log >> $o
h "python check_upper_exact_par.py x324_C600_int.npz 17 200 verify x324_C600_int_residues.npz 1 random:2" "Energy inputs of case (a): density 7/8, two random primes recomputed (long integers cut)"; cut -c1-400 ../logs/verify.log >> $o
'''+s[j:].replace('x324_C600_12.npz','x324_C600_int.npz'); open(p,'w').write(s)
E
bash -n est/final_docs.sh && echo syntax ok
python - <<'E'
import numpy as np,json,glob
z=np.load('release/energy/x324_C600_int_residues.npz',allow_pickle=False)
for k in z.files: print(k,z[k].shape,z[k].dtype,str(z[k])[:70].replace('\n',' '))
[line removed: private text]
E
sed -i 's/x324_C600_12/x324_C600_int/' logs/margins.log; grep -n "x324" logs/margins.log release/energy/margins.py; cat > jobs/54.sh <<'E'
export PYTHONDONTWRITEBYTECODE=1
cd release/energy; $PY check_upper_exact_par.py x324_C600_int.npz 17 200 verify x324_C600_int_residues.npz 1 random:2 > ../../logs/verify.log 2>&1; echo "exit code $?" >> ../../logs/verify.log; cd ../..
E
date; tail -1 logs/release_check_a.log | cut -c1-120
~~~~

### 2026-12-23T14:20:41Z output

~~~~
syntax ok
tag (259,) uint8 [123  34  97 114 105 116 104 109 101 116 105  99  34  58  32  34 114 1
primes (158,) int32 [4194301 4194287 4194277 4194271 4194247 4194217 4194199 4194191 41941
residues (158, 3278) int32 [[1190263  613133 2096399 ... 2658382 2658382 2127372]  [3688332 37389
<class 'dict'> ['prime', 'tag', 'residues'] {'prime': '4194301', 'tag': "['35f19ed177f2c44cbe21c47e81b0d25dc371d05c65f2ba64d00a35dbb2", 'residues': '[1190263, 613133, 2096399, 656508, 1119661, 656508, 1119661,'}
Wed Dec 23 09:20:41 EST 2026
r_0.25_0.75.npz: middle of [1/4,3/4] lambda=6.505382; 8 blocks, 439 squares, 358 multipliers, 1852751 monomials, 106066
~~~~

### 2026-12-23T14:20:44Z tool call: Bash (Compare residues and wait for case (a))

~~~~
cd WORK/h3; python - <<'E'
import numpy as np,json
[line removed: private text]
E
for i in $(seq 160); do grep -q "exit code" logs/release_check_a.log && break; sleep 1; done; date; grep -c mu logs/release_check_a.log; grep "mu in\|VERD\|exit" logs/release_check_a.log
~~~~

### 2026-12-23T14:23:28Z output

~~~~
all equal to my residue files: True 158
Wed Dec 23 09:23:28 EST 2026
31
~~~~

### 2026-12-23T14:23:31Z tool call: Bash (Wait for the verdict of case (a))

~~~~
cd WORK/h3; for i in $(seq 172); do grep -q "exit code" logs/release_check_a.log && break; sleep 1; done; date; grep -c mu logs/release_check_a.log; grep "mu in\|VERD\|exit" logs/release_check_a.log; free -g | sed -n 2p
~~~~

### 2026-12-23T14:26:26Z output

~~~~
Wed Dec 23 09:26:26 EST 2026
38
mu in [0.3029,0.7500]: 3 families; A <= 0.23515 if all components have density 7/8, A <= 0.24262 in general
mu in [0.7500,1.2500]: 3 families; A <= 0.24655 if all components have density 7/8, A <= 0.24831 in general
mu in [1.2500,1.7500]: 3 families; A <= 0.24804 if all components have density 7/8, A <= 0.24861 in general
mu in [1.7500,2.2500]: 3 families; A <= 0.24618 if all components have density 7/8, A <= 0.24648 in general
mu in [2.2500,2.9782]: 3 families; A <= 0.21239 if all components have density 7/8, A <= 0.21239 in general
VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24862 for all ground states at density 7/8, U=8, given these energy bounds
Mem:              50          40           2          10          18          10
~~~~

### 2026-12-23T14:26:31Z tool call: Bash (Fill the documents and build the output file)

~~~~
cd WORK/h3; sleep 8; tail -1 logs/release_check_a.log; grep "Elapsed\|Maximum" logs/release_time_a.log logs/release_time_b.log; cmp logs/lines_a.json release/lines.json && echo "lines identical"; grep -n "ALLTIME\|PY=" est/fill.py runner.sh | head; sed -i "s/@ALLTIME@/about 1 h with 4 processes (3.7 core-hours)/" est/README_release.md; python3 est/fill.py 0.24469 0.24862 0.24862 −0.699347714 37 "" ""; grep -n "@" release/README.md release/proof.md | head; bash est/final_docs.sh; python3 est/check_docs.py | tail -15; du -sm release; find release -name "__pycache__" -o -name "tmp*"; grep -rlI "/home\|USER\|scratchpad\|openrsi\|440291758074" release | head
~~~~

### 2026-12-23T14:29:25Z output

~~~~
exit code 0
logs/release_time_a.log:	Elapsed (wall clock) time (h:mm:ss or m:ss): 35:10.74
logs/release_time_a.log:	Maximum resident set size (kbytes): 1467088
logs/release_time_b.log:	Elapsed (wall clock) time (h:mm:ss or m:ss): 36:24.73
logs/release_time_b.log:	Maximum resident set size (kbytes): 1468184
lines identical
runner.sh:4:export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$PWD/sdp PY=python
4:=== Full check, case (a); inputs_exact.json has SHA-256 827a7658a993f12c32ac48360ac60aef42dea2ad4cf13bc91e10e562c3735a8d
46:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24862 for all ground states at density 7/8, U=8, given these energy bounds
51:=== Full check, case (b); inputs.json has SHA-256 eb177e213211d0a96e75806f1ef041af1148c131a2919f144bfa49422f2fb1ee
93:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24469 for all ground states at density 7/8, U=8, given these energy bounds
98:=== Case (c): evaluation of the inequalities saved by a full run (same certificates)
109:=== Density average as a linear program, case (a)
111:mu 0.3029: A at density 7/8 0.13152, largest average 0.18287, densities [0.     0.9813]
112:mu 0.3363: A at density 7/8 0.14174, largest average 0.18616, densities [0.     0.9853]
113:mu 0.3697: A at density 7/8 0.15163, largest average 0.18933, densities [0.     0.9893]
114:mu 0.4032: A at density 7/8 0.16120, largest average 0.19239, densities [0.     0.9933]
115:mu 0.4366: A at density 7/8 0.17045, largest average 0.19533, densities [0.     0.9973]
116:mu 0.4701: A at density 7/8 0.17938, largest average 0.19928, densities [0.8132 1.0013]
117:mu 0.5035: A at density 7/8 0.18799, largest average 0.20566, densities [0.8152 1.0053]
118:mu 0.5369: A at density 7/8 0.19627, largest average 0.21189, densities [0.817  1.0093]
119:mu 0.5704: A at density 7/8 0.20423, largest average 0.21801, densities [0.8188 1.0133]
120:mu 0.6038: A at density 7/8 0.21187, largest average 0.22425, densities [0.8202 1.0187]
121:mu 0.6373: A at density 7/8 0.21918, largest average 0.23003, densities [0.8215 1.0227]
122:mu 0.6707: A at density 7/8 0.22618, largest average 0.23564, densities [0.8227 1.0267]
123:mu 0.7042: A at density 7/8 0.23285, largest average 0.24129, densities [0.8235 1.032 ]
124:mu 0.7376: A at density 7/8 0.23490, largest average 0.24226, densities [0.824  1.0333]
125:mu 0.7710: A at density 7/8 0.23617, largest average 0.24291, densities [0.825 1.036]
126:mu 0.8045: A at density 7/8 0.23770, largest average 0.24382, densities [0.827  1.0387]
127:mu 0.8379: A at density 7/8 0.23910, largest average 0.24463, densities [0.8288 1.0413]
128:mu 0.8714: A at density 7/8 0.24039, largest average 
[... 6767 characters omitted ...]
med, largest entry 6270, 3278 integers, 158 primes from 4194301 to 4191857
356:=== Energy inputs of case (a): density 7/8, two random primes recomputed (long integers cut)
358:32x4 open cluster, N_up = N_dn = 56, U=8: at most 182 products summed, largest entry 6270, 3278 integers, 158 primes from 4194301 to 4191857
362:=== Energy inputs of case (a): sizes that the exactness proof limits
364:sites 128 bonds 220 | largest number of products summed in a matrix product 182 (limit 1000)
365:largest entry of A_i[s] 6270 = 2^12.61 (limit 2^21-1)
366:largest partial sum in G_i = 2^31.22 (limit 2^53)
367:largest absolute row sum of G_i = 2^27.47 (int64 limit 2^63), margin factor 4.95e+10
0
inputs [['7/8', '-0.708408785'], ['1', '-0.480266022'], ['15/16', '-0.588554295'], ['13/16', '-0.784791268'], ['3/4', '-0.868774470'], ['1/2', '-0.966147961']] -0.85250429 3 [11, 11, 11]
   release/README.md []
   release/proof.md []
inputs_seam [['7/8', '-0.699353774'], ['1', '-0.480266022'], ['15/16', '-0.588554295'], ['13/16', '-0.784791268'], ['3/4', '-0.868774470'], ['1/2', '-0.966147961']] -0.85250429 3 [11, 11, 11]
   release/README.md []
   release/proof.md []
inputs_exact [['7/8', '-0.699347714'], ['1', '-0.480223122'], ['1/2', '-0.966073221']] -0.85250429 3 [11, 11, 11]
   release/README.md []
   release/proof.md []
35	release
~~~~

### 2026-12-23T14:29:32Z tool call: Bash (Record program versions in the output file and wait for the verify run)

~~~~
cd WORK/h3; python3 - <<'E'
p='est/final_docs.sh'; s=open(p).read()
a='echo "Output of the checker and of the tests.  All parts were produced by check_ceiling.py with SHA-256" >> $o; echo "$v" >> $o'
assert a in s
s=s.replace(a,'''echo "Output of the checker, the tests and the energy programs.  Versions (SHA-256):" >> $o; echo "$v  check_ceiling.py (all full checks and tests of the ceiling)" >> $o
for f in check_sos.py check_upper_exact.py check_upper_exact_par.py; do echo "$(si energy/$f)  energy/$f" >> $o; done''')
s=s.replace('nothing else"; grep','nothing else (SHA-256 of the version that ran: '+__import__('hashlib').sha256(open('exact_up/check_upper_exact.py','rb').read()).hexdigest()+')"; grep')
open(p,'w').write(s)
E
sed -n 85,100p release/README.md; for i in $(seq 160); do grep -q "exit code" logs/verify.log && break; sleep 1; done; cut -c1-250 logs/verify.log; date
~~~~

### 2026-12-23T14:31:29Z output

~~~~
| bound | command | time |
|---|---|---|
| e(7/8) ≥ −0.85250429 | `python check_sos.py sos_cert.npz` | 40 s |
| e(1) ≤ −0.480223122 | `python check_upper_exact.py n1.npz 9 100` | 24 min |
| e(1/2) ≤ −0.966073221 | `python check_upper_exact.py n1-2.npz 7 100` | 18 min |
| e(7/8) ≤ −0.699347714, complete | `python check_upper_exact_par.py x324_C600_int.npz 17 200 all 4` | about 1 h with 4 processes (3.7 core-hours) |
| the same from stored residues, no certificate | `python check_upper_exact_par.py x324_C600_int.npz 17 200 combine x324_C600_int_residues.npz` | 10 s |
| comparison of k random primes with the stored residues | `python check_upper_exact_par.py x324_C600_int.npz 17 200 verify x324_C600_int_residues.npz 1 random:k` | about 90 s per prime |

- The two numbers after the file are p and q of the rotation angle, tan(φ/2) = p/q. The number after `all` or after the residue file in `verify` is the number of processes.
- `x324_C600_int.npz` is a matrix product state with integer entries on an open 32×4 cluster with 112 electrons. Its norm and energy are integers. They are computed modulo 158 primes and reconstructed.
- **Only `all` certifies the bound**: it computes every residue itself, prints ACCEPTED and ends with exit code 0. One core needs about 3.7 hours for all primes.
- `combine` and `verify` print what the stored residues give, say that this is not certified by the run, and end with exit code 3 (1 if something is wrong). After the reconstruction the sizes of all integers are tested; this detects arbitrary errors in up to 11 primes, but not a file that was forged for all primes. `verify` recomputes primes of your choice, for example `4193869,4192607`, or `random:k`.
- `margins.py` prints the sizes that the exactness proof limits, `make_exact.py` made the integer states from states in floating point.

32x4 open cluster, N_up = N_dn = 56, U=8: at most 182 products summed, largest entry 6270, 3278 integers, 158 primes from 4194301 to 4191857
2|H|B+1 has 3470 bits, the product of the primes is larger by the factor 81.3; B' has 3204 bits; wrong residues for up to 11 primes are always detected
prime 4192519: all 3278 residues recomputed, equal to the stored ones, t=137 s
prime 4192381: all 3278 residues recomputed, equal to the stored ones, t=292 s
<psi|psi> has 3073 bits; energy per site without rotations -0.6854786761861014, with tan(phi/2) = 17/200 -0.6993477145482395; t=295 s
if the residues of <psi|psi> are right, wrong residues of the other integers are detected for up to 17 primes
RECOMPUTED IN THIS RUN: 2 of 158 primes, equal to the stored residues; 156 primes not recomputed
a file that gives a wrong number and passes the tests is wrong for at least 12 primes; a random selection of 2 finds it with probability >= 0.1466
STORED RESIDUES, 2 OF 158 PRIMES RECOMPUTED BY THIS RUN: they give -0.685478676 without rotations and -0.699347714 with rotations for the upper bound of e(7/8); not certified by this run
{"valid": false, "certified_by_this_run": false, "primes_recomputed": 2, "from_stored_residues": "-349673857/500000000", "from_stored_residues_float": -0.699347714, "from_stored_residues_plain": "-171369669/250000000", "n": "7/8", "U": 8, "cluster": 
exit code 3
Wed Dec 23 09:31:29 EST 2026
~~~~

### 2026-12-23T14:31:34Z tool call: Bash (Finalize the documents, stop my runner and clean up)

~~~~
[line removed: private text]
~~~~

### 2026-12-23T14:31:34Z tool call: ToolSearch

~~~~
{
 "query": "select:SendMessage"
}
~~~~

### 2026-12-23T14:34:36Z output

~~~~
Command did not complete within its 179s timeout and was moved to the background (ID: ba07x5wq7). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains PKG; directory changes made by the backgrounded command do not apply to subsequent commands.
~~~~

### 2026-12-23T14:34:36Z output

~~~~
[output withheld: it contains files of a private repository, notes or texts of papers]
~~~~

### 2026-12-23T14:34:40Z tool call: Bash (Check progress of the document build)

~~~~
cat SCRATCH ps -eo pid,etimes,args | grep "final_docs\|tests/test" | grep -v grep | cut -c1-120; uptime; sleep 100; cat SCRATCH
~~~~

### 2026-12-23T14:36:21Z output

~~~~
49:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24862 for all ground states at density 7/8, U=8, given these energy bounds
96:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24469 for all ground states at density 7/8, U=8, given these energy bounds
217:PASS
244:PASS
323:PASS
344:=== Energy inputs of case (a): density 7/8, complete computation (long integers cut): not finished yet
0
Output of the checker, the tests and the energy programs.  Versions (SHA-256):
232f1cb693b15bea23330d2775707b5f66d3690c26fbe01c8eff673d8bf76784  check_ceiling.py (all full checks and tests of the ceiling)
9a8ab212cce931b7e253cc117f04ba6eff2416aaa37f9617894c7d27bee503ab  energy/check_sos.py
44425705e7afd7eacc80834d7a9acd3116c5e7e5f6571df572e59930ce16f5e3  energy/check_upper_exact.py
6b5815868cfa0d107f1e5ff2b4959b6c8cb30a710795b417cf9be2c80fbb1b52  energy/check_upper_exact_par.py

=== Full check, case (a); inputs_exact.json has SHA-256 827a7658a993f12c32ac48360ac60aef42dea2ad4cf13bc91e10e562c3735a8d
$ python check_ceiling.py inputs_exact.json
124	.
5:**A ≤ 0.24862.** Every number that enters this statement is checked in exact integer or rational arithmetic: the certificates, the lower and upper bounds on the energy, and the final evaluation.
9:| (a) | **A ≤ 0.24862** | everything exact |
10:| (b) | A ≤ 0.24469 | certificates exact; upper bounds of the energies in double precision with a proved bound of the rounding error |
11:| (c) | A ≤ 0.24862 | as (b), with the trial state of (a) for e(7/8) |
68:Python 3 with NumPy and Numba (SciPy for `test_average.py`). One core, 2 GB. A full check takes about 36 minutes.
 
 
300 .
380 ..
8705 README.md
700 cert
26445 check_ceiling.py
42713 check_output.txt
300 energy
1272 inputs.json
1157 inputs_exact.json
1272 inputs_seam.json
5215 lines.json
10101 log.md
21982 proof.md
260 search
140 tests
 
 
 
300 .
300 ..
16066 check_sos.py
12864 check_upper_exact.py
21132 check_upper_exact_par.py
994 make_exact.py
1816 margins.py
1496755 n1-2.npz
731496 n1.npz
1173 output_densities.txt
23591 proof_energy_bounds.md
714313 sos_cert.npz
7541407 x324_C600_int.npz
1136154 x324_C600_int_residues.npz
7559 x324_C600_int_result.json

[exited with code 0]
 09:34:40 up 18 days, 20:30, 11 users,  load average: 17.60, 17.59, 17.40
49:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24862 for all ground states at density 7/8, U=8, given these energy bounds
96:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24469 for all ground states at density 7/8, U=8, given these energy bounds
217:PASS
244:PASS
323:PASS
344:=== Energy inputs of case (a): density 7/8, complete computation (long integers cut): not finished yet
0
Output of the che
[... 451 characters omitted ...]
r_exact_par.py

=== Full check, case (a); inputs_exact.json has SHA-256 827a7658a993f12c32ac48360ac60aef42dea2ad4cf13bc91e10e562c3735a8d
$ python check_ceiling.py inputs_exact.json
124	.
5:**A ≤ 0.24862.** Every number that enters this statement is checked in exact integer or rational arithmetic: the certificates, the lower and upper bounds on the energy, and the final evaluation.
9:| (a) | **A ≤ 0.24862** | everything exact |
10:| (b) | A ≤ 0.24469 | certificates exact; upper bounds of the energies in double precision with a proved bound of the rounding error |
11:| (c) | A ≤ 0.24862 | as (b), with the trial state of (a) for e(7/8) |
68:Python 3 with NumPy and Numba (SciPy for `test_average.py`). One core, 2 GB. A full check takes about 36 minutes.
 
 
300 .
380 ..
8705 README.md
700 cert
26445 check_ceiling.py
42713 check_output.txt
300 energy
1272 inputs.json
1157 inputs_exact.json
1272 inputs_seam.json
5215 lines.json
10101 log.md
21982 proof.md
260 search
140 tests
 
 
 
300 .
300 ..
16066 check_sos.py
12864 check_upper_exact.py
21132 check_upper_exact_par.py
994 make_exact.py
1816 margins.py
1496755 n1-2.npz
731496 n1.npz
1173 output_densities.txt
23591 proof_energy_bounds.md
714313 sos_cert.npz
7541407 x324_C600_int.npz
1136154 x324_C600_int_residues.npz
7559 x324_C600_int_result.json

[exited with code 0]
~~~~

### 2026-12-23T14:36:32Z tool call: SendMessage

~~~~
H3: the full run of (a) is accepted: A <= 0.24862, exit code 0, 33 certificates, 35 minutes. The release is complete except for the output of your `all` run.

**The two full runs**
| case | result | input file, SHA-256 starts with |
|---|---|---|
| (a), every energy exact | A <= 0.24862 | inputs_exact.json, 827a7658 |
| (b), energies in double precision with a proved rounding bound | A <= 0.24469 | inputs.json, eb177e21 |

Both ran with check_ceiling.py 232f1cb6. The saved inequalities of the two runs are identical. Case (c), 0.24862, is a re-evaluation of these inequalities, not a full run of its own.

**Changed in hub/h3/release/**
- README.md and proof.md: (a) is the headline, (b) is the second row with its reservation. The assumptions table in proof.md has the new energy and names energy/ as the place of the energy proofs.
- energy/: your revised program, state, residues and result file; the files for densities 1 and 1/2; the lower-bound certificate with its program; proof_energy_bounds.md, copied from h13/release2 with Lemma 1c. The old program, the JSON files and recompute_prime.py are gone. The README says that only `all` certifies the bound.
- check_output.txt: filled, with the SHA-256 of every program. test_gauss, test_final and test_reject pass with the final version.
- Your `combine` ran here in 11 s, exit code 3. `verify` with 2 random primes found both equal, exit code 3. The stored residues equal my 158 files.
- check_upper_exact.py: two comment references now point to proof_energy_bounds.md. The outputs for densities 1 and 1/2 come from the version before that change; check_output.txt gives its SHA-256.
- log.md: the stopped workers with the three primes, and the gap in the combination program.
- tests/test_reject.py now puts its temporary folder outside the package; the leftover folder and __pycache__ are deleted.
- check_ceiling.py and cert/ are unchanged. The package has 35 MB.

**Still open:** the section "complete computation" in check_output.txt says "not finished yet". When your run ends, send me the path of its output, or copy it to hub/h3/logs/all.log and run `bash hub/h3/est/final_docs.sh` (about 3 minutes).

My runner services are stopped, and I hold no cores.
~~~~

### 2026-12-23T14:36:36Z tool call: Bash (Test the package from a clean copy as an outside reader would)

~~~~
D=WORK/h3/try; rm -rf $D; mkdir $D; cp -r WORK/h3/release $D/p; cd $D/p; P=python; export OMP_NUM_THREADS=1; $P check_ceiling.py inputs_seam.json --lines lines.json | tail -2 | cut -c1-200; echo "exit ${PIPESTATUS[0]}"; cd energy; $P check_sos.py sos_cert.npz | tail -2 | cut -c1-120; $P check_upper_exact_par.py x324_C600_int.npz 17 200 combine x324_C600_int_residues.npz | tail -2 | cut -c1-160; $P margins.py x324_C600_int.npz | head -2; cd ..; grep -o '`[a-zA-Z_/.0-9-]*\.\(py\|json\|npz\|md\|txt\|cpp\)`' README.md proof.md log.md | sort -u | while IFS=: read f x; do n=$(echo $x | tr -d '`'); [ -e $n ] || [ -e energy/$n ] || [ -e search/$n ] || [ -e tests/$n ] || echo "missing: $f $n"; done; sed -n 1,12p proof.md | cut -c1-400; cd /tmp; rm -rf $D
~~~~

### 2026-12-23T14:36:36Z output

~~~~
{"success":true,"message":"Message queued for the main conversation's next turn."}
~~~~

### 2026-12-23T14:37:47Z output

~~~~
mu in [2.2500,2.9779]: 3 families; A <= 0.21237 if all components have density 7/8, A <= 0.21237 in general
VERDICT: NOT A CHECK.  No certificate was read.  If this program wrote lines.json (--save), these energies give A <= 0.24862
exit 2
ACCEPTED: e(7/8) >= -0.85250429 at U=8
{"valid": true, "n": "7/8", "U": 8, "e_lower": "-85250429/100000000", "e_lower_float": -0.85250429}
COMBINED FROM STORED RESIDUES, NOT RECOMPUTED BY THIS RUN: they give -0.685478676 without rotations and -0.699347714 with rotations for the upper bound of e(7/8
{"valid": false, "certified_by_this_run": false, "primes_recomputed": 0, "from_stored_residues": "-349673857/500000000", "from_stored_residues_float": -0.699347
sites 128 bonds 220 | largest number of products summed in a matrix product 182 (limit 1000)
largest entry of A_i[s] 6270 = 2^12.61 (limit 2^21-1)
# A ceiling on uniform d-wave pair order in the ground states of the square-lattice Hubbard model: statement and proof

## 1. Conventions and statement

- Λ_L = (Z/L)², H_L = −Σ_{⟨xy⟩,σ}(c†_{xσ}c_{yσ} + h.c.) + U Σ_x n_{x↑}n_{x↓}, U = 8. No chemical potential is included in H_L.
- Δ_x = (4√2)⁻¹ Σ_e η_e (c_{x↑}c_{x+e↓} − c_{x↓}c_{x+e↑}), e over the four neighbours, η = +1 (horizontal), −1 (vertical). P_L(ψ) = L⁻⁴ Σ_{x,y} ⟨Δ_x†Δ_y⟩_ψ.
- For every L let S_L be the set of all ground states of H_L (vectors or density matrices, any S_z, any momentum) with N_L electrons, N_L/L² → 7/8. A = 2 limsup_L sup_{ψ∈S_L} P_L(ψ)^{1/2}.
- e(n), 0 ≤ n ≤ 2: ground-state energy per site at density n in the thermodynamic limit (ground state at fixed N first, then volume). The limit exists, is the same for open rectangles and tori, and e(n) = inf E(Λ,n|Λ|)/|Λ| over open rectangles Λ with n|Λ| integer (Lemma 0 of the energy-bound note, `energy/proof_energy_bounds.md`; for n > 1 use E(Λ,2|Λ|−N) = E(Λ,N) + U(|Λ|−N)).
- [N,M] = q(M)M for a monomial M with q(M) = (number of c†) − (number of c).

**Theorem 1.** At U = 8 and density 7/8, for all ground states:
~~~~

### 2026-12-23T14:37:49Z tool call: Bash (Wait for the energy run output)

~~~~
sleep 176; date
~~~~

### 2026-12-23T14:37:50Z tool call: Bash (Wait and look for the energy run)

~~~~
sleep 176; date; ls WORK/h3/logs/all.log 2>&1 | tail -1; ps -eo pid,etimes,args | grep "check_upper_exact_par" | grep -v grep | head -2 | cut -c1-200
~~~~

### 2026-12-23T14:40:47Z output

~~~~
Wed Dec 23 09:40:46 EST 2026
~~~~

### 2026-12-23T14:43:43Z output

~~~~
Wed Dec 23 09:43:43 EST 2026
ls: cannot access 'WORK/h3/logs/all.log': No such file or directory
[row withheld: process or commit list]
~~~~

### 2026-12-23T14:43:47Z tool call: Bash (Wait for the coordinator's energy run (read only))

~~~~
ls -la HOME for i in $(seq 175); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:43:48Z tool call: Bash (Wait)

~~~~
for i in $(seq 176); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:43:49Z tool call: Bash (Wait)

~~~~
for i in $(seq 176); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:43:49Z tool call: Bash (Wait)

~~~~
for i in $(seq 176); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:46:50Z output

~~~~
total 7408
drwxrwxr-x  2 USER USER    4096 Dec 23 09:16 .
drwxrwxr-x 10 USER USER    4096 Dec 23 09:36 ..
-rw-rw-r--  1 USER USER   21132 Dec 23 09:16 check_upper_exact_par.py
-rw-rw-r--  1 USER USER    1385 Dec 23 09:43 err.txt
-rw-rw-r--  1 USER USER     293 Dec 23 09:17 out.txt
-rw-rw-r--  1 USER USER 7541407 Dec 23 09:16 x324_C600_int.npz
Command did not complete within its 180s timeout and was moved to the background (ID: bz0o3043o). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
~~~~

### 2026-12-23T14:49:50Z output

~~~~
Command did not complete within its 180s timeout and was moved to the background (ID: b2maiqyy1). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
~~~~

### 2026-12-23T14:52:50Z output

~~~~
Command did not complete within its 180s timeout and was moved to the background (ID: bv6n28n47). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
~~~~

### 2026-12-23T14:55:50Z output

~~~~
Command did not complete within its 180s timeout and was moved to the background (ID: bne30yom0). Output is being written to: SCRATCH You will be notified when it completes. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
~~~~

### 2026-12-23T14:55:53Z tool call: Bash (Look at the progress of the energy run)

~~~~
date; tail -2 HOME tail -c 300 HOME sleep 170
~~~~

### 2026-12-23T14:58:43Z output

~~~~
Wed Dec 23 09:55:53 EST 2026
prime 75 of 158, t=2262 s
prime 76 of 158, t=2270 s
32x4 open cluster, N_up = N_dn = 56, U=8: at most 182 products summed, largest entry 6270, 3278 integers, 158 primes from 4194301 to 4191857
2|H|B+1 has 3470 bits, the product of the primes is larger by the factor 81.3; B' has 3204 bits; wrong residues for up to 11 primes are always detected
~~~~

### 2026-12-23T14:58:51Z tool call: Bash (Wait 1)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:58:52Z tool call: Bash (Wait 2)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:58:52Z tool call: Bash (Wait 3)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:58:53Z tool call: Bash (Wait 4)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T14:58:54Z tool call: Bash (Wait 5)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date; tail -1 HOME
~~~~

### 2026-12-23T15:01:48Z output

~~~~
Wed Dec 23 10:01:48 EST 2026
~~~~

### 2026-12-23T15:04:42Z output

~~~~
Wed Dec 23 10:04:42 EST 2026
~~~~

### 2026-12-23T15:07:35Z output

~~~~
Wed Dec 23 10:07:35 EST 2026
~~~~

### 2026-12-23T15:07:35Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T15:07:35Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T15:07:35Z message from the lead agent

~~~~
H3: one small update. hub/h13/release2/proof.md changed after you copied it (section 2.2, and the remark on Strassen multiplication); copy it again as energy/proof_energy_bounds.md and correct the hash in check_output.txt if it is listed there. The full `all` run is at prime 100 of 158 and should end at about 10:40; I will then send you the output. If it is accepted, state the measured run time together with the 3.7 core-hours on a free machine.
~~~~

### 2026-12-23T15:07:40Z tool call: Bash (Take the updated energy proof and compare the shared files)

~~~~
cd WORK/; diff h13/release2/proof.md h3/release/energy/proof_energy_bounds.md | cut -c1-900; cp h13/release2/proof.md h3/release/energy/proof_energy_bounds.md; grep -n "/home\|scratchpad\|h13\|H13" h3/release/energy/proof_energy_bounds.md; grep -c "proof_energy" h3/release/check_output.txt; for f in check_upper_exact_par.py x324_C600_int.npz x324_C600_int_residues.npz x324_C600_int_result.json; do cmp h13/release2/upper/$f h3/release/energy/$f && echo same $f; done; cmp HOME h3/release/energy/check_upper_exact_par.py && echo "running program = release program"; grep -n "Strassen\|sum of integer products\|below 2⁵³" h3/release/proof.md | cut -c1-400
~~~~

### 2026-12-23T15:07:40Z output

~~~~
96c96
< These tests do not replace the computation. If h is replaced by 2h for every prime, this state still passes all tests. A reader who does not trust the file has to run `all`, or to recompute primes of his choice with `verify`. A file that gives a wrong number and passes the tests is wrong for at least 12 of the 158 primes, so 10 primes chosen at random find an error with probability at least 0.55, and 40 with probability at least 0.97.
---
> These tests do not replace the computation. If h is replaced by 2h for every prime, all tests are passed. A reader who does not trust the file has to run `all`, or to recompute primes of his choice with `verify`. A file that gives a wrong number and passes the tests is wrong for at least 12 of the 158 primes, so 10 primes chosen at random find an error with probability at least 0.55, and 40 with probability at least 0.97.
0
same check_upper_exact_par.py
same x324_C600_int.npz
same x324_C600_int_residues.npz
same x324_C600_int_result.json
running program = release program
166:- R^TR is formed exactly from 15-bit parts, whose sums of products stay below 2⁵³ in double precision, and stored as X_h2³⁰ + X_l.
220:Not tested by the program: the statements of Sections 2 to 8, the energy bounds above, and the correctness of Python, NumPy and Numba integer arithmetic and of double-precision products and sums of integers below 2⁵³.
~~~~

### 2026-12-23T15:07:46Z tool call: Bash (State the matrix multiplication assumption in the proof, then wait)

~~~~
cd WORK/h3; python3 - <<'E'
p='est/proof_template.md'; s=open(p).read()
a="double-precision products and sums of integers below 2⁵³."; assert s.count(a)==1
s=s.replace(a,"double-precision products and sums of integers below 2⁵³. For the matrix products this counts the partial sums of conventional matrix multiplication; a library with a Strassen-type algorithm forms other intermediate sums and is excluded.")
open(p,'w').write(s)
E
python3 est/fill.py 0.24469 0.24862 0.24862 −0.699347714 36 "" ""; tail -1 release/proof.md; for i in $(seq 160); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:07:47Z tool call: Bash (Wait 2)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:07:48Z tool call: Bash (Wait 3)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:07:49Z tool call: Bash (Wait 4)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:07:49Z tool call: Bash (Wait 5)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date; tail -1 HOME
~~~~

### 2026-12-23T15:10:35Z output

~~~~
Not tested by the program: the statements of Sections 2 to 8, the energy bounds above, and the correctness of Python, NumPy and Numba integer arithmetic and of double-precision products and sums of integers below 2⁵³. For the matrix products this counts the partial sums of conventional matrix multiplication; a library with a Strassen-type algorithm forms other intermediate sums and is excluded.
Wed Dec 23 10:10:35 EST 2026
~~~~

### 2026-12-23T15:13:29Z output

~~~~
Wed Dec 23 10:13:29 EST 2026
~~~~

### 2026-12-23T15:16:22Z output

~~~~
Wed Dec 23 10:16:22 EST 2026
~~~~

### 2026-12-23T15:19:16Z output

~~~~
Wed Dec 23 10:19:16 EST 2026
~~~~

### 2026-12-23T15:22:09Z output

~~~~
Wed Dec 23 10:22:09 EST 2026
prime 131 of 158, t=3909 s
~~~~

### 2026-12-23T15:22:12Z tool call: Bash (Wait 1)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:22:13Z tool call: Bash (Wait 2)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:22:14Z tool call: Bash (Wait 3)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:22:15Z tool call: Bash (Wait 4)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date
~~~~

### 2026-12-23T15:22:16Z tool call: Bash (Wait 5)

~~~~
for i in $(seq 168); do pgrep -f exact324-all/check_upper_exact_par.py >/dev/null || break; sleep 1; done; date; tail -2 HOME cut -c1-300 HOME
~~~~

### 2026-12-23T15:25:09Z output

~~~~
Wed Dec 23 10:25:09 EST 2026
~~~~

### 2026-12-23T15:28:02Z output

~~~~
Wed Dec 23 10:28:02 EST 2026
~~~~

### 2026-12-23T15:30:55Z output

~~~~
Wed Dec 23 10:30:55 EST 2026
~~~~

### 2026-12-23T15:32:35Z output

~~~~
Wed Dec 23 10:32:35 EST 2026
~~~~

### 2026-12-23T15:32:35Z output

~~~~
Wed Dec 23 10:32:35 EST 2026
prime 157 of 158, t=4531 s
prime 158 of 158, t=4532 s
32x4 open cluster, N_up = N_dn = 56, U=8: at most 182 products summed, largest entry 6270, 3278 integers, 158 primes from 4194301 to 4191857
2|H|B+1 has 3470 bits, the product of the primes is larger by the factor 81.3; B' has 3204 bits; wrong residues for up to 11 primes are always detected
<psi|psi> has 3073 bits; energy per site without rotations -0.6854786761861014, with tan(phi/2) = 17/200 -0.6993477145482395; t=4536 s
if the residues of <psi|psi> are right, wrong residues of the other integers are detected for up to 17 primes
all 158 primes computed in this run, no stored residue used
ACCEPTED: e(7/8) <= -0.685478676 without rotations
ACCEPTED: e(7/8) <= -0.699347714
{"valid": true, "e_upper": "-349673857/500000000", "e_upper_float": -0.699347714, "e_upper_plain": "-171369669/250000000", "e_upper_plain_float": -0.685478676, "n": "7/8", "U": 8, "cluster": [32, 4], "electrons": 112, "rotation": [17, 200], "primes": 158, "norm": "58680269744301552363332894681233992
~~~~

### 2026-12-23T15:32:43Z tool call: Bash (Add the complete energy run and rebuild the output file)

~~~~
cd WORK/h3; ls HOME cp HOME logs/all.log; python3 - <<'E'
p='est/README_release.md'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
R("about 1 h with 4 processes (3.7 core-hours)","76 min measured with 4 processes on a busy machine")
R("One core needs about 3.7 hours for all primes.","The complete run took 4536 s with 4 processes on a busy machine (5.0 core-hours). On a free core one prime takes about 84 s, so all 158 primes need about 3.7 core-hours.")
open(p,'w').write(s)
p='log.md'; s=open(p).read()
a="The combination of stored residues now says that it is not a certificate and ends with exit code 3."; assert s.count(a)==1
s=s.replace(a,a+" The complete run with the revised program (all 158 primes, no stored residue read, 4536 s with 4 processes) was accepted and gives the same number.")
open(p,'w').write(s)
E
cp log.md release/log.md; python3 est/fill.py 0.24469 0.24862 0.24862 −0.699347714 36 "" ""; (nohup bash est/final_docs.sh > logs/final_docs.out 2>&1; echo finished >> logs/final_docs.out) & sleep 172; tail -3 WORK/h3/logs/final_docs.out
~~~~

### 2026-12-23T15:32:45Z tool call: Bash (Verify the final package)

~~~~
cd WORK/h3; for i in $(seq 160); do grep -q finished$ logs/final_docs.out && break; sleep 1; done; grep "PASS\|FAIL\|VERD\|not finished\|STALE\|^0\|finished" logs/final_docs.out; grep -n "ACCEPTED\|exit code\|t=4536" release/check_output.txt | cut -c1-140; find release -name "__pycache__" -o -name "tmp*"; grep -rlI "/home\|USER\|scratchpad\|openrsi" release; cmp log.md release/log.md; sha256sum release/check_ceiling.py | cut -c1-8; du -sm release .; date
~~~~

### 2026-12-23T15:35:38Z output

~~~~
check_upper_exact_par.py
err.txt
new_residues.npz
out.txt
x324_C600_int.npz
386:largest absolute row sum of G_i = 2^27.47 (int64 limit 2^63), margin factor 4.95e+10
0
finished
~~~~

### 2026-12-23T15:35:38Z output

~~~~
<tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
~~~~

### 2026-12-23T15:35:38Z message from the lead agent

~~~~
H3: the full `all` run is ACCEPTED: e(7/8) <= -0.699347714, all 158 primes computed in this run, residues equal to the stored ones, 4536 s with 4 processes (5.0 core-hours on the busy machine). Output: HOME (progress in err.txt). Please run your final_docs.sh with it now. My own clean-copy runs with your release also passed: check_ceiling.py inputs_exact.json (ACCEPTED 0.24862, 2552 s, saved lines identical), n1.npz (-0.480223122), n1-2.npz (-0.966073221), exit 0 each. In log.md add one line near the top: "All reviews mentioned here were made by a separate AI agent with its own programs, not by a human expert." and change "found by the independent check" in item 13 accordingly. Check that energy/proof_energy_bounds.md equals hub/h13/release2/proof.md, remove __pycache__, set the folder read-only and tell me "final".
~~~~

### 2026-12-23T15:35:41Z tool call: Bash (Find the review wording in the log)

~~~~
cd WORK/h3; grep -n -i "review\|independent\|referee\|separate" log.md | cut -c1-260; head -8 log.md | cut -c1-300; grep -n -i "review\|independent\|referee\|separate" release/README.md release/proof.md | cut -c1-200
~~~~

### 2026-12-23T15:35:41Z output

~~~~
38:10. **Larger set (Y)**: operators c†cc with all three sites within distance 3 and spread ≤ 2, or within distance 2 and spread ≤ 3, plus ccc, plus hopping-dressed pair and hopping operators; pruned by their weight in a preliminary dual solution (1858 of abou
41:13. **Export error, found by the independent check.** The first large certificates (mu = 1.25, 1.75) were reported from the solver log with c = −1.267487 at μ = 1.75, i.e. A = 0.2431 with e_up = −0.7084. The exact checker gave c = −1.333630 for the same fil
45:14. **Repeated sector, found by the same review.** The rewritten files were valid, but the solved problem itself contained the odd sector (1,−1,−1,1,1,−1,−1,1) twice and the sector (1,−1,−1,1,−1,1,1,−1) not at all: the same reference charge problem inside t
58:18. **Final evaluation**: the division of every μ interval into 8 parts cost 0.0004 in A compared with an independent linear program (0.24456). With 32 parts the ceiling is 0.24469 instead of 0.24503. The certificates are unchanged.
62:    - The residues of 4193869, 4192607, 4193807, 4194301 and 4191857 were computed a second time with the functions of the original program: equal. For a check with independent code these primes are a good start.
63:21. **Gap in the combination of stored residues** (found in review): the first version of the parallel program printed ACCEPTED also for a forged residue file. With all energy residues doubled it gave −1.3848. The number −0.699347714 was not affected: its r
# Log: ceiling on uniform d-wave pair order

What was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.

1. **Exact diagonalisation with a d-wave pair field** (10-site torus, density 7/8): A = 0.10 at e = −0.699, 0.22 at −0.671, 0.36 at −0.539. The variational energy alone cannot give 0.25 with the certified upper bound: states with large pairing exist only 0.03 above the ground state.
2. **Sums of squares with the energy only**: ceilings 0.33 (at e_up = −0.683), 0.31 (at −0.72).
3. **Free relations**: stationarity ω([H−μN,A]) = 0 for neutral A only: small gain. With charged A (needs μ): main gain, 0.33 → 0.285 for the same operator set.
4. **Bug found**: relations whose moments occur in no block made the linear system singular, and the pseudo-inverse then dropped all relations. Fixed with a small proximal term. The affected runs were discarded.
release/README.md:57:| `tests/test_gauss.py` | the identity behind a certificate, evaluated independently on quasi-free paired states (Pfaffians of raw operator strings) |
release/proof.md:115:**Lemma 5.** Let O_1..O_r be polynomials with real coefficients, each of definite charge q_j, all q_j of the same parity. Let G₀ ⊂ D4 be a subgroup with a real character χ, and χ_
~~~~

### 2026-12-23T15:35:49Z tool call: Bash (Finish the log, verify the package and set it read-only)

~~~~
cd WORK/h3; python3 - <<'E'
p='log.md'; s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,a; s=s.replace(a,b)
R("What was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.\n","What was tried, in order; energies per site, U = 8, density 7/8, A = 2√2 F.\n\nAll reviews mentioned here were made by a separate AI agent with its own programs, not by a human expert.\n")
R("**Export error, found by the independent check.**","**Export error, found in review.**")
R("**Repeated sector, found by the same review.**","**Repeated sector, found in the same review.**")
open(p,'w').write(s)
E
cp log.md release/log.md; for i in $(seq 100); do pgrep -f "est/final_docs.sh" >/dev/null || break; sleep 1; done; cat logs/final_docs.out | grep "PASS\|FAIL\|VERD\|not finished\|STALE\|^0\|finished"; cmp release/energy/proof_energy_bounds.md ../h13/release2/proof.md && echo "energy proof identical"; for f in check_upper_exact_par.py x324_C600_int.npz x324_C600_int_residues.npz x324_C600_int_result.json; do cmp ../h13/release2/upper/$f release/energy/$f && echo same $f; done; cmp logs/all.log HOME && echo same output; grep -n "ACCEPTED\|exit code\|t=4536" release/check_output.txt | cut -c1-140; for f in check_ceiling.py inputs.json inputs_exact.json energy/check_sos.py energy/check_upper_exact.py energy/check_upper_exact_par.py; do h=$(sha256sum release/$f | cut -c1-64); echo "$f $(grep -c $h release/check_output.txt)"; done; rm -rf $(find release -name "__pycache__"); find release -name "tmp*"; grep -rlI "/home\|USER\|scratchpad\|openrsi\|h13" release; find release -type f | wc -l; chmod -R a-w release; du -sm release .; date
~~~~

### 2026-12-23T15:35:49Z output

~~~~
49:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24862 for all ground states at density 7/8, U=8, given these energy bounds
96:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24469 for all ground states at density 7/8, U=8, given these energy bounds
217:PASS
244:PASS
323:PASS
0
finished
energy proof identical
same check_upper_exact_par.py
same x324_C600_int.npz
same x324_C600_int_residues.npz
same x324_C600_int_result.json
same output
49:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24862 for all ground states at density 7/8, U=8, given these energy bounds
50:exit code 0
96:VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.24469 for all ground states at density 7/8, U=8, given these energy bounds
97:exit code 0
110:exit code 2
221:ok    the undamaged family is accepted | exit 0 | VERDICT: ACCEPTED: A = 2 limsup sqrt(P_L) <= 0.46741 for all ground states at density 
330:ACCEPTED: e(7/8) >= -0.85250429 at U=8
337:ACCEPTED: e(1) <= -0.480223122
341:ACCEPTED: e(1/2) <= -0.966073221
348:<psi|psi> has 3073 bits; energy per site without rotations -0.6854786761861014, with tan(phi/2) = 17/200 -0.6993477145482395; t=4536 s
351:ACCEPTED: e(7/8) <= -0.685478676 without rotations
352:ACCEPTED: e(7/8) <= -0.699347714
365:exit code 3
379:exit code 3
check_ceiling.py 1
inputs.json 1
inputs_exact.json 1
energy/check_sos.py 1
energy/check_upper_exact.py 1
energy/check_upper_exact_par.py 1
73
35	release
90	.
Wed Dec 23 10:35:49 EST 2026
~~~~

### 2026-12-23T15:36:03Z tool call: SubagentHandback

~~~~
H3 is final: A <= 0.24862 for all ground states, with every number exact. The first target (0.25) is met; 0.20 and 0.10 are not. The package `WORK/h3/release/` is now read-only (73 files, 35 MB).

**Statement.** Square-lattice Hubbard model, U = 8, t' = 0, density 7/8, zero temperature. A = 2 limsup sqrt(P_L), with the supremum over all ground states on L×L tori (any spin, momentum or mixture). Density alone gives 0.573.

| case | ceiling | arithmetic |
|---|---|---|
| (a) headline | A <= 0.24862 | everything exact |
| (b) | A <= 0.24469 | certificates exact; upper energy bounds in double precision with a proved rounding bound, so not strictly exact |

**How it was checked**
- **Ceiling:** full runs of `check_ceiling.py` (SHA-256 232f1cb6…) accepted (a) and (b), exit code 0, 33 certificates, 35 and 36 minutes. Your clean-copy run of (a) and the referee's recomputation agree.
- **Energies in (a):** e(7/8) <= -0.699347714, e(1) <= -0.480223122, e(1/2) <= -0.966073221 and e(7/8) >= -0.85250429, all in exact arithmetic. Your complete `all` run for density 7/8 is in `check_output.txt`.
- **Tests:** damaged, forged and incomplete input is rejected. Quasi-free paired states satisfy the certificate identity. A separate linear program for the density average in (a) gives 0.24849, below the ceiling.

**Changes since the referee's second round**
- `proof.md`: the last paragraph now says that the exactness argument assumes conventional matrix multiplication, so a Strassen-type library is excluded. The text on the energy inputs and the numbers of (a) were also updated.
- `energy/`: your revised program and files; `proof_energy_bounds.md` is identical to the version in `h13/release2`.
- `log.md`: the line on AI reviews, the stopped workers and the gap in the combination program.
- `check_ceiling.py` and `cert/` are unchanged.

**Weakest points**
- The step from finite tori to the checked inequalities (`proof.md`, Sections 2 to 8) is a written proof. It is not formalized in Lean, and only AI agents have reviewed it.
- The margin below 0.25 is small (0.0014). It depends on e(7/8): each 0.01 in that energy moves A by about 0.0043.
- The package does not contain the energy certificates for (b) and (c). Case (c), 0.24862, is a re-evaluation of saved inequalities, not a full run of its own.
- This is an upper limit only. It does not show that pairing exists, and it does not cover pair-density waves or other pair operators.

**Not reached.** 0.20 and 0.10 would need both a much better upper bound on e(7/8) and a larger operator set. The ceiling is limited near μ = 1.5, and small additions would gain only about 0.001 to 0.003 (estimate). No larger set was run, as you asked.

**Cost.** The exact energy took 4.9 core-hours, your confirming run 5.0, and each full check of the ceiling about 0.6. I did not total the certificate search.

**Next step.** A better trial state for e(7/8), evaluated exactly. An exact version of the -0.708408785 bound used in (b) should bring the exact ceiling close to 0.2447; that also needs exact versions of its bounds at the other densities, or a check that they do not matter.

All my services are stopped and I hold no cores. The working files outside `release/` bring the folder to 90 MB. Nothing was published, and I did no git operations.
~~~~

### 2026-12-23T15:36:03Z output

~~~~
{"success":true,"message":"Report delivered to your caller."}
~~~~

