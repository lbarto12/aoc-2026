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

Part 2 says we can now order the instructions however we like, and asks for the longest possible distance travelled. This had a much more interesting mathematical property, facilitated by the provided input.

For starters, the longest possible distance between two instructions `i₀` and `i₁`, is if those instructions are the same color. The distance covered would be 

If we assume that our input contains all of the colors in `"roygbv"`
