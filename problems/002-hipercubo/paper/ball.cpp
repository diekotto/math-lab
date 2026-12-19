// Finite test for 1533 edges, a 2 + 7 partition, and adjacent even squares.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <vector>

using namespace std;
using Row = array<int,4>; // sums of y and R, first diagonal then second
int bits(int m) { return popcount(unsigned(m)); }
int sq(int n) { return n*n; }
int h(Row w) { return w[0]+w[2]; }
int r(Row w) { return w[1]+w[3]; }
int demand(int v, Row w) { return 3*h(w)-v+r(w); }
int supply(int v, Row w) { return 3*h(w)-v-r(w); }

array<set<Row>,12> options;

void diagonals() {
    for (int a=-3; a<=3; ++a) for (int b=-3; b<=3; ++b)
    for (int c=-3; c<=3; ++c) for (int d=-3; d<=3; ++d) {
        int u=sq(a)+sq(b), w=sq(c)+sq(d), v=u+w;
        if (w%2 || v>11) continue;
        // Put the smaller vertical degree first on each diagonal.
        for (int j : {0,1}) {
            int s=u+2*((j-1)*a+j*b), t=w+2*((j-1)*c+j*d);
            if (t<=4) options[v].insert({a+b,s,c+d,t});
        }
    }
}

using Assignment = vector<Row>;
using Table = map<Row,vector<Assignment>>;
array<int,128> v, mass;
array<vector<Row>,128> domain;
vector<int> sites;
long long positions=0, supports=0, balances=0, flows=0;

void build(Table& out, const vector<int>& side, Assignment& path, Row total) {
    if (path.size()==side.size()) {
        auto [a,b,c,d]=total;
        if (d==4 && 3*a-b==3*c-d) out[total].push_back(path);
        return;
    }
    int x=side[path.size()];
    for (Row w : domain[x]) {
        if (total[3]+w[3]>4) continue;
        Row next=total;
        for (int j=0; j<4; ++j) next[j]+=w[j];
        path.push_back(w);
        build(out,side,path,next);
        path.pop_back();
    }
}

bool possible(const array<Row,128>& label) {
    int lo[128]{}, hi[128]{}, budget=12;
    for (int i=1; i<128; i*=2) {
        int left=0, right=0, sum=0, Y=0;
        for (int x : sites) {
            int t=x^i, b=mass[t]-v[x], q=-demand(v[t],label[t]);
            int l=max(-v[x],q-b), u=min(v[x],q+b);
            lo[x]+=l; hi[x]+=u;
            if (x&i) {
                left+=l; right+=u;
                Y+=h(label[x]);
                sum+=3*h(label[x])-v[x];
            }
        }
        // f - sum = 3p - 512, with p odd.
        int first=left+((1+sum-left)%6+6)%6;
        if (first>right) return false;
        budget-=abs(Y-3);
    }
    if (budget<0) return false;
    for (int x : sites) {
        int t=supply(v[x],label[x]);
        if (t<lo[x] || t>hi[x]) return false;
    }
    return true;
}

void check() {
    ++positions;
    sites.clear();
    for (int x=0; x<128; ++x) if (v[x]) sites.push_back(x);
    mass.fill(0);
    for (int x : sites) for (int i=1; i<128; i*=2) mass[x^i]+=v[x];
    vector<int> even,odd;
    for (int x : sites) {
        int bound=0;
        for (int i=1; i<128; i*=2)
            bound+=v[x^i] ? v[x] : min(v[x],mass[x^i]-v[x]);
        domain[x].clear();
        for (Row w : options[v[x]])
            if (abs(demand(v[x],w))<=mass[x] && abs(supply(v[x],w))<=bound)
                domain[x].push_back(w);
        if (domain[x].empty()) return;
        (bits(x)%2 ? odd : even).push_back(x);
    }
    ++supports;
    Table e,o;
    Assignment path;
    build(e,even,path,{});
    if (e.empty()) return;
    build(o,odd,path,{});
    array<Row,128> label{};
    for (auto& [key,ev] : e) {
        auto [a,b,c,d]=key;
        auto it=o.find({3-c,b,3-a,d});
        if (it==o.end()) continue;
        for (auto& u : ev) {
            for (size_t j=0; j<even.size(); ++j) label[even[j]]=u[j];
            for (auto& w : it->second) {
                for (size_t j=0; j<odd.size(); ++j) label[odd[j]]=w[j];
                ++balances;
                if (possible(label)) ++flows;
            }
        }
    }
}

// Sort the seven masks and the five positions in the incidence matrix.
void place(int bit, int low, array<int,5> x) {
    if (bit==128) {
        if (!is_sorted(x.begin(),x.end())) return;
        for (int t : x) v[t]+=2;
        check();
        for (int t : x) v[t]-=2;
        return;
    }
    for (int mask=low; mask<32; ++mask) {
        auto y=x;
        for (int j=0; j<5; ++j) if (mask>>j&1) y[j]|=bit;
        place(2*bit,mask,y);
    }
}

int main() {
    diagonals();
    for (int x=0; x<128; ++x) if (bits(x)<=1) v[x]=1;
    place(1,1,{});
    cout<<positions<<" positions, "<<supports<<" supports, "<<balances
        <<" balanced profiles, "<<flows<<" survivors\n";
    if (positions!=1019224 || supports!=9522 || balances!=77745 || flows)
        throw runtime_error("unexpected counts in the ball test");
}
