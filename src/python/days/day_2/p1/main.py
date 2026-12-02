from ..load import load


def solve(data: str) -> int:
    inst: str = "roygbv"

    p: int = 1
    for i in data:
        while inst[p % 6] != i:
            p += 1
        p += 1

    return p - 1


if __name__ == "__main__":
    print(solve(load("days/day_2/in.txt")))
