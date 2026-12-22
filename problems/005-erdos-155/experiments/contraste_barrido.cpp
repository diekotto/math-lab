// Recorrido por diferencias absolutas. Órdenes 7,8,9 y 4,6,5.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#ifdef NDEBUG
#error Se necesitan comprobaciones
#endif
using namespace std;

using Bits = uint64_t;
struct Bill {
    int v[7];
    Bill operator+(const Bill& b) const {
        Bill t;
        for (int i = 0; i < 7; i++)
            t.v[i] = v[i] + b.v[i];
        return t;
    }
    int dot(const Bill& b) const {
        int s = 0;
        for (int i = 0; i < 7; i++)
            s += v[i] * b.v[i];
        return s;
    }
};
const Bill w = {2, 20, 6, 19, 9, 8, 18};
const Bill sizes = {57, 83, 108, 128, 132, 157, 175}, outer = {3, 6, 10, 15, 15, 21, 26};
const Bill col[10] = {{},
                      {-2, -3, -4, -4, -5, -6, -7},
                      {0, -1, -2, -3, -3, -4, -5},
                      {2, 1, 0, -1, -1, -2, -3},
                      {3, 2, 1, 0, 0, -2, -2},
                      {-1, 2, 1, 0, 0, -1, -2},
                      {-1, -1, 2, 1, 1, 0, -1},
                      {0, -1, -1, 0, 2, 1, 0},
                      {0, 0, -1, -1, -1, 2, 1},
                      {0, 0, 0, -1, -1, -1, 2}};
const Bill cut[3][6] = {{{1, 10, 3, 14, 0, 4, 9}, {1, 10, 3, 0, 14, 4, 9}},
                        {{0, 1, 0, 2, 0, 0, 1}, {0, 1, 0, 0, 2, 0, 1}, {1, 3, 3, 0, 0, 4, 2}},
                        {{0, 1, 0, 2, 0, 0, 1},
                         {2, 5, 0, 7, 0, 8, 0},
                         {0, 1, 0, 0, 2, 0, 1},
                         {2, 5, 0, 0, 7, 8, 0},
                         {0, 3, 4, 0, 0, 0, 5},
                         {5, 9, 7, 0, 0, 20, 0}}};
const int amount[] = {2, 3, 6};
int L, miss, h1, h2, part, parts;
long long starts, parents, tasks, total[4], valid, openNine;
Bits checksum;
struct Points {
    int x[10];
} a, b;
const int order[] = {0, 1, 2, 3, 7, 8, 9, 4, 6, 5};
Bill penalty[10][10][589], origin;
Bill priced[2][10][589];
void init() {
    const char* edges[] = {"4321122222", "5432233333", "6543344444", "6554455555",
                           "7654455555", "8765666666", "9876677777"};
    for (int r = 0; r < 7; r++) {
        int s = sizes.v[r], t = s + int(s >= miss);
        origin.v[r] = s * (s + 1) / 2 + max(0, s + 1 - miss) - outer.v[r] * L;
        for (int i = 0; i < 10; i++)
            for (int j = 0; j < i; j++) {
                bool in = i - j <= edges[r][j] - '0';
                for (int d = 0; d <= L; d++)
                    penalty[j][i][d].v[r] = penalty[i][j][d].v[r] = max(0, t - d) + in * (d - t);
            }
    }
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < amount[i]; j++) {
            for (int v : cut[i][j].v)
                assert(v >= 0);
            for (int k = 5 + i; k < 10; k++)
                assert(cut[i][j].dot(col[order[k]]) == 0);
        }
}
// Inserción exacta, también para los extremos no contiguos.
struct Dist {
    Bits d[10];
    bool add(int val) {
        Bits m = Bits(1) << (val % 64);
        Bits& z = d[val / 64];
        if (z & m)
            return false;
        z |= m;
        return true;
    }
    bool has(int v) const { return d[v / 64] >> (v % 64) & 1; }
    int shortest(int n) const {
        int sum = 0;
        for (int i = 1; n; i++)
            if (!has(i)) {
                sum += i;
                n--;
            }
        return sum;
    }
};
bool insert(Dist& e, const Points& left, const Points& right, int k, int x, int y) {
    if (!e.add(L - x - y))
        return false;
    for (int u = 0; u < k; u++) {
        int i = order[u];
        if (!e.add(abs(x - left.x[i])) || !e.add(abs(y - right.x[i])) || !e.add(L - x - right.x[i]) ||
            !e.add(L - y - left.x[i]))
            return false;
    }
    return true;
}
bool complete(const Dist& e, int* v, int n, int end) {
    if (n == 29) {
        for (int i = 0; i < n; i++)
            cerr << v[i] << ' ';
        cerr << endl;
        return true;
    }
    for (int z = (n == 20 ? a.x[9] + 1 : v[n - 1] + 1); z <= end - (29 - n); z++) {
        Dist f = e;
        int i = 0;
        while (i < n && f.add(abs(z - v[i])))
            i++;
        if (i == n) {
            v[n] = z;
            if (complete(f, v, n + 1, end))
                return true;
        }
    }
    return false;
}

