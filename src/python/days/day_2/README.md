# Day 2
Solution description for my friends

The concept of this problem is that a robot travels in a straight line across the repeating sequence `roygbv`. Both questions ask for the number of steps the robot takes given certain conditions.

## Part 1
The condition for part 1 is that the given instructions denote the exact order that the robot must visit each color.

Knowing that the robot cannot travel backwards, and that an instruction `i` refers to the *next* instance of `i`, we can simply start the robot at position `1` to account for an initial `r` instruction, and then crawl across the line until we find `i`. The total distance travelled across all instructions is answer to this problem. We can also take the position `p (mod len(sequence))` instead of pre-generating anything:

```python
inst: str = "roygbv"

p: int = 1
for i in data:
    while inst[p % 6] != i:
        p += 1
    p += 1

return p - 1
```


## Part 2

Part 2 says we can now order the instructions however we like, and asks for the distance if the robot were to repeatedly select the next furthest instruction. This had a much more interesting mathematical property, facilitated by the provided input.

For starters, the longest possible distance between two instructions `i₀` and `i₁`, is if those instructions are the same color. The distance covered would be `dist(i₀, i₁) == len(sequence)`. However, the longest distance between `i₁` and some different color instruction `i₂` is at most `len(sequence) - 1`

This suggests that one possible solution will be:

```
let n = |sequence|
dist(0, iᵣ) + n(count(iᵣ) - 1) + dist(iᵣ, iᵥ) + n(count(iᵥ) - 1) + dist(iᵥ, ...) + .
```

...when the colors are grouped in an order that maximizes the distance between two distinct colors. In this case `dist(iᵣ, iᵥ)` is the maximum of `5` steps, since `v` appears exactly `1` step before `r` in the sequence. We subtract `1` from each count because between `n` items, there will be `n - 1` gaps.

For a general solution, if we assume that our input contains all of the colors in `"roygbv"` then we can choose the order that maximizes steps: `r -> v -> b -> g -> y -> o`, for `5` steps between each grouping. However, we cannot assume this, as it is possible that some set of colors is missing from our input, and would break such a solution. So we would be forced to calculate the maximum distance to the next color before running the calculation.

However, for this problem there is actually no need to search for a general solution. If we take a look at my provided input, we can check how many of each color appear:

```python
Counter(data) = Counter({'r': 286, 'g': 207, 'y': 196, 'o': 182, 'v': 108})
```

Note, that `blue` never appears. This is certainly intentional. (this is true of everyone's input, this code will work for anyone, but will fail on some of the demo examples. Though, at the end I will explain why this doesn't actually matter)

Knowing blue is missing, and re-evaluating our options, we can find that the best order for the groupings is `r -5-> v -4-> g -5-> y -5-> o`. This order maximizes the gaps between colors by finding the furthest number from the current.

You may be tempted to want to maximize *all* the gaps, and start with `g` so the order is `g -5-> y -5-> o -5-> r -5-> v`, but remember that you *start* on an `r`. If you add the distance from the initial position, to the first instruction, these are the new ranges:

```
r -6-> r -5-> v -4-> g -5-> y -5-> o == 25
r -3-> g -5-> y -5-> o -5-> r -5-> v == 23
```

And given the context of the question, the robot wouldn't choose the smaller initial range.

Now that we know the optimal order, let's reintroduce our formula from earlier:

```
dist(0, iᵣ) + n(count(iᵣ) - 1) + dist(iᵣ, iᵥ) + n(count(iᵥ) - 1) + dist(iᵥ, ...) + ...
```

We know that `n = 6`, and we know the individual counts. So we can rewrite our entire formula as:

```
6 + 6(286 - 1) + 5 + 6(108 - 1) + 4 + 6(207 - 1) + 5 + 6(196 - 1) + 5 + 6(182 - 1)
6(286 + 108 + 207 + 196 + 182 - 5) + 25
```

It should now be noted that the inner sum, is exactly the length of the instruction set - 5. Let's call it `(x - 5)` where `x = len(data)`

```
6(x - 5) + 25
```

Finally, expanding this equation, we get:

```
6x - 30 + 25
6x - 5
```

And so, our final answer is:

```python
def solve(data: str) -> int:
    return 6 * len(data) - 5
```

## Why the missing blues don't actually matter
The simplest way to think about this is that the answer is

```
6x - (the total distance around the sequence, in reverse, to arrive at the first non-r color)
or
6x - (6 - the first non-r index)
```

This also provides a general solution if you want one. You can find `f` by finding the index of the first non-`r` color in the sequence that is present in the instruction set.

```
If set(data) = {r, o, y, g, v}, like our input -> f = 1
If set(data) = {r, y} -> f = 2
...
```

Which may seem confusing, but recall that the robot always selects the longest available distance. As such, the robot will *always walk backwards* around the color spectrum, no matter how many colors are present:

```
r -> v -> b -> g -> y -> o
r -> b -> y
r -> g -> o
```

We lose `1` step between every color, irrespective of whether the color was actually present in the instruction set or not. This is why `{r, o, y, g, v}` and `{o}` both have `f = 1`


Some examples:

```
If set(data) = {r, y, b}, then
f = 2
order = r -4-> b -4-> y
b is backwards from r by 2
y is backwards from b by 2
so the total non-travelled gap distance is 2 + 2 = 4
6x - (6 - f) = 6x - (6 - 2) = 6x - 4
```

```
If set(data) = {r, y, g}
f = 2
order = r -3-> g -5-> y
g is backwards from r by 3
y is backwards from g by 1
so the total non-travelled gap backwards is 3 + 1 = 4
6x - 4
```

```
If set(data) = {r, o, v}
f = 1
order = r -5-> v -2-> o
v is backwards from r by 1
o is backwards from v by 4
so the total non-travelled gap backwards is 1 + 4 = 5
6x - 5

If set(data) = {r}
there is no non-r index, so (6 - f) is not necessary
6x
```
