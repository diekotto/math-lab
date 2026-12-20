#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

using Dom=array<unsigned,79>;
vector<array<int,3>> filas[79];
vector<array<int,2>> espejo[79];
unsigned rev[128], fijos;
int fin;
long long nodos, total;

// Las posiciones simétricas siempre tienen dominios simétricos.
bool propagar(Dom &s,int pos) {
    int cola[40]={pos}, n=1;
    auto quitar=[&](int i,unsigned mask) {
        unsigned antes=s[i];
        if ((antes & mask)==0) return true;
        s[i] &= ~mask;
        if (!s[i]) return false;
        s[fin-i] = rev[s[i]];
        if (has_single_bit(s[i])) cola[n++]=min(i,fin-i);
        return true;
    };
    for (int h=0;h<n;++h) {
        int i=cola[h];
        unsigned x=s[i];
        // Los dos puntos restantes forman una pareja reflejada.
        for (auto [j,k]:espejo[i]) if (has_single_bit(s[j])) {
            unsigned vistos=x|s[j];
            if (!quitar(k,(vistos & rev[vistos]) | (s[j]==x ? fijos : 0))) return false;
        }
        for (auto [j,k,l]:filas[i]) {
            if (s[j]==x) {
                unsigned prohibir=x | (k+l==fin?fijos:0);
                if (!quitar(k,prohibir) || !quitar(l,prohibir)) return false;
                if (has_single_bit(s[k]) && !quitar(l,s[k])) return false;
                if (has_single_bit(s[l]) && !quitar(k,s[l])) return false;
            } else if (s[k]==s[l] && has_single_bit(s[k])) {
                if (!quitar(j,x | s[k])) return false;
            }
        }
    }
    return true;
}

void recorrer(Dom s,int pos) {
    ++nodos;
    if (pos>=0 && !propagar(s,pos)) return;
    int prox=-1, mejor=8;
    unsigned usados=0;
    for (int i=fin/2;i>=0;--i) {
        int n=popcount(s[i]);
        if (n==1) usados |= s[i]|s[fin-i];
        if (n>1 && n<mejor) { mejor=n; prox=i; }
    }
    if (prox<0) {
        for(int i=0;i<=fin;++i) cout << countr_zero(s[i]);
        cout << '\n';
        ++total;
        return;
    }
    // Queda un representante por tipo de órbita aún sin usar.
    unsigned a=s[prox]&~usados&fijos, b=s[prox]&~usados&~fijos;
    unsigned opciones=(s[prox]&usados)|(a&-a)|(b&-b);
    for (;opciones;opciones&=opciones-1) {
        s[prox]=opciones&-opciones;
        s[fin-prox]=rev[s[prox]];
        recorrer(s,prox);
    }
}

int main(int argc,char **argv) {
    assert(argc==3);
    int n=stoi(argv[1]), p=stoi(argv[2]);
    assert(n>=5 && n<=79 && p>=0 && p<=3);
    fin=n-1;
    // Intercambios (1 2), (3 4), (5 6), tomando los primeros p.
    fijos=127u-((1u<<(2*p+1))-2);
    for(int mask=0;mask<=127;++mask)
        rev[mask]=(mask&fijos)|((mask&0b0101010u&~fijos)<<1)|((mask&0b1010100u&~fijos)>>1);
    for (int d=1;3*d<n;++d) for (int a=0;a+3*d<n;++a) {
        array<int,4> f{a,a+d,a+2*d,a+3*d};
        for(int i:f) if(2*i<=fin) for(int j:f) if(j!=i) {
            array<int,3> otros{j};
            int r=1;
            for(int t:f) if(t!=i&&t!=j) otros[r++]=t;
            filas[i].push_back(otros);
            if (n%2==0 && otros[1]+otros[2]==fin) espejo[i].push_back({j,otros[1]});
        }
    }
    Dom s;
    s.fill(127);
    if (n%2) {
        int c=n/2;
        s[c]=1;
        // Si c+t comparte color con c, también c-t. El punto c+2t no puede salvar la fila.
        for(int t=1;2*t<=c;++t) s[c-t]=s[c+t]=126;
        recorrer(s,c);
    } else recorrer(s,-1);
    cout << n << ' ' << p << " total " << total << " nodos " << nodos << endl;
}
