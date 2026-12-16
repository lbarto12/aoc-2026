from copy import deepcopy

from utils.array.grids import getxy, in_bounds
from utils.tuples.transform import t_add
from utils.types import Vec2


def score(data: list[list[str]]) -> int:
    opts: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    res: int = 0
    for y, row in enumerate(data):
        for x, c in enumerate(row):
            res += (1 + y + x * 1000) * opts.get(c, 0)

    return res


def options(data: list[list[str]], p: Vec2[int]) -> set[str]:
    l, r, t, b = (-1, 0), (1, 0), (0, -1), (0, 1)

    sides: dict[Vec2[int], str | None] = {}
    for check in (l, r, t, b):
        pos: Vec2[int] = t_add(check, p)
        if not in_bounds(data, pos):
            sides[check] = None
            continue
        sides[check] = getxy(data, pos)

    opts: set[str] = set()

    if (
        sides[l] in {"F", "L", "-"}
        and sides[r] in {"7", "J", "-"}
        or sides[t] in {None, "L", "J", "-", "#"}
        and sides[b]
        in {
            None,
            "F",
            "7",
            "-",
            "#",
        }
    ):
        opts.add("-")

    if (
        sides[t] in {"F", "7", "|"}
        and sides[b] in {"L", "J", "|"}
        or sides[l] in {None, "7", "J", "|", "#"}
        and sides[r]
        in {
            None,
            "F",
            "L",
            "|",
            "#",
        }
    ):
        opts.add("|")

    if sides[l] in {None, "|", "7", "J", "#"}:
        if sides[t] in {None, "-", "L", "J", "#"}:
            opts.add("F")
        if sides[b] in {None, "-", "F", "7", "#"}:
            opts.add("L")
    if sides[r] in {None, "|", "L", "F", "#"}:
        if sides[t] in {None, "-", "L", "J", "#"}:
            opts.add("7")
        if sides[b] in {None, "-", "F", "7", "#"}:
            opts.add("J")

    if sides[l] in {"L", "F", "-"}:
        if sides[t] in {"|", "F", "7"}:
            opts.add("J")
        elif sides[b] in {"|", "J", "L"}:
            opts.add("7")
    if sides[r] in {"7", "J", "-"}:
        if sides[t] in {"|", "F", "7"}:
            opts.add("L")
        elif sides[b] in {"|", "J", "L"}:
            opts.add("F")

    return opts


def deduce_p1(i: list[list[str]]) -> list[list[str]]:
    data: list[list[str]] = deepcopy(i)

    changed: bool = True
    while changed:
        changed = False

        for y, row in enumerate(data):
            for x, c in enumerate(row):
                if c != ".":
                    continue

                p: Vec2[int] = (x, y)

                opts: set[str] = options(data, p)

                if len(opts) == 1:
                    data[y][x] = opts.pop()
                    changed = True

    return data
