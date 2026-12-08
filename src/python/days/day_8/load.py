from days.day_8.types import Input


def load(path: str) -> Input:
    with open(path) as file:
        lines: list[str] = [i.strip() for i in file.readlines()]
        seed, start, length = [i.split(" ")[-1] for i in lines]

        return Input(seed=seed, start=int(start), length=int(length))
