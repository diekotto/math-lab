#include <array>
#include <bit>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#ifdef CRUCES
#include "cruces.h"
#endif

using namespace std;
#ifdef LONGITUD
constexpr int N = LONGITUD;
static_assert(4<=N && N<=79);
#elif defined(CONTROL_73)
constexpr int N = 73;
#elif defined(REPARTOS_77)
constexpr int N = 77;
#elif defined(PARIDAD_76)
constexpr int N = 76;
#else
constexpr int N = 79;
#endif
using Estado = array<unsigned, N>;
#if defined(CONTROL_73) || defined(CENTRAR)
constexpr bool porGrado = false;
#else
constexpr bool porGrado = true;
#endif
vector<array<int,3>> filas[N];
long long nodos;

// Si dos puntos tienen color x, los otros dos deben evitar x y diferir.
bool propagar(Estado &s, int nuevo) {
    int cola[N], fin=0;
    if (nuevo >= 0) cola[fin++] = nuevo;
    else for (int i=0; i<N; ++i) if (has_single_bit(s[i])) cola[fin++] = i;
    auto quitar = [&](int i, unsigned prohibidos) {
        unsigned antes = s[i];
        s[i] &= ~prohibidos;
        if (s[i] != antes && has_single_bit(s[i])) cola[fin++] = i;
        return s[i] != 0;
    };
    for (int h=0; h<fin; ++h) {
        int i=cola[h];
        unsigned x=s[i];
        for (auto [j,k,l] : filas[i]) {
            if (!s[j] || !s[k] || !s[l]) continue;
            if (s[j] == x) {
                if (!quitar(k,x) || !quitar(l,x)) return false;
                if (has_single_bit(s[k]) && !quitar(l,s[k])) return false;
                if (has_single_bit(s[l]) && !quitar(k,s[l])) return false;
            } else if (s[k] == s[l] && has_single_bit(s[k])) {
                if (!quitar(j,x | s[k])) return false;
            }
        }
    }
    return true;
}

bool completar(Estado s, int nuevo = -1) {
    ++nodos;
    if (!propagar(s,nuevo)) return false;
    int pos=-1, mejor=9;
    unsigned usados=0;
    for (int i=0; i<N; ++i) {
        int n=popcount(s[i]);
        if (n==1) usados |= s[i];
        if (n<=1) continue;
#ifdef CENTRAR
        n=16*n+abs(2*i+1-N);
#endif
        if (pos<0 || n<mejor || (porGrado && n==mejor && filas[i].size()>filas[pos].size())) {
            pos=i;
            mejor=n;
        }
    }
    if (pos<0) {
        for (unsigned x : s) cout << (x ? char('0'+countr_zero(x)) : '-');
        cout << endl;
#ifdef ENUMERAR
        return false;
#else
        return N!=77 && N!=76;
#endif
    }
    // Los colores nuevos del mismo dominio inicial son intercambiables.
#ifdef CRUCES
    usados=127; // Cada posición puede tener un dominio inicial diferente.
#endif
    unsigned nuevos=s[pos] & ~usados;
    unsigned candidatos=(s[pos] & usados) | (nuevos & -nuevos);
    for (unsigned colores=candidatos; colores; colores &= colores-1) {
        s[pos]=colores & -colores;
        if (completar(s,pos)) return true;
    }
    return false;
}

int main(int argc, char **argv) {
    assert(argc==2 || argc==3);
#ifndef CRUCES
    int paleta=argc==3 ? stoi(argv[2]) : 7;
    assert(paleta==7 || paleta==8);
#endif
    int total=0;
    for (int a=0; a<N; ++a) for (int b=a+3; b<N; b+=3) {
        array<int,4> f{a,(2*a+b)/3,(a+2*b)/3,b};
        for (int i : f) for (int j : f) if (j!=i) {
            array<int,3> otros{j};
            int p=1;
            for (int k : f) if (k!=i && k!=j) otros[p++]=k;
            filas[i].push_back(otros);
        }
        ++total;
    }
    constexpr int pasos=(N-1)/3;
    assert(total==N*pasos-3*pasos*(pasos+1)/2);
    ifstream in(argv[1]);
#ifdef CRUCES
    return cruzar(in,argc==3 ? stoi(argv[2]) : 79,nodos,[](Estado s){ return completar(s); });
#else
    string linea;
    int casos=0;
    while (in >> linea) {
        assert(linea.size()==N);
        Estado inicial;
#ifdef REPARTOS_77
        assert(linea.find_first_not_of("AB")==string::npos ||
               linea.find_first_not_of("CD")==string::npos ||
               linea.find_first_not_of("EF")==string::npos);
        for (int i=0; i<N; ++i) {
            char c=linea[i];
            inicial[i]=c=='A' ? 7u : c=='B' ? 120u : c=='C' ? 3u : c=='D' ? 124u : c=='E' ? 1u : 126u;
        }
#else
        bool grupos=linea.find_first_of("AB")!=string::npos;
        for (int i=0; i<N; ++i) {
            char c=linea[i];
            if (c=='-') {
                inicial[i]=0; // Punto omitido. Sus filas no participan.
                continue;
            }
            if (grupos) {
                assert(c=='A' || c=='B' || (paleta==8 && c=='7'));
                inicial[i]=c=='A' ? 7u : c=='B' ? 120u : 128u;
                continue;
            }
            assert(c=='.' || ('0'<=c && c<'0'+paleta));
            inicial[i]=c=='.' ? (1u << paleta)-1 : 1u << (c-'0');
        }
#endif
        if (completar(inicial)) return 0;
        ++casos;
    }
    assert(in.eof() && casos);
#ifdef ENUMERAR
    cerr << casos << " plantillas, " << nodos << " nodos" << endl;
#else
    if (N==77 || N==76) cerr << casos << " plantillas, " << nodos << " nodos" << endl;
    else cout << casos << " plantillas sin solución, " << nodos << " nodos" << endl;
#endif
#endif
}
