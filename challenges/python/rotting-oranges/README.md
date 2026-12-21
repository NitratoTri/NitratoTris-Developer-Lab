# Rotting Oranges — Python

**Difficulty:** Medium  
**Topics:** Breadth-first search, graphs, matrices, multi-source traversal

## Problem

You are given a grid where:

- `0` represents an empty cell.
- `1` represents a fresh orange.
- `2` represents a rotten orange.

Every minute, each rotten orange makes its fresh orthogonal neighbours rotten. Return the minimum number of minutes until no fresh orange remains. If some fresh orange can never become rotten, return `-1`.

Diagonal neighbours do not count.

## Examples

**Example 1**

```text
Input:  [[2,1,1],[1,1,0],[0,1,1]]
Output: 4
```

**Example 2**

```text
Input:  [[2,0,1]]
Output: -1
```

**Example 3**

```text
Input:  [[0,2]]
Output: 0
```

## Contract

- An empty grid or a grid without fresh oranges returns `0`.
- Rows must have equal lengths.
- Cells must be integers in `{0, 1, 2}`.
- Invalid grids raise `ValueError`.
- The input grid is not modified.

## Approach: multi-source BFS

Start by adding **all initially rotten oranges** to one queue at minute zero. This is the key observation: all sources spread simultaneously, so a single breadth-first search naturally processes the infection in time layers.

For each dequeued cell, inspect its four orthogonal neighbours. When a fresh orange is found, mark it as discovered, decrease the fresh-orange counter, and enqueue it with the next minute. Marking at enqueue time prevents duplicate visits.

At the end, return the largest minute reached if the fresh counter is zero; otherwise, at least one orange was unreachable and the answer is `-1`.

## Complexity

For a grid with `r` rows and `c` columns:

- **Time:** `O(r * c)`. Each cell is inspected a constant number of times and enqueued at most once.
- **Space:** `O(r * c)` for the queue in the worst case.

## Run tests

Requires Python 3.10+ and no third-party packages.

From this directory:

```bash
python -m unittest -v
```

Or run the Python challenge tests across the repository:

```bash
python -m unittest discover -s challenges/python -p "test_*.py" -v
```

## AI assistance

This challenge and its documentation were prepared with AI assistance. Review the multi-source BFS, prove why the queue order represents elapsed minutes, and practise explaining the unreachable case before presenting it as portfolio work.
