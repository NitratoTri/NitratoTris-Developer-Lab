# Number of Islands — Python

**Difficulty:** Medium  
**Topics:** Graph traversal, breadth-first search (BFS), matrices, sets

## Problem

Given a rectangular grid containing `"1"` (land) and `"0"` (water), count the number of islands. An island is a group of land cells connected horizontally or vertically. Diagonal contact does not connect two islands.

## Examples

```text
Input:
[
  ["1","1","0","0"],
  ["1","0","0","1"],
  ["0","0","1","1"]
]
Output: 2
```

The top-left land cells form one island. The land cells on the right and bottom-right form the second.

## Contract

- An empty grid or a grid with zero columns contains zero islands.
- Rows must have equal lengths.
- Cells must be exactly `"0"` or `"1"`.
- Invalid grids raise `ValueError`.
- The input is not modified.

## Approach: BFS

Scan every cell. When an unvisited land cell is found, a new island has been discovered. Start a breadth-first search from it and mark every reachable land cell as visited. Continue scanning until all cells have been considered.

A set stores visited coordinates. A queue ensures each discovered cell is processed once. Only the four orthogonal neighbours are considered, so diagonal contact does not merge islands.

## Complexity

For `r` rows and `c` columns:

- **Time:** `O(r * c)`. Each cell is inspected during the scan and each land cell enters the queue at most once.
- **Space:** `O(r * c)` worst case for the visited set and queue.

## Run tests

Requires Python 3.10+; no third-party dependencies.

From the repository root:

```bash
python -m unittest discover -s challenges/python -p "test_*.py" -v
```

## AI assistance

This challenge implementation and its documentation were prepared with AI assistance. Review the BFS traversal, edge cases, and complexity analysis before presenting it as portfolio work.
