from days.day_5.types import Button

from ..load import load


def solve(buttons: list[Button]) -> int:
    res: set[int] = set()

    for f in buttons:
        res.add(int(a := f("0")))
        for g in buttons:
            res.add(int(b := g(a)))
            for h in buttons:
                res.add(int(h(b)))

    return sum(res)


if __name__ == "__main__":
    print(solve(load("days/day_5/in.txt")))
