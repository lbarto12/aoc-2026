from typing import cast

from days.day_5.types import Button


def load(path: str) -> list[Button]:
    with open(path) as file:
        buttons: list[str] = file.read().strip().split(" ")
        funcs: list[Button] = []

        for button in buttons:
            c: str = button[1:-1]
            if c == "oct":
                funcs.append(lambda x: f"{int(x):o}")
            elif c == "bksp":
                funcs.append(lambda x: x[:-1] or "0")
            elif "->" in c:
                funcs.append(lambda x, c=c: x.replace(c[0], c[-1]))
            elif c[0] in "*/":
                funcs.append(
                    lambda x, c=c: cast(str, eval(f"str(int(int({x}) {c[0]} {c[1]}))"))
                )
            else:
                funcs.append(lambda x, c=c: x + c if x != "0" else c)

        return funcs
