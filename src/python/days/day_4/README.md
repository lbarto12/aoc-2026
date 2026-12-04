# Day 4

The general concept for this question is to find the smallest, repeating pattern that fits into the provided barcode.

There are several thing to get caught up on here in terms of an implementation, but there are some truths that we can prove that make a programmatic solution a lot simpler.

The first assumption we can make is that because the only colors that must be matched appear within the first and last non-? characters, the beginning and ending of the barcode are irrelevant. Consider:

`?abc`

If we find the shortest repeating substring ('abc'), we can choose to start on n\[-(number of leading '?' characters)\], which is n\[-1\] == 'c'; and ans == 'cab'

For

`??abc`

n\[-2\] == b. so ans == 'bca'.

As a result, the subsequent '?' are also irrelevant. And given the lengths of all these solutions are the same, we need only consider the span of characters between these margins. If no inner characters exist, the answer is 1, so leave a single '?'. So, step 1 is:

```python
fold: str = s.strip('?') or '?'
```


```
```
