import re
from collections import deque
from typing import cast

from days.day_7.types import Equation
from utils.tuples.transform import t_add
from utils.types import Vec2


def load(path: str) -> dict[str, Vec2[int]]:
    with open(path) as file:
        lines: list[str] = [i.strip() for i in file]

        result: dict[str, Vec2[int]] = {}

        q: deque[str] = deque(lines)
        repeats: int = 0
        while q:
            if repeats >= len(q) * 2:
                break

            line: str = q.popleft()

            if "at" in line:
                id: str = line.split(" ")[0]  # pyright: ignore[reportRedeclaration]
                left, right = cast(Vec2[str], re.findall(r"(\d+),(\d+)", line)[0])
                result[id] = (int(left), int(right))
            elif "from" in line:
                split: list[str] = line.split(" ")  # pyright: ignore[reportRedeclaration]
                id: str = split[0]
                ref: str = split[-1]
                if ref not in result:
                    q.append(line)
                    repeats += 1
                    continue
                x, y = cast(Vec2[str], re.findall(r"(\-*\d+),([\+\-]\d+)", line)[0])
                y = y.replace("+", "")
                result[id] = t_add(result[ref], (int(x), int(y)))
            elif "between" in line:
                split: list[str] = line.split(" ")
                id, aid, bid = split[0], split[-3], split[-1]
                if aid not in result or bid not in result:
                    q.append(line)
                    repeats += 1
                    continue
                a, b = result[aid], result[bid]
                result[id] = (
                    min(a[0], b[0]) + abs(a[0] - b[0]) // 2,
                    min(a[1], b[1]) + abs(a[1] - b[1]) // 2,
                )
            repeats = 0

        return result


def load_p2(path: str) -> list[Equation]:
    with open(path) as file:
        lines: list[str] = [line.strip() for line in file if line.strip()]

    equations: list[Equation] = []
    for line in lines:
        words: list[str] = line.split()
        name: str = words[0]
        nums: list[int] = [
            int(n) for n in cast(list[int], re.findall(r"[+-]?\d+", line))
        ]
        coeffs: dict[str, float] = {name: 1.0}

        if "at" in words:  # N = (x, y)
            equations.append((coeffs, (nums[0], nums[1])))
        elif "from" in words:  # N - R = (dx, dy)
            ref: str = words[-1]
            coeffs[ref] = coeffs.get(ref, 0.0) - 1.0
            equations.append((coeffs, (nums[0], nums[1])))
        else:  # N - A/2 - B/2 = 0
            for other in (words[-3], words[-1]):
                coeffs[other] = coeffs.get(other, 0.0) - 0.5
            equations.append((coeffs, (0, 0)))

    return equations
