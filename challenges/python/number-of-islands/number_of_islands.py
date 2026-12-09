"""Number of Islands — count connected groups of land cells.

Land is represented by "1" and water by "0". Connectivity is orthogonal:
up, down, left and right (diagonal cells are not connected).

Time: O(rows * columns), because each cell is visited at most once.
Space: O(rows * columns) for the visited set and BFS queue in the worst case.
"""

from collections import deque


def count_islands(grid: list[list[str]]) -> int:
    """Count islands without modifying the input grid.

    An empty grid (or a grid with zero columns) contains no islands.
    Raises ValueError when rows have different lengths or cells are invalid.
    """
    if not grid:
        return 0

    columns = len(grid[0])
    if any(len(row) != columns for row in grid):
        raise ValueError("grid must be rectangular")
    if any(cell not in {"0", "1"} for row in grid for cell in row):
        raise ValueError('grid cells must be "0" or "1"')

    rows = len(grid)
    visited: set[tuple[int, int]] = set()
    islands = 0

    for row in range(rows):
        for column in range(columns):
            start = (row, column)
            if grid[row][column] == "0" or start in visited:
                continue

            islands += 1
            visited.add(start)
            queue = deque([start])

            while queue:
                current_row, current_column = queue.popleft()
                for next_row, next_column in (
                    (current_row - 1, current_column),
                    (current_row + 1, current_column),
                    (current_row, current_column - 1),
                    (current_row, current_column + 1),
                ):
                    neighbor = (next_row, next_column)
                    if (
                        0 <= next_row < rows
                        and 0 <= next_column < columns
                        and grid[next_row][next_column] == "1"
                        and neighbor not in visited
                    ):
                        visited.add(neighbor)
                        queue.append(neighbor)

    return islands
