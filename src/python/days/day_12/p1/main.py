import heapq
from collections import deque

from days.day_12.types import DistTable, Graph, Node, Port, Room
from utils.array.grids import adjacent4, getxy, in_bounds
from utils.types import Vec2

from ..load import load


def compute_paths(expand: list[str]) -> dict[str, dict[str, int]]:

    positions: dict[Vec2[int], str] = {
        (len(expand[0]) // 2, 0): "T",
        (len(expand[0]) // 2, len(expand) - 1): "B",
        (0, len(expand) // 2): "L",
        (len(expand[0]) - 1, len(expand) // 2): "R",
    }

    result: dict[str, dict[str, int]] = {"T": {}, "B": {}, "L": {}, "R": {}}

    for pos in positions:
        seen: set[Vec2[int]] = set()
        q: deque[tuple[Vec2[int], int]] = deque([(pos, 0)])

        while q:
            nxt, d = q.popleft()
            if nxt in seen or not in_bounds(expand, nxt) or getxy(expand, nxt) == "#":
                continue
            seen.add(nxt)

            if (
                nxt != pos
                and nxt in positions
                and positions[nxt] not in result[positions[pos]]
            ):
                result[positions[pos]][positions[nxt]] = d

            for new in adjacent4(nxt):
                q.append((new, d + 1))

    return result


def solve_rooms(data: list[Room]) -> dict[str, dict[str, dict[str, int]]]:
    return {r.id: compute_paths(r.expansion) for r in data}


def add_edges(table: DistTable) -> DistTable:
    table["<"] = dict(table["L"])
    for row in table.values():
        if "R" in row:
            row[">"] = row["R"]
    return table


def combine(template: list[str], child: dict[str, DistTable]) -> DistTable:
    n: int = len(template)
    adj: Graph = {}

    def edge(u: Node, v: Node, w: int) -> None:
        adj.setdefault(u, []).append((v, w))

    for y in range(n):
        for x in range(n):
            for a, row in child[template[y][x]].items():
                for b, d in row.items():
                    edge((x, y, a), (x, y, b), d)
            if x + 1 < n:
                edge((x, y, "R"), (x + 1, y, "L"), 1)
                edge((x + 1, y, "L"), (x, y, "R"), 1)
            if y + 1 < n:
                edge((x, y, "B"), (x, y + 1, "T"), 1)
                edge((x, y + 1, "T"), (x, y, "B"), 1)
        edge("SRC", (0, y, "<"), 0)
        edge((n - 1, y, ">"), "SINK", 0)

    m: int = n // 2
    doors: dict[Port, Node] = {
        "T": (m, 0, "T"),
        "B": (m, n - 1, "B"),
        "L": (0, m, "L"),
        "R": (n - 1, m, "R"),
    }
    srcs: dict[Port, Node] = doors | {"<": "SRC"}
    dsts: dict[Port, Node] = doors | {">": "SINK"}

    result: DistTable = {}
    for a, s in srcs.items():
        dist: dict[Node, int] = {s: 0}
        heap: list[tuple[int, int, Node]] = [(0, 0, s)]
        tie: int = 1
        while heap:
            d, _, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v, w in adj.get(u, []):
                nd: int = d + w
                if v not in dist or nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, tie, v))
                    tie += 1
        result[a] = {b: dist[t] for b, t in dsts.items() if t in dist and t != s}
    return result


def create_memo(data: list[Room]) -> dict[str, list[str]]:
    return {r.id: r.pattern for r in data}


def solve(data: list[Room], depth: int = 9) -> int:
    level: dict[str, DistTable] = {
        r.id: add_edges(compute_paths(r.expansion)) for r in data
    }
    templates: dict[str, list[str]] = create_memo(data)
    for _ in range(depth):
        level = {k: combine(templates[k], level) for k in templates}
    return level["T"]["<"][">"]


if __name__ == "__main__":
    print(solve(load("days/day_12/in.txt")))
