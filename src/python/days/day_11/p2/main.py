import math

from days.day_11.types import Expr, If, Interval

from ..load import load


# def express(expr: str) -> str:
#     return expr.split("=")[1].strip()


def invert(iv: Interval, is_add: bool, x: int) -> Interval:
    lo, hi = iv
    if is_add:
        return (lo - x, hi - x)
    return (x - hi, x - lo)


# Too big for non ranges :(
# def solve(data: list[If | Expr]) -> int:
#     data.reverse()
#
#     opts: set[int] = {2026}
#     for line in data:
#         if type(line) is str:
#             print(f"{invert(line)=}")
#             opts = {eval(invert(line).replace("acc", str(i))) for i in opts}
#         elif type(line) is If:
#             new: set[int] = set()
#             expr: str = invert(line.expr)
#             print(f"eval: {expr}")
#             for opt in opts:
#                 before: int = cast(int, eval(expr.replace("acc", str(opt))))
#                 if cast(bool, eval(line.cond.replace("acc", str(before)))):
#                     new.add(before)
#                 if not cast(bool, eval(line.cond.replace("acc", str(opt)))):
#                     new.add(opt)
#
#             opts = new
#
#         print(len(opts))
#
#     return len(opts)


def parse_expr(expr: str) -> tuple[bool, int]:
    rhs: str = expr.split("=", 1)[1].strip()
    if rhs.startswith("acc"):
        return True, int(rhs.split("+", 1)[1])
    return False, int(rhs.rsplit("-", 1)[0])


def parse_cond(cond: str) -> tuple[str, int]:
    parts: list[str] = cond.split()
    return parts[-2], int(parts[-1])


def clip(iv: Interval, lo: float, hi: float) -> Interval | None:
    a, b = int(max(iv[0], lo)), int(min(iv[1], hi))
    return (a, b) if a <= b else None


def merge(ivs: list[Interval]) -> list[Interval]:
    out: list[Interval] = []
    for lo, hi in sorted(ivs):
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def solve(data: list[If | Expr]) -> int:
    data = list(reversed(data))

    opts: list[Interval] = [(2026, 2026)]
    for line in data:
        if type(line) is str:
            is_add, x = parse_expr(line)
            opts = [invert(iv, is_add, x) for iv in opts]
        elif type(line) is If:
            is_add, x = parse_expr(line.expr)
            op, y = parse_cond(line.cond)
            if op == "<":
                cond, notcond = (-math.inf, y - 1), (y, math.inf)
            else:
                cond, notcond = (y + 1, math.inf), (-math.inf, y)

            new: list[Interval] = []
            for iv in opts:
                before = clip(invert(iv, is_add, x), *cond)
                if before:
                    new.append(before)
                same = clip(iv, *notcond)
                if same:
                    new.append(same)
            opts = new

        opts = merge(opts)

    return sum(hi - lo + 1 for lo, hi in opts)


if __name__ == "__main__":
    print(solve(load("days/day_11/in.txt")))
