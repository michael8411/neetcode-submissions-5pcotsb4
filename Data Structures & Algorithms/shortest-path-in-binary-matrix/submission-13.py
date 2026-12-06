from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        BLOCKED = 1
        DIRECTIONS = [
            (-1, -1), (-1, 0), (-1, 1),
            ( 0, -1),          ( 0, 1),
            ( 1, -1), ( 1, 0), ( 1, 1),
        ]

        if grid[0][0] == BLOCKED:
            return -1

        queue = deque([(0, 0)])
        visited = {(0, 0)}
        path_length = 1  # counts cells, so the start cell already counts as 1

        while queue:
            cells_in_this_ring = len(queue)
            for _ in range(cells_in_this_ring):
                row, col = queue.popleft()

                if row == ROWS - 1 and col == COLS - 1:
                    return path_length

                for row_change, col_change in DIRECTIONS:
                    new_row = row + row_change
                    new_col = col + col_change

                    in_bounds = 0 <= new_row < ROWS and 0 <= new_col < COLS
                    if not in_bounds:
                        continue
                    if grid[new_row][new_col] == BLOCKED:
                        continue
                    if (new_row, new_col) in visited:
                        continue

                    visited.add((new_row, new_col))
                    queue.append((new_row, new_col))

            path_length += 1

        return -1