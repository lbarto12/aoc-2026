from ..load import load

inst: str = "roygbv"


def solve(data: str) -> int:
    p = 1
    for x, i in enumerate(data):
        while inst[p % 6] != i:
            p += 1
        p += 1

    return p - 1


if __name__ == "__main__":
    print(solve(load("days/day_2/in.txt")))
