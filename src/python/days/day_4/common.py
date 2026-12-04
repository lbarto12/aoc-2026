def try_fold(s: str) -> int:
    fold: str = s.strip("?") or "?"

    for n in range(1, len(fold) + 1):
        rep: list[str] = list(fold[:n])

        for i in range(n, len(fold)):
            c, r = fold[i], rep[i % n]
            if r == "?":
                rep[i % n] = c
            elif c != "?" and c != r:
                break
        else:
            return n

    return -1
