// Second, independent verifier for the ground-state energy of the 4x4 Hubbard lattice, 7 up + 7 down electrons, t=1, U=8.
// It reads no data. CPU only; residuals and quadratic forms are exact 64/128-bit integers. No external libraries.
//
//   g++ -O3 -march=native -fopenmp -std=c++20 verify.cpp -o verify -lquadmath
//   ./verify quick            dimension count, the four smallest blocks, trial vector: minutes, no claim of proof
//   ./verify all              all 32 blocks, smallest first
//   ./verify i j ...          single blocks
// Exit status: 0 all 32 blocks passed in this run, 1 a block failed or an input was refused, 2 blocks not run, 3 blocks taken from a log.
//   options (first): -n <electrons per spin> -z <num/den> -nu <num/den> -e1 <num/den> -K <cut> -g <ground block>
//                    -log <file>   finished blocks are appended to file and skipped on restart; such a run never prints PROVED
//                    -gpu "python propose.py"   approximate solutions come from this program; it is not trusted
//
// Differences from check.py: torus site labels x+4y, other subgroups and characters (proof.md, remark after L1), states found by
// canonical search instead of an orbit table, conjugate gradients instead of Chebyshev iteration, integer residuals, its own
// determinants, and its own trial vector.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <fstream>
#include <functional>
#ifdef __F16C__
#include <immintrin.h>
#endif
#include <map>
#include <numeric>
#include <new>
#include <omp.h>
#include <quadmath.h>
#include <string>
#include <sys/mman.h>
#include <unistd.h>
#include <vector>
#ifdef __FAST_MATH__
#error "the rounding bounds do not hold with -ffast-math"
#endif
using namespace std;
typedef int64_t i64;
typedef __int128 i128;
typedef array<int, 16> Perm;
const int M = 32;                                    // right-hand sides treated together
template <class T> struct Aligned {                  // cache-line aligned storage for vectors
    typedef T value_type;
    Aligned() {}
    template <class S> Aligned(const Aligned<S> &) {}
    T *allocate(size_t k) { return (T *)::operator new(k * sizeof(T), align_val_t(64)); }
    void deallocate(T *p, size_t) { ::operator delete(p, align_val_t(64)); }
    template <class S> bool operator==(const Aligned<S> &) const { return true; }
};
template <class T> using Vec = vector<T, Aligned<T>>;
const double U1 = 0x1p-53;
double now() { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }
#define REQUIRE(c, msg) do { if (!(c)) { printf("FAILED: %s (line %d)\n", msg, __LINE__); fflush(stdout); throw 1; } } while (0)
struct Frac { i64 p, q; double d() const { return double(p) / double(q); } };

// ---------------------------------------------------------------- model on the torus
int n = 7, Ub = 8, Kcut = -20;
Frac z{-1519, 128}, nu{-23, 2}, e1{-21, 2};
bool adj[16][16];
vector<int> conf, ind;                               // sorted 16-bit masks with n bits; inverse
int C;
struct Hop { int to; signed char s; };               // matrix element of the hopping term
vector<vector<Hop>> hop;

void model() {
    for (int x = 0; x < 4; x++) for (int y = 0; y < 4; y++) for (int d : {1, 3})
        adj[x + 4 * y][(x + d) % 4 + 4 * y] = adj[x + 4 * y][x + 4 * ((y + d) % 4)] = true;
    int nb = 0;
    for (auto &r : adj) for (bool b : r) nb += b;
    REQUIRE(nb == 64, "32 bonds");
    ind.assign(1 << 16, -1);
    for (int m = 0; m < 1 << 16; m++) if (__builtin_popcount(m) == n) ind[m] = conf.size(), conf.push_back(m);
    C = conf.size(), hop.resize(C);
    for (int a = 0; a < C; a++) for (int i = 0; i < 16; i++) if (conf[a] >> i & 1) for (int j = 0; j < 16; j++) if (adj[i][j] && !(conf[a] >> j & 1)) {
        int r = conf[a] ^ 1 << i;                    // -c+_j c_i, operators ordered by site
        int s = __builtin_popcount(r & ((1 << i) - 1)) + __builtin_popcount(r & ((1 << j) - 1));
        hop[a].push_back({ind[r | 1 << j], (signed char)(s & 1 ? 1 : -1)});
    }
    for (int a = 0; a < C; a++) for (auto h : hop[a]) {
        bool ok = false;
        for (auto k : hop[h.to]) ok |= k.to == a && k.s == h.s;
        REQUIRE(ok, "hopping matrix symmetric");
    }
}

// ---------------------------------------------------------------- symmetry
int label(int s) { static const int g[4] = {0, 1, 3, 2}; return g[s % 4] | g[s / 4] << 2; }
Perm automorphism(array<int, 4> sigma, int flip) {   // label x -> sigma(x) xor flip, as a permutation of the torus sites
    int site[16];
    for (int s = 0; s < 16; s++) site[label(s)] = s;
    Perm p;
    for (int s = 0; s < 16; s++) {
        int t = 0;
        for (int i = 0; i < 4; i++) t |= (label(s) >> i & 1) << sigma[i];
        p[s] = site[t ^ flip];
    }
    for (int a = 0; a < 16; a++) for (int b = 0; b < 16; b++) REQUIRE(adj[a][b] == adj[p[a]][p[b]], "permutation preserves the bonds");
    return p;
}
struct Gen { Perm p; int swap, chi; };
struct Elem { Perm p; int swap, chi; vector<int> im; vector<signed char> sg; };
array<int, 4> tr(int a, int b) { array<int, 4> s{0, 1, 2, 3}; swap(s[a], s[b]); return s; }
const array<int, 4> ID{0, 1, 2, 3}, V1{1, 0, 3, 2}, V2{2, 3, 0, 1};

struct BlockDef { string name; vector<Gen> gens; };
vector<BlockDef> cover(bool extra) {                 // extra: additional characters needed only for the dimension count
    vector<BlockDef> out;
    for (int k = 0; k < 5; k++) for (int f : {1, -1}) {
        vector<Gen> base;                            // the last k flips are odd
        for (int i = 0; i < 4; i++) base.push_back({automorphism(ID, 1 << i), 0, i >= 4 - k ? -1 : 1});
        base.push_back({automorphism(ID, 0), 1, f});
        auto add = [&](string s, vector<pair<array<int, 4>, int>> g) {
            auto v = base;
            for (auto &[q, c] : g) v.push_back({automorphism(q, 0), 0, c});
            out.push_back({"k" + to_string(k) + ":" + s + ":" + (f > 0 ? "+" : "-"), v});
        };
        if (k == 0 || k == 4) {
            if (extra) add("S4-", {{tr(0, 1), -1}, {tr(1, 2), -1}, {tr(2, 3), -1}});
            else {
                add("V-", {{V1, 1}, {V2, 1}, {tr(0, 1), -1}});
                add("Da", {{V1, -1}, {V2, 1}, {tr(0, 2), 1}}), add("Db", {{V1, -1}, {V2, 1}, {tr(0, 2), -1}});
                add("S4+", {{tr(0, 1), 1}, {tr(1, 2), 1}, {tr(2, 3), 1}});
            }
        } else if (k == 1 || k == 3) {
            int a = k == 1 ? 0 : 1;
            if (extra) add("S3-", {{tr(a, a + 1), -1}, {tr(a + 1, a + 2), -1}});
            else add("S2-", {{tr(a, a + 1), -1}}), add("S3+", {{tr(a, a + 1), 1}, {tr(a + 1, a + 2), 1}});
        } else if (!extra) for (int x : {1, -1}) for (int y : {1, -1}) add(string(x > 0 ? "+" : "-") + (y > 0 ? "+" : "-"), {{tr(0, 1), x}, {tr(2, 3), y}});
    }
    return out;
}

