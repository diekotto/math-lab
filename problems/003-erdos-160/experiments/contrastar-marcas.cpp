#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using namespace std;
using B = unsigned __int128;
using Estado = array<B, 3>;
int n;
set<Estado> vistas;
set<string> finales;

bool admite(B a, B b) {
    for (int d=1; 3*d<n; ++d) {
        B x=a>>d, y=a>>(2*d), z=a>>(3*d);
        B tres=(a&x&(y|z)) | ((a|x)&y&z);
        if (tres&((B(1)<<(n-3*d))-1)) return false;
        B p=(a|b)&((a|b)>>d);
        if (p&(p>>(2*d))) return false;
    }
    return true;
}

B invertir(B x) {
    B y=0;
    for (int i=0; i<n; ++i) y=(y<<1)|((x>>i)&1);
    return y;
}

Estado normal(B x, B y, B u) { return {min(x,y),max(x,y),u}; }

string palabra(B x, B y, B u) {
    string w(n,'.');
    for (int i=0; i<n; ++i)
        w[i]=x>>i&1 ? '5' : y>>i&1 ? '6' : u>>i&1 ? 'x' : '.';
    return w;
}

void buscar(B a, B b, B u, const vector<pair<B,int>> &opciones) {
    B x=invertir(a), y=invertir(b), z=invertir(u);
    if (!vistas.insert(min(normal(a,b,u),normal(x,y,z))).second) return;
    vector<pair<B,int>> posibles;
    for (auto [p,i] : opciones)
        if (!((a|b)&p) && (i ? admite(b|p,a) : admite(a|p,b)))
            posibles.push_back({p,i});
    if (posibles.empty()) {
        finales.insert(min({palabra(a,b,u),palabra(b,a,u),palabra(x,y,z),palabra(y,x,z)}));
        return;
    }
    for (auto [p,i] : posibles) buscar(i ? a : a|p,i ? b|p : b,u,posibles);
}

int main() {
    string w;
    while (cin>>w) {
        assert((!n || n==int(w.size())) && w.size()<=79 && w.find_first_not_of(".x56")==string::npos);
        n=w.size();
        B a=0, b=0, u=0;
        vector<pair<B,int>> opciones;
        for (int i=0; i<n; ++i) {
            B p=B(1)<<i;
            if (w[i]=='5') a|=p;
            else if (w[i]=='6') b|=p;
            else if (w[i]=='x') u|=p;
            else {
                opciones.push_back({p,0});
                opciones.push_back({p,1});
            }
        }
        assert(admite(a,b) && admite(b,a));
        buscar(a,b,u,opciones);
    }
    assert(cin.eof() && !vistas.empty());
    cout<<vistas.size()<<'\n';
    for (const string &s : finales) cout<<s<<'\n';
}
