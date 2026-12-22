// Auditoría independiente: enumera parejas de listas a=(0,1,...), b=(0,2,...)
// de n marcas, crecientes, con todas sus diferencias internas positivas
// distintas en conjunto, bajo topes a_i + b_j <= H(i, j).
//
// Uso:
//   pares n caja T          a_i <= T y b_j <= T (sin topes mixtos)
//   pares n recortes D o_2 ... o_{n-1}
//                           a_i + b_j <= D - o_{i+j} para 2 <= i+j <= n-1
//                           y C_1 <= 2.
//   pares n topes h_1 ... h_{n-1}
//                           a_i + b_j <= h_{i+j} para 1 <= i+j <= n-1.
//   pares n primera h_1 ... h_{n-1}
//                           igual que topes, pero se detiene en la primera pareja.
//   Cualquier modo admite al final «parte P Q» para recorrer solo la parte P
//   (0 <= P < Q) de un reparto en Q partes; la unión de las Q partes es el
//   recorrido completo. Se imprime el número de nodos repartidos.
// Imprime cada pareja como 2n enteros y al final el recuento por stderr.
// Todas las posiciones deben ser menores que 128.
//
// Método distinto del de los programas auditados de cinco fallos: búsqueda
// conjunta que alterna las dos listas (a cuando tienen igual número de
// marcas). Solo poda por los topes explícitos y por sumas de los menores
// huecos aún libres, que son diferencias distintas no usadas.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>

using Bits = __uint128_t;
constexpr int INF = 1 << 20;
constexpr int MAXN = 16;

int n;
int H[MAXN][MAXN];  // H[i][j], INF si no hay tope
int a[MAXN], b[MAXN];
uint64_t nodos = 0, encontradas = 0;
bool primera = false;
// Reparto opcional: los nodos con 5 marcas puestas se numeran en orden de
// recorrido y la parte P de Q solo explora los de número congruente con P.
int parte = 0, partes = 1;
uint64_t cortes = 0;

Bits bit(int x) { return Bits(1) << x; }
int menor(Bits z) {
    uint64_t lo = uint64_t(z);
    return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll(uint64_t(z >> 64));
}

// Tope de la marca k de la lista propia frente a la marca j de la otra.
int Hd(bool propia_es_a, int k, int j) { return propia_es_a ? H[k][j] : H[j][k]; }

void buscar(int ia, int ib, Bits usadas) {
    if (primera && encontradas) return;
    if (partes > 1 && ia + ib == 5 && cortes++ % partes != uint64_t(parte)) return;
    ++nodos;
    if (ia == n && ib == n) {
        ++encontradas;
        for (int i = 0; i < n; ++i) std::printf("%d ", a[i]);
        for (int i = 0; i < n; ++i) std::printf(i ? " %d" : "%d", b[i]);
        std::printf("\n");
        return;
    }
    bool en_a = ib == n || (ia < n && ia <= ib);
    int* lado = en_a ? a : b;
    int* otra = en_a ? b : a;
    int k = en_a ? ia : ib;  // índice de la marca que se coloca
    int m = en_a ? ib : ia;  // marcas ya puestas en la otra lista
    // pref[t]: menor suma de t diferencias libres distintas.
    int pref[2 * MAXN + 1];
    pref[0] = 0;
    {
        Bits libres = ~usadas & ~Bits(1);
        for (int t = 1; t <= 2 * n; ++t) {
            pref[t] = pref[t - 1] + menor(libres);
            libres &= libres - 1;
        }
    }
    // lado[k2] + otra[j] <= H(k2, j). Los huecos propios entre x y lado[k2]
    // y los ajenos entre otra[m-1] y otra[j] son todos distintos y libres.
    int hi = INF;
    for (int k2 = k; k2 < n; ++k2)
        for (int j = 0; k2 + j < n; ++j) {
            int h = Hd(en_a, k2, j);
            if (h >= INF) continue;
            int cota = j < m ? h - otra[j] - pref[k2 - k]
                             : h - otra[m - 1] - pref[(k2 - k) + (j - m + 1)];
            hi = std::min(hi, cota);
        }
    // Todos los huecos pendientes de ambas listas son distintos y libres.
    int up = Hd(en_a, n - 1, 0), uo = Hd(!en_a, n - 1, 0);
    if (up < INF && uo < INF)
        hi = std::min(hi, up + uo - otra[m - 1] - pref[(n - 1 - k) + (n - m)]);
    int lo = lado[k - 1] + 1;
    if (hi < lo) return;
    if (hi > 127) {
        std::fprintf(stderr, "tope fuera de 128 bits\n");
        std::exit(2);
    }
    Bits cand = (hi == 127 ? ~Bits(0) : bit(hi + 1) - 1) & ~(bit(lo) - 1);
    for (int l = 0; l < k; ++l) cand &= ~(usadas << lado[l]);  // x - lado[l] usada
    for (; cand; cand &= cand - 1) {
        int x = menor(cand);
        Bits nuevas = 0;
        for (int l = 0; l < k; ++l) nuevas |= bit(x - lado[l]);
        lado[k] = x;
        buscar(ia + en_a, ib + !en_a, usadas | nuevas);
    }
}