vector<Elem> closure(const vector<Gen> &g) {
    map<pair<Perm, int>, int> have;
    vector<pair<Perm, int>> todo;
    Perm e;
    iota(e.begin(), e.end(), 0);
    have[{e, 0}] = 1, todo.push_back({e, 0});
    while (todo.size()) {
        auto h = todo.back();
        todo.pop_back();
        for (auto &x : g) {
            pair<Perm, int> t{{}, h.second ^ x.swap};
            for (int i = 0; i < 16; i++) t.first[i] = x.p[h.first[i]];
            int c = have[h] * x.chi;
            if (!have.count(t)) have[t] = c, todo.push_back(t);
            REQUIRE(have[t] == c, "signs form a representation");
        }
    }
    vector<Elem> out;
    for (auto &[k, c] : have) {
        Elem x{k.first, k.second, c, vector<int>(C), vector<signed char>(C)};
        for (int a = 0; a < C; a++) {                // image of c+_{s1}...c+_{sn}|0> and the sign of the reordering
            int m = 0, inv = 0;
            for (int i = 0; i < 16; i++) if (conf[a] >> i & 1) inv += __builtin_popcount(m >> x.p[i]), m |= 1 << x.p[i];
            x.im[a] = ind[m], x.sg[a] = inv & 1 ? -1 : 1;
        }
        out.push_back(x);
    }
    return out;
}
i64 dimension(const vector<Elem> &G) {               // trace of the projector
    i64 t = 0;
    for (auto &g : G) {
        i64 a = 0;
        for (int u = 0; u < C; u++) {
            if (!g.swap) a += g.im[u] == u ? g.sg[u] : 0;
            else if (g.im[g.im[u]] == u) a += g.sg[u] * g.sg[g.im[u]];
        }
        t += g.chi * (g.swap ? a : a * a);
    }
    REQUIRE(t % (i64)G.size() == 0, "integer dimension");
    return t / (i64)G.size();
}
map<string, i64> count_dimensions() {
    map<string, i64> d;
    for (bool x : {false, true}) for (auto &b : cover(x)) d[b.name] = dimension(closure(b.gens));
    i64 t = 0;
    for (string f : {":+", ":-"}) {
        for (string k : {"k0:", "k4:"}) t += d[k + "S4+" + f] + 2 * (d[k + "V-" + f] - d[k + "S4-" + f]) + 3 * (d[k + "Da" + f] + d[k + "Db" + f]) + d[k + "S4-" + f];
        for (string k : {"k1:", "k3:"}) t += 4 * d[k + "S3+" + f] + 8 * (d[k + "S2-" + f] - d[k + "S3-" + f]) + 4 * d[k + "S3-" + f];
        for (string s : {"++", "+-", "-+", "--"}) t += 6 * d["k2:" + s + f];
    }
    printf("dimensions of all irreducible sectors add up to %ld of %ld states\n", (long)t, (long)C * C);
    REQUIRE(t == (i64)C * C, "completeness");
    return d;
}

// ---------------------------------------------------------------- one block
#ifndef AHEAD
#define AHEAD 40                                      // prefetch distance
#endif
struct Csr { vector<uint32_t> ptr, mid, col; };      // entries ptr..mid are +1, mid..next are -1
struct Block {
    vector<Elem> G;
    vector<int> u, d, D;
    vector<i64> om;
    size_t N, n0;
    vector<pair<i64, uint32_t>> key;                 // sorted canonical key -> row
    Csr A00, A01, A10, A11;                          // index 0: no doubly occupied site, 1: at least one
    vector<int> im;                                  // im[a*|G|+g]
    vector<signed char> sg;

    Block(const vector<Gen> &gens, i64 dim) : G(closure(gens)) {
        size_t g = G.size();
        im.resize(C * g), sg.resize(C * g);
        for (int a = 0; a < C; a++) for (size_t i = 0; i < g; i++) im[a * g + i] = G[i].im[a], sg[a * g + i] = G[i].sg[a];
        vector<array<int, 4>> all;
        vector<vector<array<int, 4>>> part(C);
        #pragma omp parallel for schedule(dynamic, 16)
        for (int a = 0; a < C; a++) for (int b = 0; b < C; b++) {
            i64 k0 = (i64)a * C + b;
            int st = 0;
            bool ok = true, zero = false;
            for (size_t i = 0; i < g; i++) {
                i64 k = image(a, b, i);
                if (k < k0) { ok = false; break; }
                if (k == k0) st++, zero |= phase(a, b, i) < 0;
            }
            if (ok && !zero) part[a].push_back({__builtin_popcount(conf[a] & conf[b]), a, b, int(g) / st});
        }
        for (auto &v : part) all.insert(all.end(), v.begin(), v.end());
        vector<int> orbit(C, C);                     // order: D = 0 first, then by u, orbit of d, d (keeps hop targets close together)
        for (int a = 0; a < C; a++) for (size_t i = 0; i < g; i++) orbit[a] = min(orbit[a], im[a * g + i]);
        sort(all.begin(), all.end(), [&](auto &x, auto &y) {
            return make_tuple(x[0] > 0, x[1], orbit[x[2]], x[2]) < make_tuple(y[0] > 0, y[1], orbit[y[2]], y[2]);
        });
        N = all.size(), n0 = 0;
        for (auto &x : all) D.push_back(x[0]), u.push_back(x[1]), d.push_back(x[2]), om.push_back(x[3]), n0 += x[0] == 0;
        REQUIRE((i64)N == dim, "number of orbits equals the character formula");
        for (size_t r = 0; r < N; r++) key.push_back({(i64)u[r] * C + d[r], (uint32_t)r});
        sort(key.begin(), key.end());
        A00 = csr(0, 0), A01 = csr(0, 1), A10 = csr(1, 0), A11 = csr(1, 1);
    }
    i64 image(int a, int b, size_t i) const {
        i64 x = im[a * G.size() + i], y = im[b * G.size() + i];
        return G[i].swap ? y * C + x : x * C + y;
    }
    int phase(int a, int b, size_t i) const { return G[i].chi * sg[a * G.size() + i] * sg[b * G.size() + i]; }
    int find(int a, int b) const {                   // +-(row+1) such that psi(a,b) = +-psi(row), or 0
        i64 best = INT64_MAX;
        int s = 0;
        for (size_t i = 0; i < G.size(); i++) {
            i64 k = image(a, b, i);
            if (k < best) best = k, s = phase(a, b, i);
        }
        auto it = lower_bound(key.begin(), key.end(), make_pair(best, (uint32_t)0));
        return it != key.end() && it->first == best ? s * int(it->second + 1) : 0;
    }
    Csr csr(int R, int K) const {
        size_t r0 = R ? n0 : 0, r1 = R ? N : n0, c0 = K ? n0 : 0, c1 = K ? N : n0;
        vector<vector<uint32_t>> pos(r1 - r0), neg(r1 - r0);
        #pragma omp parallel for schedule(dynamic, 256)
        for (size_t r = r0; r < r1; r++) for (int sp = 0; sp < 2; sp++) for (auto h : hop[sp ? d[r] : u[r]]) {
            int a = sp ? u[r] : h.to, b = sp ? h.to : d[r];
            if (((conf[a] & conf[b]) != 0) != K) continue;
            int v = find(a, b);
            if (v) (v * h.s > 0 ? pos : neg)[r - r0].push_back(abs(v) - 1 - c0);
        }
        Csr m;
        m.ptr.push_back(0);
        for (size_t r = 0; r < pos.size(); r++) {
            m.col.insert(m.col.end(), pos[r].begin(), pos[r].end()), m.mid.push_back(m.col.size());
            m.col.insert(m.col.end(), neg[r].begin(), neg[r].end()), m.ptr.push_back(m.col.size());
            vector<uint32_t>().swap(pos[r]), vector<uint32_t>().swap(neg[r]);
        }
        for (auto c : m.col) REQUIRE(c < c1 - c0, "column index");
        return m;
    }
};

