// Cruza caras de 682, con las dos condiciones necesarias para 1533 del diario.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using namespace std;
using Mascara = array<unsigned, 256>;
using Ejes = array<unsigned, 8>;
using Conjunto = array<uint64_t, 4>;

struct Permutacion {
    Ejes ejes;
    Mascara p{}, inversa{};

    explicit Permutacion(Ejes e) : ejes(e) {
        for (unsigned x = 1; x < 256; ++x) {
            p[x] = p[x & (x - 1)] | (1u << e[countr_zero(x)]);
            inversa[p[x]] = x;
        }
    }
};

struct Emparejamiento {
    Mascara comunes{}, visto{};
    array<int, 256> pareja;

    bool aumentar(int x, unsigned turno) {
        for (unsigned r = comunes[x]; r; r &= r - 1) {
            int y = x ^ (r & -r);
            if (visto[y] == turno) continue;
            visto[y] = turno;
            if (pareja[y] < 0 || aumentar(pareja[y], turno)) {
                pareja[y] = x;
                return true;
            }
        }
        return false;
    }

    int contar(const Mascara& a, const Mascara& b, const Permutacion& f, unsigned t) {
        pareja.fill(-1);
        array<int, 128> pendientes;
        int n = 0, faltan = 0;
        for (unsigned k = 0; k < 256; k += 2) {
            unsigned x = k + popcount(k) % 2;
            comunes[x] = a[x] & f.p[b[f.inversa[x] ^ t]];
            if (!comunes[x]) continue;
            unsigned r = comunes[x];
            while (r) {
                unsigned y = x ^ (r & -r);
                if (pareja[y] < 0) {
                    pareja[y] = x;
                    if (++n > 88) return n;
                    break;
                }
                r &= r - 1;
            }
            if (!r) pendientes[faltan++] = x;
        }
        for (int k = 0; k < faltan; ++k)
            if (aumentar(pendientes[k], k + 1) && ++n > 88) break;
        return n;
    }
};

struct Grupo {
    vector<int> caras;
    vector<unsigned> altos;
    array<Conjunto, 256> trasladados{};
};

bool sirve(const Ejes& a, const Ejes& b, const Ejes& p) {
    for (int i = 0; i < 8; ++i)
        if (a[p[i]] + b[i] < 169) return false;
    return true;
}

int main() {
    int n;
    if (!(cin >> n) || n <= 0) return 1;
    vector<Mascara> caras(n);
    map<pair<Ejes, Conjunto>, Grupo> grupos;
    for (int i = 0; i < n; ++i) {
        Ejes e{};
        Conjunto h{};
        for (unsigned x = 0; x < 256; ++x) {
            unsigned& v = caras[i][x];
            if (!(cin >> v) || v > 255) return 1;
            if (popcount(v) >= 6) h[x / 64] |= 1ull << (x % 64);
            for (int j = 0; j < 8; ++j) e[j] += (v & ~x) >> j & 1;
        }
        auto& g = grupos[{e, h}];
        g.caras.push_back(i);
        if (g.caras.size() == 1) {
            for (unsigned x = 0; x < 256; ++x) {
                if (popcount(caras[i][x]) < 6) continue;
                g.altos.push_back(x);
                for (unsigned t = 0; t < 256; ++t)
                    g.trasladados[t][(x ^ t) / 64] |= 1ull << ((x ^ t) % 64);
            }
        }
    }
    const Ejes identidad{0, 1, 2, 3, 4, 5, 6, 7};
    Ejes orden = identidad;
    vector<Permutacion> perm;
    perm.reserve(40320);
    do {
        perm.emplace_back(orden);
    } while (next_permutation(orden.begin(), orden.end()));

    uint64_t pruebas = 0;
    for (const auto& [claveA, a] : grupos) {
        for (const auto& [claveB, b] : grupos) {
            if (claveB < claveA) continue;
            auto e = claveA.first, d = claveB.first;
            sort(e.begin(), e.end());
            sort(d.rbegin(), d.rend());
            // Las mayores de B deben poder cubrir las menores de A.
            if (!sirve(e, d, identidad)) continue;
            for (const auto& f : perm) {
                if (!sirve(claveA.first, claveB.first, f.ejes)) continue;
                // Coordenadas de B. El desplazamiento en A es f.p[t].
                Conjunto altos{};
                for (auto v : a.altos) {
                    unsigned x = f.inversa[v];
                    altos[x / 64] |= 1ull << (x % 64);
                }
                for (unsigned t = 0; t < 256; ++t) {
                    int h = 0;
                    for (int k = 0; k < 4; ++k)
                        h += popcount(altos[k] ^ b.trasladados[t][k]);
                    if (h > 64) continue;
                    for (auto i : a.caras) for (auto j : b.caras) {
                        if (&a == &b && j < i) continue;
                        ++pruebas;
                        int m = Emparejamiento{}.contar(caras[i], caras[j], f, t);
                        if (m > 88) continue;
                        cout << i << ' ' << j << ' ' << h << ' ' << m << ' ' << f.p[t] << ' ';
                        for (auto u : f.ejes) cout << u;
                        cout << '\n';
                    }
                }
            }
        }
    }
    cerr << grupos.size() << " grupos, " << pruebas << " emparejamientos\n";
}
