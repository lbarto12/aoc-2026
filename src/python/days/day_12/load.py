import re
from typing import cast

from days.day_12.types import Room


def load(path: str) -> list[Room]:
    with open(path) as file:
        chunks: list[str] = file.read().strip().split("\n\n\n")

        result: list[Room] = []
        for chunk in chunks:
            header, rm, exp = chunk.split("\n\n")

            id: str = cast(str, re.findall(r"\"(\w+)\"", header)[0])
            pattern: list[str] = rm.split("\n")
            expansion: list[str] = exp.split("\n")

            result.append(Room(id, pattern, expansion))

        return result
