#pragma once
#include <aoclib/lib.h>

#include "types.h"

using namespace aoc;

inline Input load(const str& path) {
    vec<str> lines = File(path).readlines();

    const auto& [seed, start, length] =
        map(lines, [](const str& line) -> str { return line.split(" ")[-1]; }).unpack<3>();

    return Input{seed, int(start), int(length)};
}
