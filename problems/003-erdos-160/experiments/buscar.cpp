#include "huecos.h"
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#ifdef TRAMOS
#include <unordered_set>
#endif
#include <vector>

using namespace std;
using U = uint64_t;
#if defined(COBERTURA)
constexpr int N = COBERTURA;
static_assert(N==53 || N==76 || N==77 || N==78 || N==79 || N==80);
#elif defined(CONTROL_78)
constexpr int N = 78;
#else
constexpr int N = 79;
#endif
constexpr int K = N==53 ? 6 : 7, saltos=(N-1)/3, total=saltos*N - 3*saltos*(saltos+1)/2;
using Fila = array<int, 4>;
struct Vecinos { int b, c, d, fila; };
vector<Fila> filas;
vector<Vecinos> incide[N];
vector<array<int,3>> comun[N];
// La marca puede estar entre los vecinos pero nunca es un color de destino.
U tabla[K+1][K+1][K+1], cambio[K][K][K+1][K+1];
#ifdef SESGO
U sesgo[K][K][K], ajuste[K][K][K][K];
int peso31, peso22;
#endif
U semilla;
int longitud=0, pares=0;
int plazo=5, intervalo=10;
int omitido=-1, otro=-1;
bool marca=false;
bool libre=false;
Huecos huecos(N,13,K);
string columna, inicial;
int basePeso[total]{};
#ifdef TRAMOS
unordered_set<string> centros;
#endif
#ifdef REPLICA
constexpr bool replica=true;
#else
constexpr bool replica=false;
#endif
#ifdef PAREJAS
constexpr bool contarPares=true;
#else
constexpr bool contarPares=false;
#endif

int espejo(int i) { return i < longitud ? longitud-1-i : i; }
int permuta(int c) { return c && c<=2*pares ? 1+((c-1)^1) : c; }

int azar(int n) {
    semilla ^= semilla << 13;
    semilla ^= semilla >> 7;
    semilla ^= semilla << 17;
    return (replica ? semilla : semilla >> 16) % n;
}

#if defined(FOCO) && !defined(IMPULSO)
#error "FOCO necesita las filas marcadas de IMPULSO"
#endif
#ifdef IMPULSO
constexpr int bits=9, pesoMaximo=3;
#else
constexpr int bits=8, pesoMaximo=2;
#endif
constexpr U mascara=(U(1)<<bits)-1;
static_assert(bits*K<64);
int coste(U v, int c) { return (v >> (bits*c)) & mascara; }
U unidad(int c) { return U(1) << (bits*c); }
int bit(int x) { return 1 << x; }

void preparar() {
    for (int d = 1; 3*d < N; ++d)
        for (int i = 0; i + 3*d < N; ++i) {
            Fila f{i, i+d, i+2*d, i+3*d};
#ifdef FILA_CUATRO
            assert(marca && omitido==3 && N==79);
            if (find(f.begin(),f.end(),omitido)!=f.end() && (i!=2 || d!=1)) continue;
#else
            if (!marca && find(f.begin(),f.end(),omitido)!=f.end()) continue;
#endif
            if (otro>=0 && find(f.begin(),f.end(),otro)!=f.end()) continue;
            if (libre && i%13==0 && d%13==0) continue;
            for (int j = 0; j < 4; ++j) {
                incide[f[j]].push_back({f[(j+1)%4], f[(j+2)%4], f[(j+3)%4], int(filas.size())});
                for (int h=j+1; h<4; ++h) if (f[h]==espejo(f[j])) {
                    array<int,3> otros{int(filas.size())};
                    int p=1;
                    for (int v : f) if (v!=f[j] && v!=f[h]) otros[p++]=v;
                    comun[f[j]].push_back(otros);
                }
            }
            filas.push_back(f);
        }
    int limite=1+pesoMaximo;
#ifdef SESGO
    limite+=max(peso31,peso22);
#endif
    for (auto &v : incide) assert(v.size()*limite <= mascara);
    int colores=K+marca;
    for (int a=0; a<colores; ++a) for (int b=0; b<colores; ++b) for (int c=0; c<colores; ++c)
        for (int x=0; x<K; ++x)
            if (popcount(unsigned(bit(a)|bit(b)|bit(c)|bit(x))) < 3) {
                tabla[a][b][c] |= unidad(x);
#ifdef SESGO
                bool par=(a==b && c==x)||(a==c && b==x)||(a==x && b==c);
                sesgo[a][b][c] |= unidad(x)*(par ? peso22 : peso31);
#endif
            }
    for (int a=0; a<K; ++a) for (int x=0; x<K; ++x)
        for (int b=0; b<colores; ++b) for (int c=0; c<colores; ++c) {
            cambio[a][x][b][c] = tabla[x][b][c] - tabla[a][b][c];
#ifdef SESGO
            ajuste[a][x][b][c] = sesgo[x][b][c] - sesgo[a][b][c];
#endif
        }
}

