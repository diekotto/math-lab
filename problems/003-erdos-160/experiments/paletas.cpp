#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

using namespace std;
#ifdef CONTROL_77
constexpr int N=77;
#else
constexpr int N=79;
#endif
using Fila = array<int,4>;
vector<Fila> filas;
vector<string> cola;
unordered_set<string> visitadas, plantillas;
int colores, limite;
long long nodos, hojas;

string normalizar(string w) {
    char nombres[7]{}, c='0';
    for (char &x : w) if (x!='.') {
        char &v=nombres[x-'0'];
        if (!v) v=c++;
        x=v;
    }
    return w;
}

string clave(string w) {
    string v=normalizar(w);
    reverse(w.begin(),w.end());
    return min(v,normalizar(w));
}

int fallos(const string &w) {
    int n=0;
    for (auto f : filas) {
        unsigned m=0;
        for (int i : f) m |= 1u<<(w[i]-'0');
        n += popcount(m)<3;
    }
    return n;
}

void guardar(const string &w, int coste) {
    string v=clave(w);
    if (!visitadas.insert(v).second) return;
    assert(fallos(v)==coste);
    cout << coste << ' ' << v << '\n';
    if (!coste && N==79) { cerr << "Solución " << v << endl; exit(0); }
    cola.push_back(v);
}

struct Regla {
    Fila libres{};
    int cantidad=0, necesarios=0;
};

struct Reparto {
    vector<Regla> toca[N];
    string w;
    int x[N], grado[N]{}, veto[N][5]{};
    char nombres[5]{};

    void recorrer(int libres, int coste, int usados) {
        ++nodos;
        if (!libres) {
            ++hojas;
            string v=w;
            for (int i=0; i<N; ++i) if (v[i]=='.') v[i]=nombres[x[i]];
            guardar(v,coste);
            return;
        }
        int cota=coste, u=-1, mejor=-1, descuento=0;
        for (int i=0; i<N; ++i) if (x[i]<0) {
            int m=1001, n=0, suma=0;
            for (int j=0; j<colores; ++j) {
                int f=veto[i][j];
                suma+=f;
                if (f<m) { m=f; n=0; }
                n += f==m;
            }
            cota+=m;
            if (cota>limite) return;
            int prioridad=10000*(colores-n)+100*suma+grado[i];
            if (prioridad>mejor) { mejor=prioridad; u=i; descuento=m; }
        }
        // Un solo nombre nuevo basta. Los demás aún son intercambiables.
        for (int c=0; c<colores && c<=usados; ++c) {
            if (cota-descuento+veto[u][c]>limite) continue;
            x[u]=c;
            // Solo se carga una fila al quedar un hueco, siempre a ese hueco.
            array<pair<int,unsigned>,N> cambios;
            int n=0;
            for (const auto &f : toca[u]) {
                int v=-1, faltan=0;
                unsigned vistos=0;
                for (int j=0; j<f.cantidad; ++j) {
                    int h=f.libres[j];
                    if (x[h]<0) { v=h; ++faltan; }
                    else vistos |= 1u<<x[h];
                }
                if (faltan!=1 || popcount(vistos)>=f.necesarios) continue;
                unsigned prohibidos=popcount(vistos)+1<f.necesarios ? (1u<<colores)-1 : vistos;
                assert(n<N);
                cambios[n++]={v,prohibidos};
                for (unsigned m=prohibidos; m; m&=m-1) ++veto[v][countr_zero(m)];
            }
            recorrer(libres-1,coste+veto[u][c],max(usados,c+1));
            while (n) {
                auto [v,m]=cambios[--n];
                for (; m; m&=m-1) --veto[v][countr_zero(m)];
            }
            x[u]=-1;
        }
    }

    void resolver(const string &base) {
        w=base;
        unsigned disponibles=127;
        int huecos=0, malas=0;
        for (int i=0; i<N; ++i) {
            x[i]=0;
            if (w[i]=='.') { x[i]=-1; ++huecos; }
            else disponibles &= ~(1u<<(w[i]-'0'));
        }
        assert(popcount(disponibles)>=colores);
        for (int j=0; j<colores; ++j) {
            nombres[j]=char('0'+countr_zero(disponibles));
            disponibles &= disponibles-1;
        }
        for (auto fila : filas) {
            Regla f;
            unsigned fijos=0;
            for (int i : fila) {
                if (w[i]=='.') f.libres[f.cantidad++]=i;
                else fijos |= 1u<<(w[i]-'0');
            }
            f.necesarios=3-popcount(fijos);
            if (f.necesarios>f.cantidad) { ++malas; continue; }
            if (f.necesarios<=1) continue;
            for (int j=0; j<f.cantidad; ++j) {
                int i=f.libres[j];
                toca[i].push_back(f);
                grado[i]+=f.cantidad==2 ? 7 : f.cantidad==3 ? 1 : 4;
            }
        }
        if (malas<=limite) recorrer(huecos,malas,0);
    }
};

int main(int argc, char **argv) {
    assert(argc==4);
    colores=stoi(argv[1]);
    limite=stoi(argv[2]);
    size_t tope=stoul(argv[3]);
    assert(colores>=2 && colores<=5 && limite>=0 && tope);
    for (int d=1; 3*d<N; ++d) for (int i=0; i+3*d<N; ++i)
        filas.push_back({i,i+d,i+2*d,i+3*d});
    string w;
    while (cin>>w) {
        assert(w.size()==N && w.find_first_not_of("0123456")==string::npos);
        int n=fallos(w);
        if (n<=limite) guardar(w,n);
    }
    assert(cin.eof() && !cola.empty());
    size_t j=0;
    for (; j<tope && j<cola.size(); ++j) {
        for (unsigned m=1; m<128; ++m) if (popcount(m)==colores) {
            string q=cola[j];
            for (char &c : q) if ((m>>(c-'0'))&1) c='.';
            string r=clave(q);
            if (plantillas.insert(r).second) Reparto().resolver(r);
        }
    }
    cerr << j << "/" << cola.size() << " listas, " << plantillas.size() << " plantillas, "
         << nodos << " nodos, " << hojas << " hojas" << endl;
    if (j<cola.size()) return 2;
}
