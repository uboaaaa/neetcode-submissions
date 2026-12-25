from collections import deque 

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        ROW, COL = len(grid), len(grid[0])
        DIR = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        seen = set() #(r, c)
        q = deque() #(r, c)

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 0:
                    seen.add((r, c))
                    q.append((r, c))
        
        while q:
            r, c = q.popleft()
            for dr, dc in DIR:
                nr, nc = r + dr, c + dc
                if (nr, nc) in seen:
                    continue
                if (not 0 <= nr < ROW) or (not 0 <= nc < COL):
                    continue
                if grid[nr][nc] == -1:
                    continue
                seen.add((nr, nc))
                q.append((nr, nc))
                grid[nr][nc] = grid[r][c] + 1