template <class T, class S> inline void row(const Csr &m, size_t r, const T *x, S *a) {      // a = (m x)_r for M columns
    S t[M] = {};
    const size_t end = m.col.size();
    auto fetch = [&](size_t k) { if (k < end) for (size_t b = 0; b < M * sizeof(T); b += 64) __builtin_prefetch((const char *)(x + (size_t)m.col[k] * M) + b); };
    for (uint32_t k = m.ptr[r]; k < m.mid[r]; k++) {
        fetch(k + AHEAD);
        const T *p = x + (size_t)m.col[k] * M;
        for (int j = 0; j < M; j++) t[j] += p[j];
    }
    for (uint32_t k = m.mid[r]; k < m.ptr[r + 1]; k++) {
        fetch(k + AHEAD);
        const T *p = x + (size_t)m.col[k] * M;
        for (int j = 0; j < M; j++) t[j] -= p[j];
    }
    for (int j = 0; j < M; j++) a[j] = t[j];
}

// ---------------------------------------------------------------- approximate solves (untrusted) with exact integer residual
#ifdef __F16C__                                      // half-precision storage, used only for guesses
typedef uint16_t Half;
inline void widen(const Half *a, float *b) { for (int j = 0; j < M; j += 8) _mm256_storeu_ps(b + j, _mm256_cvtph_ps(_mm_load_si128((const __m128i *)(a + j)))); }
inline void narrow(const float *a, Half *b) { for (int j = 0; j < M; j += 8) _mm_store_si128((__m128i *)(b + j), _mm256_cvtps_ph(_mm256_loadu_ps(a + j), 0)); }
inline void row(const Csr &m, size_t r, const Half *x, float *a) {
    __m256 t[M / 8];
    for (auto &v : t) v = _mm256_setzero_ps();
    const size_t end = m.col.size();
    for (uint32_t k = m.ptr[r]; k < m.ptr[r + 1]; k++) {
        if (k + AHEAD < end) __builtin_prefetch(x + (size_t)m.col[k + AHEAD] * M);
        const Half *p = x + (size_t)m.col[k] * M;
        if (k < m.mid[r]) for (int j = 0; j < M / 8; j++) t[j] = _mm256_add_ps(t[j], _mm256_cvtph_ps(_mm_load_si128((const __m128i *)(p + 8 * j))));
        else for (int j = 0; j < M / 8; j++) t[j] = _mm256_sub_ps(t[j], _mm256_cvtph_ps(_mm_load_si128((const __m128i *)(p + 8 * j))));
    }
    for (int j = 0; j < M / 8; j++) _mm256_storeu_ps(a + 8 * j, t[j]);
}
#else
typedef float Half;
inline void widen(const Half *a, float *b) { memcpy(b, a, M * sizeof(float)); }
inline void narrow(const float *a, Half *b) { memcpy(b, a, M * sizeof(float)); }
#endif
typedef array<double, M> Vm;
#pragma omp declare reduction(vplus : Vm : [](Vm &a, const Vm &b) { for (int j = 0; j < M; j++) a[j] += b[j]; }(omp_out, omp_in)) initializer(omp_priv = Vm{})

struct Helper {                                      // optional external program that proposes solutions; nothing it returns is trusted
    FILE *in = nullptr, *out = nullptr;
    string path;
    char *base = nullptr;
    size_t len = 0;
    void start(const string &cmd) {
        int a[2], b[2];
        REQUIRE(!pipe(a) && !pipe(b), "pipes");
        if (!fork()) { dup2(a[0], 0), dup2(b[1], 1); for (int f : {a[0], a[1], b[0], b[1]}) close(f); execl("/bin/sh", "sh", "-c", cmd.c_str(), (char *)0); _exit(1); }
        close(a[0]), close(b[1]), in = fdopen(a[1], "w"), out = fdopen(b[0], "r");
        path = "/dev/shm/verify_" + to_string(getpid());
        reply();
    }
    string reply() { char l[100]; REQUIRE(fgets(l, 100, out), "helper program answers"); return l; }
    void send(const string &l) { fputs((l + "\n").c_str(), in), fflush(in); }
    void close_file() { if (base) munmap(base, len), unlink(path.c_str()), base = nullptr; }
    uint32_t *words() { return (uint32_t *)base; }
    void matrix(const Csr &m, const vector<float> &om) {
        size_t n1 = om.size(), nz = m.col.size();
        close_file(), len = 4 * (n1 + 1 + n1 + nz + 2 * n1 + 2 * n1 * M);
        int f = open(path.c_str(), O_RDWR | O_CREAT | O_TRUNC, 0600);
        REQUIRE(f >= 0 && !ftruncate(f, len), "shared file");
        base = (char *)mmap(0, len, PROT_READ | PROT_WRITE, MAP_SHARED, f, 0), close(f);
        REQUIRE(base != MAP_FAILED, "shared file");
        uint32_t *w = words();
        memcpy(w, m.ptr.data(), 4 * (n1 + 1)), w += n1 + 1, memcpy(w, m.mid.data(), 4 * n1), w += n1, memcpy(w, m.col.data(), 4 * nz), memcpy(w + nz, om.data(), 4 * n1);
        send("matrix " + path + " " + to_string(n1) + " " + to_string(nz) + " " + to_string(M));
    }
    float *slot(size_t n1, size_t nz, int k) { return (float *)words() + n1 + 1 + n1 + nz + 2 * n1 + k * n1 * M; }
} helper;

