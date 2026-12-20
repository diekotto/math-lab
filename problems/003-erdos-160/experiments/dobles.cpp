#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

struct Contar {
    int p,w[23]{};
    vector<array<int,4>> filas[23];
    Contar(int P):p(P){
        assert(p>=1 && p<=23);
        for(int a=0;a<2*p;++a)for(int b=a+3;b<2*p;b+=3){
            array<int,4> f{a%p, (2*a+b)/3%p, (a+2*b)/3%p, b%p};
            filas[*max_element(f.begin(),f.end())].push_back(f);
        }
    }
    void recorrer(int i=0,int k=0){
        if(i==p){
            for(int j=0;j<p;++j)cout<<w[j];
            cout<<'\n';
            return;
        }
        for(int x=0;x<=min(k,6);++x){
            w[i]=x;
            bool ok=true;
            for(auto [a,b,c,d]:filas[i]){
                int m=(1<<w[a])|(1<<w[b])|(1<<w[c])|(1<<w[d]);
                if(popcount(unsigned(m))<3){ok=false;break;}
            }
            if(ok)recorrer(i+1,max(k,x+1));
        }
    }
};
int main(){
    for(int p=1;p<=23;p+=2) Contar(p).recorrer();
}
