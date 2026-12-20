#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

using Plantilla = std::array<uint64_t,3>;

struct Mezcla {
    size_t operator()(const Plantilla &p) const {
        return (p[0]*7624381975783341313ULL+p[1])*4128118037540310923ULL+p[2];
    }
};

template<class Motor> int tresClases(Motor &e) {
    using namespace std;
    assert(e.k==7 && (e.n>=75 && e.n<=79));
    vector<string> datos;
    string w;
    while (cin>>w) {
        assert(w.size()==70 && w.find_first_not_of("0123456")==string::npos);
        datos.push_back(w);
    }
    assert(cin.eof() && !datos.empty());
    vector<int> grupos;
    for (unsigned g=1; g<128; ++g) if (popcount(g)==3) grupos.push_back(g);

    long long casos=0, intentos=0;
    string v(e.n,'.');
    // La ocupación de los primeros cuatro lugares separa conjuntos disjuntos de claves.
    for (int prefijo=0; prefijo<16; ++prefijo) {
        unordered_set<Plantilla,Mezcla> vistos;
        for (auto &s : datos) for (int sentido=0; sentido<2; ++sentido) {
            for (int g : grupos) {
                int mascara=0;
                for (int j=0; j<4; ++j) mascara|=((g>>(s[j]-'0'))&1)<<j;
                if (mascara!=prefijo) continue;
                ++intentos;
                Plantilla p{};
                uint64_t nombre[7]{}, num=0;
                for (int j=0; j<70; ++j) {
                    int c=s[j]-'0';
                    bool marcar=g&(1<<c);
                    v[e.n-70+j]=marcar ? s[j] : '.';
                    if (!marcar) continue;
                    if (!nombre[c]) nombre[c]=++num;
                    p[j/32]|=nombre[c]<<(2*(j%32));
                }
                if (!vistos.insert(p).second) continue;
                if (e.completar(v)) {
                    cout<<e.resultado<<' '<<v<<' '<<s<<endl;
                    return 0;
                }
            }
            reverse(s.begin(),s.end());
        }
        casos+=vistos.size();
        cerr<<prefijo<<' '<<vistos.size()<<' '<<casos<<' '<<e.nodos<<endl;
    }
    assert(intentos==70*static_cast<long long>(datos.size()));
    cerr<<datos.size()<<" listas, "<<intentos<<" elecciones, "<<casos<<" plantillas, "<<e.nodos<<" nodos"<<endl;
    return 0;
}
