#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
#ifdef ENUMERAR
constexpr int N = ENUMERAR;
long long nodos;
array<int,N> orden;
#elif defined(CONTROL_73)
constexpr int N = 73;
#else
constexpr int N = 79;
#endif
using Opciones = array<unsigned char,N>;
vector<array<int,4>> toca[N];
unsigned color[N];
#ifdef DOS_MARCAS
unsigned marca;
#endif

// Cada casilla vacía añade a lo sumo un color a los ya visibles.
bool poner(int i, unsigned x, Opciones &libres) {
    color[i] = x;
    for (const auto &fila : toca[i]) {
        unsigned vistos=0;
        int huecos=0;
        for (int j : fila) {
            vistos |= color[j];
            huecos += !color[j];
        }
        int maximo=popcount(vistos)+huecos;
        if (maximo<3) return false;
        if (maximo==3 && huecos) {
            for (int j : fila) if (!color[j]) {
                libres[j] &= ~vistos;
                if (!libres[j]) return false;
            }
        }
    }
    return true;
}

#ifdef DOS_MARCAS
bool completar(const Opciones &libres, unsigned usados, bool dos=false) {
#else
bool completar(const Opciones &libres, unsigned usados) {
#endif
#ifdef ENUMERAR
    ++nodos;
#endif
    int mejor=-1, minimo=10;
#ifdef ENUMERAR
    for (int i : orden) if (!color[i]) {
        int n=popcount(libres[i]);
        if (n<minimo) {
            mejor=i;
            minimo=n;
            if (n==1) break;
        }
    }
#else
    for (int i=N-1; i>=0; --i) if (!color[i]) {
        int n=popcount(libres[i]);
        if (n<minimo || (n==minimo && toca[i].size()>toca[mejor].size())) {
            mejor=i;
            minimo=n;
        }
    }
#endif
    if (mejor<0) {
#ifdef DOS_MARCAS
        if (!dos) return false;
#endif
#ifdef ENUMERAR
        for (unsigned x : color) cout << countr_zero(x);
        cout << '\n';
        return false;
#else
        return true;
#endif
    }
    bool nuevo=false;
    for (unsigned x=128; x; x>>=1) if (libres[mejor] & x) {
        if (!(usados & x)) {
            if (nuevo) continue;
            nuevo=true;
        }
        Opciones copia=libres;
#ifdef DOS_MARCAS
        if (x==marca) {
            assert(!dos);
            bool ok=true;
            for (int j=0; j<N; ++j) if (!color[j] && j!=mejor) {
                copia[j]&=~marca;
                if (!copia[j]) ok=false;
            }
            if (!ok) continue;
        }
        if (poner(mejor,x,copia) && completar(copia,usados|x,dos || x==marca)) return true;
#else
        if (poner(mejor,x,copia) && completar(copia,usados|x)) return true;
#endif
        color[mejor]=0;
    }
    return false;
}

int main(int argc, char **argv) {
    int k=argc>=2 ? stoi(argv[1]) : 7;
#ifdef ENUMERAR
    int centro=N;
#ifdef PLANTILLAS
    assert(argc==2 && 3<=k && k<=7);
#elif defined(MARCA)
    assert(argc==3 && 3<=k && k<=7);
    int marca=stoi(argv[2])-1;
    assert(marca>=0 && marca<N);
    centro=(N+2*marca)/3; // Desempatar hacia el tramo anterior a la marca.
#else
    assert(argc==2 && 3<=k && k<=7);
#endif
    // En un empate por distancia se sigue visitando primero el índice mayor.
    for (int i=0; i<N; ++i) orden[i]=N-1-i;
    stable_sort(orden.begin(),orden.end(),[centro](int i, int j) {
        return abs(2*i+1-centro)<abs(2*j+1-centro);
    });
    for (int a=0; a<N; ++a) for (int b=a+3; b<N; b+=3) {
        array<int,4> fila{a,(2*a+b)/3,(a+2*b)/3,b};
#ifdef OMITIR
        assert(marca+1==OMITIR);
        if (find(fila.begin(),fila.end(),marca)!=fila.end()) continue;
#endif
        for (int j : fila) toca[j].push_back(fila);
    }
    Opciones libres;
#ifdef PLANTILLAS
    string w;
    int cantidad=0;
    while (cin>>w) {
        assert(w.size()==N);
        fill_n(color,N,0);
        unsigned usados=0;
        libres.fill((1<<k)-1);
        bool posible=true;
#ifdef DOS_MARCAS
        assert(count(w.begin(),w.end(),'0'+k-1)<=1);
        marca=1u<<(k-1);
        usados|=marca;
        for (int i=0; i<N; ++i) if (w[i]=='.') libres[i]&=~marca;
        replace(w.begin(),w.end(),'?','.');
#endif
        for (int i=N-1; i>=0; --i) if (w[i]!='.') {
            assert('0'<=w[i] && w[i]<'0'+k);
            unsigned x=1u<<(w[i]-'0');
            usados|=x;
            if (!(libres[i]&x) || !poner(i,x,libres)) {
                posible=false;
                break;
            }
        }
        if (posible) completar(libres,usados);
        ++cantidad;
    }
    assert(cin.eof() && cantidad);
    cerr<<cantidad<<" entradas, ";
#elif defined(MARCA)
    unsigned unico=1u<<(k-1);
    libres.fill(unico-1);
    if (poner(marca,unico,libres)) completar(libres,unico);
#else
    libres.fill((1<<k)-1);
    completar(libres,0);
#endif
    cerr << nodos << " nodos" << endl;
#else
    assert(k==7 || k==8);
    for (int d=1; d<=26; ++d) for (int i=0; i+3*d<N; ++i) {
        array<int,4> fila{i,i+d,i+2*d,i+3*d};
        for (int j : fila) toca[j].push_back(fila);
    }
    string w;
    int casos=0;
    while (cin >> w) {
        assert(w.size()==N);
        Opciones libres;
        libres.fill((1<<k)-1);
        fill_n(color,N,0);
        unsigned usados=0;
        bool posible=true;
        bool grupos=w.find_first_of("AB")!=string::npos;
        for (int i=0; i<N; ++i) if (w[i]!='.') {
            if (grupos && (w[i]=='A' || w[i]=='B')) {
                libres[i]&=w[i]=='A' ? 0b0000111 : 0b1111000;
                continue;
            }
            assert(!grupos || (k==8 && w[i]=='7'));
            assert(w[i]>='0' && w[i]<'0'+k);
            unsigned x=1u<<(w[i]-'0');
            usados |= x;
            if (!poner(i,x,libres)) { posible=false; break; }
        }
        assert(!grupos || w.find('.')==string::npos);
        if (posible && completar(libres,usados)) {
            for (unsigned x : color) cout << countr_zero(x);
            cout << endl;
            return 0;
        }
        ++casos;
    }
    assert(cin.eof() && casos);
    cout << casos << " plantillas sin solución" << endl;
#endif
}
