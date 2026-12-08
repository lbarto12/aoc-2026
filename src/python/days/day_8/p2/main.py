from math import isqrt
from random import seed

from utils.types import Vec2

from ..load import load

from days.day_8.types import Input

# the string will always end with the character we were last starting on
# the size of the string will be at least some large triangular number

# ok ok, so
# this is obviously about triangular numbers.
# each operation adds one more char to the string each time
#
# So our answer is going to exist somewhere in chunk N.
# The chunks are (after len(seed)) 1 + 2 + 3 + ... + N
#
# We can say with certainty that if position p is in step N, then we
# can straight up just move position p back to index N + the distance from p
# to the start of chunk N.
#
# If we repeat this process for all 16 numbers in the expected, we can walk
# all the way back to the seed, and find the initial number.
#
# This is skips massive amounts of the string at a time, and obviously we don't
# actually have to generate anything.
#


def get_step(p: int) -> Vec2[int]:  # step, position in step. triangular number calc
    m: int = (isqrt(8 * (p - 1) + 1) - 1) // 2
    return m + 1, p - m * (m + 1) // 2


def solve(data: Input) -> str:
    data.start += 100000000000000
    n_s: int = len(data.seed)

    positions: list[int] = []

    for p in range(data.start, data.start + data.length):
        while p > n_s:
            step, off = get_step(p - n_s)
            p = 2 * step - off
        positions.append(p - 1)

    return "".join(data.seed[i] for i in positions)


if __name__ == "__main__":
    print(solve(load("days/day_8/in.txt")))


# RESET = "\x1b[0m"
#
#
# def _rgb(r: int, g: int, b: int) -> str:
#     return f"\x1b[38;2;{r};{g};{b}m"
#
#
# CHAR_COLORS = {
#     "n": _rgb(230, 85, 85),  # red
#     "c": _rgb(240, 160, 60),  # orange
#     "t": _rgb(235, 215, 80),  # yellow
#     "k": _rgb(120, 200, 90),  # green
#     "d": _rgb(70, 200, 190),  # teal
#     "b": _rgb(80, 140, 240),  # blue
#     "w": _rgb(160, 110, 230),  # purple
#     "v": _rgb(235, 110, 190),  # pink
# }
#
#
# def colorize(text: str) -> str:
#     return "".join(
#         CHAR_COLORS[ch] + ch + RESET if ch in CHAR_COLORS else ch for ch in text
#     )
#
#
# def colorize_block(text: str) -> str:
#     return "".join(
#         CHAR_COLORS[ch] + "█" + RESET if ch in CHAR_COLORS else ch for ch in text
#     )
#