struct Busqueda {
#ifdef FRECUENCIA
    int veces[K]{};
#endif
    int w[N], tabu[N][K]{}, fallos = 0, mejor = total+1;
    U puntos[N]{}, extra[N]{}, parejas[N]{};
    int peso[total]{};
    string lista;

#ifdef IMPULSO
    using Marcas = array<U,(total+63)/64>;
    Marcas rotas{}, cargadas{};

#ifdef FOCO
    int pendiente() const {
        int n=azar(fallos);
        for (size_t j=0; j<rotas.size(); ++j) {
            U u=rotas[j];
            int t=popcount(u);
            if (n<t) {
                while (n--) u&=u-1;
                return j*64+countr_zero(u);
            }
            n-=t;
        }
        abort();
    }
#endif

    void ajustar(bool subir) {
        const auto &conjunto=subir ? rotas : cargadas;
        for (size_t p=0; p<conjunto.size(); ++p) {
            for (U v=conjunto[p]; v; v&=v-1) {
                int j=64*p+countr_zero(v);
                if (subir && peso[j]==pesoMaximo) continue;
                int delta=subir ? 1 : -1;
                peso[j]+=delta;
                assert(peso[j]>=0);
                U marca=U(1)<<(j%64);
                if (peso[j]) cargadas[p]|=marca;
                else cargadas[p]&=~marca;
                auto [a,b,c,d]=filas[j];
                extra[a]+=tabla[w[b]][w[c]][w[d]]*delta;
                extra[b]+=tabla[w[a]][w[c]][w[d]]*delta;
                extra[c]+=tabla[w[a]][w[b]][w[d]]*delta;
                extra[d]+=tabla[w[a]][w[b]][w[c]]*delta;
            }
        }
    }
#endif

    int recargo(int j) const { return replica ? int(peso[j]>0) : peso[j]; }

    bool mala(Fila f) const {
        int mask = 0;
        for (int i : f) mask |= bit(w[i]);
        return popcount(unsigned(mask)) < 3;
    }

