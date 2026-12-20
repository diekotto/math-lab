#pragma once
#include <array>
#include <bit>
#include <cassert>
#include <string>
#include <vector>

struct Huecos {
    using Terna = std::array<int,3>;
    using Fila = std::array<int,4>;
    int n, paso;
    unsigned todos;
    std::vector<Fila> fuera;
    std::vector<Terna> cruces[7], bloqueo[7], fin[7];
    long long consultas=0, aciertos=0;

    Huecos(int n,int paso,int k): n(n),paso(paso),todos((1u<<k)-1) {
        assert(n>0 && n<=7*paso && k>=3 && k<=8);
        for (int d=1; 3*d<n; ++d) for (int a=0; a+3*d<n; ++a) {
            Fila f{a,a+d,a+2*d,a+3*d}, resto{};
            int m=0, h=-1;
            for (int i:f) {
                if (i%paso) resto[m++]=i;
                else h=i/paso;
            }
            if (m==4) fuera.push_back(f);
            else if (!m) fin[h].push_back({a,a+d,a+2*d});
            else {
                assert(m==3);
                cruces[h].push_back({resto[0],resto[1],resto[2]});
            }
        }
    }

    static unsigned conjunto(const std::string &w,Terna f) {
        unsigned m=0;
        for (int i:f) m|=1u<<(w[i]-'0');
        return m;
    }

    unsigned prohibidos(const std::string &w,Terna f) const {
        unsigned m=conjunto(w,f);
        if (std::has_single_bit(m)) return todos;
        return std::popcount(m)==2 ? m : 0;
    }

    unsigned dominio(const std::string &w,int h) {
        // Guardamos ternas, nunca los colores de la consulta anterior.
        ++consultas;
        unsigned veto=0;
        for (auto f:bloqueo[h]) veto|=prohibidos(w,f);
        if (veto==todos) { ++aciertos; return 0; }
        std::vector<Terna> causa;
        veto=0;
        for (auto f:cruces[h]) {
            unsigned m=prohibidos(w,f);
            if (!(m & ~veto)) continue;
            if (m==todos) causa.clear();
            causa.push_back(f);
            veto|=m;
            if (veto==todos) {
                bloqueo[h].swap(causa);
                return 0;
            }
        }
        return todos & ~veto;
    }

    bool completar(std::string &w,const unsigned *dom,int h=0) const {
        int i=h*paso;
        if (i>=n) return true;
        unsigned opciones=dom[h];
        for (auto f:fin[h]) opciones &= ~prohibidos(w,f);
        for (;opciones;opciones&=opciones-1) {
            w[i]='0'+std::countr_zero(opciones);
            if (completar(w,dom,h+1)) return true;
        }
        w[i]='.';
        return false;
    }
};
