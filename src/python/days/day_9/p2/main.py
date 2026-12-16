from dataclasses import dataclass, field

from days.day_9.load import load
from days.day_9.types import Cell, Edge

# This was ass

OPENINGS: dict[str, str] = {
    "|": "UD",
    "-": "LR",
    "F": "DR",
    "7": "DL",
    "L": "UR",
    "J": "UL",
}
SHAPE_BY_OPENINGS: dict[frozenset[str], str] = {
    frozenset(dirs): shape for shape, dirs in OPENINGS.items()
}
PRINT_COST: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
OFFSETS: dict[str, Cell] = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


class Contradiction(Exception):
    pass


def edge(a: Cell, b: Cell) -> Edge:
    return frozenset((a, b))


@dataclass
class SolverState:
    edge_in_loop: dict[Edge, bool] = field(default_factory=dict)
    other_end: dict[Cell, Cell] = field(default_factory=dict)
    path_length: dict[Cell, int] = field(default_factory=dict)
    to_recheck: list[Cell] = field(default_factory=list)

    def copy(self) -> SolverState:
        return SolverState(
            dict(self.edge_in_loop), dict(self.other_end), dict(self.path_length), []
        )


class Board:
    def __init__(self, grid: list[str]) -> None:
        self.grid: list[str] = grid
        self.tiles: set[Cell] = {
            (x, y)
            for y, row in enumerate(grid)
            for x, ch in enumerate(row)
            if ch != "#"
        }
        self.neighbours: dict[Cell, dict[str, Cell]] = {
            (x, y): {
                direction: (x + dx, y + dy)
                for direction, (dx, dy) in OFFSETS.items()
                if (x + dx, y + dy) in self.tiles
            }
            for x, y in self.tiles
        }
        self.tile_count: int = len(self.tiles)

    def connections(self, state: SolverState, tile: Cell) -> int:
        return sum(
            state.edge_in_loop.get(edge(tile, n), False)
            for n in self.neighbours[tile].values()
        )

    def set_edge(self, state: SolverState, a: Cell, b: Cell, in_loop: bool) -> None:
        key: Edge = edge(a, b)
        if key in state.edge_in_loop:
            if state.edge_in_loop[key] != in_loop:
                raise Contradiction
            return
        state.edge_in_loop[key] = in_loop
        state.to_recheck += [a, b]
        if not in_loop:
            return
        if self.connections(state, a) > 2 or self.connections(state, b) > 2:
            raise Contradiction

        far_end_a: Cell = state.other_end[a]
        far_end_b: Cell = state.other_end[b]
        if far_end_a == b:
            if state.path_length[a] != self.tile_count:
                raise Contradiction
            return
        merged_length: int = state.path_length[far_end_a] + state.path_length[far_end_b]
        state.other_end[far_end_a], state.other_end[far_end_b] = far_end_b, far_end_a
        state.path_length[far_end_a] = state.path_length[far_end_b] = merged_length

        if (
            2 < merged_length < self.tile_count
            and far_end_b in self.neighbours[far_end_a].values()
        ):
            self.set_edge(state, far_end_a, far_end_b, False)

    def propagate(self, state: SolverState) -> None:
        while state.to_recheck:
            tile: Cell = state.to_recheck.pop()
            edge_states: list[bool | None] = [
                state.edge_in_loop.get(edge(tile, n))
                for n in self.neighbours[tile].values()
            ]
            connected: int = edge_states.count(True)
            undecided: int = edge_states.count(None)
            if connected > 2 or connected + undecided < 2:
                raise Contradiction
            if undecided and (connected == 2 or connected + undecided == 2):
                fill_with: bool = connected < 2
                for n in self.neighbours[tile].values():
                    if edge(tile, n) not in state.edge_in_loop:
                        self.set_edge(state, tile, n, fill_with)

    def first_undecided_edge(self, state: SolverState) -> tuple[Cell, Cell] | None:
        for tile in self.tiles:
            for n in self.neighbours[tile].values():
                if edge(tile, n) not in state.edge_in_loop:
                    return tile, n
        return None

    def solve(self, state: SolverState) -> SolverState:
        self.propagate(state)
        undecided: tuple[Cell, Cell] | None = self.first_undecided_edge(state)
        if undecided is None:
            return state
        a, b = undecided
        for guess in (True, False):
            attempt: SolverState = state.copy()
            try:
                self.set_edge(attempt, a, b, guess)
                return self.solve(attempt)
            except Contradiction:
                pass
        raise Contradiction

    def initial_state(self) -> SolverState:
        state = SolverState(
            other_end={tile: tile for tile in self.tiles},
            path_length={tile: 1 for tile in self.tiles},
            to_recheck=list(self.tiles),
        )
        for x, y in self.tiles:
            shape: str = self.grid[y][x]
            if shape not in OPENINGS:
                continue
            for direction in "UDLR":
                neighbour: Cell | None = self.neighbours[(x, y)].get(direction)
                opens: bool = direction in OPENINGS[shape]
                if neighbour is not None:
                    self.set_edge(state, (x, y), neighbour, opens)
                elif opens:
                    raise Contradiction
        return state

    def shape_at(self, state: SolverState, tile: Cell) -> str:
        directions: frozenset[str] = frozenset(
            d
            for d, n in self.neighbours[tile].items()
            if state.edge_in_loop[edge(tile, n)]
        )
        return SHAPE_BY_OPENINGS[directions]


def score(board: Board, state: SolverState) -> int:
    return sum(
        PRINT_COST[board.shape_at(state, (x, y))] * (1 + y + 1000 * x)
        for x, y in board.tiles
    )


def solve(data: list[list[str]]) -> int:
    board: Board = Board(["".join(i) for i in data])
    solved: SolverState = board.solve(board.initial_state())

    return score(board, solved)


if __name__ == "__main__":
    print(solve(load("days/day_9/in.txt")))
