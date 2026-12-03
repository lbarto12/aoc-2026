from utils.tuples.transform import rotate_cw, t_add
from utils.types import Vec2

from ..load import load


def has_square(trees: set[Vec2[int]], a: Vec2[int], b: Vec2[int]) -> bool:
    v: Vec2[int] = (b[0] - a[0], b[1] - a[1])
    return (
        len(
            trees.intersection(
                {c := t_add(b, v := rotate_cw(v)), t_add(c, rotate_cw(v))}
            )
        )
        == 2
    )


def solve(data: list[str]) -> int:
    trees: set[Vec2[int]] = {
        (x, y) for x, row in enumerate(data) for y, c in enumerate(row) if c == "#"
    }

    res: int = 0
    it = sorted(list(trees), key=lambda x: (x[1], x[0]))
    for i, a in enumerate(it):
        for b in it[i + 1 :]:
            if b[0] > a[0]:
                res += int(has_square(trees, a, b))

    return res


if __name__ == "__main__":
    print(solve(load("days/day_3/in.txt")))
