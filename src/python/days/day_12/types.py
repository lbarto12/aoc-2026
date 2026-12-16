from dataclasses import dataclass


@dataclass
class Room:
    id: str
    pattern: list[str]
    expansion: list[str]


type Port = str  # "T" "B" "L" "R" doors, "<" left edge, ">" right edge
type DistTable = dict[Port, dict[Port, int]]
type Node = tuple[int, int, Port] | str  # (child x, child y, port) or "SRC" / "SINK"
type Graph = dict[Node, list[tuple[Node, int]]]
