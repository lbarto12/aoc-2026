from collections import Counter

from ..load import load


inst: str = "roygbv"
order: str = "rbovyg"


def solve(data: str) -> int:
    return sum(x * 6 for _, x in Counter(data).items()) - 5


if __name__ == "__main__":
    print(solve(load("days/day_2/in.txt")))
