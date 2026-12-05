#include "../load.h"
#include "../types.h"
#include <aoclib/lib.h>

using namespace aoc;

int solve(const vec<button>& buttons) {
    set<int> res;

    for (const auto& f : buttons) {
        str a = f("0");
        res.add(a);
        for (const auto& g : buttons) {
            str b = g(a);
            res.add(b);
            for (const auto& h : buttons) {
                res.add(h(b));
            }
        }
    }

    return sum(res);
}

int main() { std::cout << solve(load("days/day_5/in.txt")) << '\n'; }
