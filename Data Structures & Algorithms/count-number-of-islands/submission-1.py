class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        dir = [[1,0], [0, 1], [-1,0], [0,-1]]
        islands = 0
        Q= deque()
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    Q.append([i,j])
                    grid[i][j] = "0"
                    while Q:
                        u, v = Q.popleft()
                        for dx , dy in dir:
                            if 0 <=u+dx < ROWS and 0 <= v + dy <COLS and grid[u+dx][v+dy] == "1":
                                Q.append([u+dx, v+dy])
                                grid[u+dx][v+dy] = "0"
                    islands += 1
        return islands