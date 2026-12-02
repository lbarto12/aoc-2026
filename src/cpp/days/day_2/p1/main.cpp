#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

const str loop = "roygbv";

int solve(const str& data) {
    std::size_t p = 1;
    for (const char& i : data) {
        while (loop[p % 6] != i) ++p;
        ++p;
    }

    return p - 1;
}

int main() { std::cout << solve(load("days/day_2/in.txt")) << '\n'; }
