class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        visit = set()

        def dfs(r, c):
            if r == ROWS or c == COLS or r < 0 or c < 0 or grid[r][c] == 0:
                return 1
            if (r, c) in visit:
                return 0

            visit.add((r, c))
            p = dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c - 1) + dfs(r, c + 1)

            
            return p

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return dfs(r, c)