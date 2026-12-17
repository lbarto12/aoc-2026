#include "../load.h"
#include <aoclib/lib.h>

using namespace aoc;

int d(const dict<int, set<int>>& data, int start, int end) {
    set<int> seen;
    deque<vec2<int>> q = {{start, 0}};

    while (q.size() > 0) {
        const auto& [nxt, dist] = q.popleft();

        if (nxt == end) return dist;
        if (seen.contains(nxt)) continue;
        seen.add(nxt);

        for (const int& c : data[nxt]) q.push_right({c, dist + 1});
    }

    return -1;
}

int dxy(const vec2<int>& a, const vec2<int>& b) { return abs(a.x - b.x) + abs(a.y - b.y); }

int manhattan(const dict<int, set<int>>& data, const vec<vec2<int>>& points) {
    set<int> corners;
    for (const auto& [i, v] : data.items())
        if (v.size() == 2) corners.add(i);

    for (const int& corner : corners) {
        int k = 0;
        set<int> check;
        for (const auto& [i, p] : enumerate(points, 1)) {
            k = p.x + p.y + d(data, corner, i);
            check.add(k);
        }

        if (check.size() == 1) return k - d(data, corner, 2026);
    }
    return -1;
}

str solve(const dict<int, set<int>>& data) {
    vec<vec2<int>> points = {{47, 30}, {29, 59}, {56, 35}};

    vec<int> dists;
    for (int i = 1; i <= 3; ++i) dists.push_back(d(data, i, 2026));

    vec<std::tuple<vec2<int>, int>> checks = zip(points, dists);

    int xy = manhattan(data, points);

    vec<vec2<int>> opts;
    for (int y = 0; y < 100; ++y) {
        for (int x = 0; x < 100; ++x) {
            vec2<int> p = {x, y};

            if (xy == p.x + p.y && all(map(checks, [&p](const auto& c) -> bool {
                    const auto& [a, dst] = c;
                    return dxy(p, a) == dst;
                }))) {
                opts.push_back(p);
            }
        }
    }

    return str(opts[0].x) + "," + str(opts[0].y);
}

int main() { std::cout << solve(load("days/day_6/in.txt")) << '\n'; }
