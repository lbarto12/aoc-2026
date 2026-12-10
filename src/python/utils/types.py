from collections.abc import MutableSequence, Sequence


type Vec2[T] = tuple[T, T]

type P2D = tuple[int, int]

type Grid[T] = Sequence[Sequence[T]]
type MutableGrid[T] = Sequence[MutableSequence[T]]
