#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

int solve(const vec<str>& data) {
    const auto c = Counter<int>(data);
    const auto& [x, y, z] =
        map(c.most_common()(-3), [](const std::pair<int, int>& k) -> int { return k.first; }).unpack<3>();
    return x * y * z;
}

int main() { std::cout << solve(load("days/day_1/in.txt")) << '\n'; }
