from dataclasses import dataclass

from utils.types import Vec2


@dataclass
class If:
    cond: str
    expr: str


type Expr = str


type Interval = Vec2[int]
