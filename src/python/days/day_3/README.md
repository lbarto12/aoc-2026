# Day 3
A description of my solution for my friends

This problem was a classic count-squares problem. With part 1 being restricted to strictly squares that are rotated such that their sides are parallel to the x/y axes.

## Part 1
For the first part, it's easy enough to realize that:

For any tree (x, y), and some constant c, a square exists iff (x + c, y), (x, y + c), and (x + c, y + c) are all *also* trees. This has the added benefit of never double counting squares, as we always orient from the top corner.

For preparing data, we can place trees in a `set[Vec2]` to facilitate O(1) lookup, at the cost of some spatial efficiency.

```python
w, h = len(data[0]), len(data)

result: int = 0

trees: set[Vec2[int]] = {
    (x, y) for x, row in enumerate(data) for y, c in enumerate(row) if c == "#"
}
```

Then, for all trees in `trees`, we fan out, to the right and down, at the same rate with a variable `i`. We choose the `min(w - x, h - y)` as our range. 

```python
for x, y in trees
    for i in range(min(w - x, h - y))
```

Then, we check if the points generated from the above equations all exist within trees. If they do, then we know a square can be formed.

```python
    c: bool = len(trees.intersection({(x + i, y), (x, y + i), (x + i, y + i)})) == 3
    result += int(c)
```

## Part 2
For the second part, we need to construct a formula that accounts for rotated squares. This means our perpendicular fanning strategy no longer works for this part.

Since squares, even when rotated on a integer-only 2d vector space, retain their properties of even side lengths, and uniform 90 degree internal angles, we can develop a vector `v` between two corners `a` and `b` of the square and extrapolate the result by rotating `v` 90 degrees clockwise from `a` and `b`.

Once we have obtained the initial vector `v`, and then the rotated vector `v'` between points `a` and `b`, we can find points `c` and `d`:

`c = a + v'`
`d = b + v'`

<img width="1232" height="982" alt="image" src="https://github.com/user-attachments/assets/910be788-a50d-448f-b03d-af18990d840c" />

And thus, the rotated square `x` has points `{a, b, c, d}`

We prepare the data the same way we did in part 1., and define a function for checking if points `a` and `b` can extrapolate points `c` and `d` to form a square `s` in `trees`

```python
def has_square(trees: set[Vec2[int]], a: Vec2[int], b: Vec2[int]) -> bool:
    ...
```

In this function, we calculate the initial vector `v` between `a` and `b`, and rotate it:

```python
    v: Vec2[int] = rotate_cw((b[0] - a[0], b[1] - a[1]))
```

Then we infer the points `c` and `d`:

```python
    c: Vec2[int] = t_add(a, v)
    d: Vec2[int] = t_add(b, v)
```


And finally, we check whether `c` and `d` are both also in `trees`, forming `s`:

```python
    return len(trees.intersection({c, d})) == 2 # true if both c and d exist in trees
```


In our main function now, to properly organize the data, we must first sort it such that vectors are ordered from closest to the top left, to the closest to the bottom right.

```python
it: list[Vec2[int]] = sorted(list(trees), key=lambda x: (x[1], x[0]))
```


This allows us to only consider combinations of vectors exactly forward from our currently location, and prevents duplicate squares from forming on all points:

```python
return sum(has_square(trees, a, b) for a, b in combinations(it, 2) if b[0] > a[0])
```

