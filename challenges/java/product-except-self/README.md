# Product of Array Except Self — Java

**Difficulty:** Medium  
**Topics:** Arrays, prefix products, suffix products

## Problem

Given an integer array `nums`, return an array `result` where `result[i]` is the product of every element in `nums` except `nums[i]`. Do not use division and solve it in O(n) time.

## Examples

| Input | Output |
|---|---|
| `[1, 2, 3, 4]` | `[24, 12, 8, 6]` |
| `[-2, 3, -4]` | `[-12, 8, -6]` |
| `[1, 2, 0, 4]` | `[0, 0, 8, 0]` |
| `[0, 2, 0, 4]` | `[0, 0, 0, 0]` |

## Contract

- The input must contain at least two integers; null or shorter input raises `IllegalArgumentException`.
- The input array is not modified.
- As in the original problem constraints, every required product fits in a signed 32-bit integer. Java `int` overflow is not checked.
- Division is never used, so zero values are handled naturally.

## Approach: prefix and suffix products

1. Scan left to right. At each position, store the product of all values strictly to its left (`prefixProduct`).
2. Scan right to left. Multiply each result position by the product of all values strictly to its right (`suffixProduct`).
3. Update the running suffix after processing each position.

At the end, each position contains its left-side product multiplied by its right-side product, excluding itself. Only the output array and two running integers are used; no second prefix/suffix array is needed.

## Complexity

For n values:

- **Time:** O(n), two linear passes.
- **Auxiliary space:** O(1) beyond the required O(n) output array.

## Run tests (JDK 17+)

No Maven or external dependencies are required. From this directory:

    ./run-tests.sh

The script compiles with Java 17 compatibility, enables all compiler warnings as errors, and runs a dependency-free test harness in a temporary directory.

## AI assistance

This contribution was prepared with AI assistance. Review the prefix/suffix invariant, integer constraints, and tests before using it as a portfolio example.