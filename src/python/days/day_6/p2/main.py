from collections import defaultdict, deque
from itertools import combinations, product
from tabnanny import check
from typing import cast

from utils.types import Vec2

from ..load import load


def d(data: defaultdict[int, set[int]], start: int, end: int) -> int:
    seen: set[int] = set()
    q: deque[tuple[int, int]] = deque([(start, 0)])
    while q:
        nxt, dist = q.popleft()

        if nxt == end:
            return dist

        if nxt in seen:
            continue
        seen.add(nxt)

        for c in data[nxt]:
            q.append((c, dist + 1))
    return -1


def dxy(a: Vec2[int], b: Vec2[int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def manhattan(
    data: defaultdict[int, set[int]], points: tuple[Vec2[int], ...]
) -> int:  # the manhattan distance from (0, 0) of point 2026
    corners: set[int] = {i for i, v in data.items() if len(v) == 2}
    for corner in corners:
        # find the bottom right corner
        if (
            len(
                set([k := sum(p) + d(data, corner, i) for i, p in enumerate(points, 1)])
            )
            == 1
        ):
            # compliment of 2026's distance to the bottom right corner
            return k - d(data, corner, 2026)
    return -1


def solve(data: defaultdict[int, set[int]]) -> str:
    checks: list[tuple[Vec2[int], int]] = list(
        zip(
            points := ((47, 30), (29, 59), (56, 35)),
            (d(data, i, 2026) for i in range(1, 4)),
        )
    )
    xy: int = manhattan(data, points)

    opts: list[Vec2[int]] = [
        x
        for p in product(range(100), repeat=2)
        if all(dxy(x := cast(Vec2[int], p), a) == dst for a, dst in checks)
        and xy == sum(p)
    ]

    return f"{opts[0]}"[1:-1].replace(" ", "")


if __name__ == "__main__":
    print(solve(load("days/day_6/in.txt")))
