#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

using Dominios=array<unsigned char,79>;
unsigned color[79], imagen[128];
unsigned aptos[128];
vector<array<int,4>> filas[79];
int n;
long long nodos, total;

bool poner(Dominios &d,int i,unsigned x) {
    if (!(d[i]&x)) return false;
    color[i]=x;
    for (auto f:filas[i]) {
        unsigned vistos=0;
        int huecos=0;
        for (int j:f) {
            vistos |= color[j];
            huecos += !color[j];
        }
        int maximo=popcount(vistos)+huecos;
        if (maximo<3) return false;
        if (n%2==0 && huecos==2) {
            int a=-1,b=-1;
            for (int j:f) if (!color[j]) { b=a; a=j; }
            if (a+b==n-1) {
                d[a]&=aptos[vistos];
                d[b]&=aptos[vistos];
                if (!d[a] || !d[b]) return false;
                continue;
            }
        }
        if (maximo==3 && huecos) {
            for (int j:f) if (!color[j]) {
                d[j] &= ~vistos;
                if (!d[j]) return false;
            }
        }
    }
    return true;
}

void contar(const Dominios &d) {
    ++nodos;
    int pos=-1, minimo=8;
    unsigned opciones=0;
    for (int i=n/2-1;i>=0;--i) if (!color[i]) {
        unsigned mascara=d[i] & imagen[d[n-1-i]];
        int k=popcount(mascara);
        if (!k) return;
        if (k<minimo) {
            pos=i;
            minimo=k;
            opciones=mascara;
        }
    }
    if (pos<0) {
        ++total;
        for (int j=0;j<n;++j) cout << countr_zero(color[j]);
        cout << '\n';
        return;
    }
    int otro=n-1-pos;
    for (unsigned x=64;x;x>>=1) if (opciones & x) {
        Dominios copia=d;
        if (poner(copia,pos,x) && poner(copia,otro,imagen[x])) contar(copia);
        color[pos]=color[otro]=0;
    }
}

int main(int argc,char **argv) {
    assert(argc==3);
    n=stoi(argv[1]);
    int p=stoi(argv[2]);
    assert(n>=5 && n<=79 && p>=0 && p<=3);
    for (int x=0;x<128;++x) {
        for (int j=0;j<7;++j) if (x & (1<<j)) {
            int y=j;
            if (j>0 && j<=2*p) y=j%2 ? j+1 : j-1;
            imagen[x] |= 1<<y;
        }
    }
    for (int a=0;a<n;++a) for (int b=a+3;b<n;b+=3) {
        array<int,4> f{a,(2*a+b)/3,(a+2*b)/3,b};
        for(int i:f) filas[i].push_back(f);
    }
    for (int m=0;m<128;++m)
        for (unsigned x=1;x<128;x<<=1)
            if (popcount(m|x|imagen[x])>=3) aptos[m]|=x;
    Dominios d;
    d.fill(127);
    if (n%2 && !poner(d,n/2,1)) return 1;
    contar(d);
    cout << n << ' ' << p << " total " << total << " nodos " << nodos << endl;
}
