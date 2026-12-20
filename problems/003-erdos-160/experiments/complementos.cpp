#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>

using namespace std;
using B = unsigned __int128;
using U = unsigned long long;
B bit(int i) { return B(1)<<i; }
int cuenta(B v) { return popcount(U(v))+popcount(U(v>>64)); }
int primero(B v) { return U(v) ? countr_zero(U(v)) : 64+countr_zero(U(v>>64)); }
int longitud(B v) { return v>>64 ? 128-countl_zero(U(v>>64)) : 64-countl_zero(U(v)); }

int n, k, pares;
long long casos, nodos, hojas;
B alcance[79], veto[79][79], libres;

struct Opciones {
    int r=0;
    B mascara[6];
};
Opciones complemento[79][79], fila[21];

// Las tres marcas prohibirán la fila solo si su extremo derecho cae dentro del intervalo.
int limite(B x) {
    int l=n;
    for (int d=1; 3*d<l; ++d) {
        B b=x>>d, c=x>>(2*d), e=x>>(3*d);
        B v=(x&b&(c|e))|((x|b)&c&e);
        if (v) l=min(l,3*d+primero(v));
    }
    return l;
}

bool completa(B a) {
    for (int d=1; d*3<n; ++d) {
        B p=a&(a>>d);
        if (p&(p>>(2*d))) return true;
    }
    return false;
}

struct Color {
    B x=0, prohibido=0;
    int maximo=79;

    Color agregar(B y) const {
        Color c=*this;
        bool triple=false;
        for (B v=y&~x; v; v&=v-1) {
            int i=primero(v);
            if (c.prohibido&bit(i)) triple=true;
            for (B z=c.x; z; z&=z-1) c.prohibido|=veto[i][primero(z)];
            c.x|=bit(i);
        }
        if (triple) c.maximo=limite(c.x);
        return c;
    }
};

void color(int t, Color a, Color b) {
    ++nodos;
    if (t==pares) {
        if (!((a.x|b.x|libres)&1)) return;
        ++hojas;
        string s(n,'.');
        for (int i=0; i<n; ++i) s[i]=a.x&bit(i) ? '5' : b.x&bit(i) ? '6' : libres&bit(i) ? 'x' : '.';
        cout<<s<<'\n';
        return;
    }
    auto &q=fila[t];
    for (int j=0; j<q.r; ++j) {
        B y=q.mascara[j];
        if ((y&a.x)==y || (y&b.x)==y) { color(t+1,a,b); return; }
    }
    for (int j=0; j<q.r; ++j) {
        B y=q.mascara[j], w=a.x|b.x|y;
        int l=longitud(w|libres);
        if (l>min(a.maximo,b.maximo)) continue;
        bool ca=!(y&b.x), cb=t && !(y&a.x);
        if (!(ca||cb) || completa(w)) continue;
        if (ca) {
            auto c=a.agregar(y);
            if (l<=c.maximo) color(t+1,c,b);
        }
        if (cb) {
            auto c=b.agregar(y);
            if (l<=c.maximo) color(t+1,a,c);
        }
    }
}

void asignar(B u) {
    ++casos;
    Opciones anteriores[21];
    copy_n(fila,pares,anteriores);
    bool toca=u&1;
    for (int j=0; j<pares; ++j) {
        auto &q=fila[j];
        int m=0;
        for (int h=0; h<q.r; ++h) if (!(q.mascara[h]&u)) {
            if (q.mascara[h]&1) toca=true;
            q.mascara[m++]=q.mascara[h];
        }
        q.r=m;
        assert(m);
    }
    if (toca) {
        sort(fila,fila+pares,[](auto &a,auto &b) { return a.r<b.r; });
        libres=u;
        color(0,{},{});
    }
    copy_n(anteriores,pares,fila);
}

bool queda(B u, int len) {
    for (int j=0; j<len; ++j) {
        auto &q=fila[j];
        int h=0;
        while (h<q.r && (q.mascara[h]&u)) ++h;
        if (h==q.r) return false;
    }
    return true;
}

void paso(int m, B u, B disponibles) {
    if (m==k) { asignar(u); return; }
    while (cuenta(disponibles)>=k-m) {
        int i=primero(disponibles);
        disponibles&=disponibles-1;
        B prox=disponibles&alcance[i];
        if (!m) prox&=bit(n-i)-1;
        if (cuenta(prox)<k-m-1) continue;
        int p=m*(m-1)/2;
        for (B v=u; v; v&=v-1) fila[p++]=complemento[primero(v)][i];
        if (queda(u|bit(i),p)) paso(m+1,u|bit(i),prox);
    }
}

int main(int argc, char **argv) {
    assert(argc==3);
    n=stoi(argv[1]);
    k=stoi(argv[2]);
    assert(2<=k && k<=7 && k<=n && n<=79);
    pares=k*(k-1)/2;
    for (int d=1; 3*d<n; ++d) for (int a=0; a+3*d<n; ++a) {
        B f=0;
        for (int z=0; z<4; ++z) f|=bit(a+d*z);
        for (int i=a; i<=a+3*d; i+=d) for (int j=i+d; j<=a+3*d; j+=d) {
            B p=f^bit(i)^bit(j);
            veto[i][j]|=p;
            veto[j][i]|=p;
            alcance[i]|=bit(j);
            auto &q=complemento[i][j];
            assert(q.r<6);
            q.mascara[q.r++]=p;
        }
    }
    paso(0,0,bit(n)-1);
    cerr<<casos<<" grupos, "<<nodos<<" nodos, "<<hojas<<" soluciones\n";
}
