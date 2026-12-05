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

For the first part, we only need to consider the first `3` button presses. So the real optimization here is to not recount functions selected by using generic combinations helpers.

The general logic here is this:

```math
\(\text{Result} = \sum_{x \in R} x, \quad \text{where } R = \bigcup_{k=1}^{3} \left\{ \text{int}\big((f_k \circ \dots \circ f_1)(s_0)\big) \;\middle\vert{}\; f_1, \dots, f_k \in B \right\}\)
```

So in python:

```python

```
