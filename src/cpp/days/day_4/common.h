#pragma once

#include <aoclib/lib.h>

using namespace aoc;

inline int tryFold(const str& s) {
    str fold = s.strip("?");
    if (fold.empty()) fold = "?";

    for (int n = 1; n <= fold.length(); ++n) {
        vec<char> rep = vec<char>(fold({}, n));

        bool success = true;
        for (int i = 0; i < fold.length(); ++i) {
            char c = fold[i], r = rep[i % n];
            if (r == '?')
                rep[i % n] = c;
            else if (c != '?' && c != r) {
                success = false;
                break;
            }
        }
        if (success) return n;
    }

    return -1;
}
