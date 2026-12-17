#pragma once
#include <aoclib/lib.h>

using namespace aoc;

inline dict<int, set<int>> load(const str& path) {
    vec<str> lines = File(path).readlines();

    dict<int, set<int>> result;

    for (const str& line : lines) {
        const auto& [l, r] = line.split("-").unpack<2>();
        set<int> s;
        for (const str& i : r.split(",")) s.add(int(i));
        for (const int& i : s) result[i].add(int(l));
        result[int(l)] = result[int(l)].set_union(s);
    }

    return result;
}
