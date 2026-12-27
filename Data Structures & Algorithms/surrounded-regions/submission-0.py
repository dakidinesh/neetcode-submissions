class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        par = [i for i in range(ROWS * COLS + 1)]
        rank = [1] * (ROWS * COLS + 1)
        def find(x):
            while x != par[x]:
                par[x] = par[par[x]]
                x = par[x]
            return x
        def union(x, y):
            px, py = find(x), find(y)
            if px == py:
                return
            if rank[px] < rank[py]:
                par[px] = py
            elif rank[px] > rank[py]:
                par[py] = px
            else:
                par[px] = py
                rank[py] += 1
        dummy = ROWS * COLS
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    if r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1:
                        union(r * COLS + c, dummy)
                    else:
                        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            nr, nc = r + dr, c + dc
                            if board[nr][nc] == "O":
                                union(r * COLS + c, nr * COLS + nc)
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and find(r * COLS + c) != find(dummy):
                    board[r][c] = "X"
