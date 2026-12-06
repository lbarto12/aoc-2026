from collections import defaultdict


def load(path: str) -> defaultdict[int, set[int]]:
    with open(path) as file:
        result: defaultdict[int, set[int]] = defaultdict(set)

        lines: list[str] = [i.strip() for i in file.readlines()]

        for line in lines:
            l, r = line.split("-")
            s = set(map(int, r.split(",")))
            for x in s:
                result[x].add(int(l))
            result[int(l)] |= s

        return result
