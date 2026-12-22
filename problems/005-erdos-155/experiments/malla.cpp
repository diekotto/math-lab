// Coste mínimo de todas las listas con primera marca cero. Se permiten empates.
#include <algorithm>
#include <array>
#include <iostream>

template <int n> struct Malla {
  static constexpr int K = 70;
  std::array<int, K + 1> peso{};
  std::array<int, n> a{};
  long long listas = 0;
  int minimo = 210000001;

  template <int i> void extender(int coste) {
    for (int p = a[i - 1]; p <= K; ++p) {
      a[i] = p;
      int siguiente = coste;
      for (int j = 0; j < i; ++j)
        siguiente += peso[p - a[j]];
      if constexpr (i == n - 1) {
        ++listas;
        minimo = std::min(minimo, siguiente);
      } else {
        extender<i + 1>(siguiente);
      }
    }
  }

  bool comprobar() {
    for (int &w : peso)
      if (!(std::cin >> w) || w < 0 || w > 10000000)
        return false;
    extender<1>(0);
    std::cout << n << ' ' << listas << ' ' << minimo << '\n';
    return true;
  }
};

int main() {
  int extra;
  return !(Malla<6>{}.comprobar() && Malla<7>{}.comprobar() &&
           !(std::cin >> extra) && std::cin.eof());
}
