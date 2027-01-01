class DSU:
    def __init__(self, n):
        self.Parent = list(range(n))
        self.Size = [1] * n

    def find(self, x):
        if self.Parent[x] != x:
            self.Parent[x] = self.find(self.Parent[x])
        return self.Parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.Size[px] < self.Size[py]:
            px, py = py, px
        self.Parent[py] = px
        self.Size[px] += self.Size[py]
        return True

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dsu = DSU(ROWS * COLS)
        max_area = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    if r + 1 < ROWS and grid[r + 1][c] == 1:
                        dsu.union(r * COLS + c, (r + 1) * COLS + c)
                    if c + 1 < COLS and grid[r][c + 1] == 1:
                        dsu.union(r * COLS + c, r * COLS + c + 1)
                    root = dsu.find(r * COLS + c)
                    max_area = max(max_area, dsu.Size[root])
        return max_area
