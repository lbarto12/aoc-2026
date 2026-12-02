#pragma once
#include <aoclib/lib.h>

using namespace aoc;

inline str load(const str& path) { return File(path).read().strip(); }
