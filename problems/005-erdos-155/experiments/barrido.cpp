// Barrido exacto de 29 marcas. El índice 7 separa los lotes disjuntos.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#ifdef NDEBUG
#error "Compilar con aserciones."
#endif
using namespace std;

constexpr int R = 7, H = 10;
constexpr int order[10] = {0, 1, 2, 3, 7, 9, 8, 6, 4, 5};
constexpr int proj[10][9][7] = {
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {{1, 10, 3, 0, 14, 4, 9}, {1, 10, 3, 14, 0, 4, 9}},
    {{0, 1, 0, 0, 2, 0, 1},
     {0, 1, 0, 2, 0, 0, 1},
     {0, 3, 4, 0, 0, 0, 5},
     {1, 3, 3, 0, 0, 4, 2},
     {1, 10, 3, 0, 14, 4, 9},
     {1, 10, 3, 14, 0, 4, 9},
     {2, 5, 0, 0, 7, 8, 0},
     {2, 5, 0, 7, 0, 8, 0},
     {5, 9, 7, 0, 0, 20, 0}},
    {{0, 2, 2, 0, 1, 0, 3},
     {0, 2, 2, 1, 0, 0, 3},
     {1, 10, 3, 0, 14, 4, 9},
     {1, 10, 3, 14, 0, 4, 9},
     {2, 14, 0, 0, 25, 8, 9},
     {2, 14, 0, 25, 0, 8, 9}},
};
constexpr int len[10] = {0, 0, 0, 0, 0, 0, 0, 2, 9, 6};
int L, miss, residue, parts;
constexpr int w[R] = {2, 20, 6, 19, 9, 8, 18}, s[R] = {57, 83, 108, 128, 132, 157, 175};
const char* mask[R] = {"43211222222222222222221143210", "54322333333333333333322543210",
                       "65433444444444444444336543210", "65544555555555555554456543210",
                       "76544555555555555554476543210", "87656666666666666665876543210",
                       "98766777776677777669876543210"};
int a[H], b[H], c[R][29], th[R], coeff[H][9];
int profiles;
long long survive, branches, assigned, joins[11], nine;
uint64_t checkSum;
struct V {
    int v[7];
};

