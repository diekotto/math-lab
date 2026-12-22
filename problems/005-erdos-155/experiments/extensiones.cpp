#include <algorithm>
#include <bitset>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
using namespace std;

constexpr int N = 22, W = 600;
constexpr int restar[] = {0, 0, 124, 122, 73, 71, 37, 35, 14, 12, 2, 0};
using Set = bitset<W>;
int parte, partes;
int n, D, tope, p, q, t, margen, coste[N][N][W], x[2][N], g[4];
long long nodos[2 * N], inicios;
int patron[2][N], soluciones;
bool control;

// El coste de las cuatro terceras marcas es 2tT.
int tercera(int i, int k, int a) {
    if (k == 2)
        return 2 * t * a;
    if (k == n - 3)
        return 2 * t * (x[i][n - 1] - a);
    return 0;
}
bool poner(int i, int k, int a, int& saldo, Set& usadas) {
    if (tope)
        for (int j = 0; j < n - k; j++)
            if (x[1 - i][j] != -1 && a + x[1 - i][j] > tope - restar[k + j])
                return false;
    saldo -= tercera(i, k, a);
    for (int j = 0; j < n; j++)
        if (x[i][j] >= 0) {
            int d = abs(a - x[i][j]);
            if (!d || usadas[d])
                return false;
            usadas[d] = true;
            saldo -= coste[k][j][d];
            if (saldo < 0)
                return false;
        }
    return true;
}
struct Op {
    int a, b;
};
void prolongar(int nivel, int b, const Set& usadas) {
    nodos[nivel]++;
    if (nivel == 2 * n - 8) {
        if (!control) {
            for (auto& a : x) {
                for (int j = 0; j < n; j++)
                    cerr << a[j] << ' ';
                cerr << '\n';
            }
            throw runtime_error("pareja encontrada");
        }
        ++soluciones;
        return;
    }
    int s[N] = {};
    for (int u = 0, j = 1; j <= n - 3; j++) {
        do
            u++;
        while (usadas[u]);
        s[j] = s[j - 1] + u;
    }
    Op best[W], cur[W];
    int count = W, side = -1, k = -1, tot = 0, base = 0;
    for (int i = 0; i < 2; i++) {
        int l = 2, r = n - 3;
        while (l <= r && x[i][l] >= 0)
            l++;
        while (l <= r && x[i][r] >= 0)
            r--;
        if (l > r)
            continue;
        for (int j = l; j <= r; j += max(1, r - l)) {
            int nc = 0, low = b + 1;
            int lo = x[i][l - 1] + s[j - l + 1], hi = x[i][r + 1] - s[r - j + 1];
            if (j == 2)
                hi = min(hi, b / (2 * t));
            if (j == n - 3)
                lo = max(lo, x[i][n - 1] - b / (2 * t));
            for (int y = lo; y <= hi; y++) {
                int rem = b;
                Set v = usadas;
                if (poner(i, j, y, rem, v)) {
                    cur[nc++] = {y, rem};
                    low = min(low, b - rem);
                }
            }
            if (!nc)
                return;
            // Estos pagos solo usan pares con una marca ya puesta.
            tot += low;
            if (tot > b)
                return;
            if (nc < count) {
                copy_n(cur, nc, best);
                count = nc;
                side = i;
                k = j;
                base = low;
            }
        }
    }
    assert(side != -1);
    for (int h = 0; h < count; h++) {
        auto [a, rem] = best[h];
        if (rem < tot - base || (control && a != patron[side][k]))
            continue;
        Set v = usadas;
        for (int j = 0; j < n; j++)
            if (x[side][j] >= 0)
                v[abs(x[side][j] - a)] = true;
        x[side][k] = a;
        prolongar(nivel + 1, rem, v);
        x[side][k] = -1;
    }
}
void puntas(int z, int b, Set usadas) {
    if (z == 4) {
        if (inicios++ % partes == parte)
            prolongar(0, b + 78 * t, usadas);
        return;
    }
    int i = z / 2, j = z % 2 ? n - 2 : 1, diam = x[i][n - 1];
    for (int h = z % 2 ? g[z - 1] + 1 : 1; 2 * q * h <= b && h < diam; h++) {
        if (tope && z == 0 && h > 2)
            break;
        if (tope && z == 2 && h + g[0] != 3)
            continue;
        int a = z % 2 ? diam - h : h;
        if (z % 2 && a <= x[i][1])
            break;
        if (control && a != patron[i][j])
            continue;
        int rem = b - 2 * q * h;
        Set v = usadas;
        if (!poner(i, j, a, rem, v))
            continue;
        g[z] = h;
        x[i][j] = a;
        puntas(z + 1, rem, v);
        x[i][j] = -1;
    }
}
int main(int argc, char** argv) {
    if (argc != 6 && argc != 7)
        throw invalid_argument("n D tope parte partes [testigo]");
    n = stoi(argv[1]);
    D = stoi(argv[2]);
    tope = stoi(argv[3]);
    parte = stoi(argv[4]);
    partes = stoi(argv[5]);
    control = argc == 7;
    if (n < 12 || n > 21 || D < n * (n - 1) || D >= W || (tope && (n != 12 || D > tope)) || parte < 0 ||
        parte >= partes)
        throw invalid_argument("parametros");
    if (control) {
        istringstream entrada(argv[6]);
        for (auto& a : patron)
            for (int j = 0; j < n; j++)
                if (!(entrada >> a[j]))
                    throw invalid_argument("testigo");
    }
    string line, word;
    for (int j = 11; j <= n; j++)
        getline(cin, line);
    istringstream in(line);
    if (!(in >> p >> q >> t) || q <= 0 || t <= 0)
        throw invalid_argument("fila inicial");
    margen = (2 * p + 8 * q) * D - p - 28 * q - 78 * t;
    while (in >> word) {
        int w = stoi(word);
        string a = word.substr(word.find(':') + 1);
        assert(a.size() == size_t(n));
        int r = 2 * accumulate(a.begin(), a.end(), 0, [](int u, char h) { return u + h - '0'; });
        margen -= w * r * (r + 1) / 2;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int y = 1; y <= D; y++)
                    coste[j][i][y] = coste[i][j][y] += w * max(0, (j - i <= a[i] - '0' ? 1 : -1) * (y - r));
    }
    for (int d = 1; d < D; d++) {
        if (control && D - d != patron[1][n - 1])
            continue;
        int b = margen - p * (d - 1) - q * (4 * d - 28);
        if (b < 20 * q)
            break;
        Set usadas;
        for (int i = 0; i < 2; i++) {
            int length = D - i * d;
            fill_n(x[i], n, -1);
            x[i][0] = 0;
            x[i][n - 1] = length;
            usadas[length] = true;
            b -= coste[0][n - 1][length];
        }
        puntas(0, b, usadas);
    }
    if (control && soluciones != 1)
        throw runtime_error("testigo perdido");
    cout << n << " " << D << " " << tope << " " << parte << " " << partes << " " << inicios;

    for (int i = 0; i <= 2 * n - 8; i++)
        cout << " " << nodos[i];
    cout << " " << soluciones << endl;
}
