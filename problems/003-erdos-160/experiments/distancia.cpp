#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
using namespace std;

using Bits = unsigned __int128;
using Fila = array<int,4>;
constexpr int N=79;
vector<Fila> filas, toca[N];
unsigned long long nodos;
string w;
int k=7;
Bits bit(int i) { return Bits(1)<<i; }

// Basta con una terna monocroma. Si hay dos parejas, se conservan los cuatro puntos.
Bits conflicto(Fila f) {
    auto [a,b,c,d]=f;
    if (w[a]==w[b]) {
        if (w[c]==w[a]) return bit(a)|bit(b)|bit(c);
        if (w[d]==w[a]) return bit(a)|bit(b)|bit(d);
        if (w[c]!=w[d]) return 0;
    } else {
        if (w[c]!=w[a] && w[c]!=w[b]) return 0;
        if (w[d]!=w[a] && w[d]!=w[b]) return 0;
        if (w[c]==w[d]) return bit(c)|bit(d)|bit(w[c]==w[a]?a:b);
    }
    return bit(a)|bit(b)|bit(c)|bit(d);
}

int primero(Bits v) {
    if (uint64_t(v)) return countr_zero(uint64_t(v));
    return 64+countr_zero(uint64_t(v>>64));
}

bool reparar(int quedan, Bits fijos, const Fila *antes, int n, int nuevo=-1) {
    ++nodos;
    Bits usados=0, rama=0;
    Fila malas[1001];
    int m=0, minimo=5, cota=0;
    auto agregar=[&](Fila f) {
        Bits r=conflicto(f);
        if (!r) return true;
        Bits libres=r & ~fijos;
        if (!libres) return false;
        if (!(usados & libres)) {
            usados |= libres;
            if (++cota>quedan) return false;
        }
        int tam=popcount(uint64_t(libres))+popcount(uint64_t(libres>>64));
        if (tam<minimo) { minimo=tam; rama=libres; }
        malas[m++]=f;
        return true;
    };
    for (int j=0; j<n; ++j) {
        auto [a,b,c,d]=antes[j];
        if (a!=nuevo && b!=nuevo && c!=nuevo && d!=nuevo && !agregar(antes[j])) return false;
    }
    for (auto f : nuevo<0 ? filas : toca[nuevo]) {
        if (!agregar(f)) return false;
    }
    if (!m) { cout << "SOLUCION " << w << endl; return true; }
    for (; rama; rama &= rama-1) {
        int i=primero(rama);
        // En las siguientes ramas esta posición mantendrá su color original.
        fijos |= bit(i);
        char original=w[i];
        for (char c='0'; c<'0'+k; ++c) if (original!=c) {
            w[i]=c;
            if (reparar(quedan-1,fijos,malas,m,i)) return true;
        }
        w[i]=original;
    }
    return false;
}

int main(int argc, char **argv) {
    assert(argc==3 || argc==4);
    int limite=stoi(argv[1]);
    w=argv[2];
    if (argc==4) k=stoi(argv[3]);
    assert((w.size()==N || w.size()==N-1) && k>=7 && k<=8 && limite>=0 && limite<=N);
    for (char c:w) assert(c>='0' && c<'0'+k);
    for (int d=1; 3*d<N; ++d) for (int a=0; a+3*d<N; ++a) {
        Fila fila{a,a+d,a+2*d,a+3*d};
        filas.push_back(fila);
        for (int j : fila) toca[j].push_back(fila);
    }
    if (w.size()==N) {
        if (reparar(limite,0,nullptr,0)) return 0;
    } else {
        const string base=w;
        for (int i=0;i<N;++i) for (char c='0';c<'0'+k;++c) {
            w=base.substr(0,i)+c+base.substr(i);
            if (reparar(limite,bit(i),nullptr,0)) return 0;
        }
    }
    cout << "Sin solución a distancia <= " << limite << ", " << nodos << " nodos" << endl;
}
