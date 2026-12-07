from utils.types import Vec2

from ..load import load


def solve(data: dict[str, Vec2[int]]) -> str:
    return f"{data['SHOVEL']}"[1:-1].replace(" ", "")


if __name__ == "__main__":
    print(solve(load("days/day_7/in.txt")))