int main(int argc, char** argv) {
    if (argc < 4) {
        std::fprintf(stderr, "uso: pares n caja T | recortes D o_2..o_{n-1} | topes h_1..h_{n-1}\n");
        return 2;
    }
    if (argc >= 7 && std::string(argv[argc - 3]) == "parte") {
        parte = std::atoi(argv[argc - 2]);
        partes = std::atoi(argv[argc - 1]);
        if (partes < 1 || parte < 0 || parte >= partes) return 2;
        argc -= 3;
    }
    n = std::atoi(argv[1]);
    if (n < 3 || n > MAXN) return 2;
    std::string modo = argv[2];
    for (int i = 0; i < MAXN; ++i)
        for (int j = 0; j < MAXN; ++j) H[i][j] = INF;
    std::vector<int> h(n, INF);
    if (modo == "caja") {
        int T = std::atoi(argv[3]);
        for (int i = 0; i < n; ++i) H[i][0] = H[0][i] = T;
    } else {
        if (modo == "recortes") {
            if (argc != 4 + (n - 2)) return 2;
            int D = std::atoi(argv[3]);
            h[1] = 2;
            for (int s = 2; s < n; ++s) h[s] = D - std::atoi(argv[4 + s - 2]);
        } else if (modo == "topes" || modo == "primera") {
            if (argc != 3 + (n - 1)) return 2;
            primera = modo == "primera";
            for (int s = 1; s < n; ++s) h[s] = std::atoi(argv[3 + s - 1]);
        } else {
            std::fprintf(stderr, "modo desconocido\n");
            return 2;
        }
        for (int i = 0; i < n; ++i)
            for (int j = 0; i + j < n; ++j)
                if (i + j >= 1) H[i][j] = h[i + j];
    }
    a[0] = b[0] = 0;
    a[1] = 1;
    b[1] = 2;
    if (std::max(a[1], b[1]) > std::min(Hd(true, 1, 0), Hd(false, 1, 0))) {
        std::fprintf(stderr, "n=%d modo=%s parejas=0 nodos=0\n", n, modo.c_str());
        return 0;
    }
    // Bit 0 impide repetir posiciones; 1 y 2 son los huecos iniciales.
    buscar(2, 2, bit(0) | bit(1) | bit(2));
    std::fprintf(stderr, "n=%d modo=%s parte=%d/%d repartidos=%llu parejas=%llu nodos=%llu\n", n,
                 modo.c_str(), parte, partes, (unsigned long long)cortes,
                 (unsigned long long)encontradas, (unsigned long long)nodos);
}
