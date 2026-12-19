#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
using namespace std;

using Puntos = bitset<79>;
using Vecinos = array<int,3>;
vector<Vecinos> toca[79];
string w;
int k=7;
unsigned long long visitas;
array<vector<Puntos>,80> nivel;

Puntos conjunto(int a,int b,int c) { return Puntos().set(a).set(b).set(c); }

// Cada conflicto es una terna monocroma o dos parejas disjuntas de colores iguales.
template<class Agregar>
bool conflictos(int i, int j, int h, int l, Agregar agregar) {
    if (w[j]==w[h]) {
        if (w[i]==w[j] && !agregar(conjunto(i,j,h))) return false;
        if (w[i]==w[l] && !agregar(conjunto(i,j,h).set(l))) return false;
    }
    return true;
}

bool recorrer(Puntos libres, const vector<Puntos> &fallos, int quedan, int cambio=-1) {
    ++visitas;
    Puntos reservados, elegir;
    size_t tam=80;
    int cantidad=0;
    auto &actuales=nivel[quedan];
    actuales.clear();
    auto agregar=[&](Puntos conflicto) {
        Puntos opcion=libres & conflicto;
        if (opcion.none()) return false;
        if ((opcion & reservados).none()) {
            reservados |= opcion;
            if (++cantidad>quedan) return false;
        }
        if (opcion.count()<tam) {
            elegir=opcion;
            tam=opcion.count();
        }
        actuales.push_back(conflicto);
        return true;
    };
    for (auto v:fallos) if ((cambio<0 || !v[cambio]) && !agregar(v)) return false;
    if (cambio>=0) for (auto [j,h,l]:toca[cambio]) {
        if (!conflictos(cambio,j,h,l,agregar)) return false;
    }
    if (!cantidad) { cout << "SOLUCION " << w << endl; return true; }
    for (int i=78;i>=0;--i) if (elegir[i]) {
        libres.reset(i);
        char antes=w[i];
        for (char c='0'+k-1;c>='0';--c) if (c!=antes) {
            w[i]=c;
            if (recorrer(libres,actuales,quedan-1,i)) return true;
        }
        w[i]=antes;
    }
    return false;
}

bool probar(int limite, Puntos libres) {
    vector<Puntos> base;
    for (auto &v:toca) v.clear();
    for (int b=78;b>=3;--b) for (int a=b-3;a>=0;a-=3) {
        array<int,4> fila{a,(2*a+b)/3,(a+2*b)/3,b};
        for (int i:fila) for (int l:fila) if (i!=l) {
            int j=-1,h=-1;
            for (int t:fila) if (t!=i && t!=l) {
                if (j<0) j=t; else h=t;
            }
            toca[i].push_back({j,h,l});
            conflictos(i,j,h,l,[&](Puntos p) {
                if (find(base.begin(),base.end(),p)==base.end()) base.push_back(p);
                return true;
            });
        }
    }
    return recorrer(libres,base,limite);
}

int main(int argc, char **argv) {
    assert(argc==3 || argc==4);
    int limite=stoi(argv[1]);
    w=argv[2];
    if (argc==4) k=stoi(argv[3]);
    assert((w.size()==79 || w.size()==78) && (k==7 || k==8) && limite>=0 && limite<=79);
    for (char c:w) assert(c>='0' && c<'0'+k);
    if (w.size()==79) {
        if (probar(limite,Puntos().set())) return 0;
    } else {
        for (int pos=78;pos>=0;--pos) {
            w.insert(pos,1,'0');
            for (int c=k-1;c>=0;--c) {
                w[pos]='0'+c;
                if (probar(limite,Puntos().set().reset(pos))) return 0;
            }
            w.erase(pos,1);
        }
    }
    cout << "Sin solución a distancia <= " << limite << ", " << visitas << " nodos" << endl;
}
