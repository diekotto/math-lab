#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
#ifndef LONGITUD
#define LONGITUD 79
#endif
constexpr int N = LONGITUD;
static_assert(4 <= N && N <= 79);
using Bits = unsigned __int128;
using M = unsigned char;
constexpr Bits bit(int i) { return Bits(1)<<i; }

int menor(Bits x) {
    return uint64_t(x) ? countr_zero(uint64_t(x)) : 64+countr_zero(uint64_t(x>>64));
}

struct Estado {
    M dominio[N];
    Bits clase[7]{};
};
struct Arista { M a,b; };
vector<Arista> opuestos[N][N];
long long nodos;
#ifdef PALETA
static_assert(3<=PALETA && PALETA<7);
bool marca[N];
#endif

// Solo se apila la primera prohibición de una pareja en la rama.
struct Cambios {
    Bits no[N]{};
    Arista pila[1001];
    int fin=0;
    void poner(int i,int j) {
        if (no[i]&bit(j)) return;
        no[i]|=bit(j);
        no[j]|=bit(i);
        pila[fin++]={M(i),M(j)};
    }
    void volver(int base) {
        while (fin>base) {
            auto [i,j]=pila[--fin];
            no[i]^=bit(j);
            no[j]^=bit(i);
        }
    }
} pares;

bool visitar(Estado w, int nuevo=-1) {
    ++nodos;
    M *s=w.dominio, cola[N];
    int fin=0;
    if (nuevo<0) {
        for (int i=0; i<N; ++i) if (has_single_bit(s[i])) cola[fin++]=i;
    } else cola[fin++]=nuevo;
    auto quitar=[&](int i, unsigned x) {
        if (!(s[i]&x)) return true;
        s[i] &= ~x;
        if (!s[i]) return false;
        if (has_single_bit(s[i])) cola[fin++]=i;
        return true;
    };
    for (int h=0; h<fin; ++h) {
        int i=cola[h];
        unsigned x=s[i];
        for (Bits t=pares.no[i]; t; t&=t-1)
            if (!quitar(menor(t),x)) return false;
        auto &clase=w.clase[countr_zero(x)];
        for (Bits t=clase; t; t&=t-1) {
            for (auto [a,b]:opuestos[i][menor(t)]) {
                if (!quitar(a,x) || !quitar(b,x)) return false;
                if (has_single_bit(s[a])) {
                    if (!quitar(b,s[a])) return false;
                } else if (has_single_bit(s[b])) {
                    if (!quitar(a,s[b])) return false;
                } else pares.poner(a,b);
            }
        }
        clase|=bit(i);
    }
    int pos=-1, mejor=200;
    unsigned usados=0;
    for (int i=0; i<N; ++i) {
        int t=popcount(s[i]);
        if (t==1) { usados|=s[i]; continue; }
        int v=16*t+abs(2*i+1-N);
#ifdef PALETA
        // Antes de la primera elección libre ya se habrán fijado todas las marcas.
        if (marca[i]) v-=200;
#endif
        if (v<mejor) { pos=i; mejor=v; }
    }
    if (pos<0) {
        for (int i=0; i<N; ++i) cout<<countr_zero(s[i]);
        cout<<endl;
        return N==79;
    }
    unsigned otros=s[pos]&~usados;
    unsigned q=(s[pos]&usados)|(otros&-otros);
    int base=pares.fin;
    for (; q; q&=q-1) {
        s[pos]=q&-q;
        if (visitar(w,pos)) return true;
        pares.volver(base);
    }
    return false;
}

int main() {
    for (int a=0; a<N; ++a) for (int b=a+3; b<N; b+=3) {
        int fila[4]={a,(2*a+b)/3,(a+2*b)/3,b};
        for (int i:fila) for (int j:fila) if (i<j) {
            int k=-1,l=-1;
            for (int t:fila) if (t!=i && t!=j) { k=l; l=t; }
            opuestos[i][j].push_back({M(k),M(l)});
            opuestos[j][i].push_back({M(k),M(l)});
        }
    }
    int total=0;
    string linea;
    while (cin>>linea) {
        ++total;
        assert(linea.size()==N);
        Estado w{};
        for (int i=0; i<N; ++i) {
            char c=linea[i];
#ifdef PALETA
            marca[i]=c=='*';
            if (marca[i]) { w.dominio[i]=(1<<PALETA)-1; continue; }
#endif
            assert(c=='.' || ('0'<=c && c<='6'));
            w.dominio[i]=c=='.' ? 127 : 1<<(c-'0');
        }
        if (visitar(w)) return 0;
        pares.volver(0);
    }
    assert(cin.eof() && total);
    cerr << total << " plantillas, " << nodos << " nodos" << endl;
}
