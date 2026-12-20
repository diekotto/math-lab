#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using U=uint64_t;
constexpr int N=LONGITUD, K=N==53?6:7;
constexpr int H=K; // Hueco.
static_assert(N==53 || N==79);
using F=array<int,4>;
vector<F> filas;
vector<array<int,3>> inc[N];
U semilla;
int azar(int n) {
    assert(n>0);
    semilla^=semilla<<13;
    semilla^=semilla>>7;
    semilla^=semilla<<17;
    return (semilla>>16)%n;
}
int coste(U v,int j) {return (v>>(8*j))&255;}
U conflicto[K+1][K+1][K+1], cambio[K+1][K+1][K+1][K+1];

void preparar() {
    for (int d=1;3*d<N;++d) for (int a=0;a+3*d<N;++a) {
        F f={a,a+d,a+2*d,a+3*d};
        for (int i=0;i<4;i++)inc[f[i]].push_back({f[(i+1)%4],f[(i+2)%4],f[(i+3)%4]});
        filas.push_back(f);
    }
    for (const auto &v : inc) assert(v.size()<=65);
    for (int a=0;a<=H;++a) for (int b=0;b<=H;++b) for (int c=0;c<=H;++c) {
        for (int x=0;x<K;++x) {
            int k=(a==x)+(b==x)+(c==x);
            if (k>=2 || (a!=H && b!=H && c!=H &&
                popcount((1u<<a)|(1u<<b)|(1u<<c)|(1u<<x))<3))
                conflicto[a][b][c]|=U(1)<<(8*x);
        }
    }
    for (int a=0;a<=H;++a) for (int b=0;b<=H;++b) for (int c=0;c<=H;++c) for (int x=0;x<=H;++x)
        cambio[a][x][b][c]=conflicto[x][b][c]-conflicto[a][b][c];
}

struct Parcial {
    int w[N],tabu[N][K]{},huecos=N,mejor=N,mem,amplitud;
    U valor[N]{};
    string salida;
    int lugar[N],vacio[N];
    Parcial(int x,int y):mem(x),amplitud(y) {
        for (int i=0;i<N;++i) {
            w[i]=H;
            lugar[i]=vacio[i]=i;
        }
    }

    void poner(int i,int x) {
        int a=w[i];assert((x==H)!=(a==H));
        if (x==H) {
            vacio[huecos]=i;lugar[i]=huecos++;
        } else {
            int h=lugar[i],j=vacio[--huecos];
            vacio[h]=j;lugar[j]=h;
        }
        auto &d=cambio[a][x];
        for (auto [b,c,e]:inc[i]) {
            valor[b]+=d[w[c]][w[e]];
            valor[c]+=d[w[e]][w[b]];
            valor[e]+=d[w[b]][w[c]];
        }
        w[i]=x;
    }

    void revisar() {
        int h=0;
        for (int i=0;i<N;++i) {
            if (w[i]==H) {assert(vacio[lugar[i]]==i);h++;}
            U v=0;
            for (auto [b,c,d]:inc[i])v+=conflicto[w[b]][w[c]][w[d]];
            assert(v==valor[i]);
        }
        assert(huecos==h);
        for (auto f:filas) {
            int cuenta[K+1]{},colores=0;
            for (int i:f) if (++cuenta[w[i]]==1)colores++;
            for (int i=0;i<K;i++) assert(cuenta[i]<=2);
            assert(cuenta[H] || colores>=3);
        }
    }

    void mover(int t) {
        int opciones[N*K],n=0,minimo=1000;
        for (int j=0;j<huecos;++j) {
            int i=vacio[j];
            for (int k=0;k<K;k++) {
                int c=coste(valor[i],k);
                if (c&&tabu[i][k]>t)c+=100;
                if (c>minimo)continue;
                if (c<minimo) {minimo=c;n=0;}
                opciones[n++]=i*K+k;
            }
        }
        int p=opciones[azar(n)],i=p/K,x=p%K;
        if (coste(valor[i],x)) {
            int vecinos[N]{}, candidatos[N], l=0,m=0;
            for (auto [a,b,c]:inc[i]) if (coste(conflicto[w[a]][w[b]][w[c]],x)) {
                bool triple=(w[a]==x)+(w[b]==x)+(w[c]==x)>=2;
                for (int v:{a,b,c}) if (!triple||w[v]==x) {
                    int q=++vecinos[v];
                    if (q>m) {m=q;l=0;}
                    if (q==m)candidatos[l++]=v;
                }
            }
            auto quitar=[&](int v) {tabu[v][w[v]]=t+mem+azar(amplitud);poner(v,H);};
            quitar(candidatos[azar(l)]);
            if (coste(valor[i],x)) for (auto [a,b,c]:inc[i]) {
                if (!coste(conflicto[w[a]][w[b]][w[c]],x))continue;
                bool triple=(w[a]==x)+(w[b]==x)+(w[c]==x)>=2;
                int q[3],r=0;
                for (int v:{a,b,c}) if (!triple||w[v]==x)q[r++]=v;
                quitar(q[azar(r)]);
            }
        }
        assert(!coste(valor[i],x));
        poner(i,x);
    }

    void buscar(int pasos) {
        for (int t=1;t<=pasos && huecos;++t) {
            mover(t);
#ifdef CONTROL
            revisar();
#else
            if (t%4096==0)revisar();
#endif
            if (huecos<mejor) {
                mejor=huecos;
                salida.clear();
                for (int j:w)salida+=j==H?'.':'0'+j;
            }
        }
        revisar();
    }
};

int main(int argc,char**argv) {
    assert(argc==6);
    U base=stoull(argv[1]);
    int rep=stoi(argv[2]),pasos=stoi(argv[3]),m=stoi(argv[4]),s=stoi(argv[5]);
    assert(base&&rep>0&&pasos>0&&m>=0&&s>0);
    preparar();
    for (int i=0;i<rep;i++) {
        semilla=base+i*0x9E3779B97F4A7C15ULL;
        U inicial=semilla;
        Parcial b(m,s);b.buscar(pasos);
        cout<<inicial<<' '<<b.mejor<<' '<<b.salida<<'\n';
        if (N==79&&!b.mejor)break;
    }
}