    void recalcular(bool penalizar) {
#ifdef FRECUENCIA
        for (int x=0; x<K; ++x) assert(veces[x]==count(w,w+N,x));
#endif
        int suma = 0;
        for (int j=0; j<int(filas.size()); ++j) {
            bool fallo = mala(filas[j]);
            suma += fallo;
#ifdef IMPULSO
            U marca=U(1)<<(j%64);
            if (fallos) assert(bool(rotas[j/64]&marca)==fallo);
            if (fallo) rotas[j/64]|=marca;
            else rotas[j/64]&=~marca;
#endif
            if (penalizar) {
                if (replica && peso[j]==2) peso[j]=1;
                else peso[j] = fallo ? 2 : max(basePeso[j], peso[j]-1);
            }
        }
        for (int i=0; i<N; ++i) {
            U p=0, e=0, q=0;
            for (auto [b,c,d,j] : incide[i]) {
                U t = tabla[w[b]][w[c]][w[d]];
                p += t;
                e += t*recargo(j);
#ifdef SESGO
                e += sesgo[w[b]][w[c]][w[d]];
#endif
                if constexpr (contarPares) q+=unidad(w[b])+unidad(w[c])+unidad(w[d]);
            }
            if (fallos) {
                assert(p == puntos[i]);
                if (!penalizar) assert(e == extra[i]);
                if constexpr (contarPares) assert(q == parejas[i]);
            }
            puntos[i] = p;
            extra[i] = e;
            if constexpr (contarPares) parejas[i]=q;
        }
        assert(!fallos || fallos == suma);
        fallos = suma;
    }

#if defined(ANTICIPAR) && !defined(ALTERNATIVAS)
#error "ANTICIPAR necesita el desempate ALTERNATIVAS"
#endif
#ifdef ALTERNATIVAS
    int opcionesTras(int i,int x,int t) const {
#ifdef ANTICIPAR
        constexpr bool anticipar=true;
#else
        constexpr bool anticipar=false;
#endif
        static_assert(ALTERNATIVAS==1 || ALTERNATIVAS==2);
        U p[N];
        copy_n(puntos,N,p);
        auto &delta=cambio[w[i]][x];
        for(auto [b,c,d,j] : incide[i]) {
            p[b]+=delta[w[c]][w[d]];
            p[c]+=delta[w[b]][w[d]];
            p[d]+=delta[w[b]][w[c]];
        }
        // Contar otros colores con menos de ALTERNATIVAS fallos locales.
        constexpr U unos=((U(1)<<(bits*K))-1)/mascara, altos=unos<<(bits-1);
        int n=0, ganancia=0;
        int primer=coste(p[i],x)-coste(p[i],w[i]);
        if(anticipar && fallos+primer==0) return 1024*total;
        for(int j=0;j<N;++j) {
            if((anticipar && j==i) || j==omitido || j==otro) continue;
            U libres=~((p[j]|altos)-unos*ALTERNATIVAS)&altos;
            n+=popcount(libres & ~(unidad(j==i ? x : w[j])<<(bits-1)));
            if(!anticipar) continue;
            // Solo interesan las mejoras estrictas respecto al mejor segundo cambio.
            int local=coste(p[j],w[j]);
            if(local<=ganancia) continue;
            U mejores=~((p[j]|altos)-unos*(local-ganancia))&altos;
            while(mejores) {
                int y=countr_zero(mejores)/bits;
                mejores&=mejores-1;
                if(tabu[j][y]<=t+1) ganancia=max(ganancia,local-coste(p[j],y));
            }
        }
#ifdef AUDITAR
        int directo=0, exacto=0;
        for(int j=0;j<N;++j) {
            if((anticipar && j==i) || j==omitido || j==otro) continue;
            auto leer=[&](int v){return v==i ? x : w[v];};
            int q[K]{};
            for(int y=0;y<K;++y)
                for(auto [a,b,c,h]:incide[j])
                    q[y]+=popcount(unsigned(bit(y)|bit(leer(a))|bit(leer(b))|bit(leer(c))))<3;
            for(int y=0;y<K;++y) if(y!=leer(j)) {
                directo+=q[y]<ALTERNATIVAS;
                if(anticipar && tabu[j][y]<=t+1) exacto=max(exacto,q[w[j]]-q[y]);
            }
        }
        assert(directo==n && exacto==ganancia);
#endif
        static_assert(N*K<1024);
        return anticipar ? (ganancia-primer)*1024+n : n;
    }

    int elegir(const int *ops,int n,int t) const {
        if(n==1) return ops[0];
        int mejorO=-1024*total, nMejor=0, m=0;
        for(int u=0;u<n;++u) {
            int v=ops[u];
            int puntosO=opcionesTras(v/K,v%K,t);
            if(puntosO<mejorO) continue;
            if(puntosO>mejorO) { mejorO=puntosO; nMejor=0; }
            if(!azar(++nMejor)) m=v;
        }
        return m;
    }
#endif

    void cambiar(int i, int x) {
        int a = w[i];
#ifdef FRECUENCIA
        --veces[a];
        ++veces[x];
#endif
        fallos += coste(puntos[i],x) - coste(puntos[i],a);
        auto &delta = cambio[a][x];
        for (auto [b,c,d,j] : incide[i]) {
            U db = delta[w[c]][w[d]], dc = delta[w[b]][w[d]], dd = delta[w[b]][w[c]];
#ifdef IMPULSO
            U r=tabla[w[b]][w[c]][w[d]];
            if (coste(r,x)!=coste(r,a)) rotas[j/64]^=U(1)<<(j%64);
#endif
            puntos[b] += db; puntos[c] += dc; puntos[d] += dd;
#ifdef SESGO
            auto &margen=ajuste[a][x];
            extra[b]+=margen[w[c]][w[d]];
            extra[c]+=margen[w[b]][w[d]];
            extra[d]+=margen[w[b]][w[c]];
#endif
            if constexpr (contarPares) {
                U cambioPar=unidad(x)-unidad(a);
                parejas[b]+=cambioPar; parejas[c]+=cambioPar; parejas[d]+=cambioPar;
            }
            if (peso[j]) {
                extra[b] += db*recargo(j); extra[c] += dc*recargo(j); extra[d] += dd*recargo(j);
            }
        }
        w[i] = x;
    }

