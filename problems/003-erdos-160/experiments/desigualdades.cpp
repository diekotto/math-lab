#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
#ifdef CRUCES
#include "cruces.h"
#endif
#ifdef TRES_CLASES
#include "tres.h"
#endif

using namespace std;
#ifdef NUEVE
using M = unsigned short;
constexpr int COLORES = 9;
#else
using M = unsigned char;
constexpr int COLORES = 8;
#endif
constexpr int MAX = 79;

struct Estado {
    M dom[MAX], n[MAX]{}, fijos[COLORES]{};
};

struct Rellenar {
    int n, k;
#ifdef DOS_MARCAS
    int marcas;
#endif
    int grado[MAX]{};
    vector<array<M,2>> afecta[MAX][MAX];
    // Cada rama conserva los prefijos de las pilas que recibió de su padre.
    M distintos[MAX][MAX], miembros[COLORES][MAX];
    long long nodos = 0;
    string resultado;

    Rellenar(int N, int K): n(N), k(K) {
        assert(4<=n && n<=MAX && 3<=k && k<=COLORES);
        for (int d=1; 3*d<n; ++d) for (int a=0; a+3*d<n; ++a) {
            int t[4]={a,a+d,a+2*d,a+3*d};
#ifdef OMITIR
            if (find(t,t+4,OMITIR-1)!=t+4) continue;
#endif
            for (int i : t) {
                ++grado[i];
                for (int j : t) if (i!=j) {
                    array<M,2> f;
                    int r=0;
                    for (int h : t) if (h!=i && h!=j) f[r++]=h;
                    afecta[i][j].push_back(f);
                }
            }
        }
        for (int i=0; i<n; ++i) assert(grado[i]<=MAX);
    }

    bool propagar(Estado &s, int inicio) {
        M cola[MAX];
        int fin=0;
        if (inicio>=0) cola[fin++]=inicio;
        else for (int i=0; i<n; ++i) if (has_single_bit(s.dom[i])) cola[fin++]=i;
        auto quitar = [&](int i, unsigned x) {
            if (!(s.dom[i]&x)) return true;
            s.dom[i]&=~x;
            if (!s.dom[i]) return false;
            if (has_single_bit(s.dom[i])) cola[fin++]=i;
            return true;
        };
        for (int t=0; t<fin; ++t) {
            int i=cola[t];
            M x=s.dom[i];
            int c=countr_zero(x);
            for (int h=0; h<s.n[i]; ++h) if (!quitar(distintos[i][h],x)) return false;
            for (int h=0; h<s.fijos[c]; ++h) {
                int j=miembros[c][h];
                // i y j son iguales. Los otros dos deben evitar x y diferir.
                for (auto [u,v] : afecta[i][j]) {
                    if (!quitar(u,x) || !quitar(v,x)) return false;
                    if (has_single_bit(s.dom[u])) {
                        if (!quitar(v,s.dom[u])) return false;
                    } else if (has_single_bit(s.dom[v])) {
                        if (!quitar(u,s.dom[v])) return false;
                    } else {
                        distintos[u][s.n[u]++]=v;
                        distintos[v][s.n[v]++]=u;
                    }
                }
            }
            miembros[c][s.fijos[c]++]=i;
#ifdef DOS_MARCAS
            if (c==k-1 && s.fijos[c]==marcas) {
                for (int j=0; j<n; ++j)
                    if (j!=i && j!=miembros[c][0] && !quitar(j,x)) return false;
            }
#endif
        }
        return true;
    }