struct Solver {                                      // A = H11 - w for a fraction w
    const Block &B;
    Frac w;
    size_t N1;
    vector<float> dg, di, om;
    Vec<float> x, r, q;                              // used only without the helper
    Vec<Half> p;
    vector<i64> idg;                                 // w.q * A = w.q * A11 + idg ;  X = 2^qb * solution
    Vec<int32_t> X;
    int qb;
    double its = 0, unit;
    bool pending[2] = {false, false};
    Solver(const Block &b, Frac w_, int qb_) : B(b), w(w_), N1(b.N - b.n0), qb(qb_), unit(ldexp(1.0 / w_.q, -qb_)) {
        for (size_t i = 0; i < N1; i++) {
            idg.push_back((i64)Ub * B.D[B.n0 + i] * w.q - w.p);
            dg.push_back(double(idg.back()) / w.q), di.push_back(1 / dg.back()), om.push_back(B.om[B.n0 + i]);
        }
        X.assign(N1 * M, 0);
        if (helper.in) {
            helper.matrix(B.A11, om);
            memcpy(helper.words() + 3 * N1 + 1 + B.A11.col.size(), dg.data(), 4 * N1), helper.send("diag");
        } else for (p.assign(N1 * M, 0); auto v : {&x, &r, &q}) v->assign(N1 * M, 0);
    }
    // Conjugate gradients, diagonal preconditioner; target: squared residual norms. The search direction p is kept in half precision
    // with a power-of-two scale per column, because reading it is what limits the speed. x and r are updated with the rounded p, so
    // r stays the residual of x.
    void cg(const Vm &target) {
        Vm rz{};
        float sc[M], sn[M], al[M], be[M] = {};       // scale of p now and next
        double weight = 0;
        #pragma omp parallel for reduction(vplus : rz) reduction(+ : weight)
        for (size_t i = 0; i < N1; i++) {
            weight += om[i];
            for (int j = 0; j < M; j++) { float v = r[i * M + j]; x[i * M + j] = 0, rz[j] += double(om[i]) * v * v * di[i]; }
        }
        auto scale = [&](const Vm &e) { for (int j = 0; j < M; j++) sn[j] = e[j] > 0 ? (float)exp2(-round(log2(e[j] / weight / 20) / 2)) : 1; };
        auto direct = [&](bool first) {
            #pragma omp parallel for
            for (size_t i = 0; i < N1; i++) {
                float t[M];
                if (first) for (int j = 0; j < M; j++) t[j] = 0;
                else widen(&p[i * M], t);
                for (int j = 0; j < M; j++) t[j] = sn[j] * (r[i * M + j] * di[i]) + be[j] * t[j];
                narrow(t, &p[i * M]);
            }
            memcpy(sc, sn, sizeof sc);
        };
        scale(rz), direct(true);
        for (int it = 0; it < 80; it++) {
            Vm pq{}, rzn{}, rr{};
            #pragma omp parallel for schedule(dynamic, 2048) reduction(vplus : pq)
            for (size_t i = 0; i < N1; i++) {
                float a[M], t[M];
                row(B.A11, i, p.data(), a);
                widen(&p[i * M], t);
                for (int j = 0; j < M; j++) q[i * M + j] = a[j] += dg[i] * t[j], pq[j] += double(om[i]) * t[j] * a[j];
            }
            for (int j = 0; j < M; j++) al[j] = pq[j] > 0 ? rz[j] * sc[j] / pq[j] : 0;       // p, q carry the factor sc
            #pragma omp parallel for reduction(vplus : rzn, rr)
            for (size_t i = 0; i < N1; i++) {
                float t[M];
                widen(&p[i * M], t);
                for (int j = 0; j < M; j++) {
                    size_t k = i * M + j;
                    x[k] += al[j] * t[j], r[k] -= al[j] * q[k];
                    double g = double(om[i]) * r[k] * r[k];
                    rr[j] += g, rzn[j] += g * di[i];
                }
            }
            its++;
            bool done = true;
            for (int j = 0; j < M; j++) done &= rr[j] <= target[j];
            if (done) return;
            scale(rzn);
            for (int j = 0; j < M; j++) be[j] = rz[j] > 0 ? rzn[j] / rz[j] * sn[j] / sc[j] : 0;
            direct(false), rz = rzn;
        }
    }
    float *res(int k) { return helper.in ? helper.slot(N1, B.A11.col.size(), k) : r.data(); }
    void submit(int k, const Vm &norm, double target) {
        Vm t;
        for (int j = 0; j < M; j++) t[j] = max(0.7 * target * target, 1e-11 * norm[j]);
        if (!helper.in) { cg(t); return; }
        string l = "solve " + to_string(k);
        char s[40];
        for (double v : t) snprintf(s, 40, " %.3e", v), l += s;
        helper.send(l), pending[k] = true;
    }
    // rhs(i, out): exact right-hand side times w.q*2^qb at row i. load() hands it to the solver, so that a helper can work ahead.
    template <class F> void load(F rhs, double target, int k) {
        Vm nr{};
        float *o = res(k);
        #pragma omp parallel for reduction(vplus : nr)
        for (size_t i = 0; i < N1; i++) {
            i64 b[M];
            rhs(i, b);
            for (int j = 0; j < M; j++) { float v = float(b[j] * unit); o[i * M + j] = v, nr[j] += double(om[i]) * v * v; }
        }
        submit(k, nr, target);
    }
    // Returns upper bounds of sum_i om_i R_i^2, R = rhs - A X, in units (w.q*2^qb)^-2, for the integers X left in the member X.
    template <class F> Vm solve(F rhs, double target, int k) {
        fill(X.begin(), X.end(), 0);
        if (!pending[k]) load(rhs, target, k);
        for (int pass = 0;; pass++) {
            while (helper.in && pending[k]) {        // answers come in the order of the requests: slot, iterations
                int slot = -1, it = 0;
                REQUIRE(sscanf(helper.reply().c_str(), "%d %d", &slot, &it) == 2 && (slot == 0 || slot == 1) && pending[slot], "helper protocol");
                pending[slot] = false, its += it;
            }
            const float *y = helper.in ? res(k) : x.data();
            float *o = res(k);
            bool fits = true;
            #pragma omp parallel for reduction(&& : fits)
            for (size_t i = 0; i < N1 * M; i++) {
                double v = X[i] + rint(ldexp(1.0, qb) * y[i]);
                bool in = fabs(v) < 0x1p31;          // false also for NaN
                fits = fits && in, X[i] = in ? (int32_t)v : 0;
            }
            REQUIRE(fits, "solution fits in 32-bit integers");
            Vm nr{};                                 // |X| < 2^31, 56 hops, w.q <= 128, |idg| < 2^14: all sums stay below 2^53
            #pragma omp parallel for schedule(dynamic, 2048) reduction(vplus : nr)
            for (size_t i = 0; i < N1; i++) {
                i64 a[M], b[M];
                row(B.A11, i, X.data(), a);
                rhs(i, b);
                for (int j = 0; j < M; j++) {
                    double d = double(b[j] - w.q * a[j] - idg[i] * X[i * M + j]);
                    nr[j] += double(om[i]) * d * d, o[i * M + j] = float(d * unit);
                }
            }
            if (pass == 3 || *max_element(nr.begin(), nr.end()) * unit * unit <= target * target) {
                for (auto &v : nr) v *= 1 + 1e-6;    // rounding of a sum of fewer than 2^25 non-negative terms
                return nr;
            }
            Vm u;
            for (int j = 0; j < M; j++) u[j] = nr[j] * unit * unit;
            submit(k, u, target);
        }
    }
};

