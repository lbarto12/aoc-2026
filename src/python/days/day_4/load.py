def load(path: str) -> list[str]:
    with open(path) as file:
        return [i.strip() for i in file.readlines()]
