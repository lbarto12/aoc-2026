from days.day_9.common import deduce_p1, score

from ..load import load


def solve(data: list[list[str]]) -> int:

    data = deduce_p1(data)

    print(*["".join(i) for i in data], sep="\n")
    return score(data)


if __name__ == "__main__":
    print(solve(load("days/day_9/in.txt")))
