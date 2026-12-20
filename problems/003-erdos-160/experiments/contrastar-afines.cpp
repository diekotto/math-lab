#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

using Dom=array<unsigned char,79>;
using Fila=array<int,4>;

struct Directa {
    int n,m=0;
    int id[79],pre[79]{};
    unsigned fijos=0,par[128]{};
    bool recortar;
    vector<int> grupos[79];
    vector<Fila> toca[79];
    unsigned aplica[79][128]{}, origen[79][128]{}, valor[79]{};
    long long nodos=0,total=0;
    Dom inicio{};

    Directa(int N,int a,int b,int q,int p,int mod):n(N) {
        assert(n>=4 && n<=79 && (q==2 || q==3) && p>=0 && p*q<=7);
        assert(mod>0 && a>=0 && b>=0);
        int fijosPos=0;
        for (int i=0;i<n;++i) {
            int k=i;
            for (int j=0;j<q;j++) {
                k=(a*k+b)%mod;
                assert(k<n);
            }
            assert(k==i);
            if ((a*i+b)%mod==i) ++fijosPos;
        }
        assert(fijosPos<n);
        fill_n(id,n,-1);
        int perm[7]{0,1,2,3,4,5,6};
        for (int c=1;c<=p*q;c+=q) rotate(perm+c,perm+c+1,perm+c+q);
        recortar=q==2;
        for (int x=0;x<7;++x) {
            if (perm[x]==x) fijos|=1u<<x;
            par[1<<x]=1u<<perm[x];
        }
        for (int i=n-1;i>=0;i--) if (id[i]<0) {
            for (int j=i;id[j]<0;j=(a*j+b)%mod) {
                id[j]=m;
                grupos[m].push_back(j);
            }
            assert(grupos[m].size()==1 || grupos[m].size()==size_t(q));
            inicio[m]=grupos[m].size()==1 ? fijos : 127;
            for (int c=0;c<7;++c) {
                int x=c;
                for (int j:grupos[m]) {
                    for (int mask=0;mask<128;mask++) {
                        if (mask>>x&1) origen[j][mask]|=1u<<c;
                        if (mask>>c&1) aplica[j][mask]|=1u<<x;
                    }
                    x=perm[x];
                }
            }
            ++m;
        }
        // En una involución con un solo punto fijo, su color se puede llamar 0.
        for (int k=0;k<m;k++) if (recortar && fijosPos==1 && grupos[k].size()==1) {
            inicio[k]=1;
            int z=grupos[k][0];
            for(int i=0;i<m;i++) {
                int r=abs(grupos[i][0]-z);
                pre[i]=min(r,n-r)*(min(z,n-1-z)>=15?-1:1);
            }
        }
        for (int l=0;l<n;l++) for (int r=l+3;r<n;r+=3) {
            Fila f{l,(2*l+r)/3,(l+2*r)/3,r};
            for (int j=0;j<4;j++) {
                int t=0;
                while (t<j && id[f[t]]!=id[f[j]]) ++t;
                if (t==j) toca[id[f[j]]].push_back(f);
            }
        }
    }

    bool compatible(int g,Dom &d) {
        for (auto f:toca[g]) {
            int u[4],h=0;
            unsigned visto=0;
            for (int i:f) {
                if (valor[i]) visto|=valor[i];
                else u[h++]=i;
            }
            int v=popcount(visto);
            if (v>=3) continue;
            if (v+h<3) return false;
            if (v+h==3) for (int j=0;j<h;++j) {
                int i=u[j];
                d[id[i]]&=~origen[i][visto];
                if (!d[id[i]]) return false;
            }
            // Si los huecos son de una órbita, probar todos sus colores de una vez.
            if (h<2) continue;
            int k=id[u[0]];
            if (k==id[u[1]] && (h==2 || k==id[u[2]])) {
                for (unsigned y=d[k];y;y&=y-1) {
                    unsigned x=y&-y, suma=visto;
                    for (int j=0;j<h;++j) suma|=aplica[u[j]][x];
                    if (popcount(suma)<3) d[k]&=~x;
                }
                if (!d[k]) return false;
            }
        }
        return true;
    }

    void contar(const Dom &d,unsigned usados=0) {
        ++nodos;
        int g=-1,menor=8;
        for (int i=0;i<m;i++) if (!valor[grupos[i][0]]) {
            int k=popcount(d[i]);
            if (k<menor || (k==menor && (pre[g]<pre[i] ||
                (pre[g]==pre[i] && toca[g].size()<toca[i].size())))) {
                menor=k;
                g=i;
            }
        }
        if (g<0) {
            ++total;
            for (int i=0;i<n;++i) cout<<countr_zero(valor[i]);
            cout<<'\n';
            if (n>=78) exit(0);
            return;
        }
        bool vistos[2]{};
        for (unsigned x=64;x;x>>=1) if (d[g]&x) {
            if (recortar && !(usados & x)) {
                bool fijo=(x&fijos)!=0;
                if (vistos[fijo]) continue;
                vistos[fijo]=true;
            }
            for (int j:grupos[g]) valor[j]=aplica[j][x];
            Dom nuevo=d;
            if (compatible(g,nuevo)) contar(nuevo,usados|x|par[x]);
            for (int j:grupos[g]) valor[j]=0;
        }
    }
};

int main() {
    int n,q,a,b,p,mod;
    while (cin>>n>>q>>a>>b>>p>>mod) {
        Directa g(n,a,b,q,p,mod);
        g.contar(g.inicio);
        cout<<n<<" "<<q<<" "<<a<<" "<<b<<" "<<p<<' '<<mod<<" total "<<g.total<<" nodos "<<g.nodos<<endl;
    }
    assert(cin.eof());
}
