#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

using namespace std;
using U=uint64_t;
using Fila=array<int,4>;
constexpr int N=79;
array<U,4> costes[4096];

int indice(Fila f) { return f[0]*512+f[1]*64+f[2]*8+f[3]; }
int coste(U v, int c) { return (v>>(8*c)) & 255; }

// Una fila falla exactamente cuando contiene dos o más pares iguales.
void tabla() {
    for (int id=0; id<4096; ++id) for (int i=0; i<4; ++i) {
        Fila f{id/512, (id/64)%8, (id/8)%8, id%8};
        for (int x=0; x<7; ++x) {
            f[i]=x;
            int pares=0;
            for (int j=0; j<4; ++j) for (int k=0; k<j; ++k) pares+=f[j]==f[k];
            if (pares>=2) costes[id][i] |= U(1)<<(8*x);
        }
    }
}

string normal(string w) {
    char etiqueta[7]{}, siguiente='0';
    for (char &c : w) {
        char &e=etiqueta[c-'0'];
        if (!e) e=siguiente++;
        c=e;
    }
    return w;
}

string canonica(const string &w) {
    return min(normal(w),normal(string(w.rbegin(),w.rend())));
}

unordered_set<string> agotadas;

int recorrer(const string &inicio, int limite, const vector<Fila> &filas) {
    assert(inicio.size()==N && inicio.find_first_not_of("0123456")==string::npos);
    if (agotadas.contains(canonica(inicio))) {
        cout << "Ya cubierta" << endl;
        return 0;
    }
    unordered_set<string> vistas{inicio}, alcanzadas{canonica(inicio)};
    vector<const string*> anterior, actual{&*vistas.begin()}, siguiente;
    vector<int> histograma(limite+1);
    int mayor=0;
    size_t total=0;
    while (!actual.empty()) {
        for (auto punto : actual) {
            ++total;
            string w=*punto;
            U local[N]{};
            int fallos=0, distancia=0;
            for (auto f : filas) {
                auto [a,b,c,d]=f;
                Fila x{w[a]-'0',w[b]-'0',w[c]-'0',w[d]-'0'};
                const auto &p=costes[indice(x)];
                fallos+=coste(p[0],x[0]);
                for (int i=0; i<4; ++i) local[f[i]]+=p[i];
            }
            assert(fallos<=limite);
            if (fallos==0) { cout << "SOLUCION " << w << endl; return 1; }
            if (fallos==1) cout << w << '\n';
            if (fallos<=2) alcanzadas.insert(canonica(w));
            ++histograma[fallos];
            for (int i=0; i<N; ++i) {
                char original=w[i];
                distancia+=original!=inicio[i];
                int resto=fallos-coste(local[i],original-'0');
                for (int x=0; x<7; ++x) {
                    if (x==original-'0' || resto+coste(local[i],x)>limite) continue;
                    w[i]='0'+x;
                    auto [it,nueva]=vistas.insert(w);
                    if (nueva) siguiente.push_back(&*it);
                }
                w[i]=original;
            }
            mayor=max(mayor,distancia);
            if (vistas.size()>1500000) {
                cout << "Sin agotar tras " << total << " listas examinadas" << endl;
                return 2;
            }
        }
        // Una arista cambia la distancia al origen a lo sumo en uno.
        for (auto punto : anterior) vistas.erase(*punto);
        anterior.swap(actual);
        actual.swap(siguiente);
        siguiente.clear();
    }
    agotadas.insert(alcanzadas.begin(),alcanzadas.end());
    cout << total << " listas, distancia máxima " << mayor << ", histograma";
    for (int n : histograma) cout << ' ' << n;
    cout << endl;
    return 0;
}

int main(int argc, char **argv) {
    assert(argc==2 || argc==3);
    int limite=stoi(argv[1]);
    assert(0<=limite && limite<=1001);
    tabla();
    vector<Fila> filas;
    for (int a=0; a<N; ++a) for (int b=a+3; b<N; b+=3)
        filas.push_back({a,(2*a+b)/3,(a+2*b)/3,b});
    assert(filas.size()==1001);
    if (argc==3) return recorrer(argv[2],limite,filas)==2 ? 2 : 0;
    string inicio;
    bool incompleta=false, leida=false;
    while (cin >> inicio) {
        leida=true;
        cout << "Inicio " << inicio << endl;
        int resultado=recorrer(inicio,limite,filas);
        if (resultado==1) return 0;
        if (resultado==2) incompleta=true;
    }
    assert(cin.eof() && leida);
    return incompleta ? 2 : 0;
}