    // Durante esta recursión los costes de cruce solo dependen del exterior.
    void completar(int h,int cota,const int *minimos) {
        if (cota>=mejor) return;
        int i=h*13;
        if (i>=N) {
            mejor=cota;
            lista.clear();
            for (int c:w) lista+=char('0'+c);
            return;
        }
        int antes=w[i];
        for (int c=0;c<K;++c) {
            int m=cota+coste(puntos[i],c)-minimos[h];
            if (m>=mejor) continue;
            for (auto [x,y,z]:huecos.fin[h]) m+=coste(tabla[w[x]][w[y]][w[z]],c);
            w[i]=c;
            completar(h+1,m,minimos);
        }
        w[i]=antes;
    }

    void optimizarColumna() {
        int cruces=0, minimos[7], ajuste=0;
        for (int i=0;i<N;i+=13) {
            U p=puntos[i]+extra[i];
            int x=w[i], m=coste(puntos[i],x);
            for (int j=0;j<K;++j) {
                if (coste(p,j)<coste(p,x)) x=j;
                m=min(m,coste(puntos[i],j));
            }
            if (x!=w[i]) cambiar(i,x);
            cruces+=coste(puntos[i],x);
            minimos[i/13]=m;
            ajuste+=m-coste(puntos[i],x);
        }
        if (fallos==cruces) {
            string candidata;
            for (int c:w) candidata+=char('0'+c);
            unsigned dom[7]{};
            for (int i=0;i<N;i+=13) {
                dom[i/13]=huecos.dominio(candidata,i/13);
                assert(bool(dom[i/13])==!minimos[i/13]);
            }
            if (huecos.completar(candidata,dom)) {
                mejor=0;
                lista=candidata;
                return;
            }
        }
        if (fallos+ajuste<mejor) completar(0,fallos+ajuste,minimos);
    }

    // Si todos los fallos tocan un extremo, quitarlo y completar por el otro.
    bool desplazar(int lado) {
        int fuera = lado==1 ? N : -1;
        U bloqueos=0;
        for (int d=1; d<=saltos; ++d)
            bloqueos += tabla[w[fuera-lado*d]][w[fuera-2*lado*d]][w[fuera-3*lado*d]];
        for (int x=0; x<K; ++x) if (coste(bloqueos,x)==0) {
            lista.clear();
            if (lado<0) lista += char('0'+x);
            for (int i=(lado>0); i<N-(lado<0); ++i) lista += char('0'+w[i]);
            if (lado>0) lista += char('0'+x);
            mejor=0;
            return true;
        }
        return false;
    }

