from days.day_4.common import try_fold

from ..load import load


def solve(data: list[str]) -> int:
    return sum(try_fold(i) for i in data)


if __name__ == "__main__":
    print(solve(load("days/day_4/in.txt")))
