#include "huecos.h"
#include <iostream>
using namespace std;

// Referencia por extremos y número de colores distintos, sin máscaras ni caché.
int distintos(const string &w,int a,int b) {
    string vistos;
    for (int i=a; i<=b; i+=(b-a)/3)
        if (vistos.find(w[i])==string::npos) vistos+=w[i];
    return int(vistos.size());
}

bool valida(const string &w) {
    for (int a=0; a<int(w.size()); ++a) for (int b=a+3; b<int(w.size()); b+=3) {
        int d=(b-a)/3;
        if (w[a]=='.' || w[a+d]=='.' || w[b-d]=='.' || w[b]=='.') continue;
        if (distintos(w,a,b)<3) return false;
    }
    return true;
}

bool directa(string &w,int k) {
    auto i=w.find('.');
    if (i==string::npos) return valida(w);
    for (int c=0; c<k; ++c) {
        w[i]='0'+c;
        if (directa(w,k)) return true;
    }
    w[i]='.';
    return false;
}

void contrastar(int n,int k) {
    Huecos p(n,5,k);
    unsigned long long total=0, exteriores=0, completos=0, internos=0;
    string w(n,'.');
    auto visitar=[&](auto &yo,int i)->void {
        if (i<n) {
            if (i%5==0) return yo(yo,i+1);
            for (int c=0; c<k; ++c) {
                w[i]='0'+c;
                yo(yo,i+1);
            }
            return;
        }
        ++total;
        bool ok=true;
        for (auto [a,b,c,d]:p.fuera) ok &= distintos(w,a,d)>=3;
        assert(ok==valida(w));
        if (!ok) return;
        ++exteriores;
        unsigned dom[7]{};
        bool posibles=true;
        for (int h=0; 5*h<n; ++h) {
            dom[h]=p.dominio(w,h);
            posibles &= dom[h]!=0;
            for (int x=0; x<k; ++x) {
                w[5*h]='0'+x;
                assert(valida(w)==bool(dom[h] & (1u<<x)));
            }
            w[5*h]='.';
        }
        string a=w,b=w;
        bool exito=p.completar(a,dom);
        assert(directa(b,k)==exito);
        if (exito) assert(a==b && valida(a));
        completos+=exito;
        internos+=posibles && !exito;
    };
    visitar(visitar,0);
    cout << n << ' ' << k << " total " << total << " exteriores " << exteriores
         << " completos " << completos << " internos " << internos
         << " memoria " << p.aciertos << '/' << p.consultas << endl;
}

void control(string w,int k) {
    Huecos p(int(w.size()),13,k);
    assert(valida(w));
    unsigned dom[7]{};
    for (int i=0; i<p.n; i+=13) {
        dom[i/13]=p.dominio(w,i/13);
        assert(dom[i/13] & (1u<<(w[i]-'0')));
        w[i]='.';
    }
    assert(p.completar(w,dom) && w.find('.')==string::npos && valida(w));
    cout << p.n << ' ' << k << ' ' << w << endl;
}

int main(int argc,char **argv) {
    assert(argc==2);
    string publicada=argv[1];
    assert(publicada.size()==78 && publicada.find_first_not_of("0123456")==string::npos);
    control(publicada,7);
    control("7"+publicada,8);
    contrastar(11,3);
    contrastar(16,3);
    contrastar(16,4);
}
