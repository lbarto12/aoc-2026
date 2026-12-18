#include "../load.h"
#include "../types.h"
#include <aoclib/lib.h>

using namespace aoc;

str solve(const Input& data) {
    str res = data.seed;
    int n = 0;

    while (res.length() <= data.start + data.length) res += res(n++, 2 * n + 1).reversed();

    return res(data.start - 1, data.start + data.length - 1);
}

int main() { std::cout << solve(load("days/day_8/in.txt")) << '\n'; }
