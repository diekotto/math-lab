// Dos recorridos de los pares de extremos con huecos 1 y 2.

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Bits = __uint128_t;
using Regla = std::array<int, 8>;
using Lista = std::vector<std::pair<Regla, Regla>>;

constexpr Bits bit(int x) { return Bits(1) << x; }

int primero(Bits z) {
    return uint64_t(z) ? std::countr_zero(uint64_t(z)) : 64 + std::countr_zero(uint64_t(z >> 64));
}

int cantidad(Bits z) {
    return std::popcount(uint64_t(z)) + std::popcount(uint64_t(z >> 64));
}

struct Alternos {
    int n, tope;
    Regla a{0, 1}, b{0, 2};
    Lista pares{};

    void buscar(int i = 2, int j = 2, Bits usadas = 7) {
        if (j == n) {
            pares.emplace_back(a, b);
            return;
        }
        auto& lado = i == j ? a : b;
        int k = i == j ? i : j;
        int pendientes = 2*n - i - j;
        int total = 2*tope - a[i-1] - b[j-1];
        int limite = tope - lado[k-1];
        Bits libres = ~usadas;
        for (int h = 0; h < pendientes-1; ++h) {
            int d = primero(libres);
            total -= d;
            if (h < n-k-1) limite -= d;
            libres &= libres-1;
        }
        int paso = std::min(total, limite);
        if (paso <= 0 || total < primero(libres)) return;

        Bits opciones = bit(lado[k-1]+paso+1) - bit(lado[k-1]+1);
        for (int h = 0; h < k; ++h) opciones &= ~(usadas << lado[h]);
        for (; opciones; opciones &= opciones-1) {
            int x = primero(opciones);
            Bits nuevas = 0;
            for (int h = 0; h < k; ++h) nuevas |= bit(x-lado[h]);
            lado[k] = x;
            buscar(i+(i == j), j+(i != j), usadas|nuevas);
        }
    }
};

struct PorLados {
    int n, tope;
    Regla a{0, 1}, b{0, 2};
    Lista pares{};
    int izquierdas = 0;

    void derecha(int j, Bits candidatas, Bits usadas, Bits reflejo) {
        if (j == n) {
            pares.emplace_back(a, b);
            return;
        }
        while (cantidad(candidatas) >= n-j) {
            int x = primero(candidatas);
            candidatas &= candidatas-1;
            Bits siguientes = usadas | (reflejo >> (tope-x));
            b[j] = x;
            derecha(j+1, candidatas & ~(siguientes << x), siguientes, reflejo | bit(tope-x));
        }
    }

    void izquierda(int i = 2, Bits usadas = 7) {
        Bits rango = bit(tope+1)-1;
        if (i == n) {
            ++izquierdas;
            derecha(2, rango & ~(usadas | (usadas << 2)), usadas, bit(tope)|bit(tope-2));
            return;
        }
        for (int x = a[i-1]+1; x <= tope-(n-i-1); ++x) {
            Bits nuevas = 0;
            for (int k = 0; k < i; ++k) nuevas |= bit(x-a[k]);
            if (usadas & nuevas) continue;
            a[i] = x;
            izquierda(i+1, usadas|nuevas);
        }
    }
};

void comprobar(int n, int tope, int esperados) {
    Alternos u{n, tope};
    PorLados v{n, tope};
    u.buscar();
    v.izquierda();
    std::sort(u.pares.begin(), u.pares.end());
    if (u.pares != v.pares || int(u.pares.size()) != esperados)
        throw std::runtime_error("Los recuentos no coinciden");
    std::cerr << n << ' ' << tope << ' ' << v.izquierdas << ' ' << esperados << '\n';
    for (const auto& [a,b] : u.pares) {
        if (std::max(a[n-1], b[n-1]) != tope) throw std::runtime_error("Par más corto");
        if (n == 8) {
            for (int x : a) std::cout << x << ' ';
            for (int x : b) std::cout << x << ' ';
            std::cout << '\n';
        }
    }
}

int main() {
    comprobar(4, 14, 2);
    comprobar(6, 37, 11);
    comprobar(8, 73, 13);
}
