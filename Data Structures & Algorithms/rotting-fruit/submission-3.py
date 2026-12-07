class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        fresh_oranges = 0
        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    fresh_oranges += 1
        
        def add_cell(r, c):
            nonlocal fresh_oranges
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == 0 or grid[r][c] == 2:
                return
            
            grid[r][c] = 2
            q.append((r,c))
            fresh_oranges -= 1 

        minutes = 0
        while q and fresh_oranges:
            qLen = len(q)
            for i in range (qLen):
                r, c = q.popleft()
                add_cell(r + 1, c)
                add_cell(r - 1, c)
                add_cell(r, c + 1)
                add_cell(r, c - 1)
            
            minutes += 1
        
        return minutes if fresh_oranges <= 0 else -1
