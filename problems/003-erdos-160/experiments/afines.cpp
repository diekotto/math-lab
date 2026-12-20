#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

using Dom=array<unsigned,79>;
struct Pareja { int j,k,r; };
struct Accion {
    int n,q;
    int sig[79]{};
    unsigned rev[128]{}, veto[3][128]{}, fijos=0;
    vector<int> reps;
    vector<array<int,3>> filas[79];
    vector<Pareja> vinculados[79];
    long long nodos=0, total=0;

    Accion(int N,int a,int b,int Q,int p,int mod):n(N),q(Q) {
        assert(4<=n && n<=79 && (q==2 || q==3) && 0<=p && q*p<=7);
        assert(mod>0 && a>=0 && b>=0);
        for (int i=0;i<n;++i) {
            sig[i]=(a*i+b)%mod;
            assert(sig[i]<n);
        }
        for (int i=0;i<n;++i) {
            int k=i, primero=i;
            for (int t=1;t<=q;++t) { k=sig[k]; primero=min(primero,k); }
            assert(k==i);
            if (primero==i) reps.push_back(i);
        }
        assert(reps.size()<size_t(n));
        for (int c=0;c<7;++c) {
            int y=(c==0 || c>p*q)?c:((c%q)?c+1:c-q+1);
            if (y==c) fijos|=1u<<c;
            for (int m=0;m<128;m++) if (m>>c&1) rev[m]|=1u<<y;
        }
        // Dos huecos de la misma órbita se rellenan con x y su imagen r-ésima.
        for (int m=0;m<128;++m) for (unsigned x=1;x<128;x<<=1) {
            unsigned y=x;
            for (int r=1;r<q;++r) {
                y=rev[y];
                if (popcount(m|x|y)<3) veto[r][m]|=x;
            }
        }
        for (int d=1;3*d<n;++d) for (int u=0;u+3*d<n;++u) {
            array<int,4> f{u,u+d,u+2*d,u+3*d};
            // Quitar la copia solo si la imagen es también una progresión ordinaria.
            if (q==2) {
                auto h=f;
                for (int &i:h) i=sig[i];
                sort(h.begin(),h.end());
                if (h<f && h[0]+h[2]==2*h[1] && h[1]+h[3]==2*h[2]) continue;
            }
            for (int i:f) for (int j:f) if (j!=i) {
                array<int,3> otros{j};
                int t=1;
                for (int h:f) if (h!=i && h!=j) otros[t++]=h;
                filas[i].push_back(otros);
                int k=otros[1], h=k;
                for (int r=1;r<q;++r) {
                    h=sig[h];
                    if (h==otros[2]) vinculados[i].push_back({j,k,r});
                }
            }
        }
        int z=-1;
        if (n==79) for (int i:reps) if (sig[i]==i) {
            assert(z==-1);
            z=i;
        }
        auto grado=[&](int i) {
            if (z>=0 && q==2) {
                int r=min(abs(i-z),n-abs(i-z));
                return min(z,n-1-z)>=14 ? -r : r;
            }
            int g=0,h=i;
            do { g+=filas[h].size();h=sig[h]; } while(h!=i);
            return g;
        };
        stable_sort(reps.begin(),reps.end(),[&](int i,int j){return grado(i)>grado(j);});
    }

    bool propagar(Dom &s,int pos) {
        int cola[79],ncola=0;
        auto fijar=[&](int i,unsigned x) {
            bool unico=has_single_bit(x);
            int k=i;
            do {
                s[k]=x;
                if (unico) cola[ncola++]=k;
                x=rev[x]; k=sig[k];
            } while (k!=i);
        };
        // El único punto fijo en 79 puede recibir el nombre 0.
        if (pos>=0) fijar(pos,s[pos]);
        else for (int i=0;i<n;++i) if (sig[i]==i) fijar(i,n==79?1u:fijos);
        auto quitar=[&](int i,unsigned m) {
            if (!(s[i]&m)) return true;
            if (!(s[i]&~m)) return false;
            fijar(i,s[i]&~m);
            return true;
        };
        for (int t=0;t<ncola;++t) {
            int i=cola[t];
            unsigned x=s[i];
            for (auto [j,k,r]:vinculados[i]) if (has_single_bit(s[j]))
                if (!quitar(k,veto[r][x|s[j]])) return false;
            for (auto [j,k,l]:filas[i]) {
                if (s[j]==x) {
                    if (!quitar(k,x) || !quitar(l,x)) return false;
                    if (has_single_bit(s[k]) && !quitar(l,s[k])) return false;
                    if (has_single_bit(s[l]) && !quitar(k,s[l])) return false;
                } else if (s[k]==s[l] && has_single_bit(s[k])) {
                    if (!quitar(j,x|s[k])) return false;
                }
            }
        }
        return true;
    }

    void recorrer(Dom s,int pos=-1) {
        ++nodos;
        if (!propagar(s,pos)) return;
        int minimo=8,sitio=-1;
        unsigned usados=0;
        for (int i:reps) {
            int k=popcount(s[i]);
            if (k==1) {
                usados|=s[i]|rev[s[i]];
                if (q==3) usados|=rev[rev[s[i]]];
            }
            if (k>1 && k<minimo) { minimo=k; sitio=i; }
        }
        if (sitio<0) {
            ++total;
            for (int i=0;i<n;++i) cout<<countr_zero(s[i]);
            cout<<'\n';
            if (n>=78) exit(0);
            return;
        }
        // Entre las etiquetas nuevas basta un representante fijo y otro móvil.
        unsigned u=s[sitio]&~usados;
        unsigned a=u&fijos,b=u&~fijos;
        unsigned opciones=(s[sitio]&usados)|(a&-a)|(b&-b);
        for (unsigned x=opciones;x;x&=x-1) {
            s[sitio]=x&-x;
            recorrer(s,sitio);
        }
    }
};

int main() {
    int n,q,a,b,p,mod;
    while (cin>>n>>q>>a>>b>>p>>mod) {
        Accion g(n,a,b,q,p,mod);
        Dom s;
        s.fill(127);
        g.recorrer(s);
        cout<<n<<" "<<q<<" "<<a<<" "<<b<<" "<<p<<' '<<mod<<" total "<<g.total<<" nodos "<<g.nodos<<endl;
    }
    assert(cin.eof());
}
