#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
using namespace std;
constexpr int L = 640;
struct Mask {
    uint64_t a[(L * 2 + 64) / 64]{};
    void set(int i) { a[i / 64] |= 1ull << (i % 64); }
    uint64_t slice(int i) const {
        int j = i / 64, b = i % 64;
        return b ? (a[j] >> b) | (a[j + 1] << (64 - b)) : a[j];
    }
};
template <int n> struct Check {
    int D, cota;
    int p = 0, q = 0, t = 0, margen, parte, partes;
    int patron[2][n]{}, soluciones = 0;
    bool control;
    uint64_t inicios = 0;
    int X[2][n];
    int precio[n][n][L]{};
    uint64_t nodos[n * 2]{};
    Check(int diam, int c, int idx, int total, const char* ejemplo)
        : D(diam), cota(c), parte(idx), partes(total), control(ejemplo != nullptr) {
        if (control) {
            istringstream entrada(ejemplo);
            for (auto& a : patron)
                for (int& v : a)
                    if (!(entrada >> v))
                        throw invalid_argument("testigo");
        }
        string row;
        for (int i = 11; i <= n; i++)
            getline(cin, row);
        istringstream in(row);
        if (!(in >> p >> q >> t) || q <= 0 || t <= 0)
            throw invalid_argument("fila inicial");
        margen = (2 * p + 8 * q) * D - p - 28 * q;
        int w;
        char sep;
        string s;
        while (in >> w >> sep >> s) {
            assert(w > 0 && sep == ':' && s.size() == n);
            int r = 0;
            for (int i = 0; i < n; i++)
                for (int j = i + 1; j < n; j++)
                    if (j - i <= s[i] - '0')
                        r += 2;
            margen -= w * r * (r + 1) / 2;
            for (int i = 0; i < n; i++)
                for (int j = i + 1; j < n; j++)
                    for (int k = 1; k <= D; k++) {
                        int a = 2 * k - 2 * r - 1;
                        precio[i][j][k] += w * max(0, j - i <= s[i] - '0' ? a : -a);
                    }
        }
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                copy_n(precio[i][j], D + 1, precio[j][i]);
    }
    int tope(int idx, int j) {
        if (!cota)
            return D;
        int ids[] = {0, 0, 124, 122, 73, 71, 37, 35, 14, 12, 2, 0};
        int u = D;
        for (int k = 0; k < n - j; k++)
            if (X[1 - idx][k] != -1)
                u = min(u, cota - ids[k + j] - X[1 - idx][k]);
        return u;
    }
    void buscar(int nivel, int b, const Mask& ocupadas, Mask* medios) {
        if (b < 0)
            return;
        if (nivel == 4 && inicios++ % partes != static_cast<unsigned>(parte))
            return;
        nodos[nivel]++;
        if (nivel == 2 * n - 4) {
            if (!control) {
                for (auto& x : X) {
                    for (int y : x)
                        cerr << y << " ";
                    cerr << endl;
                }
                throw runtime_error("pareja encontrada");
            }
            ++soluciones;
            return;
        }
        struct Op {
            int y, w;
        };
        Op best[L], opt[L];
        int sums[n] = {};
        for (int u = 0, j = 1; j < n; j++) {
            do
                ++u;
            while (ocupadas.a[(L + u) / 64] >> ((L + u) % 64) & 1);
            sums[j] = sums[j - 1] + u;
        }
        int num = L, s = -1, k = -1, base = 0, all = 0;
        for (int i = 0; i < 2; i++) {
            int* x = X[i];
            int l = 1, r = n - 2;
            while (l <= r && x[l] != -1)
                l++;
            while (l <= r && x[r] != -1)
                r--;
            if (l > r)
                continue;
            int cnt = 0, ys[L];
            int lo = x[l - 1] + 1, hi = x[r + 1] - 1;
            // Excluir puntos medios y traslaciones de diferencias ocupadas.
            for (int a = lo; a <= hi; a += 64) {
                uint64_t z = medios[i].slice(a);
                for (int h = 0; h < l; h++)
                    z |= ocupadas.slice(L + a - x[h]);
                for (int h = r + 1; h < n; h++)
                    z |= ocupadas.slice(L + a - x[h]);
                z = ~z;
                if (hi - a < 63)
                    z &= (1ull << (hi - a + 1)) - 1;
                for (; z; z &= z - 1)
                    ys[cnt++] = a + countr_zero(z);
            }
            if (cnt <= r - l)
                return;
            for (int j = l; j <= r; j += max(1, r - l)) {
                int mincost = b + 1, count = 0;
                int upper = min(tope(i, j), x[r + 1] - sums[r - j + 1]), lower = x[l - 1] + sums[j - l + 1];
                if (j == 1)
                    upper = min(upper, b / (4 * q));
                if (j == n - 2)
                    lower = max(lower, x[n - 1] - b / (4 * q));
                if (j == 2)
                    upper = min(upper, b / (4 * t));
                if (j == n - 3)
                    lower = max(lower, x[n - 1] - b / (4 * t));
                if (j == 1) {
                    if (cota)
                        upper = min(upper, X[1 - i][1] == -1 ? 2 : 3 - X[1 - i][1]);
                    if (cota && X[1 - i][1] != -1)
                        lower = max(lower, 3 - X[1 - i][1]);
                    if (x[n - 2] != -1)
                        upper = min(upper, x[n - 1] - x[n - 2] - 1);
                }
                if (j == n - 2 && x[1] != -1)
                    upper = min(upper, x[n - 1] - x[1] - 1);
                int last = cnt - (r - j);
                for (int h = j - l; h < last; h++) {
                    int y = ys[h];
                    if (y > upper)
                        break;
                    if (y < lower)
                        continue;
                    int w = 0;
                    if (j == 1)
                        w += 4 * q * y;
                    if (j == n - 2)
                        w += 4 * q * (x[n - 1] - y);
                    if (j == 2)
                        w += 4 * t * y;
                    if (j == n - 3)
                        w += 4 * t * (x[n - 1] - y);
                    for (int z = 0; z < l; z++)
                        w += precio[j][z][y - x[z]];
                    for (int z = r + 1; z < n; z++)
                        w += precio[j][z][x[z] - y];
                    if (w > b)
                        continue;
                    mincost = min(w, mincost);
                    opt[count++] = {y, w};
                }
                if (!count)
                    return;
                all += mincost;
                if (all > b)
                    return;
                if (count <= num) {
                    copy_n(opt, count, best);
                    num = count;
                    k = j;
                    s = i;
                    base = mincost;
                }
            }
        }
        assert(s != -1);
        for (int h = num - 1; h >= 0; h--) {
            auto [y, w] = best[h];
            if (w + all - base > b || (control && patron[s][k] != y))
                continue;
            Mask diff = ocupadas, m[2] = {medios[0], medios[1]};
            for (int z : X[s])
                if (z != -1) {
                    diff.set(L + y - z);
                    diff.set(L + z - y);
                    if (!((y + z) & 1))
                        m[s].set((y + z) / 2);
                }
            X[s][k] = y;
            buscar(nivel + 1, b - w, diff, m);
            X[s][k] = -1;
        }
    }
    void solve() {
        for (int d = n * (n - 1) / 2; d < D; d++) {
            if (control && d != patron[1][n - 1])
                continue;
            int b = 2 * (margen - p * (D - d - 1) - q * (4 * (D - d) - 28)) - precio[0][n - 1][D] -
                    precio[0][n - 1][d];
            if (b < 0)
                continue;
            Mask ocupadas, medios[2];
            for (int i = 0; i < 2; i++) {
                fill_n(X[i], n, -1);
                X[i][0] = 0;
                int u = X[i][n - 1] = i ? d : D;
                ocupadas.set(L - u);
                ocupadas.set(L + u);
                if (!(u & 1))
                    medios[i].set(u / 2);
            }
            buscar(0, b, ocupadas, medios);
        }
        if (control && soluciones != 1)
            throw runtime_error("testigo perdido");
        cout << n << " " << D << " " << cota << " " << parte << " " << partes << " " << inicios;
        for (int i = 4; i <= 2 * n - 4; i++)
            cout << " " << nodos[i];
        cout << " " << soluciones << endl;
    }
};
int main(int argc, char** argv) {
    if (argc != 6 && argc != 7)
        throw invalid_argument("n D tope parte partes [testigo]");
    int n = stoi(argv[1]), d = stoi(argv[2]), c = stoi(argv[3]), i = stoi(argv[4]), m = stoi(argv[5]);
    if ((n != 12 && n != 16) || d < n * (n - 1) || d >= L || (c && (n != 12 || c < d)) || i < 0 || i >= m)
        throw invalid_argument("parametros");
    if (n == 12)
        Check<12>(d, c, i, m, argv[6]).solve();
    else
        Check<16>(d, c, i, m, argv[6]).solve();
}
