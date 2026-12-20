#include <bit>
#include <cassert>
#include <iostream>
#include <string>

using namespace std;
using B = unsigned __int128;
using U = unsigned long long;
int n, k, elegidos[79];
B veto[79][79];
long long nodos, cuenta;

B bit(int i) { return B(1) << i; }
int cuantos(B x) { return popcount(U(x)) + popcount(U(x >> 64)); }
int primero(B x) { return U(x) ? countr_zero(U(x)) : 64 + countr_zero(U(x >> 64)); }

void clases(int l, B libres) {
    ++nodos;
    if (l==k) {
        ++cuenta;
        string s(n,'.');
        for (int j=0; j<k; ++j) s[elegidos[j]]='6';
        cout << s << '\n';
        return;
    }
    while (cuantos(libres)>=k-l) {
        int i=primero(libres);
        libres &= libres-1;
        B excluir=0;
        for (int j=0; j<l; ++j) excluir |= veto[i][elegidos[j]];
        elegidos[l]=i;
        if (cuantos(libres & ~excluir)>=k-l-1) clases(l+1, libres & ~excluir);
    }
}

int main(int argc, char **argv) {
    assert(argc==3);
    n=stoi(argv[1]);
    k=stoi(argv[2]);
    assert(n>=4 && n<=79 && k>=1 && k<=n);
    for (int d=1; 3*d<n; ++d) for (int a=0; a+3*d<n; ++a) {
        B fila=0;
        for (int j=0; j<4; ++j) fila |= bit(a+j*d);
        for (int i=0; i<4; ++i) for (int j=0; j<4; ++j)
            if (i!=j) veto[a+i*d][a+j*d] |= fila;
    }
    clases(0, bit(n)-1);
    cerr << cuenta << " conjuntos, " << nodos << " nodos\n";
}
