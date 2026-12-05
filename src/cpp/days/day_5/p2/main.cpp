#include "../load.h"
#include "../types.h"
#include <aoclib/lib.h>

using namespace aoc;

int solve(const vec<button>& buttons) {
    set<str> seen;
    deque<str> q = {"0"};

    while (!q.empty()) {
        str nxt = q.popleft();
        if (seen.contains(nxt)) continue;
        seen.add(nxt);

        for (const auto& f : buttons) {
            str n = f(nxt);
            if (n.size() > 4) continue;
            q.push_right(n);
        }
    }

    return sum(map(seen, lambda::atoi<int>));
}

int main() { std::cout << solve(load("days/day_5/in.txt")) << '\n'; }
