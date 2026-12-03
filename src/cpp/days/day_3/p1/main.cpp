#include "../load.h"
#include <aoclib/lib.h>
#include <unordered_set>

using namespace aoc;

int solve(const vec<str>& data) {
    const std::size_t w = data[0].size(), h = data.size();

    set<vec2<long>> trees;
    for (const auto& [x, row] : enumerate(data)) {
        for (const auto& [y, c] : enumerate(row)) {
            if (c == '#') trees.add({x, y});
        }
    }

    std::size_t res = 0;
    for (const auto& [x, y] : trees) {
        for (int i = 0; i < std::min(w - x, h - y); ++i) {
            if (set<vec2<long>>{{x + i, y}, {x, y + i}, {x + i, y + i}}.intersection(trees).size() == 3) {
                res += 1;
            }
        }
    }

    return res;
}

int main() { std::cout << solve(load("days/day_3/in.txt")) << '\n'; }