struct Map {
    Bits bits[22] = {};
    void set(int x) { bits[x / 64] |= Bits(1) << (x & 63); }
    Bits block(int x) const {
        auto t = bits + x / 64;
        __uint128_t v = __uint128_t(t[1]) << 64 | t[0];
        return Bits(v >> (x % 64));
    }
};
struct Ends {
    const Dist& base;
    int p[29] = {};
    Map delta{}, sum[2]{}, allowed[2]{};
    explicit Ends(const Dist& e) : base(e) {}
    // Reconstruir de una vez las posiciones posibles respecto a las catorce marcas.
    bool prepare() {
        if (L - b.x[9] - a.x[9] < base.shortest(10))
            return false;
        Map half{};
        for (int j = 0; j < 7; j++) {
            int i = order[j];
            p[2 * j] = a.x[i];
            p[2 * j + 1] = L - b.x[i];
        }
        delta.set(640);
        for (int i = 0; i < 14; i++)
            for (int j = 0; j <= i; j++) {
                delta.set(640 + p[i] - p[j]);
                delta.set(640 + p[j] - p[i]);
                int z = p[i] + p[j];
                sum[0].set(z);
                sum[1].set(2 * L - z);
                if (!(z & 1))
                    half.set(z / 2);
            }
        int room = 0;
        for (int r = 0; r <= L; r += 64) {
            Bits m = ~half.bits[r / 64];
            for (int i = 0; i < 14; i++)
                m &= ~delta.block(640 + r - p[i]);
            allowed[0].bits[r / 64] = m;
            while (m) {
                int x = r + countr_zero(m);
                m &= m - 1;
                if (x > L)
                    break;
                if (a.x[9] < x && x < L - b.x[9])
                    room++;
                if (L - b.x[7] < x && x < L - b.x[3])
                    allowed[1].set(L - x);
            }
        }
        return room >= 9;
    }
    int room(const Dist& full) {
        int n = 0;
        for (int j = a.x[9] + 1; j < L - b.x[9]; j += 64) {
            Bits m = allowed[0].block(j);
            while (m) {
                int x = j + countr_zero(m);
                m &= m - 1;
                if (x >= L - b.x[9])
                    break;
                Dist test = full;
                int k = 0;
                while (k < 20 && test.add(abs(x - p[k])))
                    ++k;
                if (k == 20 && ++n == 9)
                    return n;
            }
        }
        return n;
    }
    // Volver a comprobar las noventa y nueve distancias de las seis marcas nuevas.
    __attribute__((noinline)) void assess() {
        Dist full = base;
        for (int j = 0; j < 3; j++) {
            int i = order[7 + j];
            p[14 + 2 * j] = a.x[i];
            p[15 + 2 * j] = L - b.x[i];
            if (!insert(full, a, b, 7 + j, a.x[i], b.x[i]))
                return;
        }
        valid++;
        Bits h = 0;
        for (int i = 0; i < 10; i++)
            h = h * 361201 + a.x[i] * 601 + b.x[i];
        checksum += h;
        if (room(full) == 9) {
            openNine++;
            if (complete(full, p, 20, L - b.x[9]))
                throw runtime_error("Solución");
        }
    }

