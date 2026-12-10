from ..load import load
import heapq

from collections import deque
from math import prod

from utils.array.grids import getxy
from utils.tuples.transform import t_add
from utils.types import Vec2

DIRS: tuple[Vec2[int], ...] = ((1, 0), (-1, 0), (0, 1), (0, -1))


def build_robot(maze: list[str], start: Vec2[int]) -> tuple[list[list[int]], list[int]]:
    cells: list[Vec2[int]] = [start]
    idx: dict[Vec2[int], int] = {start: 0}
    q: deque[Vec2[int]] = deque([start])
    while q:
        p: Vec2[int] = q.popleft()
        for off in DIRS:
            n: Vec2[int] = t_add(p, off)
            if n not in idx and getxy(maze, n) != "#":
                idx[n] = len(cells)
                cells.append(n)
                q.append(n)

    trans: list[list[int]] = [
        [idx.get(t_add(p, off), i) for off in DIRS] for i, p in enumerate(cells)
    ]

    inf = 10**9
    dist: list[int] = [inf] * len(cells)
    q2: deque[int] = deque()
    for i, p in enumerate(cells):
        if getxy(maze, p) == "S":
            dist[i] = 0
            q2.append(i)
    preds: list[set[int]] = [set() for _ in cells]
    for i, row in enumerate(trans):
        for j in row:
            preds[j].add(i)
    while q2:
        i = q2.popleft()
        for j in preds[i]:
            if dist[j] == inf:
                dist[j] = dist[i] + 1
                q2.append(j)

    return trans, dist


def get_distance(maze: list[str]) -> int:
    robots: list[Vec2[int]] = [
        (x, y) for y, row in enumerate(maze) for x, c in enumerate(row) if c == "@"
    ]
    tables: list[tuple[list[list[int]], list[int]]] = [
        build_robot(maze, r) for r in robots
    ]
    trans: list[list[list[int]]] = [t for t, _ in tables]
    dist: list[list[int]] = [d for _, d in tables]
    n: int = len(robots)

    def h(state: tuple[int, ...]) -> int:
        return max(dist[k][state[k]] for k in range(n))

    start: tuple[int, ...] = (0,) * n
    if h(start) >= 10**9:
        return -1

    best: dict[tuple[int, ...], int] = {start: 0}
    pq: list[tuple[int, int, tuple[int, ...]]] = [(h(start), 0, start)]

    while pq:
        _, g, state = heapq.heappop(pq)
        if g > best[state]:
            continue
        if all(dist[k][state[k]] == 0 for k in range(n)):
            return g
        for d in range(4):
            nxt: tuple[int, ...] = tuple(trans[k][state[k]][d] for k in range(n))
            if g + 1 < best.get(nxt, 10**9):
                best[nxt] = g + 1
                heapq.heappush(pq, (g + 1 + h(nxt), g + 1, nxt))

    return -1


def solve(data: list[list[str]]) -> int:
    return prod(get_distance(maze) for maze in data)


if __name__ == "__main__":
    print(solve(load("days/day_10/in.txt")))
