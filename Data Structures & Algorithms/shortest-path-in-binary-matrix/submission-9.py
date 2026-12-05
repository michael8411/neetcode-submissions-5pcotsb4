from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])       
        DIRECTIONS = [(1,0),(0,1),(-1, 0),(0, -1), (1, 1), (-1, -1), (1,-1), (-1, 1)]
        BLOCKED = 1
        

        # [0 0 0] 0,0, 2,0  
        # [0 0 0] 1,1
        # [0 0 0]
        visited = {(0,0)}
        queue = deque([(0,0)]) 
        steps = 1

        start = grid[0][0]
        if start == BLOCKED:
            return -1
        if ROWS == 1 and COLS == 1 and start == 0:
            return 1
        while queue:
            ring_count = len(queue)
            for _ in range(ring_count):
                row, col = queue.popleft()
                
                if row == ROWS - 1 and col == COLS - 1:
                    return steps
                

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
            steps += 1
        return -1