def try_fold(s: str) -> int:
    fold: list[str] = list(s.strip("?") or "?")

    for n in range(1, len(fold) + 1):
        rep: list[str] = fold[:n]

        i: int = n
        while i <= len(fold):
            for x in range(n):
                if i + x >= len(fold):
                    return len(rep)
                opts: set[str] = {rep[x], fold[i + x]}
                if len(opts) == 2:
                    if "?" in opts:
                        (item,) = opts - {"?"}
                        rep[x] = item
                    else:
                        break
            else:
                i += n
                continue
            break

    return -1
