#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>

// Un nombre de cada lista y uno común. El control de 78 deja sin usar el último punto.
template<typename Resolver>
int cruzar(std::istream &in, int n, const long long &nodos, Resolver resolver) {
    std::vector<std::string> listas;
    std::string w;
    assert(n==78 || n==79);
    while (in>>w) {
        assert(int(w.size())==n && w.find_first_not_of("0123456")==std::string::npos);
        listas.push_back(w);
    }
    assert(in.eof() && !listas.empty());
    long long casos=0;
    for (size_t i=0; i<listas.size(); ++i)
        for (size_t j=i; j<listas.size(); ++j)
            for (int dir=0; dir<2; ++dir) {
                std::string v=listas[j];
                if (dir) std::reverse(v.begin(),v.end());
                std::string p="0123456";
                do {
                    for (int c=0; c<7; ++c) {
                        std::array<unsigned,79> dom{};
                        for (int h=0; h<n; ++h)
                            dom[h]=(1u<<(listas[i][h]-'0')) | (1u<<(p[v[h]-'0']-'0')) | (1u<<c);
                        ++casos;
                        if (resolver(dom)) {
                            std::cerr<<i+1<<" "<<j+1<<" "<<dir<<" "<<p<<" "<<c<<std::endl;
                            return 0;
                        }
                    }
                } while (std::next_permutation(p.begin(),p.end()));
            }
    std::cout<<casos<<" cruces sin solución, "<<nodos<<" nodos"<<std::endl;
    return 0;
}
