#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using Fila = array<int,4>;

int main() {
    vector<Fila> fuera[79];
    vector<array<int,3>> dentro[79];
    for (int a=0; a<79; ++a) for (int b=a+3; b<79; b+=3) {
        Fila fila{a,(2*a+b)/3,(a+2*b)/3,b};
        for (int i=0; i<79; ++i) {
            Fila g{};
            int t=0;
            for (int j:fila) if (j!=i) g[t++]=j-(i<j);
            if (t==3) dentro[i].push_back({g[0],g[1],g[2]});
            else fuera[i].push_back(g);
        }
    }
    for (int i=0; i<79; ++i) assert(fuera[i].size()+dentro[i].size()==1001);
    long long n=0, cuenta[5]{};
    string w;
    while (cin>>w) {
        assert(w.size()==78 && w.find_first_not_of("0123456")==string::npos);
        ++n;
        unsigned x[78];
        for (int i=0; i<78; ++i) x[i]=1u<<(w[i]-'0');
        for (int i=0; i<79; ++i) {
            int k=0;
            for (auto [a,b,c,d]:fuera[i])
                if (popcount(x[a]|x[b]|x[c]|x[d])<3 && ++k>4) break;
            if (k>4) continue;
            int extra[7]{};
            for (auto [a,b,c]:dentro[i]) {
                unsigned m=x[a]|x[b]|x[c];
                if (popcount(m)==1) ++k;
                if (popcount(m)==2) for (int j=0; j<7; ++j) extra[j]+=(m>>j)&1;
            }
            for (int j=0; j<7; ++j) if (k+extra[j]<=4) {
                cout<<w.substr(0,i)<<char('0'+j)<<w.substr(i)<<'\n';
                ++cuenta[k+extra[j]];
                if (k+extra[j]==0) { cerr<<"Solución\n"; return 1; }
            }
        }
    }
    assert(cin.eof());
    cerr<<"Entradas "<<n<<" salidas";
    for (auto i:cuenta) cerr<<' '<<i;
    cerr<<'\n';
}
