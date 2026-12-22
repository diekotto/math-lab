// Contraste con diámetros libres y los topes simultáneos de recorte.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using M = __uint128_t;
M mask(int x) {
    return M(1) << x;
}
M range(int d) {
    return mask(d + 1) - 1;
}
int low(M x) {
    return uint64_t(x) ? std::countr_zero(uint64_t(x)) : 64 + std::countr_zero(uint64_t(x >> 64));
}
int size(M x) {
    return std::popcount(uint64_t(x)) + std::popcount(uint64_t(x >> 64));
}

template <int N> struct Audit {
    int D;
    std::array<int, N> H, a{0, 1}, b{0, 2};
    std::array<M, N> cap{};
    uint64_t as = 0, screened = 0, pairs = 0;

    template <int i> void second(M forbid, M cand) {
        int spare = size(cand) - (N - i);
        if (spare < 0)
            return;
        M xs = cand & cap[i];
        if constexpr (i == N - 1) {
            for (; xs; xs &= xs - 1) {
                b[i] = low(xs);
                ++pairs;
                for (int u : a)
                    std::cout << u << ' ';
                for (int l = 0; l < N; l++)
                    std::cout << (l ? " " : "") << b[l];
                std::cout << '\n';
            }
        } else {
            for (; xs && spare >= 0; xs &= xs - 1, --spare) {
                int x = low(xs);
                b[i] = x;
                cand &= cand - 1;
                M added = 0;
                for (int k = 0; k < i; ++k)
                    added |= mask(x - b[k]);
                M newforbid = forbid | added;
                M remain = cand & ~(newforbid << x);

                second<i + 1>(newforbid, remain);
            }
        }
    }

    bool rank2(M used) {
        M free = ~used;
        int budget = 3 * D - 4 - low(free);
        for (int i = 0; i < 2 * N - 4; ++i) {
            budget -= low(free);
            free &= free - 1;
        }
        return budget >= 0;
    }

    template <int i> void first(M used, M cand) {
        int hi = H[i];
        if constexpr (i < N - 1)
            hi = std::min(hi, H[i + 1] - 2);
        if constexpr (i == N - 1) {
            for (int j = 2; j < N; ++j) {
                int h = H[j];
                for (int k = 1; k + j < N; ++k)
                    h = std::min(h, H[k + j] - a[k]);
                cap[j] = range(h);
            }
        }
        for (M xs = cand & range(hi); xs; xs &= xs - 1) {
            int x = low(xs);
            cand &= cand - 1;
            a[i] = x;
            M add = 0;
            for (int k = 0; k < i; ++k)
                add |= mask(x - a[k]);
            M next = used | add;
            if constexpr (i == N - 1) {
                ++as;
                if (!rank2(next))
                    continue;
                ++screened;
                M y = range(D) & ~(next | (next << 2));
                second<2>(next, y);
            } else {
                M remain = cand & ~(next << x);

                if (size(remain) >= N - i - 1)
                    first<i + 1>(next, remain);
            }
        }
    }

    uint64_t run() {
        first<2>(7, range(D) & ~M(15));
        std::cerr << N << ' ' << D << ' ' << as << ' ' << screened << ' ' << pairs << '\n';
        return pairs;
    }
};
int main(int argc, char** argv) {
    if (argc != 2)
        throw std::invalid_argument("Falta el límite común de las listas");
    int d = std::stoi(argv[1]);
    if (d < 122 || d > 126)
        throw std::invalid_argument("Diámetro fuera de 122 a 126");
    if (Audit<4>{14, {0, 2, 12, 14}}.run() != 2 || Audit<6>{37, {0, 2, 23, 25, 35, 37}}.run() != 7 ||
        Audit<8>{73, {0, 2, 36, 38, 59, 61, 71, 73}}.run() != 3)
        throw std::runtime_error("Controles incorrectos");
    auto pairs = Audit<10>{d, {0, 2, d - 73, d - 71, d - 37, d - 35, d - 14, d - 12, d - 2, d}}.run();
    if (d == 122 && pairs != 0)
        throw std::runtime_error("Contraejemplo en la frontera de 122");
}