using U = uint64_t;
struct Entry {
    int p, pen;
    V delta;
};
Entry cand[10][2][600];
int unit[10][10][600];
int dot(const int* w, const V& r) {
    int z = 0;
    for (int u = 0; u < R; u++)
        z += w[u] * r.v[u];
    return z;
}
U get(const U* t, int x) {
    int i = x / 64, j = x % 64;
    assert(x >= 0);
    return (t[i] >> j) | ((t[i + 1] << (63 - j)) << 1);
}
struct State {
    U mask[12], sum[22], diff[22];
    int marks[29];
    int n;
    // Al añadir p, y+p no puede ser una suma previa, ni y-p una diferencia previa.
    void put(int p) {
        for (int i = 0; i < n; i++) {
            int y = marks[i], d = p - y;
            diff[(592 + d) / 64] |= 1ull << ((592 + d) % 64);
            diff[(592 - d) / 64] |= 1ull << ((592 - d) % 64);
            sum[(p + y) / 64] |= 1ull << ((p + y) % 64);
        }
        marks[n++] = p;
        sum[(2 * p) / 64] |= 1ull << ((2 * p) % 64);
        for (int i = 0; i < 10; i++)
            mask[i] &= ~(get(sum, p + 64 * i) | get(diff, 592 - p + 64 * i));
        for (int i = 0; i < n; i++) {
            int y = marks[i];
            if ((p + y) % 2 == 0) {
                int z = (p + y) / 2;
                mask[z / 64] &= ~(1ull << (z % 64));
            }
        }
    }
    int range(int lo, int hi, int skip) const {
        if (lo > hi)
            return 650;
        for (int i = lo / 64; i <= hi / 64; ++i) {
            U m = mask[i];
            if (i == lo / 64)
                m &= ~0ull << (lo % 64);
            if (i == hi / 64)
                m &= ~0ull >> (63 - hi % 64);
            int k = popcount(m);
            if (k <= skip)
                skip -= k;
            else {
                while (skip-- > 0)
                    m &= m - 1;
                return i * 64 + countr_zero(m);
            }
        }
        return 650;
    }
};
int low[29];
int entries(int k, int* A, Entry* out, int maxpen, State& state, bool right) {
    int i = order[k], lo = 0, hi = L, prev = -1, after = 10;
    for (int u = 0; u < k; u++) {
        int j = order[u];
        if (j < i && j > prev) {
            prev = j;
            lo = A[j] + low[i - j];
        } else if (j > i && j < after) {
            after = j;
            hi = A[j] - low[j - i];
        }
    }
    auto f = [&](int p) {
        int z = 0;
        for (int u = 0; u < k; u++) {
            int j = order[u];
            z += unit[i][j][abs(p - A[j])];
        }
        return z;
    };
    int x = lo, y = hi;
    while (x < y) {
        int z = (x + y) / 2;
        if (f(z) <= f(z + 1))
            y = z;
        else
            x = z + 1;
    }
    if (x > hi || f(x) > maxpen)
        return 0;
    int first = x, last = x;
    while (first > lo && f(first - 1) <= maxpen)
        first--;
    while (last < hi && f(last + 1) <= maxpen)
        last++;
    int n = 0;
    for (int p = first; p <= last; p++) {
        int actual = right ? L - p : p;
        if (!((state.mask[actual / 64] >> (actual % 64)) & 1))
            continue;
        V delta = {};
        for (int t = 0; t < k; t++) {
            int j = order[t], r = min(i, j), v = max(i, j), d = abs(p - A[j]);
            for (int z = 0; z < R; z++)
                delta.v[z] += max(0, (r + mask[z][r] - '0' >= v ? 1 : -1) * (d - th[z]));
        }
        int pen = dot(w, delta);
        assert(pen <= maxpen);
        for (int z = 0; z < R; z++)
            delta.v[z] -= c[z][i] * p;
        out[n++] = {p, pen, delta};
    }
    return n;
}
int rankorder[11][10];
bool finish(State& st, int lo, int hi) {
    if (st.n == 29) {
        cerr << "Testigo";
        for (int p : st.marks)
            cerr << ' ' << p;
        cerr << endl;
        return true;
    }
    if (st.range(lo, hi, 28 - st.n) > hi)
        return false;
    if (st.n == 20)
        ++nine;
    for (int p = st.range(lo, hi, 0); p <= hi; p = st.range(p + 1, hi, 0)) {
        State child = st;
        child.put(p);
        if (finish(child, p + 1, hi))
            return true;
    }
    return false;
}
using Price = short __attribute__((ext_vector_type(8)));
Price table[10][10][590], start[2][7][590];
void prices() {
    for (int i = 4; i <= 6; i++)
        for (int j = 0; j < 10; j++)
            if (i != j) {
                int l = min(i, j), u = max(i, j);
                for (int d = 0; d <= L; d++) {
                    Price p = {};
                    for (int r = 0; r < R; r++)
                        p[r] = max(0, (l + mask[r][l] - '0' >= u ? 1 : -1) * (d - th[r]));
                    table[i][j][d] = p;
                }
            }
}
void prepare() {
    for (int i = 4; i <= 6; i++)
        for (int side = 0; side < 2; side++) {
            int* t = side ? b : a;
            for (int j = t[3] + 1; j < L; j++) {
                start[side][i][j] =
                    table[i][0][j] + table[i][1][j - t[1]] + table[i][2][j - t[2]] + table[i][3][j - t[3]];
                for (int r = 0; r < R; r++)
                    start[side][i][j][r] -= j * c[r][i];
            }
        }
}
inline bool test(U* t, int x) {
    return t[x >> 6] >> (x & 63) & 1;
}
// Fijadas catorce marcas, resolver las columnas 6, 4 y 5.
struct Terminal {
    State& st;
    explicit Terminal(State& s) : st(s) {}
    template <int i, int side> inline Price val(int j) {
        int* t = side ? b : a;
        Price p = start[side][i][j] + table[i][7][t[7] - j] + table[i][8][t[8] - j] + table[i][9][t[9] - j];
        if constexpr (i == 4 || i == 5)
            p += table[i][6][t[6] - j];
        if constexpr (i == 5)
            p += table[i][4][j - t[4]];
        return p;
    }
    inline U avoid(int x, int y) { return get(st.diff, 592 + x - y) | get(st.sum, x + y); }
    template <int i> inline U legal(int pos, int top) {
        U q = get(st.mask, pos);
        if (top - pos < 63)
            q &= (1ull << (top - pos + 1)) - 1;
        if constexpr (i == 4 || i == 5)
            q &= ~(avoid(pos, a[6]) | avoid(pos, L - b[6]));
        if constexpr (i == 5)
            q &= ~(avoid(pos, a[4]) | avoid(pos, L - b[4]));
        return q;
    }
    __attribute__((noinline)) void final(const Price& d) {
        if (d[0] > 0 || d[1] > 0 || d[2] > 0 || d[3] > 0 || d[4] > 0 || d[5] > 0 || d[6] > 0)
            return;
        joins[10]++;
        State u = st;
        for (int i = 4; i <= 6; i++) {
            if (!test(u.mask, a[i]))
                return;
            u.put(a[i]);
            if (!test(u.mask, L - b[i]))
                return;
            u.put(L - b[i]);
        }
        survive++;
        uint64_t value = 0;
        for (int j = 0; j < 10; j++)
            value = (value * 601 + a[j]) * 601 + b[j];
        checkSum += value;
        if (finish(u, a[9] + 1, L - b[9] - 1))
            throw runtime_error("Se encontró una regla");
    }
    template <int i> inline void pairs(const Price& u, int lo, int hi) {
        constexpr int left = i == 5 ? 4 : 3, right = i == 6 ? 7 : 6;
        int rlow = L - b[right] + low[right - i], rhigh = L - b[left] - low[i - left];
        int xlow = max(a[left] + low[i - left], rlow - L + lo),
            xhigh = min(a[right] - low[right - i], rhigh - L + hi);
        for (int base = xlow; base <= xhigh; base += 64) {
            U X = legal<i>(base, xhigh);
            while (X) {
                int x = a[i] = base + countr_zero(X);
                X &= X - 1;
                int lowy = max(rlow, L + x - hi), highy = min(rhigh, L + x - lo);
                for (int pos = lowy; pos <= highy; pos += 64) {
                    U Y = legal<i>(pos, highy) & ~avoid(pos, x);
                    if (!Y)
                        continue;
                    Price t = u + val<i, 0>(x);
                    while (Y) {
                        int y = pos + countr_zero(Y);
                        Y &= Y - 1;
                        b[i] = L - y;
                        auto q = t + val<i, 1>(L - y);
                        if constexpr (i == 6) {
                            if (q[3] > 0 || q[4] > 0)
                                continue;
                            int A = max((q[1] + 1) / 2, int(q[2]));
                            int B = -q[6] / 2;
                            if (A > B)
                                continue;
                            int l0 = (q[0] + A + 3) / 4, l1 = -q[5] - A;
                            if (l0 > l1)
                                continue;
                            joins[8]++;
                            pairs<4>(q, l0, l1);
                        } else if constexpr (i == 4) {
                            if (q[3] > 0 || q[4] > 0)
                                continue;
                            int m0 = max((q[1] + 1) / 2, int(q[2])), m1 = min({-q[0], -q[5], -q[6] / 2});
                            if (m0 > m1)
                                continue;
                            joins[9]++;
                            pairs<5>(q, m0, m1);
                        } else
                            final(q);
                    }
                }
            }
        }
    }
    void run(const V& rhs) {
        Price u = {};
        for (int r = 0; r < R; r++)
            u[r] = rhs.v[r];
        int v0 = max({int(u[3]), int(u[4]), (2 * u[2] + u[6] + 2) / 3, (u[0] + 4 * u[5] + 5 * u[2] + 8) / 9});
        int v1 = min((-u[1] - u[6]) / 2, (-2 * u[0] - 8 * u[5] - 5 * u[1]) / 7);
        if (v0 > v1)
            return;
        joins[7]++;
        pairs<6>(u, v0, v1);
    }
};

