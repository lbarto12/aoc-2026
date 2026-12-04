from utils.types import Vec2


def get_bounds(s: str) -> Vec2[int]:
    if all(i == "?" for i in s):
        return (0, 0)
    last: int = len(s) - 1
    while s[last] == "?":
        last -= 1
    first: int = 0
    while s[first] == "?":
        first += 1
    return (first, last)


def try_fold(s: str) -> int:
    b: Vec2[int] = get_bounds(s)
    fold: list[str] = list(s[b[0] : b[1] + 1])

    i: int = 0
    for n in range(1, len(fold) + 1):
        rep: list[str] = fold[:n]

        failed: bool = False
        i = n
        while i <= len(fold):
            for x in range(n):
                if i + x >= len(fold):
                    return len(rep)
                opts: set[str] = {rep[x], fold[i + x]}
                if len(opts) == 2:
                    if "?" in opts:
                        (item,) = opts - {"?"}
                        rep[x] = item
                    else:
                        failed = True
                        break
            if failed:
                break
            i += n

    return i
