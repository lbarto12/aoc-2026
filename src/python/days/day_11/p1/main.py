from days.day_11.types import Expr, If

from ..load import load


def solve(data: list[If | Expr]) -> int:
    scope: dict[str, int] = {"acc": 2026}

    for line in data:
        if type(line) is If:
            exec(
                f"if {line.cond}: {line.expr}",
                scope,
            )
        else:
            exec(
                f"{line}",
                locals=scope,
            )

    return scope["acc"]


if __name__ == "__main__":
    print(solve(load("days/day_11/in.txt")))