void dfs(int k, const V& rhs, int budget, State& st) {
    int i = order[k], lo = 0, hi = L - 1;
    for (int j = 1, d = 0; j <= 10; j++) {
        do {
            d++;
        } while (st.diff[(592 + d) / 64] & (1ull << ((592 + d) % 64)));
        low[j] = low[j - 1] + d;
    }
    int mingaps = 0, remain = 0, idx[20], z[20];
    for (int r = 0; r < k; r++) {
        int h = rankorder[k][r];
        idx[r] = h;
        z[r] = a[h];
        idx[2 * k - 1 - r] = 28 - h;
        z[2 * k - 1 - r] = L - b[h];
    }
    for (int j = 1; j < 2 * k; j++) {
        int gap = idx[j] - idx[j - 1];
        if (gap == 1)
            continue;
        int span = z[j] - z[j - 1];
        if (gap <= 10 && span < low[gap])
            return;
        if (st.range(z[j - 1] + 1, z[j] - 1, gap - 2) >= z[j])
            return;
        mingaps += span;
        remain += gap;
    }
    if (remain <= 10 && mingaps < low[remain])
        return;
    if (k == 5) {
        if (branches++ % parts != residue)
            return;
        ++assigned;
    }
    if (k == 7) {
        Terminal te{st};
        te.run(rhs);
        return;
    }
    for (int t = 0; t < len[i]; t++) {
        int u = dot(proj[i][t], rhs), v = coeff[i][t];
        if (v == 0 && u > 0)
            return;
        if (v > 0 && u > 0)
            lo = max(lo, (u + v - 1) / v);
        if (v < 0)
            hi = min(hi, u / v);
    }
    if (lo > hi)
        return;
    Entry *A = cand[k][0], *B = cand[k][1];
    int na = entries(k, a, A, budget, st, false);
    if (!na)
        return;
    int nb = entries(k, b, B, budget, st, true);
    if (!nb)
        return;
    for (int l = 0; l < na; l++) {
        auto& X = A[l];
        int p = X.p;
        if (p + B[nb - 1].p < lo || p + B[0].p > hi)
            continue;
        State left = st;
        left.put(p);
        for (int r = 0; r < nb; r++) {
            auto& Y = B[r];
            int q = Y.p;
            if (q + p < lo)
                continue;
            if (q + p > hi)
                break;
            if (X.pen + Y.pen > budget)
                continue;
            if ((left.mask[(L - q) / 64] >> ((L - q) % 64)) & 1) {
                V next = {};
                for (int j = 0; j < R; j++)
                    next.v[j] = rhs.v[j] + X.delta.v[j] + Y.delta.v[j];
                bool ok = true;
                for (int t = 0; t < len[i]; t++)
                    if (dot(proj[i][t], next) > 0) {
                        ok = false;
                        break;
                    }
                if (ok) {
                    a[i] = p;
                    b[i] = q;
                    State child = left;
                    child.put(L - q);
                    dfs(k + 1, next, budget - X.pen - Y.pen, child);
                }
            }
        }
    }
}

