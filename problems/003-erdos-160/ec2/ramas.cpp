#define ESTIMAR
#define REPARTIR
#include "desigualdades.cpp"

// Una ruta contiene los colores elegidos. El orden de posiciones es determinista.
struct Recorrido : Medida {
    using Medida::Medida;
    string ruta;
    long long limite;
    int profundidad;

    void recorrer(Estado s, int inicio, int nivel, bool sim) {
        bool repetir = nivel < int(ruta.size());
        if (!repetir && (nivel == profundidad || nodos >= limite)) {
            cout << ruta << '\n';
            return;
        }
        if (!repetir) ++nodos;
        if (!propagar(s, inicio)) { assert(!repetir); return; }
        if (sim) {
            int lado = orientar(s);
            if (lado > 0) { assert(!repetir); return; }
            sim = lado == 0;
        }
        unsigned vistos;
        int pos = elegir(s, vistos);
        if (pos < 0) {
            assert(!repetir);
            cout << '=';
            for (int i=0; i<n; ++i) cout << countr_zero(s.dom[i]);
            cout << '\n';
            if (n == 79) { cout << '#' << nodos << endl; exit(0); }
            return;
        }
        unsigned todas = s.dom[pos], nuevas = todas & ~vistos;
        unsigned candidatas = (todas & vistos) | (nuevas & -nuevas);
        if (repetir) {
            unsigned x = 1u << (ruta[nivel]-'0');
            assert(candidatas & x);
            s.dom[pos] = x;
            recorrer(s, pos, nivel+1, sim);
            return;
        }
        for (; candidatas; candidatas &= candidatas-1) {
            s.dom[pos] = candidatas & -candidatas;
            ruta.push_back('0'+countr_zero(candidatas));
            recorrer(s, pos, nivel+1, sim);
            ruta.pop_back();
        }
    }
};

int main(int argc, char **argv) {
    assert(argc == 5);
    int n = stoi(argv[1]), k = stoi(argv[2]);
    Recorrido r(n, k);
    r.factor = 19; r.bono = 2; r.forma = 1;
    r.profundidad = stoi(argv[3]);
    r.limite = stoll(argv[4]);
    assert(k <= 7 && r.limite > 0 && r.profundidad > 0);
    while (cin >> r.ruta) {
        if (r.ruta == "-") r.ruta.clear();
        assert(int(r.ruta.size()) < n);
        for (char c : r.ruta) assert('0' <= c && c < '0'+k);
        Estado s{};
        fill_n(s.dom, n, (1<<k)-1);
        r.recorrer(s, -1, 0, true);
    }
    assert(cin.eof() && r.nodos);
    cout << '#' << r.nodos << '\n';
}
