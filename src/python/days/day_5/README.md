# Day 5

Today's question was a relatively simple combinations question. Given a set of buttons that represent some mutation of a string, determine the sum all *distinct* numbers that can be formed.

So, a button can be represented as:

```
b(x) = <some transform>(x)
```

And pressing a series of buttons as:

```
b₀ -> b₁ -> b₂ == b₂(b₁(b₀(x)))
```

The actual transformations are less important than deciding the correct combinations.

# Part 1

For the first part, we only need to consider the first `3` button presses. So the real optimization here is to not recount functions selected by not using generic combinations helpers.

The general logic here is this:

```math
Result = \sum_{x \in R} x, \quad \text{where } R = \bigcup_{k=1}^{3} \left\{ \text{int}\big((f_k \circ \dots \circ f_1)(s_0)\big) \;\middle\vert{}\; f_1, \dots, f_k \in B \right\}
```

So in python:

```python
res: set[int] = set()

for f in buttons:
    res.add(int(a := f("0")))
    for g in buttons:
        res.add(int(b := g(a)))
        for h in buttons:
            res.add(int(h(b)))

return sum(res)
```


# Part 2

The second part requires that we find how many distinct numbers < `9999` can be found with infinite button presses.

We require a BFS, as we will not know the total number of functions required to map all combinations if `B`.

The concept again is to map all sequences to some number between `0-9999`. Because multiple distinct sequences can result in the same output number, we can assert that any sequence of functions that leads to a number we've seen before can be terminated; since any superset of this sequence will have been considered by the chain that considered this number the first.

To achieve this, we can initialize two structures:

```python
seen: set[str] = set()
q: deque[str] = deque["0"]
```

Then, for the next button in the queue, we check if we've been here, and terminate if so. This will ensure that any subsequent function chain that reached this number cannot form infinite loops.

```python
while q:
    nxt: str = q.popleft()
    if nxt in seen:
        continue
    seen.add(nxt)
```

Finally, we can queue all possible `next` button presses, using the result of that function to create the next iterations starting number. We also terminate if any transform maps to a number > `9999`:

```python
    for f in buttons:
        if len(n := f(nxt)) > 4:
            continue
        q.append(n)
```


Then, we can return the sum of all numbers in the resulting mapped space:

```python
return sum(map(int, seen))
```

