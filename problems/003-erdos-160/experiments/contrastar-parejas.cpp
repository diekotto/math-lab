#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using B = unsigned __int128;
using U = unsigned long long;
int n;

bool soporte(B x) {
    for (int d=1; 3*d<n; ++d) {
        B b=x>>d, c=x>>(2*d), e=x>>(3*d);
        B ternas=(x&b&(c|e))|((x|b)&c&e);
        if (ternas & ((B(1)<<(n-3*d))-1)) return false;
    }
    return true;
}

bool compatible(B x) {
    for (int d=1; 3*d<n; ++d) {
        B pares=x & (x>>d);
        if (pares & (pares>>(2*d))) return false;
    }
    return true;
}

B leer(const string &s, int k) {
    assert(int(s.size())==n && int(count(s.begin(),s.end(),'6'))==k);
    assert(s.find_first_not_of(".6")==string::npos);
    B x=0;
    for (int i=0; i<n; ++i) if (s[i]=='6') x |= B(1)<<i;
    assert(soporte(x));
    return x;
}

void emitir(B x, B y, bool iguales) {
    string w(n,'.');
    for (int i=0; i<n; ++i) {
        if ((x>>i)&1) w[i]='6';
        if ((y>>i)&1) w[i]='5';
    }
    auto ordenar=[&](string v) {
        if (iguales && v.find('6')<v.find('5'))
            for (char &c : v) if (c!='.') c='5'+'6'-c;
        return v;
    };
    cout<<min(ordenar(w),ordenar(string(w.rbegin(),w.rend())))<<'\n';
}

// Intercambiar los dos conjuntos e invertir ambos permite fijar la orientación
// del que aparece antes en la tabla. Dentro del mismo bloque se prueban ambos órdenes.
void iguales(int k) {
    constexpr int L=16;
    struct Grupo {
        B x;
        unsigned char pos[15]{};
        explicit Grupo(B y):x(y) {
            int m=0;
            for (int i=0; i<n; ++i) if ((x>>i)&1) pos[m++]=i;
        }
    };
    assert(1<=k && k<=15 && 2*k<=n);
    vector<Grupo> v;
    vector<B> bases;
    vector<size_t> indice;
    string s;
    while (cin>>s) {
        string r(s.rbegin(),s.rend());
        if (s>r) continue;
        B x=leer(s,k);
        bases.push_back(x);
        indice.push_back(v.size());
        v.emplace_back(x);
        if (s<r) v.emplace_back(leer(r,k));
    }
    assert(cin.eof() && !v.empty());
    long long pares=0, disjuntas=0, total=0;
    for (size_t h=0; h<bases.size(); h+=64*L) {
        U tabla[79][L]{}, fin[L]{};
        size_t m=min(bases.size()-h,size_t(64*L));
        for (size_t i=0; i<m; ++i) {
            B x=bases[h+i];
            for (int j=0; j<n; ++j) if ((x>>j)&1) tabla[j][i/64]|=U(1)<<(i%64);
        }
        for (size_t i=m; i<64*L; ++i) fin[i/64]|=U(1)<<(i%64);
        pares+=m*(v.size()-indice[h]);
        for (size_t j=indice[h]; j<v.size(); ++j) {
            U veto[L];
            copy_n(fin,L,veto);
            for (int t=0; t<k; ++t)
                for (int l=0; l<L; ++l) veto[l]|=tabla[v[j].pos[t]][l];
            B y=v[j].x;
            for (int l=0; l<L; ++l) for (U p=~veto[l]; p; p&=p-1) {
                B x=bases[h+l*64+countr_zero(p)];
                assert(!(x&y));
                ++disjuntas;
                if (compatible(x|y)) {
                    emitir(x,y,true);
                    ++total;
                }
            }
        }
    }
    cerr<<bases.size()<<" bases, "<<v.size()<<" orientadas, "<<pares<<" pares, "
        <<disjuntas<<" disjuntas, "<<total<<" parejas\n";
}

int main(int argc, char **argv) {
    assert(argc==5 || argc==3);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    n=stoi(argv[1]);
    assert(4<=n && n<=79);
    if (argc==3) {
        iguales(stoi(argv[2]));
        return 0;
    }
    int a=stoi(argv[2]), b=stoi(argv[3]);
    assert(4<=n && n<=79 && 1<=b && b<=a && a+b<=n);
    ifstream entrada(argv[4]);
    vector<B> bases;
    vector<array<U,79>> indice;
    string s;
    while (entrada>>s) {
        B x=leer(s,a);
        if (string(s.rbegin(),s.rend())<s) continue;
        size_t j=bases.size();
        if (j%64==0) indice.emplace_back();
        for (int i=0; i<n; ++i) if (s[i]=='6') indice.back()[i] |= U(1)<<(j%64);
        bases.push_back(x);
    }
    assert(entrada.eof() && !bases.empty());
    if (bases.size()%64) for (U &u : indice.back()) u |= ~U(0)<<(bases.size()%64);
    long long revisadas=0, disjuntas=0, total=0;
    while (cin>>s) {
        B y=leer(s,b);
        int pos[79], m=0;
        for (int i=0; i<n; ++i) if (s[i]=='6') pos[m++]=i;
        ++revisadas;
        for (size_t j=0; j<indice.size(); ++j) {
            U prohibidos=0;
            for (int i=0; i<m; ++i) prohibidos |= indice[j][pos[i]];
            for (U p=~prohibidos; p; p&=p-1) {
                B x=bases[64*j+countr_zero(p)];
                assert(!(x&y));
                ++disjuntas;
                if (compatible(x|y)) {
                    emitir(x,y,a==b);
                    ++total;
                }
            }
        }
    }
    assert(cin.eof() && revisadas);
    cerr<<bases.size()<<" bases, "<<revisadas<<" revisadas, "<<disjuntas
        <<" disjuntas, "<<total<<" parejas\n";
}
