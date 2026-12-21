#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>

using namespace std;

string normal(string w) {
    char nombres[5]{}, sig='0';
    for (char &c:w) {
        char &x=nombres[c-'0'];
        if (!x) x=sig++;
        c=x;
    }
    return w;
}

int main(int argc, char **argv) {
    assert(argc==4);
    int n=stoi(argv[1]), m=stoi(argv[2]), d=stoi(argv[3]);
    int libres=n-1-(m-1)*d;
    assert(m>=1 && d>0 && libres>=0 && n<=79);
    cin.tie(nullptr);
    ios::sync_with_stdio(false);
    string w, t(n,'.');
    int entradas=0, salidas=0;
    while (cin>>w) {
        assert(int(w.size())==m && w.find_first_not_of("01234")==string::npos);
        ++entradas;
        int inicio=0, fin=libres/2;
        for (int h=1; 2*h<m; ++h) for (int i=0; i+2*h<m; ++i) {
            if (w[i]!=w[i+h] || w[i]!=w[i+2*h]) continue;
            fin=min(fin,(h-i)*d-1);
            inicio=max(inicio,libres-(i+3*h-m+1)*d+1);
        }
        for (int l=inicio; l<=fin; ++l) {
            if (2*l==libres && normal(w)>normal(string(w.rbegin(),w.rend()))) continue;
            fill(t.begin(),t.end(),'.');
            for (int j=0; j<m; ++j) t[l+j*d]=w[j];
            cout<<t<<'\n';
            ++salidas;
        }
    }
    assert(cin.eof() && entradas);
    cerr<<entradas<<" palabras, "<<salidas<<" plantillas"<<endl;
}