// Cholesky factorization of A = G - tau by rows with inner products. If it completes, A + E = L L^T with |E| <= gamma_(m+2) |L||L|^T
// (Higham, Theorem 10.3; any order of summation), so the smallest eigenvalue of G is at least tau - gamma_(m+4) (|L|_F^2 + m tau).
double cholesky_bound(vector<double> A, size_t m, double tau) {
    for (size_t i = 0; i < m; i++) A[i * m + i] -= tau;
    for (size_t i0 = 0; i0 < m; i0 += 8) {
        size_t i1 = min(m, i0 + 8);
        for (size_t j = 0; j < i1; j++) for (size_t i = max(i0, j); i < i1; i++) {
            const double *a = &A[i * m], *b = &A[j * m];
            double t = 0;
            #pragma omp simd reduction(+ : t)
            for (size_t k = 0; k < j; k++) t += a[k] * b[k];
            t = a[j] - t;
            if (i > j) A[i * m + j] = t / b[j];
            else if (t > 0) A[j * m + j] = sqrt(t);
            else return -INFINITY;
        }
    }
    double f = 0, g = (m + 4) * U1;
    for (size_t i = 0; i < m; i++) for (size_t k = 0; k <= i; k++) f += A[i * m + k] * A[i * m + k];
    REQUIRE(isfinite(f), "finite factor");
    return tau - 1.01 * g / (1 - g) * (f + m * tau);
}

// ---------------------------------------------------------------- H >= e1 on D >= 1 (proof.md, L3)
i64 det(vector<i64> a, int m) {                      // fraction-free elimination, exact
    i64 prev = 1, s = 1;
    for (int k = 0; k < m; k++) {
        int p = k;
        while (p < m && !a[p * m + k]) p++;
        if (p == m) return 0;
        if (p != k) { for (int j = 0; j < m; j++) swap(a[p * m + j], a[k * m + j]); s = -s; }
        for (int i = k + 1; i < m; i++) for (int j = k + 1; j < m; j++) a[i * m + j] = (a[i * m + j] * a[k * m + k] - a[i * m + k] * a[k * m + j]) / prev;
        prev = a[k * m + k];
    }
    return s * prev;
}
struct Low {
    int wk[16][16], ek[16];
    vector<int> sets, pos, en;                       // k-sets that occur, index of a mask, energy
    vector<int> Dt;                                  // Dt[u * sets + k]
    Low() {
        for (int k = 0; k < 16; k++) {
            for (int s = 0; s < 16; s++) wk[k][s] = __builtin_popcount(k & label(s)) & 1 ? -1 : 1;
            ek[k] = 0;
            for (int t = 0; t < 16; t++) if (adj[0][t]) ek[k] -= wk[k][t] * wk[k][0];
            REQUIRE(ek[k] % 2 == 0, "even levels");
            for (int s = 0; s < 16; s++) {
                int v = 0;
                for (int t = 0; t < 16; t++) if (adj[s][t]) v -= wk[k][t];
                REQUIRE(v == ek[k] * wk[k][s], "one-particle eigenfunction");
            }
            for (int l = 0; l < k; l++) { int v = 0; for (int s = 0; s < 16; s++) v += wk[k][s] * wk[l][s]; REQUIRE(v == 0, "orthogonal"); }
        }
        auto e = [&](int m) { int v = 0; for (int k = 0; k < 16; k++) if (m >> k & 1) v += ek[k]; return v; };
        int emin = 1000;
        for (int m : conf) emin = min(emin, e(m));
        pos.assign(1 << 16, -1);
        for (int m : conf) if (e(m) + emin <= Kcut) pos[m] = sets.size(), sets.push_back(m), en.push_back(e(m));
        size_t S = sets.size();
        Dt.resize(C * S);
        #pragma omp parallel for
        for (int a = 0; a < C; a++) for (size_t k = 0; k < S; k++) {
            vector<i64> m;
            for (int i = 0; i < 16; i++) if (sets[k] >> i & 1) for (int s = 0; s < 16; s++) if (conf[a] >> s & 1) m.push_back(wk[i][s]);
            Dt[a * S + k] = det(m, n);
        }
    }
};