void profile(int budget) {
    State state = {};
    for (int i = 0; i <= L; i++)
        state.mask[i / 64] |= 1ull << (i % 64);
    for (int j = 0; j < 4; j++)
        for (int x : {a[j], L - b[j]}) {
            if (!test(state.mask, x))
                return;
            state.put(x);
        }
    V rhs{};
    for (int r = 0; r < R; r++) {
        rhs.v[r] = s[r] * (s[r] + 1) / 2 + max(0, s[r] + 1 - miss);
        for (int i = 0; i < 10; i++) {
            rhs.v[r] += L * c[r][i];
            if (i < 4)
                rhs.v[r] -= (a[i] + b[i]) * c[r][i];
        }
    }
    assert(-dot(w, rhs) == budget);
    ++profiles;
    prepare();
    dfs(4, rhs, budget, state);
}

void initial(int budget) {
    for (int u = 11; 82 * (2 * u - 21) <= budget; u++) {
        int remaining = budget - 82 * (2 * u - 21);
        for (int v = 36 - u; 74 * (u + v - 36) <= remaining; v++) {
            for (a[2] = a[1] + 1; a[2] < u - b[1]; a[2]++) {
                b[2] = u - a[2];
                for (a[3] = a[2] + 1; a[3] < v - b[2]; a[3]++) {
                    b[3] = v - a[3];
                    profile(remaining - 74 * (u + v - 36));
                }
            }
        }
    }
}

