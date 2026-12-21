// ¿Puede el recorte de un fallo en 585 compartir 15 marcas con una copia del modelo?
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>

#ifdef NDEBUG
#error "Compilar con aserciones."
#endif

using namespace std;
using Regla = array<int, 28>;
using Mascara = uint32_t;
constexpr int periodo = 757, largo = 587, meta = 15;

bool extremo(int x) {
    return x == 0 || x == 1 || x == 585 || x == largo;
}

int marcas[29] = {0, 1, 585, largo};
int sumas[1175], turno;
long long nodos, selecciones, pasanDos, pasanCuatro, extensiones;
int maximo;

bool admisible(int x, int n) {
    if (sumas[2*x] == turno) return false;
    for (int i = 0; i < n; ++i)
        if (sumas[marcas[i]+x] == turno) return false;
    return true;
}

void completar(int n, const int* opciones, int cantidad) {
    ++extensiones;
    maximo = max(maximo, n);
    assert(n < 29);
    int libres[588], k = 0;
    for (int i = 0; i < cantidad; ++i)
        if (admisible(opciones[i], n)) libres[k++] = opciones[i];
    for (int i = 0; n+k-i >= 29; ++i) {
        int x = libres[i];
        marcas[n] = x;
        for (int j = 0; j <= n; ++j) sumas[marcas[j]+x] = turno;
        completar(n+1, libres+i+1, k-i-1);
        for (int j = 0; j <= n; ++j) sumas[marcas[j]+x] = 0;
    }
}

int interior[583];

void comprobar(int n) {
    ++selecciones;
    ++turno;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j <= i; ++j) sumas[marcas[i]+marcas[j]] = turno;

    // Las marcas de índices 4 a n-1 son las seleccionadas del modelo, ya ordenadas.
    auto minimo = [n](int desde, bool derecha) {
        int fijo = derecha ? largo-marcas[n-1] : marcas[4];
        if (fijo < desde) fijo = derecha ? largo-marcas[n-2] : marcas[5];
        for (int i = desde; i < min(53, fijo); ++i)
            if (admisible(derecha ? largo-i : i, n)) return i;
        return min(53, fijo);
    };
    int u = minimo(4, false);
    if (u > 16) return;
    int v = minimo(5, true);
    if (u+v > 21) return;
    ++pasanDos;
    int x = minimo(u+1, false), y = minimo(v+1, true);
    if (82*(2*(u+v)-21) + 74*(u+v+x+y-36) > 2887) return;
    ++pasanCuatro;
    completar(n, interior, 583);
}

bool individual[588], pareja[588][588];
int puntos[28];
Mascara compatibles[28], anteriores[28], prohibidas[28][28];

void seleccionar(Mascara libres, Mascara tomadas, int n, int faltan) {
    ++nodos;
    if (!faltan) return comprobar(n);
    while (popcount(libres) >= faltan) {
        int i = countr_zero(libres);
        libres &= libres-1;
        Mascara quedan = libres & compatibles[i];
        if (popcount(quedan) < faltan-1) continue;
        for (Mascara h = anteriores[i] & tomadas; h; h &= h-1)
            quedan &= ~prohibidas[countr_zero(h)][i];
        if (popcount(quedan) < faltan-1) continue;
        marcas[n] = puntos[i];
        seleccionar(quedan, tomadas | (1u << i), n+1, faltan-1);
    }
}

void estudiar(Regla copia) {
    sort(copia.begin(), copia.end());
    int m = 0, faltan = meta;
    for (int p : copia) if (p <= 585) {
        if (extremo(p)) --faltan;
        else if (individual[p]) puntos[m++] = p;
    }
    if (m < faltan) return;

    for (int j = 0; j < m; ++j) {
        compatibles[j] = anteriores[j] = 0;
        for (int i = 0; i < j; ++i) {
            int p = puntos[i], q = puntos[j];
            if (pareja[p][q]) compatibles[i] |= 1u << j;
            prohibidas[i][j] = 0;
            for (int k = j+1; k < m; ++k) {
                int r = puntos[k];
                if (extremo(p+q-r) || extremo(p+r-q) || extremo(q+r-p)) {
                    anteriores[j] |= 1u << i;
                    prohibidas[i][j] |= 1u << k;
                }
            }
        }
    }
    seleccionar((1u << m)-1, 0, 4, faltan);
}

int main() {
    int cantidad, diametro;
    char separador;
    Regla base;
    cin >> cantidad >> diametro >> separador;
    assert(cin && cantidad == 28 && diametro == 585 && separador == ':');
    for (auto& x : base) {
        cin >> x;
        assert(cin && 0 <= x && x <= 585);
    }
    set<int> residuos;
    for (int x : base) for (int y : base)
        if (x != y) residuos.insert((x-y+periodo)%periodo);
    assert(residuos.size() == periodo-1);

    for (int p = 2; p < 585; ++p) {
        interior[p-2] = p;
        ++turno;
        for (int i = 0; i < 4; ++i)
            for (int j = 0; j <= i; ++j) sumas[marcas[i]+marcas[j]] = turno;
        if (!(individual[p] = admisible(p, 4))) continue;
        marcas[4] = p;
        for (int i = 0; i <= 4; ++i) sumas[p+marcas[i]] = turno;
        for (int q = p+1; q < 585; ++q) pareja[p][q] = admisible(q, 5);
    }

    set<Regla> clases;
    for (int u = 1; u < periodo; ++u) {
        Regla menor;
        menor.fill(periodo);
        for (int origen : base) {
            Regla a;
            for (int j = 0; j < 28; ++j) a[j] = u*(base[j]+periodo-origen)%periodo;
            sort(a.begin(), a.end());
            menor = min(menor, a);
        }
        if (!clases.insert(menor).second) continue;
        for (int t = 0; t < periodo; ++t) {
            Regla copia;
            for (int j = 0; j < 28; ++j) copia[j] = (menor[j]+t)%periodo;
            estudiar(copia);
        }
    }
    cout << clases.size() << " " << clases.size()*periodo << " " << nodos << " "
         << selecciones << " " << pasanDos << " " << pasanCuatro << " "
         << extensiones << " " << maximo << "\n";
}
