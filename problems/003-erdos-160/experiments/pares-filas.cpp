#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using U = unsigned long long;
constexpr int L=16, grupos=10;
using Filas=array<U,16>;

struct Sitios {
    unsigned char marca[grupos]{};
    bool tiene(int i) const { return (marca[i/8]>>(i%8))&1; }
};

int n;
vector<array<int,4>> filas;
vector<Sitios> lista;
vector<Filas> dobles;
vector<int> primera[79], segunda[79];

void guardar(const string &s,int k) {
    assert(int(s.size())==n && int(count(s.begin(),s.end(),'6'))==k);
    assert(s.find_first_not_of(".6")==string::npos);
    Sitios p;
    for (int i=0; i<n; ++i) if (s[i]=='6') p.marca[i/8]|=1<<(i%8);
    Filas tabla{};
    for (size_t f=0; f<filas.size(); ++f) {
        auto [a,b,c,d]=filas[f];
        int t=(s[a]=='6')+(s[b]=='6')+(s[c]=='6')+(s[d]=='6');
        assert(t<=2);
        if (t==2) tabla[f/64]|=U(1)<<(f%64);
    }
    int id=lista.size(), iz=s.find('6'), de=n-1-s.rfind('6');
    // El primer punto ocupado queda a la izquierda al menos tan cerca del extremo como el último.
    if (iz<=de) primera[iz].push_back(id);
    for (int i=0; i<iz && i<=de; ++i) segunda[i].push_back(id);
    lista.push_back(p);
    dobles.push_back(tabla);
}

void emitir(const Sitios &a, const Sitios &b) {
    string w(n,'.');
    for (int i=0; i<n; ++i) {
        assert(!(a.tiene(i) && b.tiene(i)));
        if (a.tiene(i)) w[i]='5';
        if (b.tiene(i)) w[i]='6';
    }
    string v(w.rbegin(),w.rend());
    if (v.find('6')<v.find('5')) for (char &c : v)
        if (c!='.') c=c=='6'?'5':'6';
    cout<<min(w,v)<<'\n';
}

// Una fila queda cubierta si, y solo si, ambos conjuntos la tocan dos veces.
bool cabe(const Filas &a,const Filas &b) {
    for (int i=0; i<16; ++i) if (a[i]&b[i]) return false;
    return true;
}

U veto[grupos][256][L];
long long pares, disjuntas, total;

void cruzar(const vector<int> &xs, const vector<int> &ys, size_t ini) {
    size_t m=min(size_t(64*L),xs.size()-ini);
    Filas tx[64*L];
    U fin[L]{};
    for (auto &t : veto) for (int c=1; c<256; c*=2) fill_n(t[c],L,0);
    for (size_t i=0; i<m; ++i) {
        int h=xs[ini+i];
        tx[i]=dobles[h];
        for (int j=0; j<n; ++j) if (lista[h].tiene(j))
            veto[j/8][1<<(j%8)][i/64]|=U(1)<<(i%64);
    }
    for (size_t i=m; i<64*L; ++i) fin[i/64]|=U(1)<<(i%64);
    // Cada byte del segundo conjunto descarta todos los primeros que toca.
    for (auto &t : veto) for (int c=1; c<256; ++c)
        if (c&(c-1)) for (int j=0; j<L; ++j) t[c][j]=t[c&(c-1)][j]|t[c&-c][j];
    pares+=m*ys.size();
    for (int h : ys) {
        U fuera[L];
        copy_n(fin,L,fuera);
        for (int g=0; g<grupos; ++g) {
            auto &t=veto[g][lista[h].marca[g]];
            for (int l=0; l<L; ++l) fuera[l]|=t[l];
        }
        for (int l=0; l<L; ++l) for (U z=~fuera[l]; z; z&=z-1) {
            int u=l*64+countr_zero(z);
            ++disjuntas;
            if (cabe(tx[u],dobles[h])) {
                ++total;
                emitir(lista[xs[ini+u]],lista[h]);
            }
        }
    }
}

int main(int argc, char **argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    assert(argc==3);
    n=stoi(argv[1]);
    int k=stoi(argv[2]);
    assert(4<=n && n<=79 && 1<=k && 2*k<=n);
    for (int d=1; 3*d<n; ++d) for (int i=0; i+3*d<n; ++i)
        filas.push_back({i,i+d,i+2*d,i+3*d});
    string s;
    while (cin>>s) guardar(s,k);
    assert(cin.eof() && !lista.empty());
    for (int i=0; i<n; ++i) {
        for (size_t h=0; h<primera[i].size(); h+=64*L)
            cruzar(primera[i],segunda[i],h);
    }
    cerr<<lista.size()<<" conjuntos, "<<pares<<" pares, "<<disjuntas<<" disjuntas, "
        <<total<<" compatibles\n";
}
