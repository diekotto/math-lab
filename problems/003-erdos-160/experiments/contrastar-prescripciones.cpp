#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <string_view>
#include <utility>
#include <vector>

using namespace std;
#ifdef NDEBUG
#error "El verificador necesita aserciones habilitadas"
#endif

int colores(string_view w, int a, int b) {
    unsigned mascara=0;
    for(int i:{a,(2*a+b)/3,(a+2*b)/3,b})
        if(0<=i && i<int(w.size())) mascara|=1u<<(w[i]-'0');
    return popcount(mascara);
}

// Construir las filas por sus extremos en la recta del patrón.
struct Prueba {
    bool dentro=true;
    array<bool,80> izq{},der{};
    explicit Prueba(const string &w) {
        int m=int(w.size());
        for(int a=-m;a<m;++a)for(int b=a+3;b<2*m;b+=3) {
            if(0<=a && b<m) {
                if(colores(w,a,b)<3){dentro=false;return;}
            } else if(a<0 && b<m && 2*a+b>=0 && colores(w,a,b)==1) {
                fill(izq.begin()-a,izq.end(),true);
            } else if(a>=0 && b>=m && a+2*b<3*m && colores(w,a,b)==1) {
                fill(der.begin()+b-m+1,der.end(),true);
            }
        }
    }
    bool acepta(int l,int r) const {return dentro && !izq[l] && !der[r];}
};

string invertir(const string &w) {
    string v;
    char f[4]{},c='0';
    for(auto i=w.rbegin();i!=w.rend();++i) {
        char &x=f[*i-'0'];
        if(!x)x=c++;
        v+=x;
    }
    return v;
}

// Cada hueco puede aportar a lo sumo un color a la fila.
bool impide(string &s,int k,int libres) {
    int n=int(s.size());
    for(int a=0;a<n;++a)for(int b=a+3;b<n;b+=3) {
        int huecos=0;
        unsigned usados=0;
        for(int i:{a,(2*a+b)/3,(a+2*b)/3,b}) {
            if(s[i]=='.')++huecos;
            else usados|=1u<<(s[i]-'0');
        }
        if(huecos+popcount(usados)<3)return true;
    }
    size_t i=s.find('.');
    if(!libres || i==string::npos)return false;
    for(char c='0';c<'0'+k;++c) {
        s[i]=c;
        if(!impide(s,k,libres-1))return false;
    }
    s[i]='.';
    return true;
}

long long total[80]{}, admitidas[80]{}, finales[80]{}, testigos[80]{}, largo[80]{};
void revisar(const string &w,int maximo,int k,bool frontera) {
    int m=int(w.size());
    Prueba t(w);
    assert(t.dentro);
    string rev=invertir(w);
    vector<Prueba> ant,sig;
    for(char c='0';c<='3';++c) {
        ant.emplace_back(c+w);
        sig.emplace_back(w+c);
    }
    for(int d=1;d<=(m==1 ? 1 : (maximo-1)/(m-1));++d) {
        int ancho=1+(m-1)*d;
        for(int l=0;l+ancho<=maximo;++l)for(int r=0;l+ancho+r<=maximo;++r) {
            int n=l+ancho+r;
            ++total[n];
            if(!t.acepta(l/d,r/d))continue;
            ++admitidas[n];
            if(n==maximo)++largo[m];
            if(frontera) {
                if(n!=maximo)continue;
            } else if(n<maximo) {
                if(t.acepta((l+1)/d,r/d) || t.acepta(l/d,(r+1)/d))continue;
            } else {
                bool crece=false;
                for(int c=0;c<4;++c)
                    if((l>=d && ant[c].acepta(l/d-1,r/d)) ||
                       (r>=d && sig[c].acepta(l/d,r/d-1)))crece=true;
                if(crece)continue;
            }
            ++finales[n];
            if(l>r || (l==r && w>rev))continue;
            ++testigos[n];
            string s;
            getline(cin,s);
            if(frontera && s=="-") {
                string t(n,'.');
                for(int i=0;i<m;++i)t[l+i*d]=w[i];
                assert(impide(t,k,8));
                cout<<t<<'\n';
                continue;
            }
            assert(int(s.size())==n && s.find_first_not_of("01234567",0,k)==string::npos);
            for(int i=0;i<m;++i)assert(s[l+i*d]==w[i]);
            for(int a=0;a<n;++a)for(int b=a+3;b<n;b+=3)assert(colores(s,a,b)>=3);
        }
    }
}

int main(int argc,char **argv) {
    bool frontera=argc==3 && string_view(argv[2])=="--frontera";
    assert(argc==1 || ((argc==2 || frontera) && string_view(argv[1]).size()==1));
    int k=argc==1 ? 8 : argv[1][0]-'0';
    assert(4<=k && k<=8);
    constexpr int topes[]={9,12,15,36,79};
    assert(!frontera || k<8);
    int maximo=topes[k-4]+int(frontera);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<string> nivel{"0"};
    while(!nivel.empty()) {
        vector<string> otro;
        for(auto &w:nivel) {
            revisar(w,maximo,k,frontera);
            char tope=*max_element(w.begin(),w.end());
            for(char c='0';c<='3' && c<=tope+1;++c) {
                string v=w+c;
                int b=int(w.size());
                bool valida=true;
                for(int a=b-3;a>=0;a-=3)if(colores(v,a,b)<3)valida=false;
                if(valida)otro.push_back(v);
            }
        }
        nivel=std::move(otro);
    }
    assert(cin.peek()==char_traits<char>::eof());
    if(frontera) {
        cerr<<maximo<<' '<<total[maximo]<<' '<<admitidas[maximo]<<' '<<testigos[maximo]<<'\n';
        return 0;
    }
    if(maximo==79)assert(largo[20]==671 && *max_element(largo+21,largo+80)==0);
    for(int n=1;n<=maximo;++n)cout<<n<<' '<<total[n]<<' '<<admitidas[n]<<' '<<finales[n]<<' '<<testigos[n]<<'\n';
}
