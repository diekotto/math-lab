// Contraste independiente mediante sumas modulares y grupos elegidos por diferencias.
#include <array>
#include <cstdlib>
#include <utility>

#ifdef NDEBUG
#error "Compilar con aserciones."
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

pair<int,int> diam(const vector<int>& d,int v,int m){
    pair<int,int> mejor={v,-1};
    for(int i=0;i<int(d.size());++i){
        vector<int> b;
        for(int z:d)b.push_back((z+v-d[i])%v);
        nth_element(b.begin(),b.begin()+m-1,b.end());
        mejor=min(mejor,{b[m-1],i});
    }
    return mejor;
}
void sidon(const vector<int>& d,int v){
    vector<char> suma(v);
    for(int a:d) for(int b:d) if(a<=b) assert(!suma[(a+b)%v]++);
}
void modelos(){
    int prim=0,gen=0,filas=0;
    for(int p=11;p<1420;++p){
        int q=2;
        while(p%q)++q;
        if(q!=p)continue;
        ++prim;
        int v=p*(p-1);
        for(int g=2;g<p;++g){
            int o=1;
            for(int y=g;y!=1;y=y*g%p)++o;
            if(o!=p-1)continue;
            ++gen;
            int f=1;
            while((g-1)*f%p!=1)++f;
            vector<int> d;
            int L=-1;
            for(int e=0,y=1;e<o;++e,y=y*g%p){
                int j=e+o*((e+p-(y-1)*f%p)%p);
                d.push_back(j);
                if(y*(g+1)%p==2)L=j+2;
            }
            if(L>=v || 200*L<171*v)continue;
            sort(d.begin(),d.end());
            int m=int(upper_bound(d.begin(),d.end(),L)-d.begin());
            if(m<6)continue;
            assert(d[0]==0&&d[1]==1&&d[m-2]==L-2&&d[m-1]==L);
            int k=0;
            while(k<o && (d[(k+m-2)%o]+v-d[k])%v>=L-2)++k;
            if(k<o)continue;
            sidon(d,v);
            assert(diam(d,v,m).first==L&&diam(d,v,m-1).first==L-2);
            cout<<p<<" "<<g<<" "<<m<<" "<<L<<endl;
            ++filas;
        }
    }
    cout<<"primes="<<prim<<" generators="<<gen<<" rows="<<filas<<endl;
    for(auto [p,g,m]:{array{191,19,185},array{487,3,481},array{1129,11,1127}}){
        int v=p*(p-1);
        vector<int> d;
        for(int i=0,y=1;i<v;++i,y=y*g%p)if(i%p==y)d.push_back(i);
        assert(int(d.size())==p-1);sidon(d,v);
        auto [L,k]=diam(d,v,m);
        cout<<m<<" "<<L<<" "<<k<<endl;
    }
}

using Grupo=array<int,3>;
struct Fila { int k,x; vector<Grupo> testigos; };
void prueba(int p, int g, int m, int L, int T) {
    int v=p*(p-1), R=L-3;
    vector<int> d,a,alta;
    vector<bool> modelo(v);
    for(int e=0,y=1;e<p-1;++e,y=y*g%p) {
        int z=e;
        while((1LL+1LL*z*(g-1))%p!=y) z+=p-1;
        assert(z<v);
        d.push_back(z);
        modelo[z]=true;
        if(z<=L) a.push_back(z);
        for(int w=z-v; w<=L+R; w+=v) if(w>=-R && (w<0 || w>L)) alta.push_back(w);
    }
    sort(a.begin(),a.end()); sort(d.begin(),d.end());
    assert(int(a.size())==m && a[0]==0 && a[1]==1 && a[m-2]==L-2 && a[m-1]==L);
    for(int z:d){
        int n=0;
        for(int w:d) n+=(w-z+v)%v<=R;
        assert(n<m-1);
    }
    vector<pair<int,int>> delta(L+1,{-1,-1});
    for(int i=1;i<m;++i) for(int j=0;j<i;++j){
        assert(delta[a[i]-a[j]].first<0);
        delta[a[i]-a[j]]={i,j};
    }
    vector<Fila> C;
    vector<Grupo> t;
    vector<char> usado(m);
    for(int x=a[m-1-T]-R;x<=a[T]+R;++x){
        if(modelo[(x+v)%v]) continue;
        t.clear();
        fill(usado.begin(),usado.end(),0);
        for(int i=0;i<m;++i) if(abs(x-a[i])>R) {
            usado[i]=1;
            t.push_back({i,i,i});
        }
        for(int u=0;u<m && int(t.size())<=T;++u){
            int i=2*x<L?u:m-1-u;
            if(usado[i]) continue;
            auto [c,b]=delta[abs(a[i]-x)];
            if(c<0) continue;
            if(a[i]<x) swap(b,c);
            if(usado[b]||usado[c]) continue;
            assert(a[i]+a[b]==x+a[c] && i!=c && b!=c);
            usado[i]=usado[b]=usado[c]=1;
            t.push_back({i,b,c});
        }
        if(int(t.size())<=T) C.push_back({int(t.size()),x,t});
    }
    sort(C.begin(),C.end(),[](auto& a,auto& b){return a.k==b.k ? a.x>b.x : a.k<b.k;});
    assert(!C.empty());
    cout<<m<<" T="<<T<<" count="<<C.size()<<" min="<<C.front().k<<endl;
    int peor=-m, maxP=0,maxE=0, peorx=0;
    for(auto& u:C){
        fill(usado.begin(),usado.end(),0);
        for(auto [i,b,c]:u.testigos){
            assert(!usado[i]&&!usado[b]&&!usado[c]);
            usado[i]=usado[b]=usado[c]=1;
        }
        int P=0,E=0;
        for(int y:alta){
            if(abs(y-u.x)>R) continue;
            int k=u.k;
            for(int i=0;i<m && k<=T;++i) k+=!usado[i] && abs(y-a[i])>R;
            P+=k<=T;
        }
        for(auto& w:C){
            if(&w==&u) break;
            if(abs(w.x-u.x)>R) continue;
            int k=u.k;
            for(auto [i,b,c]:w.testigos){
                k+=!usado[i]&&!usado[b]&&!usado[c];
                if(k>T) break;
            }
            if(k>T) continue;
            auto bloqueado=usado;
            k=u.k;
            for(int i=0;i<m&&k<=T;++i){
                if(bloqueado[i]) continue;
                if(abs(w.x-a[i])>R) { ++k; bloqueado[i]=1; continue; }
                auto [b,c]=delta[abs(w.x-a[i])];
                if(b<0||bloqueado[b]||bloqueado[c]) continue;
                assert(a[i]+a[b]==w.x+a[c] || a[i]+a[c]==w.x+a[b]);
                bloqueado[i]=bloqueado[b]=bloqueado[c]=1;
                ++k;
            }
            E+=k<=T;
        }
        maxP=max(maxP,P);maxE=max(maxE,E);
        if(P+E+2-u.k>peor){peor=P+E+2-u.k;peorx=u.x;}
    }
    assert(peor<0);
    cout<<"maxP="<<maxP<<" maxE="<<maxE<<" peor="<<peor<<" x="<<peorx<<endl;
}
int main(){
    modelos();
    prueba(199,149,185,34693,30);
    prueba(499,349,481,231893,86);
    prueba(1171,1057,1127,1292900,200);
}
