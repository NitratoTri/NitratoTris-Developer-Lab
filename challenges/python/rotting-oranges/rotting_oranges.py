"""Rotting Oranges — minimum minutes until no fresh orange remains.

Time: O(rows * columns); each cell is enqueued at most once.
Space: O(rows * columns) for the BFS queue in the worst case.
"""

from collections import deque


def minutes_to_rot(grid: list[list[int]]) -> int:
    """Return minutes to rot every fresh orange, or -1 if impossible.

    Cells are 0 (empty), 1 (fresh) or 2 (rotten). Rot spreads to
    orthogonally adjacent fresh oranges once per minute. The input is
    not modified. Empty grids and grids without fresh oranges return 0.

    Raises ValueError for non-rectangular grids or values outside 0, 1, 2.
    """
    if not grid:
        return 0

    columns = len(grid[0])
    if any(len(row) != columns for row in grid):
        raise ValueError("grid must be rectangular")
    if any(cell not in {0, 1, 2} for row in grid for cell in row):
        raise ValueError("grid cells must be 0, 1 or 2")

    rows = len(grid)
    # Keep traversal state separate: callers may reuse the original grid.
    working_grid = [row.copy() for row in grid]
    queue: deque[tuple[int, int, int]] = deque()
    fresh = 0

    for row in range(rows):
        for column in range(columns):
            if working_grid[row][column] == 2:
                queue.append((row, column, 0))
            elif working_grid[row][column] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    elapsed = 0
    while queue:
        row, column, minute = queue.popleft()
        elapsed = max(elapsed, minute)

        for next_row, next_column in (
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ):
            if (
                0 <= next_row < rows
                and 0 <= next_column < columns
                and working_grid[next_row][next_column] == 1
            ):
                # Mark when enqueuing so the same orange is never queued twice.
                working_grid[next_row][next_column] = 2
                fresh -= 1
                queue.append((next_row, next_column, minute + 1))

    return elapsed if fresh == 0 else -1
