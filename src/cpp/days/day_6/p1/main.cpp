#include "../load.h"
#include <aoclib/lib.h>

#include <math.h>
using namespace aoc;

int solve(const dict<int, set<int>>& data) {
    set<int> seen;

    set<int> a;
    for (const auto& [i, v] : data.items())
        if (v.size() == 2) a.add(i);

    int n = *a.begin();

    for (int i = 0; i < int(sqrt(data.size()) / 2); ++i) {
        int nxt;
        for (const auto& [i, k] : data.items()) {
            if (data[n].intersection(k).size() == 2 && i != n && seen.intersection(k).size() == 0) {
                nxt = i;
                break;
            }
        }

        seen |= data[nxt] & data[n];
        n = nxt;
    }

    return n;
}

int main() { std::cout << solve(load("days/day_6/in.txt")) << '\n'; }
