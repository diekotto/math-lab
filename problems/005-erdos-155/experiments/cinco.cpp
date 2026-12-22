// Recortes con dos reglas de n marcas, la más larga de diámetro fijado.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using Bits = __uint128_t;
constexpr Bits bit(int x) { return Bits(1) << x; }

int primero(Bits z) {
    return uint64_t(z) ? std::countr_zero(uint64_t(z)) : 64 + std::countr_zero(uint64_t(z >> 64));
}

int cantidad(Bits z) {
    return std::popcount(uint64_t(z)) + std::popcount(uint64_t(z >> 64));
}

template<int n>
struct Recortes {
    using Regla = std::array<int, n>;
    int largo;
    Regla a, b, limite{}, tope{};
    std::uint64_t completas = 0, pares = 0;

    template<int i>
    void corta(Bits usadas, Bits libres, Bits reflejo) {
        int sobran = cantidad(libres) - (n-i);
        while (sobran >= 0 && (libres & (bit(tope[i]+1)-1))) {
            int x = primero(libres);
            libres &= libres-1;
            --sobran;
            b[i] = x;
            if constexpr (i == n-1) {
                ++pares;
                for (int y : a) std::cout << y << ' ';
                for (int k = 0; k < n; ++k) std::cout << (k ? " " : "") << b[k];
                std::cout << '\n';
            } else {
                Bits nuevas = usadas | (reflejo >> (127-x));
                corta<i+1>(nuevas, libres & ~(nuevas << x), reflejo | bit(127-x));
            }
        }
    }

    template<int i>
    void larga(Bits usadas) {
        int maximo = std::min(limite[i], limite[i+1]-b[1]);
        Bits libres = ~usadas;
        int extremo = largo;
        for (int j = i; j < n-1; ++j) {
            extremo -= primero(libres);
            libres &= libres-1;
        }
        maximo = std::min(maximo, extremo);
        if (maximo <= a[i-1]) return;
        Bits opciones = bit(maximo+1)-bit(a[i-1]+1);
        for (int j = 0; j < i; ++j) opciones &= ~(usadas << a[j]);
        for (; opciones; opciones &= opciones-1) {
            int x = primero(opciones);
            Bits nuevas = usadas;
            for (int j = 0; j < i; ++j) nuevas |= bit(x-a[j]);
            if (nuevas & bit(largo-x)) continue;
            nuevas |= bit(largo-x);
            a[i] = x;
            if constexpr (i < n-2) {
                larga<i+1>(nuevas);
            } else {
                ++completas;
                for (int t = 2; t < n; ++t) {
                    tope[t] = limite[t];
                    for (int j = 1; j+t < n; ++j)
                        tope[t] = std::min(tope[t], limite[j+t]-a[j]);
                }
                Bits posibles = (bit(largo)-bit(b[1]+1)) & ~(nuevas | (nuevas << b[1]));
                corta<2>(nuevas, posibles, bit(127)|bit(127-b[1]));
            }
        }
    }

    std::uint64_t buscar(int cota) {
        a[n-1] = largo;
        constexpr int previo[] = {0, 0, 12, 35, 71};
        limite[1] = 2;
        for (int i = 2; i < n; ++i)
            limite[i] = cota - previo[(n+1-i)/2] - (i%2 == 0 ? 2 : 0);
        larga<2>(7 | bit(largo) | bit(largo-a[1]));
        std::cerr << n << ' ' << largo << ' ' << a[1] << ' ' << completas << ' ' << pares << '\n';
        return pares;
    }
};

template<int n>
std::uint64_t contar(int largo, int cota) {
    auto total = Recortes<n>{largo,{0,1},{0,2}}.buscar(cota);
    return total + Recortes<n>{largo,{0,2},{0,1}}.buscar(cota);
}

int main(int argc, char** argv) {
    if (contar<4>(14,14) != 2 || contar<6>(37,37) != 7 || contar<8>(73,73) != 3)
        throw std::runtime_error("No se reproducen los controles");
    if (argc == 1) {
        if (contar<10>(122,122) != 0)
            throw std::runtime_error("Contraejemplo en la frontera de 122");
        return 0;
    }
    int largo = std::stoi(argv[1]);
    if (argc != 2 || largo < 122 || largo > 124)
        throw std::invalid_argument("El diámetro debe estar entre 122 y 124");
    if (contar<10>(largo,124) != (largo == 124))
        throw std::runtime_error("Cambió el recuento en los topes de 124");
}
