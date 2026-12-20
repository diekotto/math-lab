#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

using namespace std;
using U=uint64_t;
using Fila=array<int,4>;
#ifdef INTERIOR77
constexpr int N=77;
#else
constexpr int N=79;
#endif
array<U,4> costes[4096];

int indice(Fila f) { return f[0]*512+f[1]*64+f[2]*8+f[3]; }
int coste(U v, int c) { return (v>>(8*c)) & 255; }

// Una fila falla exactamente cuando contiene dos o más pares iguales.
void tabla(bool causas=false) {
    for (int id=0; id<4096; ++id) for (int i=0; i<4; ++i) {
        Fila f{id/512, (id/64)%8, (id/8)%8, id%8};
        for (int x=0; x<7; ++x) {
            f[i]=x;
            int pares=0;
            for (int j=0; j<4; ++j) for (int k=0; k<j; ++k) pares+=f[j]==f[k];
            if (pares>=2) costes[id][i] |= U(causas && pares==6 ? 7 : 1)<<(8*x);
        }
    }
}

string normal(string w) {
    char etiqueta[7]{}, siguiente='0';
    for (char &c : w) {
        char &e=etiqueta[c-'0'];
        if (!e) e=siguiente++;
        c=e;
    }
    return w;
}

string canonica(const string &w) {
    return min(normal(w),normal(string(w.rbegin(),w.rend())));
}
