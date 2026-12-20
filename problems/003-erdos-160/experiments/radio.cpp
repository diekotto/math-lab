#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using Clave = __uint128_t;
constexpr int ancho = 29;

// Tres bits por lugar. El cero es libre, los demás son nombres por orden de aparición.
Clave clave(const string& w, int i, int j, bool invertir) {
    Clave h=0;
    int nombres[7]{}, total=0;
    for (int p=0; p<ancho; ++p) {
        int t=invertir ? ancho-1-p : p;
        h<<=3;
        if (t==i || t==j) continue;
        int &v=nombres[w[t]-'0'];
        if (!v) v=++total;
        h|=v;
    }
    return h;
}

int main(int argc, char **argv) {
    assert(argc==2);
    int n=stoi(argv[1]);
    assert(n>=ancho && n<=79 && n%2==1);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<Clave> datos;
    string w;
    while (cin>>w) {
        assert(w.size()==ancho && w.find_first_not_of("0123456")==string::npos);
        for (int i=0; i<ancho; ++i) for (int j=i+1; j<ancho; ++j)
            datos.push_back(min(clave(w,i,j,false),clave(w,i,j,true)));
    }
    assert(cin.eof() && !datos.empty());
    size_t casos=datos.size();
    sort(datos.begin(),datos.end());
    datos.erase(unique(datos.begin(),datos.end()),datos.end());
    cerr<<casos<<" totales "<<datos.size()<<" únicas"<<endl;
    string lado((n-ancho)/2,'.');
    for (Clave h:datos) {
        w.assign(ancho,'.');
        for (int i=ancho-1; i>=0; --i) {
            if (h%8) w[i]=char('0'+h%8-1);
            h>>=3;
        }
        cout<<lado<<w<<lado<<'\n';
    }
}