    bool resolver(Estado s, int inicio=-1) {
        ++nodos;
        if (!propagar(s,inicio)) return false;
        int pos=-1, mejor=COLORES+1;
        unsigned usados=0;
#ifdef DOS_MARCAS
        // La marca no es intercambiable con los colores ordinarios aún sin usar.
        usados=1u<<(k-1);
#endif
        for (int i=0; i<n; ++i) {
            int t=popcount(s.dom[i]);
            if (t==1) { usados|=s.dom[i]; continue; }
#ifdef CENTRAR
            t=16*t+abs(2*i+1-n)-2*s.n[i];
            bool elegir=pos<0 || t<mejor;
#else
            bool elegir=t<mejor;
#endif
#ifdef DOS_MARCAS
            if (t==mejor) elegir=abs(2*i+1-n)<abs(2*pos+1-n);
#elif defined(GRADO_FIJO)
            if (t==mejor) elegir=grado[i]>grado[pos];
#elif defined(GRADO)
            if (t==mejor) elegir=grado[i]+3*s.n[i]>grado[pos]+3*s.n[pos];
#endif
            if (elegir) {
                mejor=t;
                pos=i;
            }
        }
        if (pos<0) {
#ifdef DOS_MARCAS
            if (s.fijos[k-1]!=marcas) return false;
#endif
            for (int i=0; i<n; ++i) resultado+='0'+countr_zero(s.dom[i]);
#if defined(REPARTOS_77) || defined(PARIDAD_76) || defined(ENUMERAR)
            cout<<resultado<<'\n';
            resultado.clear();
            return false; // Enumerar también las otras ramas.
#else
            return true;
#endif
        }
#ifdef CRUCES
        usados=127; // Los dominios de un cruce rompen la simetría entre nombres.
#endif
        unsigned nuevos=s.dom[pos]&~usados;
        unsigned cand=(s.dom[pos]&usados)|(nuevos & -nuevos);
        while (cand) {
            unsigned x=cand & -cand;
#ifdef EQUILIBRAR
            for (unsigned r=cand; r; r&=r-1)
                if (s.fijos[countr_zero(r)]<s.fijos[countr_zero(x)]) x=r & -r;
#endif
            s.dom[pos]=x;
            cand^=x;
            if (resolver(s,pos)) return true;
        }
        return false;
    }

    bool completar(const string &w) {
        assert((int)w.size()==n);
        Estado s{};
#ifdef REPARTOS_77
        assert(n==77 && k==7);
        bool fijos=w.find('.')!=string::npos;
        bool dos=w.find('C')!=string::npos;
        bool uno=w.find('E')!=string::npos;
        unsigned grupo=(1u<<(uno ? 1 : dos ? 2 : 3))-1;
        assert(w.find_first_not_of(fijos ? ".56" : uno ? "EF" : dos ? "CD" : "AB")==string::npos);
        for (int i=0; i<n; ++i) {
            if (fijos) s.dom[i]=w[i]=='.' ? 31 : 1u<<(w[i]-'0');
            else s.dom[i]=w[i]=='A' || w[i]=='C' || w[i]=='E' ? grupo : 127^grupo;
        }
#else
        unsigned permitidos=(1u<<k)-1;
#if defined(MARCA) || defined(DOS_MARCAS)
#ifdef DOS_MARCAS
        marcas=1+count(w.begin(),w.end(),char('0'+k-1));
        assert(marcas<=2);
#else
        assert(count(w.begin(),w.end(),char('0'+k-1))==1);
#endif
#ifdef OMITIR
        assert(1<=OMITIR && OMITIR<=n && w[OMITIR-1]==char('0'+k-1));
#endif
        permitidos>>=1; // El último nombre queda reservado para las marcas.
#endif
        for (int i=0; i<n; ++i) {
#ifdef DOS_MARCAS
            if (w[i]=='?') { s.dom[i]=(1u<<k)-1; continue; }
#endif
            assert(w[i]=='.' || (w[i]>='0' && w[i]<'0'+k));
            s.dom[i]=w[i]=='.' ? permitidos : 1u<<(w[i]-'0');
        }
#endif
        resultado.clear();
        return resolver(s);
    }
};

#ifdef ESTIMAR
#include "estimar.h"
#else
int main(int argc, char **argv) {
    assert(argc==3);
    Rellenar e(stoi(argv[1]),stoi(argv[2]));
#ifdef TRES_CLASES
    return tresClases(e);
#elif defined(CRUCES)
    assert(e.k==7);
    return cruzar(cin,e.n,e.nodos,[&](const auto &dom){
        Estado s{};
        copy_n(dom.begin(),e.n,s.dom);
        if (!e.resolver(s)) return false;
        cout<<e.resultado<<endl;
        return true;
    });
#else
    string w;
    int casos=0;
    while (cin>>w) {
#ifdef MEDIR
        long long antes=e.nodos;
#endif
        bool hallado=e.completar(w);
        ++casos;
#ifdef TEST
        cout<<(hallado ? e.resultado : "-")<<'\n';
#else
        if (hallado) {
            cout<<e.resultado<<endl;
            return 0;
        }
#ifdef MEDIR
        cout<<e.nodos-antes<<'\n';
#endif
#endif
    }
    assert(cin.eof() && casos>0);
#if defined(REPARTOS_77) || defined(PARIDAD_76) || defined(ENUMERAR)
    cerr<<casos<<" plantillas, "<<e.nodos<<" nodos"<<endl;
#elif !defined(TEST)
    cout<<casos<<" plantillas sin solución, "<<e.nodos<<" nodos"<<endl;
#endif
#endif
}
#endif
