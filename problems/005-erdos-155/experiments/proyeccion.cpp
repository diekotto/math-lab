// Comprobación por diferencias, sin resolver ni enumerar los sistemas de sumas.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <vector>

#ifdef NDEBUG
#error "Compilar con aserciones."
#endif

using namespace std;
using Fila = array<int, 7>;
using Extremo = array<int, 10>;
using Mascara = bitset<588>;

constexpr Fila pesos{2,20,6,19,9,8,18}, tamanos{57,83,108,128,132,157,175};
constexpr Extremo orden{0,1,2,3,7,9,8,4,5,6};
const char* grupos[] = {
    "43211222222222222222221143210", "54322333333333333333322543210",
    "65433444444444444444336543210", "65544555555555555554456543210",
    "76544555555555555554476543210", "87656666666666666665876543210",
    "98766777776677777669876543210"
};
const vector<Fila> cortes[] = {
    {{1,10,3,0,14,4,9},{1,10,3,14,0,4,9}},
    {{0,2,2,1,0,0,3},{0,2,2,0,1,0,3},{2,14,0,25,0,8,9},
     {2,14,0,0,25,8,9}},
    {{2,5,0,0,7,8,0},{5,9,7,0,0,20,0},{0,3,4,0,0,0,5},
     {2,5,0,7,0,8,0},{0,1,0,2,0,0,1},{0,1,0,0,2,0,1}},
    {{5,1,3,0,0,0,0},{2,1,0,0,3,0,0},{2,1,0,3,0,0,0},
     {0,1,0,0,1,2,0},{0,2,1,0,0,5,0},{0,1,0,1,0,2,0}},
    {{0,1,0,0,1,0,0},{0,2,1,0,0,0,0},{0,1,0,1,0,0,0},
     {0,0,1,0,0,0,2},{0,0,0,1,0,0,1},{2,0,1,0,0,0,0},
     {0,0,0,0,0,1,0},{0,0,0,0,1,0,1},{1,0,0,1,0,0,0},
     {1,0,0,0,1,0,0}},
    {{0,0,0,1,0,0,0},{0,0,1,0,0,0,0},{0,0,0,0,1,0,0},
     {0,1,0,0,0,0,0},{1,0,0,0,0,0,0},{0,0,0,0,0,0,1}}
};

int producto(const Fila& a, const Fila& b) {
    int z = 0;
    for (int r = 0; r < 7; ++r) z += a[r]*b[r];
    return z;
}

bool dentro(int r, int i, int j) {
    return j <= i + (grupos[r][i] - '0');
}

bool anade(vector<int>& puntos, Mascara& usadas, int x) {
    for (int y : puntos) {
        int d = abs(x-y);
        if (!d || usadas[d]) return false;
        usadas.set(d);
    }
    puntos.push_back(x);
    return true;
}

bool centro(vector<int>& puntos, const Mascara& usadas, int desde, int fin) {
    if (puntos.size() == 29) return true;
    for (int p = desde; p < fin; ++p) {
        Mascara m = usadas;
        if (anade(puntos, m, p)) {
            if (centro(puntos, m, p+1, fin)) return true;
            puntos.pop_back();
        }
    }
    return false;
}

struct Opcion {
    int x, coste;
    Fila cambio;
    Mascara nuevas;
};

struct Prueba {
    int largo, falta, perfiles = 0, finales = 0;
    Fila umbral{}, coef[29]{};
    Extremo a{}, b{};

    vector<Opcion> opciones(int k, const Extremo& t, const Mascara& usadas, int margen, int lo, int hi) const {
        int i = orden[k];
        for (int u = 0; u < k; ++u) {
            int j = orden[u];
            if (i > j) lo = max(lo, t[j]+1);
            else hi = min(hi, t[j]-1);
            for (int r = 0; r < 7; ++r) {
                bool incluido = dentro(r, min(i,j), max(i,j));
                int cota = t[j] + (i > j ? 1 : -1) *
                    (umbral[r] + (incluido ? 1 : -1)*(margen/pesos[r]));
                if (incluido == (i > j)) hi = min(hi, cota);
                else lo = max(lo, cota);
            }
        }
        vector<Opcion> lista;
        if (hi < lo) return lista;
        lista.reserve(hi-lo+1);
        for (int x = lo; x <= hi; ++x) {
            Mascara nuevas;
            bool ok = true;
            for (int u = 0; u < k; ++u) {
                int d = abs(x-t[orden[u]]);
                if (usadas[d] || nuevas[d]) {
                    ok = false;
                    break;
                }
                nuevas.set(d);
            }
            if (!ok) continue;
            Fila coste{};
            for (int u = 0; u < k; ++u) {
                int j = orden[u], d = abs(x-t[j]);
                for (int r = 0; r < 7; ++r) {
                    int signo = dentro(r, min(i,j), max(i,j)) ? 1 : -1;
                    coste[r] += max(0, signo*(d-umbral[r]));
                }
            }
            int total = producto(pesos, coste);
            if (total > margen) continue;
            for (int r = 0; r < 7; ++r) coste[r] -= x*coef[i][r];
            lista.push_back({x,total,coste,nuevas});
        }
        return lista;
    }

