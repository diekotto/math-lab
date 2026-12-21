// Se retiran de los dos progenitores las posiciones que ya se han copiado.
string cruzar(string a,string b) {
    string w(N,'.');
    if (azar(2)) reverse(b.begin(),b.end());
    for (int c=0;c<K;++c) {
        int cupo[K]{};
        for (int i=0;i<N;++i)if (w[i]=='.') ++cupo[a[i]-'0'];
        int mayor=*max_element(cupo,cupo+K);
        if (!mayor) break;
        int n=0,id=0;
        for (int j=0;j<K;++j) if (cupo[j]==mayor && !azar(++n)) id=j;
        for (int i=0;i<N;++i) if (w[i]=='.' && a[i]=='0'+id) w[i]='0'+c;
        swap(a,b);
    }
    for (char &x:w) if (x=='.') x='0'+azar(K);
    return w;
}

string forma(const string &s) {
    string res;
    for (int dir:{1,-1}) {
        int u[K]{},n=0;
        string w;
        for (int j=0;j<N;++j) {
            int c=s[dir==1?j:N-1-j]-'0';
            if (!u[c])u[c]=++n;
            w+='0'+u[c]-1;
        }
        if (res.empty()||w<res)res=w;
    }
    return res;
}

int mezclar(int argc,char **argv) {
    assert(argc==5);
    U base=stoull(argv[1]);
    int intentos=stoi(argv[2]),pasos=stoi(argv[3]),modo=stoi(argv[4]);
    assert(modo>=0 && modo<=3 && intentos>0 && pasos>0);
    preparar();
    plazo=2;
    intervalo=5;
    constexpr int L=12;
    string pob[L],clase[L];
    int valor[L]{};
    for (int g=0;g<intentos;++g) {
        inicial.clear();
        semilla=base+U(g)*0x9E3779B97F4A7C15ULL;
        if (modo==1 && g%40>=2) {
            int i=(g-2-(g&1))%L,j=(i+1)%L;
            if (g%2)swap(i,j);
            if (clase[i]!=clase[j])inicial=cruzar(pob[i],pob[j]);
        }
        if (modo>=2 && g>=L) {
            auto elegir=[&](){
                int i=azar(L),j=azar(L);
                return modo==3&&valor[j]<valor[i]?j:i;
            };
            int i=elegir(),j=elegir();
            if (clase[i]!=clase[j])inicial=cruzar(pob[i],pob[j]);
        }
        U seed=semilla;
        Busqueda b;
        b.buscar<false>(pasos,false,17);
        int i=g%L;
        pob[i]=b.lista;
        clase[i]=forma(b.lista);
        valor[i]=b.mejor;
        cout<<seed<<" "<<b.mejor<<" "<<b.lista<<" "<<(inicial.empty()?"-":inicial)<<'\n';
        if (!b.mejor && N==79)return 0;
    }
    return 0;
}
