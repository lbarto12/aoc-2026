import math
from collections import defaultdict

from ..load import load


def solve(data: defaultdict[int, set[int]]) -> int:
    seen: set[int] = set()
    a: int = {i for i, v in data.items() if len(v) == 2}.pop()
    n: int = a
    for _ in range(int(math.sqrt(len(data))) // 2):
        nxt: int = next(
            i
            for i, k in data.items()
            if len(data[n].intersection(k)) == 2 and i != n and not seen.intersection(k)
        )
        seen |= data[nxt].intersection(data[n])
        n = nxt
    return n


if __name__ == "__main__":
    print(solve(load("days/day_6/in.txt")))
