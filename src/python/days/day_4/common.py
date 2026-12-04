def try_fold(s: str) -> int:
    fold: list[str] = list(s.strip("?") or "?")

    for n in range(1, len(fold) + 1):
        rep: list[str] = fold[:n]

        for i in range(n, len(fold) + n, n):
            for x in range(n):
                if i + x >= len(fold):
                    return len(rep)
                opts: set[str] = {rep[x], fold[i + x]}
                if len(opts) == 2:
                    if "?" in opts:
                        (o,) = opts - {"?"}
                        rep[x] = o
                    else:
                        break
            else:
                continue
            break

    return -1
