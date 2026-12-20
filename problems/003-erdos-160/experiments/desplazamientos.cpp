#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;

using Cambio=array<int,7>;
using Fila=array<int,4>;

vector<int> tipo(Cambio s) {
    vector<int> t;
    bool visto[7]{};
    for(int i=0;i<7;++i) if(!visto[i]) {
        int l=0;
        for(int p=i;!visto[p];p=s[p]) { visto[p]=true;++l; }
        t.push_back(l);
    }
    sort(t.begin(),t.end());
    return t;
}

struct Comprobar {
    int t,n,w[79];
    vector<Fila> cierra[79];
    Cambio s;
    long long nodos=0;
    Comprobar(int T,int N):t(T),n(N){
        assert(1<=t && t<n && n<=79);
        for(int a=0;a<n;++a) for(int b=a+3;b<n;b+=3) {
            Fila f{a,(2*a+b)/3,(a+2*b)/3,b};
            // Al elegir la última clase de residuos de la fila, sus cuatro valores quedan fijados.
            int fin=0;
            for(int i:f) fin=max(fin,i%t);
            cierra[fin].push_back(f);
        }
    }
    bool probar(int p){
        ++nodos;
        if(p==t) return true;
        for(int x=0;x<7;++x) {
            w[p]=x;
            for(int j=p+t;j<n;j+=t) w[j]=s[w[j-t]];
            bool ok=true;
            for(auto [i,j,k,l]:cierra[p]) {
                int a=w[i],b=w[j],c=w[k],d=w[l];
                // Dos parejas iguales entre las seis equivalen a usar menos de tres colores.
                if((a==b)+(a==c)+(a==d)+(b==c)+(b==d)+(c==d)>=2){ok=false;break;}
            }
            if(ok && probar(p+1)) return true;
        }
        return false;
    }
};

int main(){
    vector<Cambio> reps;
    set<vector<int>> ts;
    Cambio sigma;
    iota(sigma.begin(),sigma.end(),0);
    do {
        if(ts.insert(tipo(sigma)).second) reps.push_back(sigma);
    } while(next_permutation(sigma.begin(),sigma.end()));
    assert(reps.size()==15);
    for(int t=1;t<=19;++t) {
        int n=60+t;
        Comprobar c(t,n);
        cout<<t<<" "<<n;
        for(Cambio s:reps) {
            c.s=s;
            if(c.probar(0)) {
                cout<<" ";
                for(int i=0;i<n;++i) cout<<c.w[i];
            }
        }
        cout<<" nodos "<<c.nodos<<endl;
    }
}
