from collections import defaultdict, deque
from math import sqrt

from utils.types import Vec2

from ..load import load


def d(data: defaultdict[int, set[int]], start: int, end: int) -> int:
    seen: set[int] = set()
    q = deque[tuple[int, int]]([(start, 0)])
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


def solve(data: defaultdict[int, set[int]]) -> int:
    a = d(data, 1, 2026)
    b = d(data, 2, 2026)
    c = d(data, 3, 2026)
    one, two, three = (47, 30), (29, 59), (56, 35)
    print(a, b, c)

    corners = {i for i, v in data.items() if len(v) == 2}
    cc: int
    for corner in corners:
        if (
            (k := sum(one) + d(data, corner, 1))
            == sum(two) + d(data, corner, 2)
            == sum(three) + d(data, corner, 3)
        ):
            cc = corner
            break

    print(corners)

    opts: list[tuple[int, int]] = []

    for y in range(100):
        for x in range(100):
            p = (x, y)
            if (
                dxy(p, one) == a
                and dxy(p, two) == b
                and dxy(p, three) == c
                and p[0] + p[1] == k - d(data, cc, 2026)
            ):
                opts.append(p)

    print(opts)
    return 0


if __name__ == "__main__":
    print(solve(load("days/day_6/in.txt")))