void step1(const Block &B, const Low &L) {
    size_t S = L.sets.size(), N1 = B.N - B.n0, g = B.G.size();
    double gap = Ub + Kcut + 2 - e1.d();
    REQUIRE(gap > 0 && Kcut % 2 == 0, "gap");        // hopping levels are even integers, so the next level after the cut is Kcut + 2
    vector<int> im(g * S), sg(g * S);                // action of the group on the k-sets, from its action on one-particle functions
    for (size_t i = 0; i < g; i++) {
        int to[16], s1[16];
        for (int k = 0; k < 16; k++) {               // (g w_k)(p(s)) = w_k(s)
            int f[16];
            for (int s = 0; s < 16; s++) f[B.G[i].p[s]] = L.wk[k][s];
            to[k] = -1;
            for (int l = 0; l < 16; l++) for (int c : {1, -1}) {
                bool same = true;
                for (int s = 0; s < 16; s++) same &= f[s] == c * L.wk[l][s];
                if (same) to[k] = l, s1[k] = c;
            }
            REQUIRE(to[k] >= 0, "one-particle functions are permuted");
        }
        for (size_t a = 0; a < S; a++) {
            int m = 0, s = 1;
            for (int k = 0; k < 16; k++) if (L.sets[a] >> k & 1) s *= (__builtin_popcount(m >> to[k]) & 1 ? -1 : 1) * s1[k], m |= 1 << to[k];
            REQUIRE(L.pos[m] >= 0, "low set is invariant");
            im[i * S + a] = L.pos[m], sg[i * S + a] = s;
        }
    }
    vector<vector<array<int, 3>>> orb;               // projected products: (up set, down set, sign)
    vector<char> seen(S * S);
    size_t nlow = 0, biggest = 0;
    for (size_t a = 0; a < S; a++) for (size_t b = 0; b < S; b++) if (L.en[a] + L.en[b] <= Kcut) {
        nlow++;
        if (seen[a * S + b]) continue;
        map<pair<int, int>, int> mem;
        bool zero = false;
        for (size_t i = 0; i < g; i++) {
            int x = im[i * S + a], y = im[i * S + b], s = B.G[i].chi * sg[i * S + a] * sg[i * S + b];
            if (B.G[i].swap) swap(x, y);
            auto [it, fresh] = mem.insert({{x, y}, s});
            if (!fresh && it->second != s) zero = true;
            seen[x * S + y] = 1;
        }
        if (zero) continue;
        orb.push_back({});
        for (auto &[k, s] : mem) orb.back().push_back({k.first, k.second, s});
        biggest = max(biggest, mem.size());
    }
    size_t p = orb.size();
    if (p == 0) { printf("  D>=1: no low states in this block\n"); return; }
    i64 mx = 0;
    for (int v : L.Dt) mx = max(mx, (i64)abs(v));
    REQUIRE(mx * mx * (i64)biggest < (i64)1 << 31, "32-bit amplitudes");
    vector<int> F(N1 * p);
    #pragma omp parallel for schedule(dynamic, 1024)
    for (size_t i = 0; i < N1; i++) for (size_t o = 0; o < p; o++) {
        const int *a = &L.Dt[B.u[B.n0 + i] * S], *b = &L.Dt[B.d[B.n0 + i] * S];
        int s = 0;
        for (auto &t : orb[o]) s += t[2] * a[t[0]] * b[t[1]];
        F[i * p + o] = s;
    }
    const int qb = n > 5 ? 36 : 30;                               // column o is scaled by 2^-(4n+h), which makes its norm about 1
    vector<int> h(p);
    double f2 = 0;
    for (size_t o = 0; o < p; o++) h[o] = lrint(log2(orb[o].size()) / 2), f2 += orb[o].size() * pow(4.0, -h[o]);
    REQUIRE(qb >= 4 * n + *max_element(h.begin(), h.end()), "integer scale");
    Solver sol(B, e1, qb);
    vector<double> P(p * p);
    double w2 = 0, r2 = 0;
    for (size_t o0 = 0; o0 < p; o0 += M) {
        auto rhs = [&](size_t i, i64 *b) { for (int j = 0; j < M; j++) b[j] = o0 + j < p ? (i64)F[i * p + o0 + j] * (e1.q << (qb - 4 * n - h[o0 + j])) : 0; };
        Vm nr = sol.solve(rhs, 1e-5, 0);
        #pragma omp parallel
        {
            vector<double> loc(p * M);
            double wl = 0;
            #pragma omp for
            for (size_t i = 0; i < N1; i++) {
                double y[M];
                for (int j = 0; j < M; j++) y[j] = double(sol.X[i * M + j]) * B.om[B.n0 + i], wl += y[j] * double(sol.X[i * M + j]);
                for (size_t o = 0; o < p; o++) { double f = F[i * p + o]; for (int j = 0; j < M; j++) loc[o * M + j] += f * y[j]; }
            }
            #pragma omp critical
            {
                w2 += wl;
                for (size_t o = 0; o < p; o++) for (int j = 0; j < M && o0 + j < p; j++) P[o * p + o0 + j] += loc[o * M + j];
            }
        }
        for (double v : nr) r2 += v;
    }
    w2 *= ldexp(1.0, -2 * qb) * (1 + 1e-6), r2 *= pow(ldexp(1.0 / e1.q, -qb), 2) * (1 + 1e-9);
    vector<double> Q(p * p);
    for (size_t a = 0; a < p; a++) for (size_t b = 0; b < p; b++) Q[a * p + b] = (ldexp(P[a * p + b], -4 * n - h[a] - qb) + ldexp(P[b * p + a], -4 * n - h[b] - qb)) / 2;
    double err = (N1 + 200) * U1 * sqrt(w2 * f2) * 1.001, need = sqrt(w2 * r2) + r2 / gap, low = -INFINITY;
    for (double tau = 0.03; tau > 1e-3 && !(low > need); tau /= 2) low = cholesky_bound(Q, p, tau) - 1.01 * err;
    printf("  D>=1: %zu low states, %zu in the block, matrix >= %.4f, needed > %.1e, so H >= %ld/%ld there\n", nlow, p, low, need, (long)e1.p, (long)e1.q), fflush(stdout);
    REQUIRE(low > need * (1 + 1e-9), "lower bound for D>=1");
}

// ---------------------------------------------------------------- Schur complement on D = 0 (proof.md, L4, L5)
bool schur(const Block &B, Frac w, bool ground, const vector<double> &guess, char *line) {
    const int qb = 31;
    size_t m = B.n0;
    double mu = double((i128)e1.p * w.q - (i128)w.p * e1.q) / double(e1.q * w.q);
    REQUIRE(mu > 0, "e1 > z");
    const double goal = 0.045, target = goal * mu / (24 * sqrt(double(m)));
    vector<double> T(m * m);                         // om_a * T_ab, in units 2^-qb / w.q
    double r2 = 0, t0 = now(), last = t0;
    {
        Solver sol(B, w, qb);
        auto rhs = [&](size_t b0) {                  // columns b0, b0+1, ... of A10
            return [&, b0, b1 = min(m, b0 + M)](size_t i, i64 *o) {
                for (int j = 0; j < M; j++) o[j] = 0;
                for (uint32_t k = B.A10.ptr[i]; k < B.A10.ptr[i + 1]; k++) {
                    uint32_t c = B.A10.col[k];
                    if (c >= b0 && c < b1) o[c - b0] += (k < B.A10.mid[i] ? w.q : -w.q) * ((i64)1 << qb);
                }
            };
        };
        auto goal_at = [&](size_t b0) { return target * sqrt(double(*min_element(B.om.begin() + b0, B.om.begin() + min(m, b0 + M)))); };
        int k = 0;
        for (size_t b0 = 0; b0 < m; b0 += M, k ^= 1) {
            size_t b1 = min(m, b0 + M);
            if (helper.in && !b0) sol.load(rhs(b0), goal_at(b0), k);
            if (helper.in && b1 < m) sol.load(rhs(b1), goal_at(b1), k ^ 1);
            Vm nr = sol.solve(rhs(b0), goal_at(b0), k);
            for (size_t b = b0; b < b1; b++) r2 += nr[b - b0] / B.om[b];
            #pragma omp parallel for schedule(dynamic, 64)
            for (size_t a = 0; a < m; a++) {
                i64 v[M];
                row(B.A01, a, sol.X.data(), v);
                for (int j = 0; j < M; j++) v[j] *= -w.q;
                for (uint32_t k = B.A00.ptr[a]; k < B.A00.ptr[a + 1]; k++) {
                    uint32_t c = B.A00.col[k];
                    if (c >= b0 && c < b1) v[c - b0] += (k < B.A00.mid[a] ? w.q : -w.q) * ((i64)1 << qb);
                }
                if (a >= b0 && a < b1) v[a - b0] -= w.p * ((i64)1 << qb);
                for (size_t b = b0; b < b1; b++) T[a * m + b] = double(v[b - b0]) * double(B.om[a]);
            }
            if (now() - last > 60) last = now(), printf("    %zu of %zu columns, %.0f s, %.1f iterations\n", b1, m, last - t0, sol.its / (b0 / M + 1.0)), fflush(stdout);
        }
    }
    r2 *= pow(ldexp(1.0 / w.q, -qb), 2) * (1 + 1e-9);
    double delta = 24 * sqrt(r2) / mu * (1 + 1e-9), rowmax = 0, asym = 0;
    vector<double> G(m * m), s(m);
    for (size_t a = 0; a < m; a++) s[a] = sqrt(ldexp(0.5 / w.q, -qb) / B.om[a]);
    for (size_t a = 0; a < m; a++) {
        double t = 0;
        for (size_t b = 0; b < m; b++) {
            double x = T[a * m + b] * s[a] * s[b], y = T[b * m + a] * s[a] * s[b];
            G[a * m + b] = x + y, t += fabs(x) + fabs(y), asym = max(asym, fabs(x - y));
        }
        rowmax = max(rowmax, t);
    }
    vector<double>().swap(T);
    double err = 10 * U1 * rowmax;                   // conversion, products, square roots, sum
    if (ground) {                                    // positive rank-one term along the approximate lowest vector
        vector<double> y = guess, v(m);
        double low = 0;
        for (int it = 0; it < 3000; it++) {
            double nn = 0;
            for (double t : y) nn += t * t;
            for (double &t : y) t /= sqrt(nn);
            low = 0;
            for (size_t a = 0; a < m; a++) {
                double t = 0;
                #pragma omp simd reduction(+ : t)
                for (size_t b = 0; b < m; b++) t += G[a * m + b] * y[b];
                v[a] = t, low += t * y[a];
            }
            for (size_t a = 0; a < m; a++) y[a] = 25 * y[a] - v[a];
        }
        double nn = 0, c = 2 * fabs(low) + 1, t = 0;
        for (double q : y) nn += q * q;
        for (double &q : y) q *= sqrt(c / nn), t += fabs(q);
        for (size_t a = 0; a < m; a++) for (size_t b = 0; b < m; b++) G[a * m + b] += y[a] * y[b];
        err += 4 * U1 * (rowmax + 2 * t * t);
        printf("  lowest value of the Schur complement about %.4f\n", low);
    }
    double low = -INFINITY;
    for (double tau : {0.04, 0.03, 0.025}) if (!(low > delta)) low = cholesky_bound(G, m, tau) - 1.01 * err;
    bool ok = low > delta;
    printf("  Schur complement at %ld/%ld%s >= %.5f, needed > %.5f: %s  (asymmetry %.0e, %.0f s)\n", (long)w.p, (long)w.q, ground ? " plus a rank-one term" : "", low, delta, ok ? "PASS" : "FAIL", asym, now() - t0);
    snprintf(line, 300, "rows %zu eliminated %zu bound %.5f needed %.5f at %ld/%ld %s", m, B.N - m, low, delta, (long)w.p, (long)w.q, ok ? "PASS" : "FAIL");
    return ok;
}

