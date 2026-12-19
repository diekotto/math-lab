// Patrones de cuadrados pares en cinco direcciones. Ver proofs/cinco.md.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;
using Bits = uint64_t;
using Patron = array<int, 10>;
int par[10], indice[32], letra[256], proyeccion[32][256][32];
vector<int> opciones;
Bits todas, compatibles[32][32][16];
Patron actual;
unordered_set<Bits> vistos;
array<int, 21> cuenta, por_orbitas, clases;
vector<array<int, 32>> permutaciones;

int comprimir(int x, int d) {
    int r = 0;
    for (int k = 16; k; k /= 2)
        if (!(d & k)) r = 2*r + bool(x & k);
    return r;
}

void preparar() {
    int n = 0;
    for (int d = 0; d < 32; ++d) if (popcount(unsigned(d)) == 2) {
        par[n] = d;
        indice[d] = n++;
    }
    for (int m = 0; m < 256; ++m) if (popcount(unsigned(m)) <= 2) {
        letra[m] = int(opciones.size());
        Bits bit = 1ULL << letra[m];
        opciones.push_back(m);
        todas |= bit;
        for (int d : par) for (int e = 1; e < 32; e *= 2) if (!(d & e)) {
            int r = 0;
            for (int z = 0; z < 32; ++z) if (!(z & (d | e))) {
                int a = m >> comprimir(z,d), b = m >> comprimir(z | e,d);
                if ((a ^ b) & 1) r |= 1 << comprimir(z,d | e);
            }
            proyeccion[d][m][e] = r;
            compatibles[d][e][r] |= bit;
        }
    }
    array<int, 5> w{1,2,4,8,16};
    do {
        array<int, 32> f{};
        for (int x = 0; x < 32; ++x)
            for (int k = 0; k < 5; ++k)
                if (x >> k & 1) f[x] |= w[k];
        permutaciones.push_back(f);
    } while (next_permutation(w.begin(), w.end()));
}

// Primera pareja por el origen. Si se repite, normalizar la distancia.
bool anclado(int m) {
    return m == 1 || m == 3 || m == 9 || m == 129;
}

Bits clave(const Patron &p) {
    Bits r = 0;
    for (int m : p) r = (r << 6) | letra[m];
    return r;
}

void registrar(int n) {
    ++cuenta[n];
    if (!anclado(actual[0]) || vistos.contains(clave(actual))) return;
    ++clases[n];
    vector<pair<int,int>> cuadrados;
    for (int d : par) for (int z = 0; z < 32; ++z)
        if (!(z & d) && (actual[indice[d]] >> comprimir(z,d) & 1))
            cuadrados.emplace_back(d,z);

    int fijas = 0;
    for (const auto &f : permutaciones) for (int t = 0; t < 32; ++t) {
        Patron imagen{};
        for (auto [d,z] : cuadrados)
            imagen[indice[f[d]]] |= 1 << comprimir(t ^ f[z],f[d]);
        if (imagen == actual) ++fijas;
        if (anclado(imagen[0])) vistos.insert(clave(imagen));
    }
    if (!fijas || 3840 % fijas) throw logic_error("Estabilizador incorrecto");
    por_orbitas[n] += 3840/fijas;
    // La recursión usa orden numérico de pares. La salida usa orden lexicográfico.
    for (int i = 1; i < 32; i *= 2) for (int j = 2*i; j < 32; j *= 2)
        cout << actual[indice[i | j]] << ' ';
    cout << '\n';
}

void buscar(int i, int usados, int comunes, int n) {
    if (i == 10) {
        if (usados == 31 && !comunes) registrar(n);
        return;
    }
    int d = par[i], a = d & -d, b = d ^ a;
    Bits quedan = todas;
    for (int e = 1; e < 32; e *= 2) if (!(d & e)) {
        int p = indice[a | e], q = indice[b | e];
        if (p >= i || q >= i) continue;
        int r = proyeccion[a | e][actual[p]][b] ^ proyeccion[b | e][actual[q]][a];
        quedan &= compatibles[d][e][r];
    }
    for (; quedan; quedan &= quedan-1) {
        int m = opciones[countr_zero(quedan)];
        actual[i] = m;
        buscar(i+1, m ? usados | d : usados, m ? comunes & d : comunes,
               n + popcount(unsigned(m)));
    }
}

int main() {
    preparar();
    buscar(0,0,31,0);
    int total = 0, orbitas = 0;
    for (int n = 0; n <= 20; ++n) if (cuenta[n]) {
        cerr << n << " cuadrados · " << cuenta[n] << " patrones, " << clases[n] << (clases[n] == 1 ? " clase\n" : " clases\n");
        total += cuenta[n];
        orbitas += clases[n];
    }
    return cuenta == por_orbitas && total == 16533088 && orbitas == 4758 && cout ? 0 : 1;
}
