from collections import Counter
from math import prod

from ..load import load


def solve(data: list[str]) -> int:
    return prod([int(y) for y, _ in Counter(data).most_common()[-3:]])


if __name__ == "__main__":
    print(solve(load("days/day_1/in.txt")))
