#include "../common.h"
#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

int solve(const vec<str>& data) { return tryFold(str().join(data)); }

int main() { std::cout << solve(load("days/day_4/in.txt")) << '\n'; }
