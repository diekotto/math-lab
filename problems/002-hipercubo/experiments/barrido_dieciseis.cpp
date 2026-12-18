#include <algorithm>
#include <charconv>
#include <cstring>
#include <iostream>

int k = 16;
long long emitidos = 0;
bool arista[256][256], dentro[256], fuera[256];
int grado[256], cola[256];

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
    int faltan[2] = {};
    for (int j = 0; j < n; ++j) {
        int v = cola[j];
        if (grado[v] >= 5) continue;
        if (j < frente) return;
        // Déficits de lados opuestos necesitan incorporaciones distintas.
        int lado = __builtin_parity(v);
        faltan[lado] = std::max(faltan[lado], 5-grado[v]);
        if (faltan[0] + faltan[1] > k-n) return;
    }
    if (n == k) {
        int t[256];
        std::copy_n(cola, k, t);
        std::sort(t, t+k);
        for (int i = 0; i < k; ++i) std::cout << (i ? " " : "") << t[i];
        std::cout << '\n';
        ++emitidos;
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

bool entero(const char *s, int &valor) {
    const char *fin = s + std::strlen(s);
    auto resultado = std::from_chars(s, fin, valor);
    return resultado.ec == std::errc{} && resultado.ptr == fin;
}

int main(int argc, char **argv) {
    // Sin argumentos se conserva la reproducción original de dieciséis.
    int primero = 0, fin = 256;
    if (argc == 3) {
        if (!entero(argv[1], k) || k < 8 || k > 128 ||
            !entero(argv[2], primero) || primero < 0 || primero >= 256) return 1;
        fin = primero+1;
    } else if (argc != 1) return 1;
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
    std::fill_n(fuera, primero, true);
    for (int x = primero; x < fin; ++x) {
        cola[0] = x;
        invertir(x);
        buscar(1, 0, 0);
        invertir(x);
        fuera[x] = true;
    }
    if (argc == 3) std::cout << "fin " << k << ' ' << primero << ' ' << emitidos << '\n';
}
