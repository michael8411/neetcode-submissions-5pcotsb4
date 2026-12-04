class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        LAND = 1
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        DIRECTIONS = [(1,0), (0, 1), (-1, 0), (0, -1)]
        curr_area, max_area = 0, 0

        def get_area(row, col):
            nonlocal curr_area
            in_bounds = row < 0 or col < 0 or row >= ROWS or col >= COLS
            if in_bounds:
                return
        
            if grid[row][col] != LAND:
                return
            in_visited = (row, col) in visited
            if in_visited:
                return
            visited.add((row, col))
            curr_area += 1
        
            for dir_row, dir_col in DIRECTIONS:
                get_area(row + dir_row, col + dir_col)

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == LAND and (row, col) not in visited:
                    get_area(row, col)
                    if curr_area > max_area:
                        max_area = curr_area
                    curr_area = 0
        return max_area
