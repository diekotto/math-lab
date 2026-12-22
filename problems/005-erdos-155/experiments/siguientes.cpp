// Exclusión de diámetros por proyecciones de las sumas de posiciones opuestas.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <vector>

#ifdef NDEBUG
#error "Compilar con aserciones."
#endif

using namespace std;

template<int n, int L, int K, int M> struct Prueba {
    using Fila = array<int, M>;
    using Lado = array<int, K>;
    using U = uint64_t;
    static constexpr int G = 64*(L/64+1);
    Lado orden, a{}, b{};
    Fila pesos{}, tam{}, base{}, coef[n]{}, coste[K][K][L+1]{};
    vector<Fila> cortes[K]{};
    int margen = 0, inicial[3]{}, perfiles = 0;
    uint64_t visitas[K+1]{}, finales = 0;

    static int producto(const Fila& f, const Fila& g) {
        return inner_product(f.begin(), f.end(), g.begin(), 0);
    }

    struct Estado {
        U libre[G/64]{}, suma[2*G/64+1]{}, dif[2*G/64+1]{};
        int marcas[n]{}, m = 0;

        static U bloque(const U* bits, int x) {
            int k = x/64, j = x%64;
            return (bits[k] >> j) | ((bits[k+1] << (63-j)) << 1);
        }

        bool cabe(int x) const { return (libre[x/64] >> (x%64)) & 1; }

        void pon(int x) {
            assert(0 <= x && x <= L && cabe(x));
            for (int i=0; i<m; ++i) {
                int y = marcas[i];
                for (int d : {G+x-y, G+y-x}) dif[d/64] |= U(1) << (d%64);
                suma[(x+y)/64] |= U(1) << ((x+y)%64);
            }
            marcas[m++] = x;
            suma[x/32] |= U(1) << (2*x%64);
            for (int i=0; i<G/64; ++i)
                libre[i] &= ~(bloque(suma,x+64*i) | bloque(dif,G-x+64*i));
            for (int i=0; i<m; ++i) if ((marcas[i]+x)%2 == 0) {
                int z = (marcas[i]+x)/2;
                libre[z/64] &= ~(U(1) << (z%64));
            }
        }
    };

    struct Opcion { int x, gasto; Fila cambio; };
    Opcion lista[K][2][L+1]{};

    int opciones(int k, const Estado& e, bool derecha, const Lado& minimos, int resto) {
        const Lado& t = derecha ? b : a;
        int i = orden[k], bajo = 1, alto = L, antes = -1, despues = K;
        for (int u=0; u<k; ++u) {
            int j = orden[u];
            if (j<i && j>antes) { antes = j; bajo = t[j]+minimos[i-j]; }
            if (j>i && j<despues) { despues = j; alto = t[j]-minimos[j-i]; }
        }
        if constexpr (n == 31) {
            if (i == 11) alto = min(alto,t[7]+91+resto/6);
        }
        int cuenta = 0;
        for (int x=bajo; x<=alto; ++x) {
            if (derecha) {
                int p = L-x, j = p%64;
                U bloque = e.libre[p/64] << (63-j);
                if (!bloque) { x += j; continue; }
                x += countl_zero(bloque);
            } else {
                int j = x%64;
                U bloque = e.libre[x/64] >> j;
                if (!bloque) { x += 63-j; continue; }
                x += countr_zero(bloque);
            }
            if (x>alto) break;
            Fila v{};
            for (int u=0; u<k; ++u) {
                int j = orden[u];
                const Fila& c = coste[i][j][abs(x-t[j])];
                for (int r=0; r<M; ++r) v[r] += c[r];
            }
            int gasto = producto(pesos,v);
            if (gasto>resto) continue;
            for (int r=0; r<M; ++r) v[r] -= x*coef[i][r];
            lista[k][derecha][cuenta++] = {x,gasto,v};
        }
        return cuenta;
    }

    bool centro(const Estado& e, int desde) {
        if (e.m == n) return true;
        for (int x=desde; x<L-b[K-1]; ++x) if (e.cabe(x)) {
            Estado hijo = e;
            hijo.pon(x);
            if (centro(hijo,x+1)) return true;
        }
        return false;
    }

    void busca(int k, const Estado& e, const Fila& rhs, int resto) {
        ++visitas[k];
        if (k == K) {
            if (*max_element(rhs.begin(),rhs.end())>0) return;
            ++finales;
            assert(!centro(e,a[K-1]+1));
            return;
        }
        int i = orden[k], bajo = 0, alto = L-1;
        for (const auto& w : cortes[k]) {
            int u = producto(w,rhs), v = producto(w,coef[i]);
            if (v>0 && u>0) bajo = max(bajo,(u+v-1)/v);
            if (v<0) alto = min(alto,u/v);
        }
        if (bajo>alto) return;
        Lado minimos{};
        for (int j=1,d=0; j<=K-4; ++j) {
            do { ++d; } while ((e.dif[(G+d)/64] >> (G+d)%64) & 1);
            minimos[j] = minimos[j-1]+d;
        }
        int izq = opciones(k,e,false,minimos,resto);
        if (!izq) return;
        int der = opciones(k,e,true,minimos,resto);
        if (!der) return;
        for (int l=0; l<izq; ++l) {
            const auto& x = lista[k][0][l];
            if (x.x+lista[k][1][der-1].x<bajo || x.x+lista[k][1][0].x>alto) continue;
            for (int h=0; h<der; ++h) {
                const auto& y = lista[k][1][h];
                if (x.x+y.x<bajo) continue;
                if (x.x+y.x>alto) break;
                if (x.gasto+y.gasto>resto) continue;
                Fila nuevo;
                for (int r=0; r<M; ++r) nuevo[r] = rhs[r]+x.cambio[r]+y.cambio[r];
                bool ok = true;
                for (const auto& w : cortes[k]) if (producto(w,nuevo)>0) { ok=false; break; }
                if (!ok) continue;
                Estado hijo = e;
                hijo.pon(x.x);
                if (!hijo.cabe(L-y.x)) continue;
                hijo.pon(L-y.x);
                a[i] = x.x;
                b[i] = y.x;
                busca(k+1,hijo,nuevo,resto-x.gasto-y.gasto);
            }
        }
    }

    void proyecta() {
        set<Fila> filas;
        for (int r=0; r<M; ++r) {
            Fila w{};
            w[r] = 1;
            filas.insert(w);
        }
        for (int k=K-1; k>=4; --k) {
            auto c = [&](const Fila& w) { return producto(w,coef[orden[k]]); };
            set<Fila> otras;
            for (const auto& x : filas) for (int z : x) assert(0<=z && z<=1000);
            for (const auto& x : filas) {
                if (!c(x)) { otras.insert(x); continue; }
                cortes[k].push_back(x);
                if (c(x)<0) continue;
                for (const auto& y : filas) if (c(y)<0) {
                    Fila w{};
                    int d = 0;
                    for (int j=0; j<M; ++j) {
                        w[j] = c(x)*y[j]-c(y)*x[j];
                        d = gcd(d,w[j]);
                    }
                    for (int& z : w) z /= d;
                    otras.insert(w);
                }
            }
            filas.clear();
            for (const auto& x : otras) {
                bool quitar = false;
                for (const auto& y : otras) if (x!=y) {
                    bool dentro = true;
                    for (int r=0; r<M; ++r) if (y[r] && !x[r]) dentro = false;
                    if (dentro) { quitar = true; break; }
                }
                if (!quitar) filas.insert(x);
            }
            for (const auto& w : cortes[k]) {
                for (int j=k+1; j<K; ++j) assert(producto(w,coef[orden[j]]) == 0);
            }
        }
    }

    void lee() {
        int r = -3, carga[n]{};
        Lado copia = orden;
        sort(copia.begin(),copia.end());
        for (int j=0; j<K; ++j) assert(copia[j]==j && (j>=4 || orden[j]==j));
        string s;
        for (int w; cin>>w>>s;) {
            if (s.size()!=n) continue;
            assert(r<M && w>0);
            int grupo[n], cuenta = 0, c[n]{};
            for (int i=0; i<n; ++i) grupo[i] = stoi(s.substr(i,1),nullptr,16);
            for (int i=0; i<n; ++i) for (int j=i+1; j<n; ++j) {
                bool dentro = j<=i+grupo[i];
                assert(dentro == (n-1-i<=n-1-j+grupo[n-1-j]));
                if (dentro) {
                    ++cuenta;
                    --c[i];
                    ++c[j];
                    carga[i] -= w;
                    carga[j] += w;
                    if (r>=0) { --coef[i][r]; ++coef[j][r]; }
                }
            }
            int minimo = cuenta*(cuenta+1)/2;
            margen -= w*minimo;
            if (r<0) {
                assert(cuenta == (r==-3 ? 2 : r==-2 ? 6 : 8));
                inicial[r+3] = w;
                for (int i=1; i<=n/2; ++i) {
                    int valor = r==-3 ? int(i==1) : r==-2 ? 2*(i==2) : int(i==2 || i==3);
                    assert(c[i]==valor);
                }
                assert(c[0] == (r==-3 ? -1 : -2));
            } else {
                pesos[r] = w;
                tam[r] = cuenta;
                base[r] = minimo;
                for (int i=n-K; i<n; ++i) base[r] -= L*coef[i][r];
                for (int i=K; i<n-K; ++i) assert(!coef[i][r]);
                int limite = abs(base[r]);
                for (int i=0; i<K; ++i) {
                    assert(abs(coef[i][r])<=12);
                    limite += L*abs(coef[i][r]);
                }
                assert(limite<=120000);
                for (int i=0; i<K; ++i) for (int j=i+1; j<K; ++j) {
                    int signo = j<=i+grupo[i] ? 1 : -1;
                    for (int d=1; d<=L; ++d)
                        coste[i][j][d][r] = coste[j][i][d][r] = max(0,signo*(d-cuenta));
                }
            }
            ++r;
        }
        assert(r==M && carga[0]==-carga[n-1]);
        for (int i=1; i<n-1; ++i) assert(!carga[i]);
        margen += L*carga[n-1];
        assert(0<=margen && margen<carga[n-1]);
        if constexpr (n==31) assert(orden[5]==7 && orden[9]==11 && tam[1]==91 && pesos[1]==6 && coste[7][11][92][1]==1);
    }

    void ejecuta() {
        lee();
        proyecta();
        for (a[1]=1; a[1]<3+margen/inicial[0]; ++a[1])
        for (b[1]=a[1]+1; b[1]<=3+margen/inicial[0]-a[1]; ++b[1]) {
            int m = margen-inicial[0]*(a[1]+b[1]-3), tope = (21+m/inicial[1])/2;
            for (a[2]=a[1]+1; a[2]<tope; ++a[2])
            for (b[2]=b[1]+1; b[2]<=tope-a[2]; ++b[2]) {
                int p = a[2]+b[2];
                if (p<11) continue;
                int libre = m-inicial[1]*(2*p-21), maximo = 36+libre/inicial[2]-p;
                for (a[3]=a[2]+1; a[3]<maximo; ++a[3])
                for (b[3]=b[2]+1; b[3]<=maximo-a[3]; ++b[3]) {
                    int v = p+a[3]+b[3];
                    if (v<36) continue;
                    Estado e{};
                    for (int i=0; i<=L; ++i) e.libre[i/64] |= U(1) << (i%64);
                    Fila rhs = base;
                    for (int i=0; i<4; ++i) {
                        if (!e.cabe(a[i])) break;
                        e.pon(a[i]);
                        if (!e.cabe(L-b[i])) break;
                        e.pon(L-b[i]);
                        for (int r=0; r<M; ++r) rhs[r] -= (a[i]+b[i])*coef[i][r];
                    }
                    if (e.m!=8) continue;
                    ++perfiles;
                    busca(4,e,rhs,libre-inicial[2]*(v-36));
                }
            }
        }
        cout << n << ' ' << L << ' ' << perfiles;
        for (int i=5; i<=K; ++i) cout << ' ' << visitas[i];
        cout << " | " << finales << endl;
    }
};

int main() {
    static Prueba<29,585,10,7> control{{0,1,2,3,7,9,8,4,5,6}};
    static Prueba<31,677,12,8> primera{{0,1,2,3,10,7,9,8,6,11,4,5}};
    static Prueba<35,881,13,10> segunda{{0,1,2,3,4,11,7,10,8,9,6,5,12}};
    static Prueba<44,1444,15,12> tercera{{0,1,2,3,4,10,8,9,7,5,11,6,12,13,14}};
    int caso;
    if (!(cin>>caso)) return 1;
    if (caso==29) control.ejecuta();
    else if (caso==31) primera.ejecuta();
    else if (caso==35) segunda.ejecuta();
    else if (caso==44) tercera.ejecuta();
    else return 1;
}