    template <int side> Bits ban(int z, int placed) const {
        return delta.block(640 + z - placed) | sum[side].block(z + placed);
    }
    template <int i, int side> Bits candidates(int lo, int hi) const {
        Bits m = allowed[side].block(lo);
        if (hi - lo < 63)
            m &= ~Bits(0) >> (63 - hi + lo);
        constexpr int current = i == 4 ? 7 : (i == 6 ? 8 : 9);
        for (int k = 7; k < current; k++) {
            int j = order[k];
            if constexpr (side == 0)
                m &= ~(ban<0>(lo, a.x[j]) | ban<0>(lo, L - b.x[j]));
            else
                m &= ~(ban<1>(lo, b.x[j]) | ban<1>(lo, L - a.x[j]));
        }
        return m;
    }
    template <int i, int side> Bill cost(int q) {
        const int* t = side ? b.x : a.x;
        Bill r = priced[side][i][q];
        constexpr int current = i == 4 ? 7 : (i == 6 ? 8 : 9);
        for (int k = 4; k < current; k++) {
            int h = order[k];
            r = r + penalty[i][h][abs(t[h] - q)];
        }
        return r;
    }
    int g[5] = {};
    // Los tres sistemas tras eliminar 5, después 6, se detallan en la prueba.
    template <int i> void tails(const Bill& r, int least, int most) {
        if (least > most)
            return;
        constexpr int il = i == 4 ? 3 : 4, ir = i == 5 ? 6 : 7;
        ++total[i == 4 ? 0 : i == 6 ? 1 : 2];
        int lowB = b.x[il] + g[i - il], highB = b.x[ir] - g[ir - i];
        int top = min(a.x[ir] - g[ir - i], most - lowB);
        for (int l = max(a.x[il] + g[i - il], least - highB); l <= top; l += 64) {
            Bits A = candidates<i, 0>(l, top);
            while (A) {
                int x = l + countr_zero(A);
                A &= A - 1;
                a.x[i] = x;
                int stop = min(highB, most - x);
                for (int o = max(lowB, least - x); o <= stop; o += 64) {
                    Bits B = candidates<i, 1>(o, stop) & ~ban<1>(o, L - x);
                    if (!B)
                        continue;
                    Bill q = r + cost<i, 0>(x);
                    while (B) {
                        int y = o + countr_zero(B);
                        B &= B - 1;
                        b.x[i] = y;
                        Bill now = q + cost<i, 1>(y);
                        auto* d = now.v;
                        if constexpr (i == 4) {
                            int lo = max({1, d[3], d[4], d[0] + d[2], (d[2] + d[5] + 1) / 2,
                                          (2 * d[2] + d[6] + 2) / 3}),
                                hi = min(
                                    {L - 1, -(2 * d[0] + d[1]) / 3, -(d[1] + 2 * d[5]), -(d[1] + d[6]) / 2});
                            if (lo <= hi)
                                tails<6>(now, lo, hi);
                        } else if constexpr (i == 6) {
                            if (d[3] > 0 || d[4] > 0)
                                continue;
                            int lo = max({1, (d[1] + 1) / 2, d[2]}),
                                hi = min({L - 1, -d[0], -d[5], -d[6] / 2});
                            if (lo <= hi)
                                tails<5>(now, lo, hi);
                        } else if (*max_element(d, d + 7) <= 0) {
                            total[3]++;
                            assess();
                        }
                    }
                }
            }
        }
    }
    void solve(const Bill& rhs) {
        const int* d = rhs.v;
        if (d[1] + 2 * d[3] + d[6] > 0 || d[1] + 2 * d[4] + d[6] > 0 || 3 * d[1] + 4 * d[2] + 5 * d[6] > 0)
            return;
        int lo = max({1, (2 * d[0] + d[1] + 3 * d[3] + 7) / 8, (2 * d[0] + d[1] + 3 * d[4] + 7) / 8,
                      (5 * d[0] + d[1] + 3 * d[2] + 19) / 20}),
            hi = min({L - 1, -(d[1] + d[3] + 2 * d[5]) / 2, -(d[1] + d[4] + 2 * d[5]) / 2,
                      -(2 * d[1] + d[2] + 5 * d[5]) / 5});
        if (lo <= hi) {
            if (!prepare())
                return;
            for (int j = 1; j <= 3; j++)
                g[j] = base.shortest(j);
            tails<4>(rhs, lo, hi);
        }
    }
};

struct Choice {
    int value;
    Bill left;
};
Choice options[2][3][590];
int sideOptions(const Dist& taken, int k, int side, int room) {
    int i = order[k], prev = order[k - 1], len = 0;
    auto* t = (side ? b.x : a.x);
    int begin = t[prev] + (i - prev) * (i - prev + 1) / 2;
    int end = L;
    for (int a0 = 0; a0 < k; a0++) {
        int j = order[a0];
        for (int r = 0; r < 7; r++) {
            int h = sizes.v[r] + (sizes.v[r] >= miss), offset = room / w.v[r];
            if (penalty[i][j][L].v[r] > 0)
                end = min(end, t[j] + h + offset);
            else
                begin = max(begin, t[j] + h - offset);
        }
    }
    for (int x = begin; x <= end; x++) {
        int j = 0;
        while (j < k && !taken.has(x - t[order[j]]))
            j++;
        if (j < k)
            continue;
        Bill q = priced[side][i][x];
        for (int v = 7; v < i; v++)
            q = q + penalty[i][v][x - t[v]];
        if (q.dot(w) <= room)
            options[side][k - 4][len++] = {x, q};
    }
    return len;
}

