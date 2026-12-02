#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

int solve(const str& data) { return 6 * data.length() - 5; }

int main() { std::cout << solve(load("days/day_2/in.txt")) << '\n'; }
