class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visit = set()
        ROWS = len(grid)
        COLS = len(grid[0])
        fresh = 0
        time = 0
        q = deque()

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    visit.add((i, j))
                    q.append([i, j])

       
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                for dx, dy in dirs:
                    nx, ny = r + dx, c + dy
                    if nx < 0 or ny < 0 or nx == ROWS or ny == COLS or (nx, ny) in visit:
                        continue
                    if grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        fresh -= 1
                        q.append((nx, ny))

                    visit.add((nx, ny))
            time += 1


        return time if fresh == 0 else -1