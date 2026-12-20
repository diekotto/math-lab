#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using B = unsigned __int128;
using U = unsigned long long;
B bit(int i) { return B(1)<<i; }
int fst(B v) { return U(v) ? countr_zero(U(v)) : 64+countr_zero(U(v>>64)); }
int cuenta(B v) { return popcount(U(v))+popcount(U(v>>64)); }

struct Arista { int p, q; };
struct Pareja {
    int k=0;
    Arista f[6];
};
int n, m;
long long casos, nodos, hojas, soluciones;
vector<Arista> posibles[79][79];
B ady[79], clase[79], centro, triples[79][79];
vector<B> falta[79], cola[79];
Pareja exigencias[21];

bool termino(int i, B usados) {
    for (B t : falta[i]) if ((t&usados)==t) return true;
    return false;
}

bool mal(B x, B nuevo) {
    for (B u=nuevo; u; u&=u-1) {
        int i=fst(u);
        for (B z=x; z; z&=z-1)
            if (triples[i][fst(z)]&x) return true;
        x|=bit(i);
    }
    return false;
}

void pintar(B libres, B a, B b) {
    if (!libres) {
        B todos=a|b|centro;
        if (!(todos&bit(n-1))) return;
        // La primera posición de cada fila pendiente ha de estar dentro del intervalo.
        for (int j=fst(todos); j<n; ++j) for (B t : cola[j])
            if ((a&t)==t || (b&t)==t) return;
        string s(n,'.');
        for (int i=0; i<n; ++i) s[i]=centro&bit(i) ? 'x' : a&bit(i) ? '5' : b&bit(i) ? '6' : '.';
        cout<<s<<'\n';
        ++soluciones;
        return;
    }
    B grupo=clase[fst(libres)];
    if (!mal(a,grupo)) pintar(libres^grupo,a|grupo,b);
    if (a && !mal(b,grupo)) pintar(libres^grupo,a,b|grupo);
}

void incluir(B pos, B componentes) {
    for (; pos; pos&=pos-1) clase[fst(pos)]=componentes;
}

void unir(int j, B usados) {
    ++nodos;
    if (j<0) { ++hojas; pintar(usados,0,0); return; }
    auto &e=exigencias[j];
    for (int i=0; i<e.k; ++i) {
        auto [p,q]=e.f[i];
        if (clase[p]&bit(q)) { unir(j-1,usados); return; }
    }
    for (int i=0; i<e.k; ++i) {
        auto [p,q]=e.f[i];
        B x=clase[p], y=clase[q], z=x|y;
        if (!(x&usados) && termino(p,usados)) continue;
        if (!(y&usados) && termino(q,usados|x)) continue;
        if (mal(x,y)) continue;
        incluir(z,z);
        unir(j-1,usados|z);
        incluir(x,x);
        incluir(y,y);
    }
}

void prueba(B u) {
    int l=0;
    bool llega=u&bit(n-1);
    for (B v=u; v; v&=v-1) {
        int i=fst(v);
        for (B z=v&(v-1); z; z&=z-1) {
            auto &e=exigencias[l++];
            e.k=0;
            for (auto [p,q] : posibles[i][fst(z)]) if (!(u&(bit(p)|bit(q)))) {
                assert(e.k<6);
                if (q==n-1) llega=true;
                e.f[e.k++]={p,q};
            }
            if (!e.k) return;
        }
    }
    ++casos;
    if (!llega) return;
    sort(exigencias,exigencias+l,[](const auto &a,const auto &b) { return a.k>b.k; });
    centro=u;
    unir(l-1,0);
}

void grupos(B u, B libres, int faltan) {
    if (!faltan) { prueba(u); return; }
    while (cuenta(libres)>=faltan) {
        int i=fst(libres);
        libres&=libres-1;
        grupos(u|bit(i),libres&ady[i],faltan-1);
    }
}

int main(int argc, char **argv) {
    assert(argc==3);
    n=stoi(argv[1]);
    m=stoi(argv[2]);
    assert(2<=m && m<=7 && m<=n && n<=79);
    for (int a=0; a<n; ++a) {
        clase[a]=bit(a);
        for (int b=a+3; b<n; b+=3) {
            array<int,4> f={a,(2*a+b)/3,(a+2*b)/3,b};
            B g=0;
            for (int i : f) g|=bit(i);
            cola[a].push_back(g^bit(a));
            for (int i : f) {
                falta[i].push_back(g^bit(i));
                for (int j : f) if (i!=j) {
                    B z=g^bit(i)^bit(j);
                    // Las ternas que contienen el primer término son siempre incompatibles.
                    triples[i][j]|=(z&bit(a)) ? bit(a) : z;
                    if (i<j) {
                        posibles[i][j].push_back({fst(z),fst(z&(z-1))});
                        ady[i]|=bit(j);
                        ady[j]|=bit(i);
                    }
                }
            }
        }
    }
    for (int i=n-1; i>=m-1; --i) for (int j=n-i-1; j<i; ++j)
        if (ady[j]&bit(i))
            grupos(bit(j)|bit(i),ady[j]&ady[i]&(bit(i)-bit(j+1)),m-2);
    cerr<<casos<<" grupos, "<<nodos<<" nodos, "<<hojas<<" asignaciones, "
        <<soluciones<<" soluciones\n";
}
