# Day 4
Written for my friends also competing :)

The general concept for this question is to find the smallest, repeating pattern that fits into the provided barcode.

There are several thing to get caught up on here in terms of an implementation, but there are some truths that we can prove that make a programmatic solution a lot simpler.

The major assumption we can make is that because the only colors that must be matched appear within the first and last non-? characters, the beginning and ending of the barcode are irrelevant. Consider:

`?abc`

If we find the shortest repeating substring ('abc'), we can choose to start on n\[-(number of leading '?' characters)\], which is n\[-1\] == 'c'; and ans == 'cab'

For

`??abc`

n\[-2\] == b. so ans == 'bca'.

As a result, the subsequent '?' are also irrelevant. And given the lengths of all these solutions are the same, we need only consider the span of characters between these margins. If no inner characters exist, the answer is 1, so leave a single '?'. So, step 1 is:

```python
fold: str = s.strip('?') or '?'
```

As an extension of this assumption, it is completely valid to simply check all the possible repeated substrings that start with the first `n` characters from the first non-? character. So:

```python
for n in range(1, len(fold) + 1):
    rep: list[str] = list(fold[:n])
```

Then, we only need to crawl across the remainder of `fold` to check if at any point, two distinct non-? characters overlap in their position `(mod n)`. If a position is '?', then the next non-? character will overwrite it, to assume that slot in the repeating pattern.

```python
for i in range(n, len(fold)):
    c, r = fold[i], rep[i % n]
    if r == "?":
        rep[i % n] = c
    elif c != "?" and c != r:
        break
else:
    return n
```
