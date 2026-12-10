def load(path: str) -> list[list[str]]:
    with open(path) as file:
        chunks: list[str] = file.read().strip().split("\n\n")
        result: list[list[str]] = []

        for chunk in chunks:
            lines: list[str] = chunk.split("\n")
            result.append(lines)

        return result
