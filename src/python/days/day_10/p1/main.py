from collections import deque
from math import prod

from utils.array.grids import adjacent4, getxy
from utils.types import Vec2

from ..load import load


def get_distance(maze: list[str]) -> int:
    robots: set[Vec2[int]] = {
        (x, y) for y, row in enumerate(maze) for x, c in enumerate(row) if c == "@"
    }

    res: int = 0

    for robot in robots:
        seen: set[Vec2[int]] = set()
        q: deque[tuple[Vec2[int], int]] = deque([(robot, 0)])

        while q:
            r, d = q.pop()
            c: str = getxy(maze, r)

            if r in seen or c == "#":
                continue
            seen.add(r)

            if c == "S":
                res += d
                break

            for p in adjacent4(r):
                q.append((p, d + 1))

    return res


def solve(data: list[list[str]]) -> int:
    return prod(get_distance(i) for i in data)


if __name__ == "__main__":
    print(solve(load("days/day_10/in.txt")))
