#include <chrono>
#include <cmath>
#include <iomanip>
#include <random>
#include <cstdint>

// Dominio más pequeño, con prioridad ajustable a la distancia al centro.
struct Medida : Rellenar {
    using Rellenar::Rellenar;
    mt19937 gen;
    int factor=0, bono=0, forma=0;
    uint64_t corte=0;
    long double suma=0;
    long long hojas=0;
    // Comparar el prefijo común ya decidido en las dos lecturas desde el centro.
    int orientar(const Estado &s) const {
        int f[7]{},r[7]{},a=0,b=0;
        for(int i=(n-1)/2;i>=0;--i) {
            unsigned x=s.dom[i], y=s.dom[n-1-i];
            if(!has_single_bit(x) || !has_single_bit(y))return 0;
            for(int j=0;j<(2*i+1==n ? 1 : 2);++j) {
                int &u=f[countr_zero(x)],&v=r[countr_zero(y)];
                if(!u)u=++a;
                if(!v)v=++b;
                if(u!=v)return u-v;
                swap(x,y);
            }
        }
        return 0;
    }
    int elegir(const Estado &s,unsigned &vistos) const {
        int pos=-1, mejor=1000000;
        vistos=0;
        for(int i=0;i<n;++i) {
            int t=popcount(s.dom[i]);
            if(t==1){vistos|=s.dom[i];continue;}
            int f=abs(2*i+1-n);
            int coste=t*factor+f-bono*s.n[i];
            if(forma==1)coste-=factor*max(0,t-4)/2;
            if(coste<mejor){mejor=coste;pos=i;}
        }
        return pos;
    }
    void contar(Estado s,int inicio=-1,uint64_t num=1,unsigned den=1,bool sim=true) {
        ++nodos;
        suma+=static_cast<long double>(num)/den;
        if(!propagar(s,inicio))return;
        if(sim){
            int lado=orientar(s);
            if(lado>0)return;
            sim=lado==0;
        }
        unsigned vistos;
        int pos=elegir(s,vistos);
        if(pos<0) {
            ++hojas;
            if(n!=79 || k!=7)return;
            for(int i=0;i<n;++i)cout<<countr_zero(s.dom[i]);
            cout<<endl;
            exit(0);
        }
        unsigned todas=s.dom[pos], nuevas=todas & ~vistos;
        // El hijo que usa un nombre nuevo representa todas las etiquetas sin usar.
        if(num<corte*den) {
            int b=popcount(todas);
            int j=uniform_int_distribution<>(0,b-1)(gen);
            while(j--)todas&=todas-1;
            unsigned x=todas & -todas;
            if(x&nuevas){
                assert(nuevas==(((1u<<k)-1)&~vistos));
                x=nuevas & -nuevas;
                den*=popcount(nuevas);
            }
            s.dom[pos]=x;
            contar(s,pos,num*b,den,sim);
            return;
        }
        unsigned cand=(todas&vistos)|(nuevas&-nuevas);
        for(;cand;cand&=cand-1) {
            s.dom[pos]=cand & -cand;
            contar(s,pos,num,den,sim);
        }
    }
};

#ifndef REPARTIR
int main(int argc,char **v) {
    assert(argc==6);
    int n=stoi(v[1]),k=stoi(v[2]),rep=stoi(v[3]),seed=stoi(v[4]);
    uint64_t corte=stoull(v[5]);
    assert(k<=7 && rep>0 && corte<=10000000000000ULL);
    int a,b,f,sim;
    while(cin>>a>>b>>f>>sim) {
        assert(0<=a && a<=1000 && 0<=b && b<=1000);
        assert((f==0 || f==1) && (sim==0 || sim==1));
        Medida m(n,k);
        m.gen.seed(seed); m.factor=a; m.bono=b; m.forma=f; m.corte=corte;
        long double prom=0, v2=0, tope=0;
        auto t=chrono::steady_clock::now();
        for(int i=1;i<=rep;++i) {
            Estado s{};
            fill_n(s.dom,n,(1<<k)-1);
            m.suma=0;m.contar(s,-1,1,1,sim);
            long double cambio=m.suma-prom;
            prom+=cambio/i;
            v2+=cambio*(m.suma-prom);
            tope=max(tope,m.suma);
        }
        double dt=chrono::duration<double>(chrono::steady_clock::now()-t).count();
        cout<<setprecision(7)<<a<<' '<<b<<' '<<f<<' '<<sim<<' '<<prom<<' '<<sqrt(v2/rep/max(1,rep-1))
            <<' '<<m.nodos<<' '<<m.hojas<<' '<<dt<<' '<<dt/m.nodos*prom/86400<<' '<<tope/prom<<endl;
    }
    assert(cin.eof());
}
#endif