// ---------------------------------------------------------------- trial vector and Temple's inequality (proof.md, L6)
struct Trial { vector<double> a0; __float128 rho, var; };
template <class T> void apply(const Block &B, const vector<T> &x, vector<T> &y) {
    #pragma omp parallel for schedule(dynamic, 2048)
    for (size_t i = 0; i < B.N; i++) {
        T t = x[i] * (Ub * B.D[i]);
        size_t j = i < B.n0 ? i : i - B.n0;
        for (int part = 0; part < 2; part++) {
            const Csr &m = i < B.n0 ? (part ? B.A01 : B.A00) : (part ? B.A11 : B.A10);
            const T *v = x.data() + (part ? B.n0 : 0);
            for (uint32_t k = m.ptr[j]; k < m.mid[j]; k++) t += v[m.col[k]];
            for (uint32_t k = m.mid[j]; k < m.ptr[j + 1]; k++) t -= v[m.col[k]];
        }
        y[i] = t;
    }
}
Trial trial(const Block &B) {
    size_t N = B.N;
    auto dot = [&](const vector<double> &a, const vector<double> &b) {
        double s = 0;
        #pragma omp parallel for reduction(+ : s)
        for (size_t i = 0; i < N; i++) s += a[i] * b[i] * B.om[i];
        return s;
    };
    vector<double> v(N), start(N), y(N), best(N), old(N);
    uint64_t seed = 12345;
    for (auto &t : start) seed = seed * 6364136223846793005ull + 1442695040888963407ull, t = double(seed >> 11) / 0x1p53 - 0.5;
    for (int restart = 0; restart < 3; restart++) {  // Lanczos in two passes, restarted from the result
        double nn = sqrt(dot(start, start));
        for (auto &t : start) t /= nn;
        const int K = 90;
        vector<double> al, be, c(K, 1);
        for (int pass = 0; pass < 2; pass++) {
            v = start, fill(old.begin(), old.end(), 0.0), fill(best.begin(), best.end(), 0.0);
            for (int k = 0; k < K; k++) {
                if (pass) for (size_t i = 0; i < N; i++) best[i] += c[k] * v[i];
                apply(B, v, y);
                if (!pass) al.push_back(dot(v, y));
                for (size_t i = 0; i < N; i++) y[i] -= al[k] * v[i] + (k ? be[k - 1] * old[i] : 0);
                if (!pass) be.push_back(sqrt(dot(y, y)));
                for (size_t i = 0; i < N; i++) old[i] = v[i], v[i] = y[i] / be[k];
            }
            if (pass) break;
            double lo = -100, hi = 100;              // lowest eigenvalue of the tridiagonal matrix by bisection
            for (int it = 0; it < 200; it++) {
                double md = (lo + hi) / 2, q = 1;
                int neg = 0;
                for (int k = 0; k < K; k++) q = al[k] - md - (k ? be[k - 1] * be[k - 1] / q : 0), q = q == 0 ? 1e-300 : q, neg += q < 0;
                (neg ? hi : lo) = md;
            }
            double th = lo - 1e-9;
            for (int it = 0; it < 4; it++) {         // its eigenvector by inverse iteration
                vector<double> d(K), b = c;
                d[0] = al[0] - th;
                for (int k = 1; k < K; k++) { double f = be[k - 1] / d[k - 1]; d[k] = al[k] - th - f * be[k - 1], b[k] -= f * b[k - 1]; }
                c[K - 1] = b[K - 1] / d[K - 1];
                for (int k = K - 2; k >= 0; k--) c[k] = (b[k] - be[k] * c[k + 1]) / d[k];
                double s = 0;
                for (double t : c) s += t * t;
                for (double &t : c) t /= sqrt(s);
            }
        }
        start = best;
    }
    double mx = 0;
    for (double t : best) mx = max(mx, fabs(t));
    vector<i64> x(N), hx(N);
    for (size_t i = 0; i < N; i++) x[i] = llrint(best[i] * (0x1p40 / mx));
    apply(B, x, hx);
    i128 a = 0, b = 0, c = 0;                        // |x| <= 2^40, |Hx| < 2^47, sum of om < 2^27: everything stays below 2^127
    for (size_t i = 0; i < N; i++) {
        REQUIRE(llabs(hx[i]) < (i64)1 << 47, "128-bit sums");
        a += (i128)x[i] * x[i] * B.om[i], b += (i128)x[i] * hx[i] * B.om[i], c += (i128)hx[i] * hx[i] * B.om[i];
    }
    Trial t;
    t.rho = (__float128)b / (__float128)a, t.var = (__float128)c / (__float128)a - t.rho * t.rho;
    for (size_t i = 0; i < B.n0; i++) t.a0.push_back(best[i] * sqrt(double(B.om[i])));
    return t;
}
string fmt(__float128 v, int up) {                   // 20 decimals, rounded outward; the quadruple operations err by less than 1e-28
    const __float128 ten20 = 1e20;                   // exactly representable
    v = up ? ceilq((v + 1e-24) * ten20) : floorq((v - 1e-24) * ten20);
    char s[64];
    quadmath_snprintf(s, 64, "%.20Qf", v / ten20);
    return s;
}

