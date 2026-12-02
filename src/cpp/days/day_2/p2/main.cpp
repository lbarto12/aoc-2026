#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

int solve(const vec<str>& data) { return 6 * data.size() - 5; }

int main() { std::cout << solve(load("days/day_2/in.txt")) << '\n'; }
