// Finite test for perturbations meeting a square of Q9. C++20, exact integers.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <set>
#include <vector>

using namespace std;
using Row = array<int, 4>;
constexpr int full = 127;
constexpr int impossible = 10000;
int bits(int m) { return popcount(unsigned(m)); }
int sq(int n) { return n*n; }
int pairs(int n) { return n*(n-1)/2; }

int minimum(int n, int total) {
    if (!n) return total ? impossible : 0;
    total = abs(total);
    int q = total/n, r = total%n;
    return (n-r)*sq(q) + r*sq(q+1);
}

// n directions, a used by G, v vertical omissions, u on used directions.
int group(int n, int a, int v, int u, int offset, int cross, int forced) {
    int total = pairs(n)+v+cross-offset*n;
    int low = pairs(a)+u+forced-offset*a;
    int high = total-(pairs(n-a)+v-u-offset*(n-a));
    int best = impossible;
    for (int j = low; j <= high; ++j)
        best = min(best, minimum(a,j) + minimum(n-a,total-j));
    return best;
}

int radial(int s, int a, int b, int v, int w, int x, int y) {
    static map<array<int,7>, int> cache;
    auto [it, fresh] = cache.try_emplace({s,a,b,v,w,x,y}, impossible);
    if (fresh) {
        for (int c = a*b; c <= s*(7-s); ++c)
            it->second = min(it->second, group(s,a,v,x,3,c,a*b)
                                       + group(7-s,b,w,y,2,c,a*b));
    }
    return it->second;
}

struct Option {
    int mask, weight;
    int price() const { return weight-6*bits(mask); }
};

Row signH, bridge, vertical, deficit, chosen, rowBound;
array<vector<Option>,4> options;
array<int,5> suffix{};
int central, norm, rounding;
long long references = 0;
map<array<int,3>, long long> survivors;

struct Local {
    set<int> profiles;
    int removed = 0;
};
map<array<int,2>, Local> multiple;

void finish(int gain, int budget) {
    Row sorted = deficit;
    sort(sorted.rbegin(),sorted.rend());
    int profile = 0;
    for (int d : sorted) profile = 10*profile + 6-d;
    if (budget >= 6) {
        int lost = 0;
        for (int x = 0; x < 4; ++x) {
            lost += bits(bridge[x] & ~chosen[x]);
            if (signH[x] > 0 && (vertical[x] & chosen[x] & chosen[(x+1)%4])) ++lost;
        }
        auto& m = multiple[{gain,18-budget}];
        m.profiles.insert(profile);
        m.removed = max(m.removed, lost);
    }
    for (; gain >= 1 && budget >= 0; --gain, budget -= 6) {
        for (int x : {0,1})
            if (sq(deficit[x])+sq(deficit[x+2])+rowBound[x+1]+rowBound[(x+3)%4]
                > 9+3*gain) return;
        for (int w = 0; w <= budget; ++w) {
            int r = 18+6*gain-norm-w;
            int extra = rounding + ((3*r-rounding)%4+4)%4;
            if (7*w < 2*r+3*extra-7*norm) continue;
            ++survivors[{gain, profile, budget}];
            break;
        }
    }
}

void rows(int x, int forbidden, int gain, int budget) {
    if (x == 4) {
        if (!forbidden) { --gain; budget -= 6; }
        finish(gain,budget);
        return;
    }
    for (auto option : options[x]) {
        if (option.price()+suffix[x+1] > budget) break;
        chosen[x] = option.mask;
        rowBound[x] = option.weight;
        int lost = x && (vertical[x-1] & chosen[x-1] & chosen[x]);
        if (x == 3 && (vertical[3] & chosen[3] & chosen[0])) ++lost;
        int upper = gain+bits(chosen[x])-lost;
        int left = budget-option.price()-6*lost;
        if (upper+7*(3-x) >= 1 && left >= suffix[x+1])
            rows(x+1, forbidden+lost, upper, left);
    }
}

void inspect() {
    norm = 0;
    int gain = 4-central;
    for (int x = 0; x < 4; ++x) {
        int degree = bits(bridge[x])+(signH[x]>0)+(signH[(x+3)%4]>0);
        deficit[x] = 6-degree;
        norm += sq(deficit[x]);
        gain -= bits(bridge[x]);
        vertical[x] = bridge[x]^bridge[(x+1)%4]^(signH[x]<0 ? full : 0);
    }
    for (int set = 1; set < 16; ++set) {
        int loss = 0;
        for (int x = 0; x < 4; ++x) if (set>>x&1) {
            loss += 3-2*deficit[x];
            if (set>>((x+1)%4)&1) loss -= 2*signH[x];
        }
        if (loss < 0) return;
    }
    ++references;
    rounding = 0;
    for (int x = 0; x < 4; ++x) {
        int prev = (x+3)%4;
        rounding += abs(deficit[x]-2*(signH[x]*deficit[(x+1)%4]+signH[prev]*deficit[prev]));
        auto missing = [&](int mask) {
            return bits(mask & ~vertical[x]) + bits(mask & ~vertical[prev]);
        };
        auto& choices = options[x];
        choices.clear();
        int p = bridge[x], n = full^p;
        for (int q = 0; q <= full; ++q)
            choices.push_back({q, radial(bits(p), bits(p&q), bits(n&q),
                              missing(p), missing(n), missing(p&q), missing(n&q))});
        sort(choices.begin(), choices.end(), [](auto a, auto b) { return a.price() < b.price(); });
    }
    for (int x = 3; x >= 0; --x) suffix[x] = suffix[x+1]+options[x][0].price();
    rows(0,0,gain,18+6*gain-norm);
}

void columns(int i, int start) {
    if (i == 7) { inspect(); return; }
    for (int c = start; c < 16; ++c) {
        for (int x = 0; x < 4; ++x) bridge[x] |= ((c>>x)&1)<<i;
        columns(i+1,c);
        for (int x = 0; x < 4; ++x) bridge[x] &= ~(1<<i);
    }
}

int main() {
    for (central = 1; central <= 3; central += 2) {
        signH = central == 1 ? Row{1,-1,-1,-1} : Row{-1,1,1,1};
        columns(0,0);
    }
    cout << "References " << references << '\n';
    for (auto& [key, m] : multiple) {
        auto [gain, cost] = key;
        cout << "Local " << gain << ' ' << cost << ' ' << m.removed;
        for (int d : m.profiles) cout << ' ' << d;
        cout << '\n';
        if (cost < 6 || (cost == 6 && (gain != 1 || m.removed > 1)))
            throw runtime_error("Unexpected cheap configuration");
        for (int d : m.profiles)
            if (d == 6666 || d%10 > 7 || (cost <= 8 && gain > 2) || (cost == 8 && gain == 2 && d != 5556 && d != 5566))
                throw runtime_error("Unexpected central degrees");
    }
    for (auto [key, count] : survivors) {
        auto [gain, d, w] = key;
        cout << gain << ' ' << d << ' ' << w << ' ' << count << '\n';
        if (gain == 1 && d%10 <= 7 && (w < 12 || (w == 12 && d != 5566 && d != 5667 && d != 6677)))
            continue;
        if (gain == 2 && d%10 <= 6 && w < 12) continue;
        throw runtime_error("Profile requires another argument");
    }
}
