from utils.types import Vec2

from ..load import load


def solve(data: list[str]) -> int:
    w, h = len(data[0]), len(data)

    trees: set[Vec2[int]] = {
        (x, y) for x, row in enumerate(data) for y, c in enumerate(row) if c == "#"
    }

    return sum(
        len(trees.intersection({(x + i, y), (x, y + i), (x + i, y + i)})) == 3
        for x, y in trees
        for i in range(min(w - x, h - y))
    )


if __name__ == "__main__":
    print(solve(load("days/day_3/in.txt")))
