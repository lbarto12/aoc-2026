from ..load import load

from days.day_8.types import Input


def solve(data: Input) -> str:
    res: str = data.seed
    n: int = 0
    while len(res) <= data.start + data.length:
        res += res[n : 2 * n + 1][::-1]
        print(res)
        n += 1

    return res[data.start - 1 : data.start - 1 + data.length]


if __name__ == "__main__":
    print(solve(load("days/day_8/in.txt")))
