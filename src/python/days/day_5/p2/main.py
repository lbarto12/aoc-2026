from collections import deque
from typing import Callable

from ..load import load


def solve(buttons: list[Callable[[str], str]]) -> int:
    seen: set[str] = set()
    q: deque[str] = deque(["0"])

    while q:
        nxt: str = q.popleft()
        if nxt in seen:
            continue
        seen.add(nxt)

        for f in buttons:
            if len(n := f(nxt)) > 4:
                continue
            q.append(n)

    return sum(map(int, seen))


if __name__ == "__main__":
    print(solve(load("days/day_5/in.txt")))
