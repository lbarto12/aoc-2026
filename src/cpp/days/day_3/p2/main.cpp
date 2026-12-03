#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

vec2<long> rotate(const vec2<long>& p) { return {-p.y, p.x}; }

bool hasSquare(const set<vec2<long>>& trees, vec2<long> a, vec2<long> b) {
    vec2<long> v = {b.x - a.x, b.y - a.y};
    v = rotate(v);
    vec2<long> c = b + v;
    v = rotate(v);
    vec2<long> d = c + v;

    return set<vec2<long>>{c, d}.intersection(trees).size() == 2;
}

int solve(const vec<str>& data) {
    set<vec2<long>> trees;
    for (const auto& [x, row] : enumerate(data)) {
        for (const auto& [y, c] : enumerate(row)) {
            if (c == '#') trees.add({x, y});
        }
    }

    vec<vec2<long>> it =
        vec<vec2<long>>(trees).sort([](const vec2<long>& p) -> std::pair<long, long> { return {p.y, p.x}; });

    int result = 0;
    for (const auto& [i, a] : enumerate(it)) {
        for (const vec2<long> b : it(i + 1)) {
            if (b.x > a.x) result += int(hasSquare(trees, a, b));
        }
    }

    return result;
}

int main() { std::cout << solve(load("days/day_3/in.txt")) << '\n'; }