void visit(int k, const Dist& used, const Bill& need) {
    if (k == 7) {
        Ends(used).solve(need);
        return;
    }
    if (k == 5) {
        if (parents++ % parts != part)
            return;
        tasks++;
    }
    int i = order[k], room = -need.dot(w);
    int left = sideOptions(used, k, 0, room);
    if (!left)
        return;
    int right = sideOptions(used, k, 1, room);
    for (int v = 0; v < left; v++) {
        const auto& X = options[0][k - 4][v];
        Bill q = need + X.left;
        for (int u = 0; u < right; u++) {
            const auto& Y = options[1][k - 4][u];
            if (X.value + Y.value >= L)
                break;
            Bill r = q + Y.left;
            int t = 0;
            while (t < amount[k - 4] && r.dot(cut[k - 4][t]) <= 0)
                ++t;
            if (t < amount[k - 4])
                continue;
            Dist next = used;
            if (insert(next, a, b, k, X.value, Y.value)) {
                a.x[i] = X.value;
                b.x[i] = Y.value;
                visit(k + 1, next, r);
            }
        }
    }
}

void seed() {
    Bill need = origin;
    for (int i = 1; i < 4; i++)
        for (int r = 0; r < 7; r++)
            need.v[r] -= col[i].v[r] * (a.x[i] + b.x[i]);
    if (need.dot(w) > 0)
        return;
    Dist root = {};
    root.add(0);
    for (int j = 0; j < 4; j++)
        if (!insert(root, a, b, j, a.x[j], b.x[j]))
            return;
    starts++;
    for (int side = 0; side <= 1; side++) {
        auto* t = side ? b.x : a.x;
        for (int i = 4; i <= 9; i++)
            for (int j = t[3] + 1; j <= L; j++) {
                Bill cost = {};
                for (int p = 0; p < 4; p++)
                    cost = cost + penalty[i][p][j - t[p]];
                for (int r = 0; r < 7; r++)
                    cost.v[r] -= col[i].v[r] * j;
                priced[side][i][j] = cost;
            }
    }
    visit(4, root, need);
}
int main(int argc, char** argv) {
    if (argc != 7)
        throw invalid_argument("L d h1 h2 lote total");
    L = stoi(argv[1]);
    miss = stoi(argv[2]);
    h1 = stoi(argv[3]);
    h2 = stoi(argv[4]);
    part = stoi(argv[5]);
    parts = stoi(argv[6]);
    assert(585 <= L && L <= 587 && 105 <= miss && miss <= L + 1 && 0 <= part && part < parts);
    assert((h1 == 0 && h2 == 0) || (1 <= h1 && h1 < h2 && h2 <= 10));
    init();
    for (a.x[1] = 1; a.x[1] <= 4; a.x[1]++)
        for (b.x[1] = a.x[1] + 1; a.x[1] + b.x[1] <= 10; b.x[1]++) {
            if (h1 && (a.x[1] != h1 || b.x[1] != h2))
                continue;
            for (a.x[2] = a.x[1] + 1; a.x[2] <= 28; a.x[2]++)
                for (b.x[2] = b.x[1] + 1; a.x[2] + b.x[2] <= 28; b.x[2]++) {
                    int u = a.x[2] + b.x[2];
                    if (u < 11)
                        continue;
                    for (a.x[3] = a.x[2] + 1; a.x[3] <= 64; a.x[3]++)
                        for (b.x[3] = b.x[2] + 1; a.x[3] + b.x[3] <= 64; b.x[3]++)
                            if (u + a.x[3] + b.x[3] >= 36)
                                seed();
                }
        }
    cout << L << ' ' << miss << ' ' << h1 << ' ' << h2 << ' ' << part << ' ' << parts << ' ' << starts << ' '
         << parents << ' ' << tasks;
    for (auto z : total)
        cout << ' ' << z;
    cout << ' ' << valid << ' ' << openNine << ' ' << checksum << endl;
}
