#include <bitset>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using Grupo = bitset<79>;
int n;
vector<Grupo> toca[79];
long long cuenta;

// Seleccionar primero los puntos de la paridad más numerosa.
void elegir(Grupo usados, Grupo libres, Grupo otros, int faltan, int minimo) {
    if (!faltan) {
        string w(n,'.');
        for (int i=0; i<n; ++i) if (usados[i]) w[i]='6';
        cout << w << '\n';
        ++cuenta;
        return;
    }
    if (minimo<=0 && int(otros.count())>=faltan)
        elegir(usados,otros,{},faltan,faltan);
    for (int i=n-1; i>=0; --i) if (libres[i]) {
        if (int(libres.count())<minimo || int((libres|otros).count())<faltan) break;
        libres.reset(i);
        Grupo fuera;
        for (auto f : toca[i]) if ((f & usados).any()) fuera |= f;
        usados.set(i);
        elegir(usados, libres & ~fuera, otros & ~fuera, faltan-1, minimo-1);
        usados.reset(i);
    }
}

int main(int argc, char **argv) {
    assert(argc==3);
    n=stoi(argv[1]);
    int k=stoi(argv[2]);
    assert(n>=4 && n<=79 && k>=1 && k<=n);
    Grupo paridad[2];
    for (int a=0; a<n; ++a) {
        paridad[a%2].set(a);
        for (int b=a+3; b<n; b+=3) {
            Grupo f;
            f.set(a).set((2*a+b)/3).set((a+2*b)/3).set(b);
            for (int i=a; i<=b; ++i) if (f[i]) toca[i].push_back(f);
        }
    }
    // Si hay empate, solo se visita desde la primera paridad.
    elegir({}, paridad[0], paridad[1], k, (k+1)/2);
    elegir({}, paridad[1], paridad[0], k, k/2+1);
    cerr << cuenta << " conjuntos\n";
}
