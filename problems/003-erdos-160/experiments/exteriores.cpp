#include "huecos.h"
#include <algorithm>
#include <iostream>
#include <unordered_set>
using namespace std;

struct Grafo {
    Huecos p{79,13,7};
    vector<Huecos::Terna> filas[79];
    int limite;

    Grafo(int b): limite(b) {
        assert(p.fuera.size()==684 && b>=0 && b<=7);
        for (auto f:p.fuera) for (int i:f) {
            Huecos::Terna otros;
            int j=0;
            for (int t:f) if (t!=i) otros[j++]=t;
            filas[i].push_back(otros);
        }
    }

    unsigned opciones(const string &w,int i) const {
        unsigned dom=p.todos;
        for (auto f:filas[i]) dom &= ~p.prohibidos(w,f);
        return dom;
    }

    bool recorrer(string inicio,int linea) {
        assert(inicio.size()==79 && inicio.find_first_not_of("0123456")==string::npos);
        for (int i=0; i<79; ++i) {
            if (i%13==0) inicio[i]='.';
            else if (!(opciones(inicio,i) & (1u<<(inicio[i]-'0')))) return false;
        }
        unordered_set<string> vistas;
        vector<const string*> cola;
        int hist[8]{}, distancia=0;
        auto visitar=[&](string &w) {
            if (vistas.contains(w)) return false;
            int b=0;
            unsigned dom[7];
            for (int h=0; h<7; ++h) {
                dom[h]=p.dominio(w,h);
                b+=!dom[h];
                if (b>limite) return false;
            }
            if (!b && p.completar(w,dom)) {
                cout << "SOLUCION " << w << endl;
                return true;
            }
            ++hist[b];
            cola.push_back(&*vistas.insert(w).first);
            return false;
        };
        if (visitar(inicio)) return true;
        for (size_t j=0; j<cola.size(); ++j) {
            string w=*cola[j];
            int cambios=0;
            for (int i=0; i<79; ++i) if (i%13) {
                char antes=w[i];
                cambios+=antes!=inicio[i];
                unsigned x=opciones(w,i) & ~(1u<<(antes-'0'));
                for (; x; x&=x-1) {
                    w[i]='0'+countr_zero(x);
                    if (visitar(w)) return true;
                }
                w[i]=antes;
            }
            distancia=max(distancia,cambios);
        }
        cout << linea << ' ' << vistas.size() << ' ' << distancia;
        for (int b=0; b<=limite; ++b) cout << ' ' << hist[b];
        cout << endl;
        return false;
    }
};

int main(int argc,char **argv) {
    assert(argc==2);
    Grafo g(stoi(argv[1]));
    string w;
    int linea=0;
    while (cin>>w) if (g.recorrer(w,++linea)) return 0;
    assert(cin.eof() && linea);
    cerr << "Memoria " << g.p.aciertos << '/' << g.p.consultas << endl;
}
