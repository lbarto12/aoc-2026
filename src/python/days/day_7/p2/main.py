from ..load import load_p2
from ..types import Equation

import numpy as np
import numpy.typing as npt

# def get_same(relations: dict[str, list[str]], line: str, slf: str) -> list[str]:
#     res: list[str] = []
#     for id, e in relations.items():
#         for ln in e:
#             if ln == line and id != slf:
#                 res.append(id)
#     return res
#
#
# def get_inclusive(relations: dict[str, list[str]], opt: str) -> list[str]:
#     pass
#
#
# def solve(relations: dict[str, list[str]], data: dict[str, Vec2[int]]) -> str:
#     # print(*data.items(), sep="\n")
#     assertions: list[str] = []
#     seen: set[str] = set()
#     q: deque[str] = deque(["X"])
#     while q:
#         print(f"{q=}")
#         nxt: str = q.popleft()
#         print(f"eval({nxt})")
#         if nxt in seen:
#             continue
#         seen.add(nxt)
#
#         if nxt in data:
#             print("found")
#             break  ##
#
#         opts: list[str] = relations[nxt]
#         for opt in opts:
#             print(opt)
#             same = get_same(relations, opt, nxt)
#             for s in same:
#                 assertions.append(f"{nxt} == {s}")
#
#             if "between" in opt:
#                 left, right = (s := opt.split(" "))[-3], s[-1]
#                 q += [left, right]
#
#     print(*assertions, sep="\n")
#     return ""


# def names_in(instruction: str) -> list[str]:
#     return [w for w in instruction.split() if w.isupper()]
#
#
# def find_siblings(relations: dict[str, list[str]], id: str) -> list[str]:
#     """Other ids that share an instruction with `id`."""
#     opts: list[str] = []
#     for v in relations.values():
#         if id in v:
#             opts += [i for i in v if i != id]
#     return opts
#
#
# def find_instructions(relations: dict[str, list[str]], id: str) -> list[str]:
#     """Instructions that define `id`."""
#     return [k for k, v in relations.items() if id in v]
#
#
# def find_keys(relations: dict[str, list[str]], id: str) -> list[str]:
#     """Instructions that reference `id`."""
#     return [k for k in relations if id in names_in(k)]
#
#
# def ids_from_instruction(
#     relations: dict[str, list[str]], instruction: str
# ) -> list[str]:
#     """Ids defined by `instruction`."""
#     return relations.get(instruction, [])
#
#
# def solve(relations: dict[str, list[str]], data: dict[str, Vec2[int]]) -> str:
#     # print(find_siblings(relations, "X"))
#     # print(find_keys(relations, "NBG"))
#     # print(ids_from_instruction(relations, "is -217,-170 from NBG"))
#     #
#     print(find_instructions(relations, "RTDM"))
#     # print(find_instructions(relations, "FDSR"))
#
#     # print(find_siblings(relations, "SHNCNW"))
#     # print(find_siblings(relations, "PCSH"))
#     # print(find_instructions(relations, "SHNCNW"))
#     # print(find_instructions(relations, "PCSH"))
#
#     # print("MVPCNB" in data)
#     # print("SNFF" in data)
#
#     q: deque[str] = deque(["X"])
#     seen: set[str] = set()
#     while q:
#         step: str = q.popleft()
#
#         if step in seen:
#             continue
#         seen.add(step)
#
#         print("\nSTEP:", step)
#
#         siblings = find_siblings(relations, step)
#         if siblings:
#             print("Found siblings:", siblings)
#             for sibling in siblings:
#                 if sibling not in seen:
#                     q.append(sibling)
#
#         keys = find_keys(relations, step)
#         if keys:
#             print(f"found {step} keys:", keys)
#             for key in keys:
#                 if key not in seen:
#                     q.append(key)
#
#         inst_incl = ids_from_instruction(relations, step)
#         if inst_incl:
#             print("found ids:", inst_incl)
#             print(inst_incl)
#             for id in inst_incl:
#                 print("here")
#                 if id not in seen:
#                     print("and here")
#                     q.append(id)
#
#         instructions = find_instructions(relations, step)
#         if instructions:
#             print("found instructions:", instructions)
#             for instruction in instructions:
#                 if instruction not in seen:
#                     q.append(instruction)
#
#         if " " in step:  # it's an instruction
#             for r in names_in(step):
#                 if r not in seen:
#                     q.append(r)
#
#     print("constructible from:", [i for i in seen if i in data])
#
#     return ""


# 1000% transparency here, I *did not* solve this on my own. I couldn't
# figure out the linalg component, and as you can see from my attempts above,
# I did A LOT of work to deduce, only to figure out that X was not ultimately
# deducable from equivalencies. I checked the reddit for part 2, and only part 2
def solve(equations: list[Equation]) -> str:
    names: list[str] = sorted({n for coeffs, _ in equations for n in coeffs})
    col: dict[str, int] = {n: i for i, n in enumerate(names)}

    a: npt.NDArray[np.float64] = np.zeros((len(equations), len(names)))
    b: npt.NDArray[np.float64] = np.zeros((len(equations), 2))
    for row, (coeffs, rhs) in enumerate(equations):
        for name, k in coeffs.items():
            a[row, col[name]] += k
        b[row] = rhs

    sol: npt.NDArray[np.float64] = np.linalg.lstsq(a, b, rcond=None)[0]
    i: int = col["X"]
    x: int = round(sol.item(i, 0))
    y: int = round(sol.item(i, 1))
    return f"{x},{y}"


if __name__ == "__main__":
    print(solve(load_p2("days/day_7/in.txt")))
