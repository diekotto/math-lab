#include "costes.h"
#include <bit>

// Se conserva la clave entera. Un choque de hash solo cambia el tiempo.
struct Clave {
    array<U,4> v{};
    bool operator==(const Clave&) const = default;
    explicit Clave(const string &w) {
        for (int i=0; i<N; ++i) v[i/20]|=U(w[i]-'0')<<(3*(i%20));
    }
    string leer() const {
        string w(N,'0');
        for (int i=0; i<N; ++i) w[i]+=int((v[i/20]>>(3*(i%20)))&7);
        return w;
    }
};

struct Hash {
    size_t operator()(const Clave &k) const {
        U h=11;
        for (U x : k.v) h=(h^x)*0x9e3779b97f4a7c15ULL;
        return h^(h>>31);
    }
};

struct Par {
    int i, j;
    vector<array<int,2>> otras;
};

vector<Fila> filas;
vector<Par> comunes;
vector<array<int,3>> dobles;
unordered_set<Clave,Hash> vistas;
vector<const Clave*> cola;

void agregar(const string &w) {
    auto [it,nueva]=vistas.emplace(canonica(w));
    if (nueva) cola.push_back(&*it);
}

void preparar(const string &modo) {
    tabla(modo=="causas");
    for (int d=1; 3*d<N; ++d) for (int i=0; i+3*d<N; ++i) {
        filas.push_back({i,i+d,i+2*d,i+3*d});
        if (modo=="causas" && i>=d) dobles.push_back({i,i+d,i+2*d});
    }
    assert(filas.size()==(N==77 ? 950 : 1001));
    assert(modo!="causas" || (N==79 && dobles.size()==741));
    if (modo!="permuta" && modo!="dos") return;
    for (int i=0; i<N; ++i) for (int j=0; j<i; ++j) {
        Par p{i,j,{}};
        for (auto f : filas) {
            if (find(f.begin(),f.end(),i)==f.end() || find(f.begin(),f.end(),j)==f.end()) continue;
            array<int,2> u{};
            int a=0;
            for (int k : f) if (k!=i && k!=j) u[a++]=k;
            p.otras.push_back(u);
        }
        if (!p.otras.empty()) comunes.push_back(p);
    }
}

// Solo hacen falta los saltos que salen del límite por ambos caminos de dos pasos.
void saltar(string &w, const int delta[N][7], int margen, bool permuta) {
    for (auto &[i,j,otras] : comunes) {
        int l=w[i]-'0', m=w[j]-'0', n=int(otras.size());
        if (n==1) {
            if (margen || delta[i][m]!=1 || delta[j][l]!=1) continue;
            auto [a,b]=otras[0];
            if (w[a]==w[b] && w[a]!=w[i] && w[a]!=w[j]) {
                swap(w[i],w[j]); agregar(w); swap(w[i],w[j]);
            }
            continue;
        }
        for (int x=permuta ? m : 0; x<(permuta ? m+1 : 7); ++x) {
            if (delta[i][x]<1 || margen+delta[i][x]>=2*n) continue;
            for (int y=permuta ? l : 0; y<(permuta ? l+1 : 7); ++y) {
                int saldo=margen+delta[i][x]+delta[j][y];
                if (delta[j][y]<1 || saldo>2*n) continue;
                for (auto [a,b] : otras) {
                    int par=(1<<(w[a]-'0')) | (1<<(w[b]-'0'));
                    auto mal=[&](int u, int v) {
                        return int(popcount(unsigned(par | (1<<u) | (1<<v)))<3);
                    };
                    saldo+=mal(l,m)+mal(x,y)-mal(x,m)-mal(l,y);
                }
                if (saldo<=0) {
                    w[i]='0'+x; w[j]='0'+y; agregar(w); w[i]='0'+l; w[j]='0'+m;
                }
            }
        }
    }
}

