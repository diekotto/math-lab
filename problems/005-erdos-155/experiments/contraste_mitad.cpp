// Segundo recorrido por diferencias positivas, sin leer un modelo inicial.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

#ifdef NDEBUG
#error "Compilar con aserciones."
#endif

using namespace std;
using Orbita = array<int, 9>;
using Modelo = vector<int>;

int marcas[29], n;
bool distancias[588], tabla[1762], *ocupada = tabla + 587;

bool insertar(int z) {
    for (int i = 0; i < n; ++i) {
        int d = abs(marcas[i]-z);
        if (!d || distancias[d]) {
            while (i > 0) distancias[abs(marcas[--i]-z)] = false;
            return false;
        }
        distancias[d] = true;
    }
    ocupada[z] = true;
    marcas[n++] = z;
    return true;
}

void retirar() {
    int z = marcas[--n];
    ocupada[z] = false;
    for (int i = 0; i < n; ++i) distancias[abs(marcas[i]-z)] = false;
}

bool libre(int z) {
    if (ocupada[z]) return false;
    for (int i = 0; i < n; ++i)
        if (distancias[abs(marcas[i]-z)] || ocupada[2*z-marcas[i]]) return false;
    return true;
}

long long selecciones, dos, cuatro, nodos;
int maximo, interior[583];

void extender(const int* opciones, int cantidad) {
    ++nodos;
    maximo = max(maximo, n);
    assert(n < 29);
    int resto[583], m = 0;
    for (int i = 0; i < cantidad; ++i)
        if (libre(opciones[i])) resto[m++] = opciones[i];
    while (m >= 29-n) {
        assert(insertar(resto[--m]));
        extender(resto, m);
        retirar();
    }
}

void estudiar() {
    ++selecciones;
    int u = 2, v = 3;
    while (!ocupada[u] && !libre(u)) ++u;
    while (!ocupada[587-v] && !libre(587-v)) ++v;
    if (u+v > 21) return;
    ++dos;
    int x = u+1, y = v+1;
    while (!ocupada[x] && !libre(x)) ++x;
    while (!ocupada[587-y] && !libre(587-y)) ++y;
    if (238*(u+v) + 74*(x+y) > 7273) return;
    ++cuatro;
    extender(interior, 583);
}

bool validas[588], parejas[588][588];
uint32_t previas[28];
int candidatas[28];

void elegir(uint32_t disponibles, int faltan) {
    if (!faltan) return estudiar();
    while (popcount(disponibles) >= faltan) {
        int i = 31-countl_zero(disponibles);
        disponibles ^= 1u << i;
        uint32_t otras = previas[i] & disponibles;
        if (popcount(otras) < faltan-1 || !insertar(candidatas[i])) continue;
        elegir(otras, faltan-1);
        retirar();
    }
}

void trasladar(const Modelo& modelo, int t) {
    int m = 0, faltan = 15;
    for (int z : modelo) {
        z = (z+t)%757;
        if (z > 585) continue;
        if (ocupada[z]) --faltan;
        else if (validas[z]) candidatas[m++] = z;
    }
    if (m < faltan) return;
    sort(candidatas, candidatas+m);
    for (int i = 0; i < m; ++i) {
        previas[i] = 0;
        for (int j = 0; j < i; ++j)
            if (parejas[candidatas[j]][candidatas[i]]) previas[i] |= 1u << j;
    }
    elegir((1u << m)-1, faltan);
}

bool circular(const Modelo& a) {
    bool vistas[379]{};
    for (int i = 0; i < 28; ++i) for (int j = 0; j < i; ++j) {
        int d = abs(a[i]-a[j]);
        d = min(d, 757-d);
        if (!d || vistas[d]) return false;
        vistas[d] = true;
    }
    return true;
}

int main() {
    bool usada[757]{};
    vector<Orbita> orbitas;
    for (int i = 1; i < 757; ++i) if (!usada[i]) {
        Orbita o;
        int y = i;
        for (int& z : o) {
            z = y;
            assert(!usada[y]);
            usada[y] = true;
            y = 3*y%757;
        }
        assert(y == i);
        orbitas.push_back(o);
    }
    assert(orbitas.size() == 84);
    for (int z : {0, 587, 1, 585}) assert(insertar(z));
    for (int i = 2; i <= 584; ++i) {
        interior[584-i] = i;
        validas[i] = insertar(i);
        if (!validas[i]) continue;
        for (int j = i+1; j <= 584; ++j) if (insertar(j)) {
            parejas[i][j] = true;
            retirar();
        }
        retirar();
    }

    int modelos = 0;
    for (int i = 0; i < 84; ++i) for (int j = 0; j < i; ++j) for (int k = 0; k < j; ++k) {
        Modelo a{0};
        for (int h : {i, j, k}) a.insert(a.end(), orbitas[h].begin(), orbitas[h].end());
        if (!circular(a)) continue;
        ++modelos;
        for (int t = 0; t < 757; ++t) trasladar(a, t);
    }
    cout << modelos << " " << modelos*757 << " " << selecciones << " "
         << dos << " " << cuatro << " " << nodos << " " << maximo << "\n";
}
