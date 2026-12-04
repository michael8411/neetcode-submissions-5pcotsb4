class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        LAND = "1"
        DIRECTIONS = [(1,0), (0,1), (-1,0), (0, -1)]     
        ROWS, COLS = len(grid), len(grid[0])
        visted = set()
        island_count = 0
        global curr_area, max_area
        curr_area, max_area = 0, 0
        def explore_island(r, c):
            out_of_bounds = r < 0 or c < 0 or r >= ROWS or c >= COLS
            if out_of_bounds:
                return
            if grid[r][c] != LAND:
                return
            if (r, c) in visted:
                return
            visted.add((r, c))

            for row_change, col_change in DIRECTIONS:
                explore_island(r + row_change, c + col_change)

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == LAND and (row, col) not in visted:
                    explore_island(row, col)
                    island_count += 1
        return island_count
