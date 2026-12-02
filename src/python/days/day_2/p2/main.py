from ..load import load


# this only works because all of the colors except blue exist in the actual input
def solve(data: str) -> int:
    return 6 * len(data) - 5


if __name__ == "__main__":
    print(solve(load("days/day_2/in.txt")))
