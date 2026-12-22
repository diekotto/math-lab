// Bajas forzadas para ahorrar tres unidades, con desplazamiento libre.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>

#ifdef NDEBUG
#error "Compilar con aserciones."
#endif

using namespace std;

struct Grupo { int a, b, c; };

struct Caso {
    int x;
    vector<Grupo> grupos;
    int coste() const { return int(grupos.size()); }
};

void comprobar(int p, int g, int m, int L, int T) {
    const int v = p*(p-1), R = L-3;
    vector<int> d, a;
    vector<bool> modelo(v);
    for (int j=0, z=1; j<v; ++j, z=z*g%p) {
        if (z!=(1LL+(long long)j*(g-1))%p) continue;
        modelo[j]=true;
        d.push_back(j);
        if (j<=L) a.push_back(j);
    }
    const int n = int(d.size());
    assert(n==p-1 && int(a.size())==m && a[0]==0 && a[1]==1 && a[m-2]==L-2 && a.back()==L);
    for (int i=0; i<n; ++i) {
        int j=i+m-2;
        assert(d[j%n]+(j/n)*v-d[i]>R);
    }
    vector<int> suma(2*L+1, -1);
    for (int i=0; i<m; ++i) for (int j=0; j<=i; ++j) {
        assert(suma[a[i]+a[j]]<0);
        suma[a[i]+a[j]]=i*m+j;
    }

    vector<Caso> casos;
    vector<int> sig(m,-1), grado(m), fuera(m), nodos(m), cola(m), uso(m,-v);
    vector<Grupo> terna(m);
    for (int x=-R; x<=L+R; ++x) {
        if (modelo[(x+v)%v]) continue;
        int l=int(lower_bound(a.begin(),a.end(),x-R)-a.begin());
        int r=int(upper_bound(a.begin(),a.end(),x+R)-a.begin());
        if (m-r+l>T) continue;
        int k=0;
        for (int j=l; j<r; ++j) {
            int s=x+a[j];
            if (s<0 || s>2*L || suma[s]<0) continue;
            int u=suma[s]/m, w=suma[s]%m;
            if (w<l || u>=r) continue;
            terna[j]={u,w,j};
            sig[u]=sig[w]=j;
            nodos[k++]=j;
            grado[j]=fuera[j]=0;
        }
        // Selección desde las hojas. Al final se corta cada ciclo sobrante.
        int fin=0, cuenta=m-r+l;
        for (int i=0; i<k; ++i)
            if (int b=sig[nodos[i]]; b>=0) ++grado[b];
        for (int i=0; i<k; ++i) if (!grado[nodos[i]]) cola[fin++]=nodos[i];
        auto elegir = [&](int j) {
            if (fuera[j]) return;
            auto [u,w,c]=terna[j];
            assert(a[u]+a[w]==x+a[c] && u!=c && w!=c);
            assert(uso[u]!=x && uso[w]!=x && uso[c]!=x);
            uso[u]=uso[w]=uso[c]=x;
            ++cuenta;
            if (sig[j]>=0) fuera[sig[j]]=1;
        };
        for (int i=0; i<fin; ++i) {
            elegir(cola[i]);
            if (int b=sig[cola[i]]; b>=0 && !--grado[b]) cola[fin++]=b;
        }
        for (int i=0; i<k; ++i) if (grado[nodos[i]]) {
            int j=nodos[i];
            fuera[j]=1;
            do {
                grado[j]=0;
                elegir(j);
                j=sig[j];
            } while (j!=nodos[i]);
        }
        fill(sig.begin()+l,sig.begin()+r,-1);
        if (cuenta>T) continue;
        Caso caso{x,{}};
        for (int i=0; i<l; ++i) caso.grupos.push_back({i,i,i});
        for (int i=r; i<m; ++i) caso.grupos.push_back({i,i,i});
        for (int i=0; i<k; ++i) if (!fuera[nodos[i]]) caso.grupos.push_back(terna[nodos[i]]);
        assert(caso.coste()==cuenta);
        casos.push_back(std::move(caso));
    }

    sort(casos.begin(),casos.end(),[](const Caso& u, const Caso& w) {
        return pair(u.coste(),u.x)<pair(w.coste(),w.x);
    });
    int peor=-m, maxP=0, maxE=0;
    for (const Caso& z : casos) {
        vector<int> usados(m), libres;
        for (auto [i,j,k] : z.grupos) {
            assert(!usados[i] && !usados[j] && !usados[k]);
            usados[i]=usados[j]=usados[k]=1;
        }
        for (int i=0; i<m; ++i) if (!usados[i]) libres.push_back(a[i]);
        int margen=T-z.coste();
        assert(int(libres.size())>margen);
        int inf=max(z.x,libres[libres.size()-1-margen])-R;
        int sup=min(z.x,libres[margen])+R;
        int izq=0, der=0, ext=0;
        for (int j : d) for (int y : {j-v,j,j+v}) {
            if (inf<=y && y<=sup) {
                izq+=y<0;
                der+=y>L;
            }
        }
        for (const Caso& y : casos) {
            if (y.x==z.x) break;
            if (abs(y.x-z.x)>R) continue;
            int extra=0;
            for (auto [i,j,k] : y.grupos) {
                extra+=!(usados[i] || usados[j] || usados[k]);
                if (extra>margen) break;
            }
            ext+=extra<=margen;
        }
        int per=max(izq,der);
        maxE=max(maxE,ext);
        maxP=max(maxP,per);
        peor=max(peor,per+ext+2-z.coste());
    }
    assert(!casos.empty() && peor<0);
    cout<<m<<" "<<T<<" "<<casos.size()<<" "<<casos.front().coste()<<" "
        <<maxP<<" "<<maxE<<" "<<peor<<"\n";
}

int main() {
    comprobar(199,149,185,34693,30);
    comprobar(499,349,481,231893,86);
    comprobar(1171,1057,1127,1292900,200);
}