    void extremos() {
        if (libre) return optimizarColumna();
        if (!columna.empty() || omitido==0 || omitido==N-1) {
            if (fallos>=mejor) return;
            mejor=fallos;
            lista.clear();
            for (int c:w) lista += char('0'+c);
            return;
        }
        bool juntos = (N-1)%3==0 && (marca || (omitido!=saltos && omitido!=2*saltos));
        int a=w[0], b=w[N-1], u=w[saltos], v=w[2*saltos];
#ifndef SIN_DESPLAZAR
        if (omitido<0 && fallos && fallos==coste(puntos[0],a) && desplazar(1)) return;
        if (omitido<0 && fallos && fallos==coste(puntos[N-1],b) && desplazar(-1)) return;
#endif
        U izq = puntos[0], der = puntos[N-1];
        if (juntos) { izq -= tabla[u][v][b]; der -= tabla[a][u][v]; }
        int centro = fallos - coste(izq,a) - coste(puntos[N-1],b);
        if (centro >= mejor) return;
        for (int x=0; x<K; ++x) for (int y=0; y<K; ++y) {
            int f = centro + coste(izq,x) + coste(der,y);
            if (juntos) f += coste(tabla[x][u][v],y);
            if (f >= mejor) continue;
            mejor = f;
            lista.clear();
            for (int c : w) lista += char('0'+c);
            lista[0] = char('0'+x);
            lista[N-1] = char('0'+y);
        }
    }

#ifdef INTERCAMBIO
    int intercambio(int i, int t, int &minimo) {
        int correccion[N]{}, a=w[i];
        // Al permutar dos puntos, las filas comunes conservan su multiconjunto de colores.
        for (auto [b,c,d,f] : incide[i]) {
            if (popcount(unsigned(bit(a)|bit(w[b])|bit(w[c])|bit(w[d])))!=3) continue;
            int k=1+recargo(f);
            correccion[b]+=k*(1+(w[c]==w[d]));
            correccion[c]+=k*(1+(w[d]==w[b]));
            correccion[d]+=k*(1+(w[b]==w[c]));
        }
        int elegidos[N], n=0;
        U p=puntos[i]+extra[i];
        for (int j=0; j<N; ++j) {
            int b=w[j];
            if (a==b || tabu[i][b]>t || tabu[j][a]>t || !correccion[j]) continue;
            U q=puntos[j]+extra[j];
            int delta=coste(p,b)-coste(p,a)+coste(q,a)-coste(q,b)-correccion[j];
            if (delta>minimo) continue;
            if (delta<minimo) { minimo=delta; n=0; }
            elegidos[n++]=j;
        }
        return n ? elegidos[azar(n)] : -1;
    }
#endif

#ifdef COMPONENTE
    int grupo(int raiz, int b, int t, int *orden, int &minimo) {
        int a=w[raiz], par=a^b;
        bool visto[N]{};
        orden[0]=raiz;
        visto[raiz]=true;
        int n=1;
        for (int u=0; u<n; ++u) {
            int i=orden[u], opuesto=w[i]^par;
            if (tabu[i][opuesto]>t) return 0;
            auto incluir=[&](int j) {
                if (w[j]==opuesto && !visto[j]) {
                    visto[j]=true;
                    orden[n++]=j;
                }
            };
            for (auto [x,y,z,f] : incide[i]) {
                int p=w[x], q=w[y], r=w[z];
                if (q==r && q!=a && q!=b) incluir(x);
                if (p==r && p!=a && p!=b) incluir(y);
                if (p==q && p!=a && p!=b) incluir(z);
            }
            if (n>4) return 0;
        }
        if (n==1) return 0;
        // Al sumar los cambios sucesivos se cancelan los estados intermedios de cada fila.
        int delta=0;
        for (int u=0; u<n; ++u) {
            int i=orden[u], opuesto=w[i]^par;
            for (auto [x,y,z,f] : incide[i]) {
                U h=tabla[w[x]][w[y]][w[z]];
                delta+=(coste(h,opuesto)-coste(h,w[i]))*(1+recargo(f));
            }
            w[i]=opuesto;
        }
#ifdef AUDITAR
        int diferencia=0;
        for (int f=0; f<total; ++f) diferencia+=mala(filas[f])*(1+recargo(f));
#endif
        for (int u=0; u<n; ++u) w[orden[u]]^=par;
#ifdef AUDITAR
        for (int f=0; f<total; ++f) diferencia-=mala(filas[f])*(1+recargo(f));
        assert(diferencia==delta);
#endif
        if (delta>minimo) return 0;
        minimo=delta;
        return n;
    }
#endif

    int reflejado(int i, int j, int x) const {
        int y=permuta(x);
        U q=puntos[j]+extra[j];
        int delta=coste(q,y)-coste(q,w[j]);
        for (auto [r,b,c] : comun[i]) {
            U a0=tabla[w[b]][w[c]][w[i]], a1=tabla[w[b]][w[c]][x];
            delta += (1+recargo(r))*(coste(a1,y)+coste(a0,w[j])-coste(a1,w[j])-coste(a0,y));
        }
        return delta;
    }

#ifdef DESLIZAR
    void deslizar() {
        static_assert(0 < DESLIZAR && DESLIZAR < N);
        int salto=1+azar(DESLIZAR), a=0, b=0;
        for (int i=0; i<salto; ++i) {
            a+=coste(puntos[i],w[i]);
            b+=coste(puntos[N-1-i],w[N-1-i]);
        }
        if (b>a || (a==b && azar(2))) reverse(w,w+N);
        for (int i=0; i<N-salto; ++i) w[i]=w[i+salto];
        for (int i=N-salto; i<N; ++i) {
            U bloqueos=0;
            for (int d=1; 3*d<=i; ++d)
                bloqueos+=tabla[w[i-d]][w[i-2*d]][w[i-3*d]];
            int mejores[K], n=0, minimo=N;
            for (int c=0; c<K; ++c) {
                int f=coste(bloqueos,c);
                if (f<minimo) { minimo=f; n=0; }
                if (f==minimo) mejores[n++]=c;
            }
            w[i]=mejores[azar(n)];
        }
        for (auto &v : tabu) fill_n(v,K,0);
        copy_n(basePeso,total,peso);
#ifdef IMPULSO
        cargadas.fill(0);
#endif
        fallos=0;
        recalcular(false);
        extremos();
    }
#endif

