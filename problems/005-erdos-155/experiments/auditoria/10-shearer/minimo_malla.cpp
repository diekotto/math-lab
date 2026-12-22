// Contraste independiente de experiments/malla.cpp: mínimo de sum_{i<j} w[a_j-a_i]
// sobre todas las listas 0=a_1<=...<=a_n<=70. Recorre las listas como odómetro y
// recalcula el coste completo de cada una en 64 bits. Lee n y 71 pesos por línea.
// Escribe: n, número de listas, mínimo y una lista que lo alcanza.
#include <cstdint>
#include <iostream>
#include <vector>

int main() {
  const int K = 70;
  int n;
  while (std::cin >> n) {
    std::vector<std::int64_t> w(K + 1);
    for (auto &x : w)
      if (!(std::cin >> x) || x < 0) return 1;
    std::vector<int> a(n, 0), mejor;
    std::int64_t minimo = INT64_MAX, listas = 0;
    while (true) {
      std::int64_t coste = 0;
      for (int j = 1; j < n; ++j)
        for (int i = 0; i < j; ++i) coste += w[a[j] - a[i]];
      ++listas;
      if (coste < minimo) minimo = coste, mejor = a;
      int p = n - 1;  // siguiente lista no decreciente en orden lexicográfico
      while (p >= 1 && a[p] == K) --p;
      if (p == 0) break;
      ++a[p];
      for (int q = p + 1; q < n; ++q) a[q] = a[p];
    }
    std::cout << n << ' ' << listas << ' ' << minimo;
    for (int x : mejor) std::cout << ' ' << x;
    std::cout << '\n';
  }
  return 0;
}
