#include "../load.h"
#include "../types.h"
#include <aoclib/lib.h>
#include <cmath>

using namespace aoc;

vec2<size_t> getStep(size_t p) {
    size_t m = (std::sqrt(8 * p + 1) - 1) / 2;
    while (m * (m + 1) / 2 >= p) --m;
    while ((m + 1) * (m + 2) / 2 < p) ++m;
    return {m + 1, p - m * (m + 1) / 2};
}

str solve(Input data) {
    size_t start = data.start + 100000000000000;
    size_t n_s = data.seed.length();

    vec<size_t> positions;

    for (size_t p = start; p < start + data.length; ++p) {
        size_t f = p;
        while (f > n_s) {
            const auto& [step, off] = getStep(f - n_s);
            f = 2 * step - off;
        }
        positions.push_back(f - 1);
    }

    return str().join(map(positions, [&data](const size_t& i) -> char { return data.seed[i]; }));
}

int main() { std::cout << solve(load("days/day_8/in.txt")) << '\n'; }
