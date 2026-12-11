"""Daily Temperatures — next warmer day for each measurement.

Uses a monotonic decreasing stack of unresolved indices.
Time: O(n); each index is pushed and popped at most once.
Space: O(n) for the answer and stack.
"""

def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Return days until a strictly warmer temperature for each day.

    Positions with no future warmer day contain 0. The input is not modified.
    Raises ValueError for non-integer values (including bool).
    """
    if any(not isinstance(value, int) or isinstance(value, bool)
           for value in temperatures):
        raise ValueError("temperatures must contain integers")

    answer = [0] * len(temperatures)
    unresolved: list[int] = []

    for day, temperature in enumerate(temperatures):
        while unresolved and temperature > temperatures[unresolved[-1]]:
            previous_day = unresolved.pop()
            answer[previous_day] = day - previous_day
        unresolved.append(day)

    return answer