    template<bool simetria>
    void buscar(int pasos, bool global, int periodo) {
#ifdef TRAMOS
        U origen=semilla;
        assert(N==79 && !libre && (omitido<26 || omitido>=53));
#endif
        for (int i=0; i<N; ++i)
            w[i]=inicial.empty() || inicial[i]=='.' ? azar(K) : inicial[i]-'0';
        if (marca) w[omitido]=K;
        for (size_t j=0; j<columna.size(); ++j) w[13*j]=columna[j]-'0';
        for (int i=0; i<longitud; ++i) {
            if (i==espejo(i)) w[i]=0;
            if (i>espejo(i)) w[i]=permuta(w[espejo(i)]);
        }
#ifdef FRECUENCIA
        for (int x:w) ++veces[x];
#endif
        if constexpr (contarPares) copy_n(basePeso,total,peso);
        recalcular(false);
        extremos();
#ifdef DESLIZAR
        assert(!simetria && !libre && columna.empty() && inicial.empty() && omitido<0);
        int ultimo=0;
#endif
        for (int t=1; t<=pasos && mejor; ++t) {
#ifdef DESLIZAR
            if (t-ultimo>=periodo) {
                deslizar();
                if (!mejor) break;
                ultimo=t;
            }
#endif
#ifdef IMPULSO
            if (t%periodo == 0) ajustar(false);
#else
            if (t%periodo == 0) recalcular(true);
#endif
#ifdef AUDITAR
            recalcular(false);
#else
            if (t%8192 == 0) recalcular(false);
#endif
            int opciones[N*K], n=0, minimo=1000, desempate=0;
#ifdef FOCO
            static_assert(FOCO>0 && FOCO<=100);
            int foco=azar(100)<FOCO ? pendiente() : -1;
#else
            constexpr int foco=-1;
#endif
            bool todas = global;
#ifdef INTERVALO_GLOBAL
            static_assert(INTERVALO_GLOBAL>0);
            todas = todas || t%INTERVALO_GLOBAL==0;
#endif
            for (int u=0; u<(foco<0 ? N : 4); ++u) {
                int i=foco<0 ? u : filas[foco][u];
                if (i==omitido || i==otro || ((libre || !columna.empty()) && i%13==0)) continue;
                int j=simetria ? espejo(i) : i;
                if (simetria && i<longitud && i>=j) continue;
                U p = puntos[i] + extra[i];
                int antes = coste(p,w[i]);
                if (!todas && antes == 0 && (i==j || !coste(puntos[j],w[j]))) continue;
                // El bit alto de cada campo marca los costes que aún pueden empatar.
                constexpr U unos=((U(1)<<(bits*K))-1)/mascara, altos=unos<<(bits-1);
                U candidatos=altos;
                if (!simetria && antes+minimo < int(mascara/2)) {
                    if (antes+minimo < 0) continue;
                    candidatos = ~((p|altos) - unos*(antes+minimo+1)) & ~p & altos;
                }
                candidatos &= ~(unidad(w[i]) << (bits-1));
                if (foco>=0) {
                    int cuenta=0;
                    for (int j:filas[foco]) {
                        cuenta+=w[j]==w[i];
                        candidatos &= ~(unidad(w[j]) << (bits-1));
                    }
                    if (cuenta==1) continue;
                }
                while (candidatos) {
                    int c=countr_zero(candidatos)/bits;
                    candidatos &= candidatos-1;
#ifdef ASPIRACION
                    int cambio = coste(puntos[i],c)-coste(puntos[i],w[i]);
                    int delta = coste(p,c)-antes;
                    if (tabu[i][c]>t && fallos+cambio>=mejor) delta+=500;
#else
                    int delta = coste(p,c) - antes + (tabu[i][c] > t ? 500 : 0);
#endif
                    if (simetria && i!=j) delta += reflejado(i,j,c);
                    if (delta > minimo) continue;
#ifdef ASPIRACION
                    int criterio=cambio;
#elif defined(FRECUENCIA)
                    static_assert(1<=FRECUENCIA && FRECUENCIA<=6);
                    int a=veces[w[i]], b=veces[c], d=b-a+1;
                    int criterio=array{d,-d,b,-b,-a,a}[FRECUENCIA-1];
#else
                    int criterio=0;
                    if constexpr (contarPares && !simetria)
                        criterio=coste(parejas[i],c)-coste(parejas[i],w[i]);
#endif
                    if (delta==minimo && criterio>desempate) continue;
                    if (delta<minimo || criterio<desempate) {
                        minimo=delta; desempate=criterio; n=0;
                    }
                    opciones[n++] = i*K+c;
                }
            }
            assert(n);
#ifdef ALTERNATIVAS
            int m=elegir(opciones,n,t), i=m/K;
#else
            int m = opciones[azar(n)], i = m/K;
#endif
#ifdef DESVIO
            static_assert(DESVIO>0 && DESVIO<=1000);
            assert(!simetria && !libre && columna.empty() && (omitido<0 || marca));
            if (foco<0 && minimo>=0 && minimo<499 && azar(1000)<DESVIO) {
                int alternativas=0;
                for (int z=0; z<N; ++z) {
                    if (z==omitido) continue;
                    int x=w[z];
                    U p=puntos[z]+extra[z];
                    int antes=coste(p,x);
                    if (!todas && !antes) continue;
                    for (int y=0; y<K; ++y)
                        if (y!=x && tabu[z][y]<=t && coste(p,y)-antes==minimo+1)
                            if (!azar(++alternativas)) m=z*K+y;
                }
                i=m/K;
            }
#endif
#ifdef INTERCAMBIO
            assert(!simetria && !libre && columna.empty() && omitido<0 && !global);
            int j=minimo>=0 && !azar(INTERCAMBIO) ? intercambio(i,t,minimo) : -1;
#ifdef AUDITAR_INTERCAMBIO
            if (j>=0) {
                int diferencia=0;
                for (int f=0; f<total; ++f) {
                    bool antes=mala(filas[f]);
                    swap(w[i],w[j]);
                    diferencia+=(mala(filas[f])-antes)*(1+recargo(f));
                    swap(w[i],w[j]);
                }
                assert(diferencia==minimo);
            }
#endif
#endif
#ifdef COMPONENTE
            int elegidos[N], ncomp=0, par=w[i]^(m%K);
            if (minimo>=0 && fallos<=8 && !azar(COMPONENTE))
                ncomp=grupo(i,m%K,t,elegidos,minimo);
#endif
#ifdef IMPULSO
            if (minimo>0) ajustar(true);
#endif
#ifdef COMPONENTE
            if (ncomp) {
                for (int u=0; u<ncomp; ++u) {
                    int z=elegidos[u];
                    tabu[z][w[z]]=t+plazo+azar(intervalo);
                    cambiar(z,w[z]^par);
                }
            } else
#endif
            {
                tabu[i][w[i]] = t+plazo+azar(intervalo);
#ifdef INTERCAMBIO
                if (j>=0) {
                    int a=w[i];
                    tabu[j][w[j]]=t+plazo+azar(intervalo);
                    cambiar(i,w[j]);
                    cambiar(j,a);
                } else
#endif
                cambiar(i,m%K);
            }
            if (simetria && i!=espejo(i)) cambiar(espejo(i),permuta(m%K));
#if defined(TRAMOS) || defined(DESLIZAR)
            int anterior=mejor;
#endif
            extremos();
#ifdef RESCATAR
            if (fallos<=RESCATAR) {
                char p[N+1];
                for (int h=0; h<N; ++h) p[h]='0'+w[h];
                p[N]='\n';
                clog.write(p,N+1);
            }
#endif
#ifdef DESLIZAR
            if (mejor<anterior) ultimo=t;
#endif
#ifdef TRAMOS
            if (fallos<=4 || (mejor<anterior && mejor<=4)) {
                string centro;
                for (int j=26; j<53; ++j) centro+=char('0'+w[j]);
                if (centros.insert(centro).second)
                    cerr << centro << ' ' << origen << ' ' << t << '\n';
            }
#endif
        }
    }
};

