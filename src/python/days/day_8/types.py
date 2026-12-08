from dataclasses import dataclass


@dataclass
class Input:
    seed: str
    start: int
    length: int