int main(int argc, char **argv) try {
    vector<string> a(argv + 1, argv + argc);
    string ground = "k0:Da:+", file;
    auto integer = [](const string &t) {
        size_t used = 0;
        i64 v = 0;
        try { v = stoll(t, &used); } catch (...) { used = 0; }
        REQUIRE(used == t.size() && used > 0, "integer option");
        return v;
    };
    auto frac = [&](const string &t) { auto k = t.find('/'); return k == string::npos ? Frac{integer(t), 1} : Frac{integer(t.substr(0, k)), integer(t.substr(k + 1))}; };
    while (a.size() && a[0][0] == '-') {
        REQUIRE(a.size() > 1, "option value");
        if (a[0] == "-n") n = integer(a[1]);
        else if (a[0] == "-z") z = frac(a[1]);
        else if (a[0] == "-nu") nu = frac(a[1]);
        else if (a[0] == "-e1") e1 = frac(a[1]);
        else if (a[0] == "-K") Kcut = integer(a[1]);
        else if (a[0] == "-g") ground = a[1];
        else if (a[0] == "-log") file = a[1];
        else if (a[0] == "-gpu") helper.start(a[1]);
        else REQUIRE(false, "unknown option");
        a.erase(a.begin(), a.begin() + 2);
    }
    REQUIRE(a.size(), "usage: verify [options] quick | all | block numbers");
    REQUIRE(n >= 2 && n <= 7, "2 to 7 electrons per spin");
    REQUIRE(Kcut % 2 == 0 && Kcut >= -24 && Kcut <= 0, "the cut is an even integer from -24 to 0");       // proof.md, L3
    for (Frac f : {z, nu, e1}) REQUIRE(f.q > 0 && (f.q & (f.q - 1)) == 0 && f.q <= 128 && llabs(f.p) < 24 * f.q, "fractions with denominator 2^k <= 128");
    double t0 = now();
    model();
    auto dim = count_dimensions();
    auto bl = cover(false);
    REQUIRE(bl.size() == 32, "32 blocks");
    vector<int> todo;
    if (a[0] == "all") {
        for (int i = 0; i < 32; i++) todo.push_back(i);
        stable_sort(todo.begin(), todo.end(), [&](int i, int j) { return dim[bl[i].name] < dim[bl[j].name]; });
    }
    else if (a[0] == "quick") { for (int i = 0; i < 32; i++) if (bl[i].name.find("S4+") != string::npos) todo.push_back(i); }
    else for (auto &s : a) todo.push_back(integer(s));
    char tag[300];
    snprintf(tag, 300, "n=%d U=%d z=%ld/%ld nu=%ld/%ld e1=%ld/%ld K=%d ground=%s", n, Ub, (long)z.p, (long)z.q, (long)nu.p, (long)nu.q, (long)e1.p, (long)e1.q, Kcut, ground.c_str());
    printf("periodic 4x4 lattice, t = 1, U = %d, no diagonal hopping, %d up + %d down electrons\n%s, %d threads\n", Ub, n, n, tag, omp_get_max_threads());
    map<string, bool> done;
    size_t resumed = 0;
    if (file.size()) { ifstream f(file); string l; while (getline(f, l)) if (l.find(tag) != string::npos) done[l.substr(0, l.find(' '))] = l.find("PASS") != string::npos; resumed = done.size(); }
    Low L;
    printf("%zu Slater determinants per spin, %.0f s\n", L.sets.size(), now() - t0), fflush(stdout);
    Trial tv;
    {
        int g = -1;
        for (int i = 0; i < 32; i++) if (bl[i].name == ground) g = i;
        REQUIRE(g >= 0, "ground block name");
        Block B(bl[g].gens, dim[ground]);
        tv = trial(B);
        printf("trial vector in block %d (%s, %zu states): <H> = %s, squared residual %.3e, %.0f s\n", g, ground.c_str(), B.N, fmt(tv.rho, 1).c_str(), (double)tv.var, now() - t0), fflush(stdout);
    }
    for (int i : todo) {
        REQUIRE(i >= 0 && i < 32, "block number");
        if (done.count(bl[i].name)) continue;
        double t = now();
        printf("[%d] %s\n", i, bl[i].name.c_str()), fflush(stdout);
        char line[300] = "FAIL";
        bool ok = false;
        try {
            Block B(bl[i].gens, dim[bl[i].name]);
            printf("  %zu states, %zu without double occupancy, %zu matrix elements, %.0f s\n", B.N, B.n0, B.A11.col.size(), now() - t), fflush(stdout);
            step1(B, L);
            bool g = bl[i].name == ground;
            ok = schur(B, g ? nu : z, g, tv.a0, line);
        } catch (int) {}
        done[bl[i].name] = ok;
        printf("  %.0f s\n", now() - t), fflush(stdout);
        if (file.size()) ofstream(file, ios::app) << bl[i].name << " " << line << " " << tag << " " << now() - t << " s\n";
    }
    string failed, missing;
    for (auto &b : bl) if (!done.count(b.name)) missing += " " + b.name; else if (!done[b.name]) failed += " " + b.name;
    __float128 v = (__float128)nu.p / nu.q, zz = (__float128)z.p / z.q;
    REQUIRE(tv.rho < v && tv.var > -1e-27, "trial energy below nu");
    __float128 lo = min(zz, tv.rho - tv.var / (v - tv.rho));
    string bounds = fmt(lo, 0) + " <= E0 <= " + fmt(tv.rho, 1);
    int status = failed.size() ? 1 : missing.size() ? 2 : resumed ? 3 : 0;
    if (status == 1) printf("NOT PROVED, blocks failed:%s; not run:%s\n", failed.c_str(), missing.size() ? missing.c_str() : " none");
    if (status == 2) printf("INCOMPLETE RUN, nothing is proved; blocks not run:%s\nIF they pass, %s\n", missing.c_str(), bounds.c_str());
    if (status == 3) printf("RESUMED RUN: %zu blocks taken from the log, not proved by this run\n", resumed);
    if (status == 0 && n == 7 && Ub == 8) printf("PROVED for 7 up + 7 down electrons, U = 8: %s   (width %.1e, per site %.1e)\n", bounds.c_str(), (double)(tv.rho - lo), (double)(tv.rho - lo) / 16);
    if (status == 0 && !(n == 7 && Ub == 8)) printf("TEST CASE, %d up + %d down electrons, U = %d, all 32 blocks passed: %s\n", n, n, Ub, bounds.c_str());
    printf("%.0f s\n", now() - t0), helper.close_file();
    return status;
} catch (int) { return 1; }
