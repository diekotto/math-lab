#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <unordered_set>
using namespace std;

using U=uint64_t;
struct Recortes {
    int n,k,m,lim;
    U tabla[7][7][7]{};
    unsigned char w[158];
    long long entradas=0, tramos=0, visitas=0, hojas=0;
    set<string> listas[2];
    unordered_set<string> inicios;
    Recortes(int N,int K,int M,int B): n(N),k(K),m(M),lim(B) {
        assert(4<=m && m<=n && n<=79 && 3<=k && k<=7 && (lim==0 || lim==1));
        for(int i=0;i<k;++i) for(int j=0;j<k;++j) for(int t=0;t<k;++t)
            for(int c=0;c<k;++c)
                if(popcount(unsigned(1<<i|1<<j|1<<t|1<<c))<3)
                    tabla[i][j][t] |= U(1)<<(8*c);
    }
    static string canon(const unsigned char *p,int l){
        string a(l,'0'), b(l,'0');
        int x[7]{}, y[7]{}, u='0', v='0';
        for(int i=0;i<l;++i){
            int &s=x[p[i]], &t=y[p[l-i-1]];
            if(!s) s=u++;
            if(!t) t=v++;
            a[i]=s;
            b[i]=t;
        }
        return min(a,b);
    }
    // Cada byte cuenta las filas nuevas que falla un color.
    U coste(int a,int signo,int len) const {
        U suma=0;
        for(int d=1;3*d<=len;++d) {
            int p=signo*d;
            suma+=tabla[w[a+p]][w[a+2*p]][w[a+3*p]];
        }
        return suma;
    }
    void recorrer(int a,int len,int fallos,bool izq){
        ++visitas;
        if(len==n) {
            ++hojas;
            string v=canon(w+a,n);
            if(listas[fallos].insert(v).second) {
                cout<<fallos<<" "<<v<<'\n';
                if(!fallos && k==7 && n==79) { cout.flush(); exit(0); }
            }
            return;
        }
        // Añadir todas las posiciones de la izquierda antes de empezar por la derecha.
        for(int lado=izq; lado>=0;--lado) {
            int pos=lado?a-1:a+len;
            U s=coste(pos,lado?1:-1,len);
            for(int c=0;c<k;++c,s>>=8) {
                int nuevos=fallos+int(s&255);
                if(nuevos<=lim) {
                    w[pos]=c;
                    recorrer(a-lado,len+1,nuevos,lado);
                }
            }
        }
    }
    void admitir(const string &v){
        ++entradas;
        assert(v.size()>=size_t(m) && v.size()<=79);
        unsigned char dig[79];
        // Una fila de extremos i,j afecta a los inicios entre j-m+1 e i.
        int delta[80]{};
        for(int j=0;j<int(v.size());++j) {
            assert('0'<=v[j] && v[j]<'0'+k);
            dig[j]=v[j]-'0';
            for(int d=1;3*d<=j && 3*d<m;++d) {
                U t=tabla[dig[j-d]][dig[j-2*d]][dig[j-3*d]];
                if(t & (U(1)<<(8*dig[j]))) {
                    ++delta[max(0,j-m+1)];
                    --delta[j-3*d+1];
                }
            }
        }
        int f=0;
        for(int j=0;j+m<=int(v.size());++j) {
            f+=delta[j];
            if(f>lim) continue;
            ++tramos;
            if(!inicios.insert(canon(dig+j,m)).second) continue;
            copy_n(dig+j,m,w+n);
            recorrer(n,m,f,true);
        }
    }
};
int main(int argc,char **argv){
    assert(argc==5);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Recortes r(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]),stoi(argv[4]));
    string s;
    while(cin>>s) r.admitir(s);
    assert(cin.eof() && r.entradas);
    cerr<<r.entradas<<" entradas "<<r.tramos<<" tramos "<<r.inicios.size()<<" clases "
        <<r.visitas<<" visitas "<<r.hojas<<" hojas "<<r.listas[0].size()<<" validas "
        <<r.listas[1].size()<<" de un fallo\n";
}
