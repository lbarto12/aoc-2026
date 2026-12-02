from ..load import load


def solve(data: str) -> int:
    return 6 * len(data) - 5


if __name__ == "__main__":
    print(solve(load("days/day_2/in.txt")))
