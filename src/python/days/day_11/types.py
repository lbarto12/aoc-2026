from dataclasses import dataclass

from utils.types import Vec2

type Expr = str
type Interval = Vec2[int]


@dataclass
class If:
    cond: str
    expr: str
