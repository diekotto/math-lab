#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>

using namespace std;
using B = unsigned long long;
int n, a, b, elegidos[64], sitio[64];
B pares[64], ternas[64][64];
long long bases, nodos, total;
string patron;

B bit(int i) { return B(1) << i; }

void emitir() {
    string w=patron;
    for (int j=0; j<b; ++j) w[sitio[elegidos[j]]]='5';
    string rep=min(w,string(w.rbegin(),w.rend()));
    if (a==b) {
        for (char &c : w) if (c!='.') c=c=='6' ? '5' : '6';
        rep=min({rep,w,string(w.rbegin(),w.rend())});
    }
    cout<<rep<<'\n';
    ++total;
}

void elegir(int t, B libres) {
    ++nodos;
    int faltan=b-t;
    while (popcount(libres)>=faltan) {
        int i=countr_zero(libres);
        libres &= libres-1;
        elegidos[t]=i;
        if (faltan==1) {
            emitir();
            continue;
        }
        B prox=libres & ~pares[i];
        if (popcount(prox)<faltan-1) continue;
        B veto=0;
        for (int j=0; j<t; ++j) veto |= ternas[i][elegidos[j]];
        if (popcount(prox & ~veto)>=faltan-1) elegir(t+1,prox & ~veto);
    }
}

void preparar() {
    int mapa[79], m=0;
    for (int i=0; i<n; ++i) if (patron[i]=='.') sitio[m++]=i;
    assert(m==n-a);
    stable_sort(sitio,sitio+m,[](int i, int j){ return min(i,n-1-i)>min(j,n-1-j); });
    for (int i=0; i<m; ++i) {
        mapa[sitio[i]]=i;
        pares[i]=0;
        fill_n(ternas[i],i,0);
    }
    for (int d=1; 3*d<n; ++d) for (int i=0; i+3*d<n; ++i) {
        B fuera=0;
        for (int j=i; j<=i+3*d; j+=d) if (patron[j]=='.') fuera |= bit(mapa[j]);
        assert(popcount(fuera)>=2);
        // Una fila con dos puntos de A veta la pareja restante. Las demás vetan ternas.
        for (B x=fuera; x; x&=x-1) {
            int p=countr_zero(x);
            if (popcount(fuera)==2) pares[p] |= fuera;
            else for (B y=fuera & (bit(p)-1); y; y&=y-1) ternas[p][countr_zero(y)] |= fuera;
        }
    }
    elegir(0, ~B(0)>>(64-m));
}

int main(int argc, char **argv) {
    assert(argc==4);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    n=stoi(argv[1]); a=stoi(argv[2]); b=stoi(argv[3]);
    assert(4<=n && n<=79 && 1<=b && b<=a && b<=n-a && n-a<=64);
    while (cin>>patron) {
        assert(int(patron.size())==n && int(count(patron.begin(),patron.end(),'6'))==a);
        assert(patron.find_first_not_of(".6")==string::npos);
        if (string(patron.rbegin(),patron.rend())<patron) continue;
        preparar();
        ++bases;
    }
    assert(cin.eof() && bases);
    cerr<<bases<<" soportes, "<<nodos<<" nodos, "<<total<<" parejas\n";
}
