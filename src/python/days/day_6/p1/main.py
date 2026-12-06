from collections import defaultdict, deque
import math

from ..load import load


# def middle(data: defaultdict[int, set[int]], start: int, end: int, side: int) -> int:
#
#     q = deque[tuple[int, int]]([(start, 1)])
#     memo: defaultdict[int, tuple[int, int]] = defaultdict(lambda: (-1, side + 1))
#
#     while q:
#         nxt, dist = q.popleft()
#
#         if dist > side:
#             continue
#
#         for c in data[nxt]:
#             _, d = memo[c]
#             if dist < d:
#                 memo[c] = (nxt, dist)
#             q.append((c, dist + 1))
#
#     print(f"checking if {start=} {end=} is in memo")
#     print(memo)
#     if end not in memo:
#         return -1
#
#     print(f"{start} -> {end}")
#     p = end
#     for _ in range(side // 2):
#         p = memo[p][0]
#
#     return p
#
#
# def solve(data: defaultdict[int, set[int]]) -> int:
#     print(data)
#     corners = {i for i, v in data.items() if len(v) == 2}
#     print(corners)
#     side: int = int(math.sqrt(len(data)))
#     print(side)
#
#     a, b, c, d = corners
#     ac = middle(data, a, c, side)
#     print(a, b, ac)
#
#     if ac == -1:
#         print(f"{a} and {c} are diametric")
#         return middle(data, middle(data, a, b, side), middle(data, c, d, side), side)
#     else:
#         print(f"{a} and {b} are diametric")
#         return middle(data, middle(data, a, c, side), middle(data, b, d, side), side)


def solve(data: defaultdict[int, set[int]]) -> int:
    print(f"{len(data)=}")
    corners = {i for i, v in data.items() if len(v) == 2}
    print(corners)
    side: int = int(math.sqrt(len(data)))
    print(f"{side=}")

    seen: set[int] = set()
    a, b, c, d = corners
    n = a
    for _ in range(side // 2):
        print(n)
        nxt = [
            i
            for i, k in data.items()
            if len(data[n].intersection(k)) == 2 and i != n and not seen.intersection(k)
        ][0]
        seen |= data[nxt].intersection(data[n])
        n = nxt
    print(n)
    return n


if __name__ == "__main__":
    print(solve(load("days/day_6/in.txt")))