int main(int argc, char** argv) {
    if (argc != 7)
        throw invalid_argument("diámetro ausencia hueco1 hueco2 lote total");
    L = stoi(argv[1]);
    miss = stoi(argv[2]);
    int first = stoi(argv[3]), second = stoi(argv[4]);
    residue = stoi(argv[5]);
    parts = stoi(argv[6]);
    assert(585 <= L && L <= 587 && 105 <= miss && miss <= L + 1);
    assert((first == 0 && second == 0) || (1 <= first && first < second && second <= 10));
    assert(0 <= residue && residue < parts);
    int budget = 1242 * L - 726167;
    for (int r = 0; r < R; r++) {
        int np = 0;
        for (int i = 0; i < 29; i++)
            for (int j = i + 1; j < 29; j++) {
                bool use = j <= i + mask[r][i] - '0';
                assert(use == (j - i <= mask[r][28 - j] - '0'));
                if (use) {
                    c[r][i]--;
                    c[r][j]++;
                    np++;
                }
            }
        assert(np == s[r]);
        for (int i = 0; i <= 14; i++)
            assert(c[r][i] == -c[r][28 - i] && (i < 10 || c[r][i] == 0));
        th[r] = s[r] + (miss <= s[r]);
        budget -= w[r] * max(0, s[r] + 1 - miss);
        for (int i = 0; i < 10; i++)
            for (int j = 0; j < i; j++)
                for (int d = 1; d <= L; d++)
                    unit[i][j][d] = unit[j][i][d] +=
                        w[r] * max(0, (j + mask[r][j] - '0' >= i ? 1 : -1) * (d - th[r]));
    }
    for (int k = 4; k <= 7; k++) {
        copy(order, order + k, rankorder[k]);
        sort(rankorder[k], rankorder[k] + k);
        int i = order[k];
        for (int t = 0; t < len[i]; t++)
            for (int j = k; j < 10; j++) {
                int z = 0;
                for (int r = 0; r < R; r++) {
                    assert(proj[i][t][r] >= 0);
                    z += c[r][order[j]] * proj[i][t][r];
                }
                if (j > k)
                    assert(!z);
                else
                    coeff[i][t] = z;
            }
    }
    prices();
    for (a[1] = 1; a[1] < 3 + budget / 383; a[1]++)
        for (b[1] = a[1] + 1; b[1] <= 3 + budget / 383 - a[1]; b[1]++)
            if (first == 0 || (a[1] == first && b[1] == second))
                initial(budget - 383 * (a[1] + b[1] - 3));
    cout << L << ' ' << miss << ' ' << first << ' ' << second << ' ' << residue << ' ' << parts << ' '
         << profiles << ' ' << branches << ' ' << assigned;
    for (int j = 7; j <= 10; j++)
        cout << ' ' << joins[j];
    cout << ' ' << survive << ' ' << nine << ' ' << checkSum << '\n';
}
