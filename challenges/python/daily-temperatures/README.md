# Daily Temperatures — Python

**Difficulty:** Medium  
**Topics:** Arrays, monotonic stack, amortized analysis

## Problem

Given a list of daily temperatures, return an array where each position tells how many days must pass until a strictly warmer temperature occurs. If no warmer future day exists, use `0`.

## Examples

```text
Input:  [73, 74, 75, 71, 69, 72, 76, 73]
Output: [1, 1, 4, 2, 1, 1, 0, 0]

Input:  [30, 40, 50, 60]
Output: [1, 1, 1, 0]

Input:  [90, 80, 70]
Output: [0, 0, 0]
```

Equal temperatures do not count as warmer.

## Approach: monotonic decreasing stack

Keep indices whose next warmer day has not been found yet. Their temperatures remain in decreasing (or equal) order.

For each new day:
1. While its temperature is strictly greater than the temperature at the index on top of the stack, pop that index.
2. The current index is the next warmer day, so the answer is the difference between the two indices.
3. Push the current index because its own answer may be found later.

Every index is pushed once and popped at most once. This makes the algorithm linear rather than checking every future day with a nested loop.

## Complexity

For `n` temperatures:

- **Time:** `O(n)` — each index enters and leaves the stack at most once.
- **Auxiliary space:** `O(n)` — the stack can contain all indices in a decreasing sequence. The returned answer also uses `O(n)` space.

## Contract and edge cases

- Empty input returns an empty list.
- Equal values are not warmer.
- Negative integer values are supported.
- Non-integer values, including booleans, raise `ValueError`.
- The input list is not modified.

## Run tests

Requires Python 3.10+ and no third-party dependencies. From the repository root:

```bash
python -m unittest discover -s challenges/python/daily-temperatures -p "test_*.py" -v
```

## AI assistance

This solution, tests, and documentation were prepared with AI assistance. Review the monotonic-stack invariant and test cases before presenting the exercise as portfolio work.
