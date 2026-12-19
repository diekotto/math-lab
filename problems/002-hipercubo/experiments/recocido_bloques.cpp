// Recocido con giros por bloques en Q9. Un giro invierte, en un vértice, las aristas
// de un bloque de direcciones. Con un solo bloque de nueve se recorre la familia impar.
// Con varios bloques, los cuadrados que mezclan bloques pueden hacerse pares.
// Uso: recocido_bloques SEMILLA MOVIMIENTOS T_ALTA T_BAJA CICLOS META BLOQUES [inicial.txt]
// BLOQUES es una lista de tamaños que suman 9, por ejemplo 4,5. Varias particiones se
// separan con +, por ejemplo 9+4,5. Sin lista inicial se
// parte del grafo impar de referencia. Imprime la lista si alcanza la meta.
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

static const int N = 9, V = 1 << N;
static bool g[V][N], mejor[V][N];
static uint64_t estado;

static uint64_t azar() {
    estado ^= estado << 13;
    estado ^= estado >> 7;
    estado ^= estado << 17;
    return estado;
}

static bool lleno(int v, int i, int j) {
    return g[v][i] && g[v][j] && g[v ^ (1 << i)][j] && g[v ^ (1 << j)][i];
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "Faltan argumentos\n"); return 1; }
    estado = strtoull(argv[1], nullptr, 10) * 0x9E3779B97F4A7C15ULL + 1;
    long long movimientos = atoll(argv[2]);
    double alta = atof(argv[3]), baja = atof(argv[4]);
    int ciclos = atoi(argv[5]), meta = atoi(argv[6]);
    std::vector<int> mascaras;
    for (char *particion = strtok(argv[7], "+"); particion; particion = strtok(nullptr, "+")) {
        int usado = 0;
        for (char *p = particion; *p; p++) {
            if (*p == ',') continue;
            int k = *p - '0';
            mascaras.push_back(((1 << k) - 1) << usado);
            usado += k;
        }
        if (usado != N) { fprintf(stderr, "Cada partición debe sumar 9\n"); return 1; }
    }
    if (argc >= 9) {
        FILE *f = fopen(argv[8], "r");
        if (!f) { perror(argv[8]); return 1; }
        int u, v;
        while (fscanf(f, "%d %d", &u, &v) == 2) {
            int i = __builtin_ctz(u ^ v);
            g[u][i] = g[v][i] = true;
        }
        fclose(f);
    } else {
        for (int v = 0; v < V; v++)
            for (int i = 0; i < N; i++)
                g[v][i] = __builtin_popcount(v & ((1 << i) - 1)) % 2 == 0;
    }
    int m = 0, record = 0;
    for (int v = 0; v < V; v++)
        for (int i = 0; i < N; i++) {
            m += g[v][i];
            for (int j = 0; j < i; j++)
                if (lleno(v, i, j)) { fprintf(stderr, "Cuadrado inicial\n"); return 1; }
        }
    m /= 2;
    for (int c = 0; c < ciclos && record < meta; c++) {
        for (long long t = 0; t < movimientos; t++) {
            int v = azar() % V, b = mascaras[azar() % mascaras.size()], d = 0;
            for (int i = 0; i < N; i++)
                if (b >> i & 1) d += g[v][i] ? -1 : 1;
            if (d < 0) {
                double temp = alta * std::pow(baja / alta, double(t) / movimientos);
                if ((azar() >> 11) * 0x1.0p-53 >= std::exp(d / temp)) continue;
            }
            for (int i = 0; i < N; i++)
                if (b >> i & 1) g[v][i] = g[v ^ (1 << i)][i] = !g[v][i];
            bool valido = true;
            for (int i = 0; i < N && valido; i++)
                if ((b >> i & 1) && g[v][i])
                    for (int j = 0; j < N; j++)
                        if (j != i && lleno(v, i, j)) { valido = false; break; }
            if (!valido) {
                for (int i = 0; i < N; i++)
                    if (b >> i & 1) g[v][i] = g[v ^ (1 << i)][i] = !g[v][i];
                continue;
            }
            m += d;
            if (m > record) {
                record = m;
                memcpy(mejor, g, sizeof g);
                if (record >= meta) break;
            }
        }
        fprintf(stderr, "ciclo %d actual %d mejor %d\n", c, m, record);
    }
    if (record >= meta)
        for (int v = 0; v < V; v++)
            for (int i = 0; i < N; i++)
                if (mejor[v][i] && !(v >> i & 1)) printf("%d %d\n", v, v ^ (1 << i));
    return 0;
}
