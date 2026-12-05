from typing import Callable

from ..load import load


def solve(buttons: list[Callable[[str], str]]) -> int:
    res: set[int] = set()

    for f in buttons:
        res.add(int(f("0")))
        for g in buttons:
            res.add(int(g(f("0"))))
            for h in buttons:
                res.add(int(h(g(f("0")))))

    return sum(res)


if __name__ == "__main__":
    print(solve(load("days/day_5/in.txt")))
