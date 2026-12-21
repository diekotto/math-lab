#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

using U=uint64_t;
using Costes=array<U,40>;
using Fila=array<int,4>;
// Un byte por color. Cada posición interviene en menos de 128 filas.
constexpr U unos=0x01010101010101ULL, altos=unos<<7;
U unidad(int c) { return U(1)<<(8*c); }
int coste(U v,int c) { return (v>>(8*c))&255; }
long long nodos,hojas;
int k,limite;

int fallos(const string &w) {
    int t=0;
    for(int a=0;a<int(w.size());++a)for(int b=a+3;b<int(w.size());b+=3) {
        unsigned m=0;
        for(int i:{a,(2*a+b)/3,(a+2*b)/3,b}) m|=1u<<(w[i]-'0');
        t+=popcount(m)<3;
    }
    return t;
}

struct Mitad {
    struct Arco { int j,a,b; };
    vector<Arco> arcos[40];
    vector<array<int,3>> libres[40];
    int valor[40],p;
    string w;

    void buscar(Costes costeActual,U restantes,int errores) {
        ++nodos;
        if(!restantes) {
            ++hojas;
            assert(fallos(w)==errores);
            cout<<errores<<' '<<w<<'\n';
            if(!errores && w.size()==79 && k==7){ cout.flush();exit(0); }
            return;
        }
        int mejor=100, pos=-1, faltan=limite-errores;
        U permitidos=0;
        for(U r=restantes;r;r&=r-1) {
            int i=countr_zero(r);
            // El bit alto evita préstamos entre bytes al restar el límite.
            U z=costeActual[i]|altos;
            U buenos=~(z-unos)&altos;
            U posibles=~(z-unos*(faltan+1))&altos;
            posibles&=(U(1)<<(8*k))-1;
            if(!posibles)return;
            buenos&=posibles;
            int n=popcount(buenos)*8+popcount(posibles);
            if(n<mejor){mejor=n;pos=i;permitidos=posibles;}
        }
        restantes^=U(1)<<pos;
        for(U m=permitidos;m;m&=m-1) {
            int c=countr_zero(m)/8;
            Costes s=costeActual;
            valor[pos]=c;
            w[2*pos+p]='0'+c;
            for(auto [j,a,b]:arcos[pos])if(valor[j]<0) {
                if(a==b) {
                    // Con a,a ya se contaba el veto de a en ambos extremos.
                    if(c==a)s[j]-=unidad(a);
                    else s[j]+=unidad(c);
                } else if(c==a || c==b)s[j]+=unidad(a)+unidad(b);
            }
            for(auto [a,b,d]:libres[pos]) {
                int i=-1;
                unsigned v=1u<<c;
                for(int j:{a,b,d}) {
                    if(valor[j]>=0)v|=1u<<valor[j];
                    else if(i<0)i=j;
                    else {i=-1;break;}
                }
                if(i>=0) {
                    if(has_single_bit(v))s[i]+=unos;
                    if(popcount(v)==2)s[i]+=unidad(countr_zero(v))+unidad(bit_width(v)-1);
                }
            }
            buscar(s,restantes,errores+coste(costeActual[pos],c));
        }
        valor[pos]=-1;
        w[2*pos+p]='.';
    }

    void resolver(const string &entrada) {
        w=entrada;
        int n=w.size();
        p=w[0]=='.'?0:1;
        int m=(n+1-p)/2;
        for(int i=0;i<n;++i)
            assert(i%2==p?w[i]=='.':('0'<=w[i] && w[i]<'0'+k));
        string fija;
        for(int j=1-p;j<n;j+=2)fija+=w[j];
        int errores=fallos(fija);
        if(errores>limite)return;
        Costes costeActual{};
        fill_n(valor,m,-1);
        for(int d=1;3*d<n;++d)for(int a=0;a+3*d<n;++a) {
            if(d%2) {
                int u=a%2==p?a:a+d, g=u==a?a+d:a;
                int x=w[g]-'0',y=w[g+2*d]-'0';
                int i=u/2,j=i+d;
                arcos[i].push_back({j,x,y});
                arcos[j].push_back({i,x,y});
                if(x==y) {
                    costeActual[i]+=unidad(x);
                    costeActual[j]+=unidad(x);
                }
            } else if(a%2==p) {
                Fila f{a/2,(a+d)/2,(a+2*d)/2,(a+3*d)/2};
                for(int i:f) {
                    array<int,3> t{};
                    int e=0;
                    for(int j:f)if(i!=j)t[e++]=j;
                    libres[i].push_back(t);
                }
            }
        }
        buscar(costeActual,(U(1)<<m)-1,errores);
    }
};
int main(int argc,char **argv) {
    assert(argc==3);
    k=stoi(argv[1]);limite=stoi(argv[2]);
    assert(k>=3 && k<=7 && limite>=0 && limite<=3);
    string w;long long t=0;
    while(cin>>w) {
        assert(w.size()>=4 && w.size()<=79);
        ++t;
        Mitad().resolver(w);
    }
    assert(cin.eof() && t>0);
    cerr<<t<<" plantillas "<<nodos<<" nodos "<<hojas<<" hojas\n";
}
