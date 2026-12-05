#pragma once
#include "types.h"
#include <aoclib/lib.h>

using namespace aoc;

inline vec<button> load(const str& path) {
    vec<str> buttons = File(path).read().strip().split(" ");
    vec<std::function<str(str)>> funcs;

    for (const str& button : buttons) {
        str c = button(1, -1);

        if (c == "oct")
            funcs.push_back([c](const str& s) -> str { return std::format("{:o}", int(s)); });
        else if (c == "bksp")
            funcs.push_back([c](const str& s) -> str {
                str n = s({}, -1);
                return n.empty() ? "0" : n;
            });
        else if (c.find("->") != str::npos)
            funcs.push_back([c](const str& s) -> str { return s.replace(str(c[0]), str(c[-1])); });
        else if (str("*/").find(c[0]) != str::npos)
            funcs.push_back([c](const str& s) -> str {
                int a = int(s), b = int(str(c[1]));
                return str(c[0] == '*' ? a * b : a / b);
            });
        else
            funcs.push_back([c](const str& s) -> str { return s != "0" ? s + c : c; });
    }

    return funcs;
}
