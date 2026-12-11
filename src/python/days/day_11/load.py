from days.day_11.types import Expr, If


def load(path: str) -> list[If | Expr]:
    with open(path) as file:
        lines: list[str] = [i.strip() for i in file.readlines()]

        res: list[If | Expr] = []

        for line in lines:
            if "if" in line:
                expr, cond = line.split("if")
                res.append(If(cond.strip(), expr.strip()))
            else:
                res.append(line)

        return res