#ifdef MEZCLAR
#include "mezclar.h"
#endif

int main(int argc, char **argv) {
#ifdef MEZCLAR
    return mezclar(argc,argv);
#endif
#if defined(ASPIRACION) && (!defined(IMPULSO) || defined(PAREJAS))
#error "ASPIRACION requiere IMPULSO y desempata por fallos sin recargos"
#endif
#if (defined(COMPONENTE)+defined(SESGO)+defined(INTERCAMBIO)+defined(ASPIRACION)) > 1
#error "Elegir una sola variante de movimiento o coste"
#endif
#if defined(FRECUENCIA) && (defined(DESLIZAR) || defined(ASPIRACION) || defined(PAREJAS))
#error "FRECUENCIA requiere cambios puntuales y un único desempate"
#endif
#ifdef SESGO
    assert(argc==12);
    peso22=stoi(argv[--argc]);
    peso31=stoi(argv[--argc]);
    assert(0<=peso22 && peso22<=2 && 0<=peso31 && peso31<=2);
#endif
#ifdef IMPULSO
    static_assert(!replica);
    assert(argc<=10);
#endif
    if (contarPares && argc==11) {
        string precios=argv[--argc];
        assert(precios.size()==total && precios.find_first_not_of("012")==string::npos);
        assert(string(argv[6])=="desde" && !replica);
        for (int j=0; j<total; ++j) basePeso[j]=precios[j]-'0';
    }
    assert(argc==4 || (argc>=6 && argc<=10));
    if (argc==7 || argc==9) {
        libre=string(argv[6])=="libre";
        assert(stoi(argv[4])!=0 && (libre || argc==7));
    }
    if (argc==7 && !libre) {
        columna=argv[6];
        assert(N==79 && stoi(argv[4])!=0 && columna.size()==7);
        assert(columna.find_first_not_of("0123456")==string::npos);
    }
    if (!libre && argc>=8 && string(argv[6])=="desde") {
        inicial=argv[7];
        assert(inicial.size()==N && inicial.find_first_not_of("0123456.")==string::npos);
    } else if (!libre && argc>=8 && string(argv[6])=="marca") {
        marca=true;
        omitido=stoi(argv[7])-1;
        assert(N==79 && omitido>0 && omitido<N-1);
    } else if (!libre && argc>=8 && string(argv[6])=="sin") {
        omitido=stoi(argv[7])-1;
        auto p=string(argv[7]).find(',');
        if (p!=string::npos) {
            otro=stoi(argv[7]+p+1)-1;
            assert(N==80 && omitido>0 && omitido<otro && otro<N-1);
        } else assert((N==79 || N==80) && omitido>=0 && omitido<N);
    } else if (!libre && argc>=8) {
        longitud=stoi(argv[6]);
        pares=stoi(argv[7]);
        assert(longitud>=0 && longitud<=N && pares>=0 && pares<=3);
    }
    if (argc>=9) {
        plazo=stoi(argv[argc-2]);
        intervalo=stoi(argv[argc-1]);
        assert(plazo>0 && intervalo>0);
    }
#if defined(COMPONENTE) || defined(SESGO) || defined(ASPIRACION) || defined(INTERCAMBIO)
    assert(omitido<0);
#endif
#if defined(PAREJAS) || defined(FRECUENCIA) || defined(TRAMOS)
    assert(!marca);
#endif
    preparar();
    semilla = stoull(argv[1]);
    int repeticiones = stoi(argv[2]), pasos = stoi(argv[3]);
    bool global = argc >= 6 && stoi(argv[4]) != 0;
#if defined(COMPONENTE) || defined(SESGO) || defined(FOCO) || defined(ASPIRACION) || defined(ALTERNATIVAS)
    assert(!longitud && !libre && columna.empty() && !global);
#endif
    int periodo = argc >= 6 ? stoi(argv[5]) : 257;
    assert(periodo > 0);
    assert(semilla && repeticiones > 0 && pasos > 0);
#ifdef FILA_CUATRO
    assert(filas.size()==972);
#else
    if (libre) assert(filas.size()==total-(N==79?5:3));
    else assert(omitido<0 || marca ? filas.size()==total : filas.size()<total);
#endif
#ifdef COBERTURA
    assert(!longitud && !libre && columna.empty() && inicial.empty());
    U base = semilla;
#endif
    for (int r=0; r<repeticiones; ++r) {
#ifdef COBERTURA
        semilla=base+U(r)*0x9E3779B97F4A7C15ULL;
#endif
        U inicio = semilla;
        Busqueda b;
        if (longitud) b.buscar<true>(pasos,global,periodo);
        else b.buscar<false>(pasos,global,periodo);
        cout << inicio << " " << b.mejor << " " << b.lista << endl;
#ifdef COBERTURA
        if (!b.mejor && ((N==79 && (omitido<0 || marca)) || N==80)) break;
#else
        if (!b.mejor) break;
#endif
    }
    if (libre) cerr << "Memoria " << huecos.aciertos << '/' << huecos.consultas << endl;
}
