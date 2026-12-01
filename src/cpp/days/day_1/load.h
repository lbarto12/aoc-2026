#pragma once
#include <aoclib/lib.h>

using namespace aoc;

inline vec<str> load(const str& path) {
    vec<str> lines = File(path).readlines();
    return lines;
}
