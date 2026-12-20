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

int main(int argc, char **argv) {
    assert(argc==5);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    n=stoi(argv[1]);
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