int visitar(string w, int limite, const string &modo, int imprimir) {
    U local[N]{};
    int fallos=0;
    for (auto f : filas) {
        auto [a,b,c,d]=f;
        Fila x{w[a]-'0',w[b]-'0',w[c]-'0',w[d]-'0'};
        const auto &q=costes[indice(x)];
        fallos+=coste(q[0],x[0]);
        for (int h=0; h<4; ++h) local[f[h]]+=q[h];
    }
    for (auto [a,b,c] : dobles) {
        if (w[a]==w[b]) local[c]-=U(1)<<(8*(w[a]-'0'));
        if (w[a]==w[c]) local[b]-=U(1)<<(8*(w[a]-'0'));
        if (w[b]==w[c]) local[a]-=U(1)<<(8*(w[b]-'0'));
        fallos-=w[a]==w[b] && w[b]==w[c];
    }
    assert(0<=fallos && fallos<=limite);
    if (fallos<=imprimir) cout<<w<<'\n';
    if (N==79 && !fallos) { cerr<<"SOLUCION "<<w<<endl; exit(3); }
    int delta[N][7];
    for (int i=0; i<N; ++i) {
        char viejo=w[i];
        int resto=fallos-coste(local[i],viejo-'0');
        for (int x=0; x<7; ++x) {
            delta[i][x]=resto+coste(local[i],x)-limite;
            if (x==viejo-'0' || delta[i][x]>0) continue;
            w[i]='0'+x;
            agregar(w);
        }
        w[i]=viejo;
    }
    if (!comunes.empty()) saltar(w,delta,limite-fallos,modo=="permuta");
    for (int lado : {0,N-1}) {
        int resto=fallos-coste(local[lado],w[0]-'0');
        if (modo=="causas") for (int d=1; 4*d<N; ++d) {
            resto+=w[d]==w[2*d] && w[d]==w[3*d];
            resto-=w[N-d]==w[N-2*d] && w[N-d]==w[N-3*d];
        }
        U extra=0;
        for (int d=1; 3*d<N; ++d)
            extra+=costes[indice({w[N-3*d]-'0',w[N-2*d]-'0',w[N-d]-'0',0})][3];
        string u=w.substr(1)+'0';
        for (int x=0; x<7; ++x) if (resto+coste(extra,x)<=limite) {
            u.back()='0'+x;
            agregar(u);
        }
        reverse(w.begin(),w.end());
    }
    return fallos;
}

int main(int argc, char **argv) {
    assert(argc==4);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string modo=argv[1], w;
    int limite=stoi(argv[2]), imprimir=stoi(argv[3]);
    assert(modo=="uno" || modo=="permuta" || modo=="dos" || modo=="causas");
    assert(1<=limite && limite<=4 && 0<=imprimir && imprimir<=limite);
    preparar(modo);
    while (cin>>w) {
        assert(w.size()==N && w.find_first_not_of("0123456")==string::npos);
        agregar(w);
    }
    assert(cin.eof() && !cola.empty());
    cerr<<"Inicio "<<cola.size()<<endl;
    vector<const Clave*> anterior, actual;
    vector<int> histograma(limite+1);
    size_t total=0, pico=0;
    while (!cola.empty()) {
        actual.swap(cola);
        cola.clear();
        for (auto p : actual) {
            if (vistas.size()>8000000) { cerr<<"Corte tras "<<total<<endl; return 2; }
            ++histograma[visitar(p->leer(),limite,modo,imprimir)];
            ++total;
        }
        pico=max(pico,vistas.size());
#ifdef PRIMER_PASO
        for (auto p : cola) cout<<p->leer()<<'\n';
        break;
#endif
        for (auto p : anterior) vistas.erase(*p);
        anterior.swap(actual);
    }
    cerr<<"Total "<<total<<", máximo guardado "<<pico<<", histograma";
    for (int k : histograma) cerr<<' '<<k;
    cerr<<endl;
}
