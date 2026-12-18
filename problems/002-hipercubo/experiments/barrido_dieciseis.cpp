#include <algorithm>
#include <array>
#include <iostream>

constexpr int k = 16;
bool arista[256][256], dentro[256], fuera[256];
int grado[256], cola[k];

void invertir(int x) {
    for (int i = 0; i < 8; ++i) {
        int y = x ^ (1 << i);
        int delta = (arista[x][y] ^ dentro[x] ^ dentro[y]) ? -1 : 1;
        grado[x] += delta;
        grado[y] += delta;
    }
    dentro[x] = !dentro[x];
}

// Una vez procesado un vértice, los cambios futuros solo pueden bajarle el grado.
void buscar(int n, int frente, int bit) {
    for (int j = 0; j < n; ++j) {
        int v = cola[j];
        if (grado[v] < 5 && (j < frente || grado[v] + k-n < 5)) return;
    }
    if (n == k) {
        std::array<int, k> t;
        std::copy_n(cola, k, t.begin());
        std::sort(t.begin(), t.end());
        for (int i = 0; i < k; ++i) std::cout << (i ? " " : "") << t[i];
        std::cout << '\n';
        return;
    }
    while (frente < n) {
        int x = cola[frente];
        for (; bit < 8; ++bit) {
            int y = x ^ (1 << bit);
            if (!arista[x][y] || dentro[y] || fuera[y]) continue;
            // La primera visita a y decide para todo el resto de esta rama.
            invertir(y);
            cola[n] = y;
            buscar(n+1, frente, bit+1);
            invertir(y);
            fuera[y] = true;
            buscar(n, frente, bit+1);
            fuera[y] = false;
            return;
        }
        if (grado[x] < 5) return;
        ++frente;
        bit = 0;
    }
}

int main() {
    int u, v, aristas = 0;
    while (std::cin >> u >> v) {
        if (u < 0 || u >= v || v >= 512 || ((u ^ v) & ((u ^ v)-1))) return 1;
        if (u % 2 && v % 2) {
            u /= 2;
            v /= 2;
            if (arista[u][v]) return 1;
            ++aristas;
            arista[u][v] = arista[v][u] = true;
            ++grado[u];
            ++grado[v];
        }
    }
    if (!std::cin.eof() || aristas != 682) return 1;
    for (int x = 0; x < 256; ++x) {
        cola[0] = x;
        invertir(x);
        buscar(1, 0, 0);
        invertir(x);
        fuera[x] = true;
    }
}