    void busca(int k, const Fila& rhs, const Mascara& usadas, int margen) {
        if (k == 10) {
            if (*max_element(rhs.begin(), rhs.end()) > 0) return;
            vector<int> p;
            Mascara m;
            for (int i = 0; i < 10; ++i)
                if (!anade(p, m, a[i]) || !anade(p, m, largo-b[i])) return;
            ++finales;
#ifdef EMITIR_CENTROS
            if (falta == 115) {
                for (int punto : p) cerr << punto << ' ';
                cerr << '\n';
            }
#endif
            assert(!centro(p, m, a[9]+1, largo-b[9]));
            return;
        }
        int i = orden[k];
        int bajo = 0, alto = largo;
        for (const auto& w : cortes[k-4]) {
            int u = producto(w, rhs), v = producto(w, coef[i]);
            if (v == 0 && u > 0) return;
            if (v > 0 && u > 0) bajo = max(bajo, (u+v-1)/v);
            if (v < 0) alto = min(alto, u/v);
        }
        if (bajo > alto) return;
        auto izq = opciones(k, a, usadas, margen, 1, alto-1);
        if (izq.empty()) return;
        auto der = opciones(k, b, usadas, margen, max(1, bajo-izq.back().x), alto-izq.front().x);
        for (const auto& x : izq) for (const auto& y : der) {
            if (x.x+y.x < bajo) continue;
            if (x.x+y.x > alto) break;
            int resto = margen-x.coste-y.coste;
            if (resto < 0 || (x.nuevas & y.nuevas).any()) continue;
            Fila nuevo;
            for (int r = 0; r < 7; ++r) nuevo[r] = rhs[r]+x.cambio[r]+y.cambio[r];
            bool ok = true;
            for (const auto& w : cortes[k-4])
                if (producto(w, nuevo) > 0) {
                    ok = false;
                    break;
                }
            if (!ok) continue;
            a[i] = x.x;
            b[i] = y.x;
            busca(k+1, nuevo, usadas | x.nuevas | y.nuevas, resto);
        }
    }

    void perfilesConHuecos(const Fila& base, int margen) {
        int cota = (21+margen/82)/2;
        for (a[2]=a[1]+1; a[2]<cota; ++a[2]) for (b[2]=b[1]+1; b[2]<=cota-a[2]; ++b[2]) {
            int u = a[2]+b[2];
            if (u < 11) continue;
            int libre = margen-82*(2*u-21);
            int tope = 36+libre/74-u;
            for (a[3]=a[2]+1; a[3]<tope; ++a[3]) for (b[3]=b[2]+1; b[3]<=tope-a[3]; ++b[3]) {
                int v = u+a[3]+b[3];
                if (v < 36) continue;
                Mascara usadas;
                for (auto t : {a,b}) for (int j=1; j<4; ++j)
                    for (int i=0; i<j; ++i) usadas.set(t[j]-t[i]);
                if (usadas.count() != 12) continue;
                ++perfiles;
                Fila rhs = base;
                for (int i=0; i<4; ++i) for (int r=0; r<7; ++r)
                    rhs[r] -= (a[i]+b[i])*coef[i][r];
                busca(4, rhs, usadas, libre-74*(v-36));
            }
        }
    }

    void ejecuta() {
        Fila base;
        int margen = 1242*largo-726167;
        for (int r = 0; r < 7; ++r) {
            int s = tamanos[r], extra = max(0, s+1-falta);
            margen -= pesos[r]*extra;
            umbral[r] = s + int(s >= falta);
            base[r] = s*(s+1)/2 + extra;
            int n = 0;
            for (int i = 0; i < 29; ++i) for (int j = i+1; j < 29; ++j) {
                assert(dentro(r,i,j) == dentro(r,28-j,28-i));
                if (!dentro(r,i,j)) continue;
                --coef[i][r];
                ++coef[j][r];
                ++n;
            }
            assert(n == s);
            for (int i = 10; i <= 18; ++i) assert(!coef[i][r]);
            for (int i = 19; i <= 28; ++i) base[r] -= largo*coef[i][r];
        }
        for (int k = 4; k < 10; ++k) for (const auto& w : cortes[k-4]) {
            assert(*min_element(w.begin(), w.end()) >= 0);
            for (int j = k+1; j < 10; ++j) assert(producto(w, coef[orden[j]]) == 0);
        }
        assert(0 <= margen && margen < 1242);
        for (a[1]=1; a[1]<3+margen/383; ++a[1])
            for (b[1]=a[1]+1; b[1]<=3+margen/383-a[1]; ++b[1])
                perfilesConHuecos(base, margen-383*(a[1]+b[1]-3));
        cout << largo << ' ' << falta << ' ' << perfiles << ' ' << finales << '\n';
    }
};

int main() {
    Prueba{585,586}.ejecuta();
    Prueba{587,105}.ejecuta();
    Prueba{587,115}.ejecuta();
}
