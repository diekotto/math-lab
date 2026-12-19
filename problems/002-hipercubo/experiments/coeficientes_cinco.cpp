// Busca multiplicadores para proofs/cinco.md. El verificador los recibe redondeados
// y vuelve a calcular todas las cotas sin confiar en esta optimización.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;
using Vector = array<double, 832>;
using Patron = array<int, 10>;

struct Termino { int indice, coeficiente; };

struct Forma {
    int constante = 0;
    vector<Termino> terminos;
    void sumar(int i, int c) {
        if (c) terminos.push_back({i,c});
    }
    double valor(const Vector &x) const {
        double s = constante;
        for (auto [i,c] : terminos) s += x[i]*c;
        return s;
    }
};

using Grupo = vector<Forma>;
Grupo vertices[32], cuadrados[80][2];
int arista[32][5], esquina[32][5][5], par[80], posicion[80];
vector<int> lados[80];

void preparar() {
    int n = 0;
    for (int v = 0; v < 32; ++v) for (int i = 0; i < 5; ++i) if (!(v >> i & 1))
        arista[v][i] = arista[v^(1<<i)][i] = n++;

    int l = 0, p = 0;
    for (int i = 0; i < 5; ++i) for (int j = i+1; j < 5; ++j) {
        int k = 0;
        for (int x = 0; x < 32; ++x) if (!((x >> i | x >> j) & 1)) {
            int q[4] = {x, x^(1<<i), x^(1<<i)^(1<<j), x^(1<<j)};
            par[l] = p;
            posicion[l] = k++;
            for (int a = 0; a < 4; ++a) {
                lados[arista[q[a]][a%2 ? j : i]].push_back(192+4*l+a);
                esquina[q[a]][i][j] = 512+4*l+a;
            }
            for (int s = 1; s < 16; ++s) {
                Forma r;
                for (int a = 0; a < 4; ++a) if (s >> a & 1) {
                    r.sumar(192+4*l+a, 2);
                    if (s >> ((a+3)%4) & 1) r.sumar(512+4*l+a, -1);
                }
                cuadrados[l][1-popcount(unsigned(s))%2].push_back(r);
            }
            ++l;
        }
        ++p;
    }
    for (int v = 0; v < 32; ++v) for (int m = 0; m < 32; ++m) {
        for (int w = -2; w <= 2; ++w) {
            Forma r;
            r.constante = popcount(unsigned(m))+w-1;
            r.sumar(v, w*w-1);
            for (int i = 0; i < 5; ++i) {
                int e = arista[v][i];
                r.sumar(32+e, w*(m >> i & 1 ? -1 : 1));
                if (m >> i & 1) {
                    r.sumar(112+e, v >> i & 1 ? -1 : 1);
                    for (int a : lados[e]) r.sumar(a, -1);
                    for (int j = i+1; j < 5; ++j)
                        if (m >> j & 1) r.sumar(esquina[v][i][j], 1);
                }
            }
            vertices[v].push_back(r);
        }
    }
}

using Modelo = array<const Grupo*, 112>;

// Suavizamos el negativo de cada mínimo con log-sum-exp.
double evaluar(const Modelo &modelo, const Vector &x, Vector &grad, double mu, double &cota) {
    double suma = 0;
    grad.fill(0);
    cota = 0;
    for (auto grupo : modelo) {
        const auto &f = *grupo;
        double val[160], m = 1e9, s = 0;
        for (size_t j = 0; j < f.size(); ++j) {
            val[j] = f[j].valor(x);
            m = min(m,val[j]);
        }
        for (size_t j = 0; j < f.size(); ++j) {
            double q = (m-val[j])/mu;
            val[j] = q < -26 ? 0 : exp(q);
            s += val[j];
        }
        for (size_t j = 0; j < f.size(); ++j) if (val[j] != 0)
            for (auto [i,c] : f[j].terminos) grad[i] -= c*val[j]/s;
        suma += mu*log(s)-m;
        cota += m;
    }
    return suma;
}

double punto(const Vector &x, const Vector &y) {
    return inner_product(x.begin(), x.end(), y.begin(), 0.);
}

void sumar(Vector &x, const Vector &y, double a) {
    for (size_t i = 0; i < x.size(); ++i) x[i] += a*y[i];
}

// L-BFGS con siete actualizaciones y descenso por mitades.
bool buscar(const Patron &g, Vector &x) {
    Modelo modelo;
    for (int i = 0; i < 32; ++i) modelo[i] = &vertices[i];
    for (int i = 0; i < 80; ++i) modelo[i+32] = &cuadrados[i][(g[par[i]] >> posicion[i]) & 1];
    for (size_t i = 0; i < x.size(); ++i)
        x[i] = (i < 32 ? 1. : i < 112 ? -1. : i < 192 ? 0. : i < 512 ? 1. : 2.) / 3.;

    Vector grad, h, dx[7], dh[7];
    double u[7], a[7], cota;
    for (double mu : {.025, .012, .006, .003, .001, .0004}) {
        double actual = evaluar(modelo, x, grad, mu, cota);
        for (int k = 0; k < 75; ++k) {
            if (cota > .46) return true;
            int primero = max(0, k-7);
            Vector d = grad;
            for (int l = k-1; l >= primero; --l) {
                int j = l%7;
                a[j] = u[j]*punto(dx[j],d);
                sumar(d, dh[j], -a[j]);
            }
            int ultimo = (k+6)%7;
            double escala = k ? 1./u[ultimo]/punto(dh[ultimo],dh[ultimo]) : mu/8;
            for (auto &t : d) t *= escala;
            for (int l = primero; l < k; ++l) {
                int j = l%7;
                sumar(d, dx[j], a[j]-u[j]*punto(dh[j],d));
            }
            Vector candidato;
            double nuevo;
            for (double paso = 1; ; paso *= .5) {
                candidato = x;
                sumar(candidato, d, -paso);
                nuevo = evaluar(modelo, candidato, h, mu, cota);
                if (nuevo < actual || paso < .02) break;
            }
            int j = k%7;
            dx[j] = candidato;
            sumar(dx[j], x, -1.);
            dh[j] = h;
            sumar(dh[j], grad, -1.);
            x = candidato;
            grad = h;
            actual = nuevo;
            double producto = punto(dx[j],dh[j]);
            if (producto < 1e-12) break;
            u[j] = 1/producto;
        }
    }
    return false;
}

int main() {
    preparar();
    Patron g;
    Vector precios;
    int n = 0;
    while (cin >> g[0]) {
        for (int i = 1; i < 10; ++i) if (!(cin >> g[i])) return 1;
        if (!buscar(g, precios)) {
            cerr << "Sin certificado para el patrón " << n+1 << '\n';
            return 1;
        }
        for (double x : precios) cout << llround(100000*x) << ' ';
        cout << '\n';
        ++n;
    }
    return cin.eof() && cout ? 0 : 1;
}
