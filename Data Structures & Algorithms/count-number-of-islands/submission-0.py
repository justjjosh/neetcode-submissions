class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        islands = 0

        def dfs(r, c):
            # Out of bounds, or water, or already visited → stop
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
                return

            grid[r][c] = '0'        # mark visited by sinking the land

            dfs(r + 1, c)           # explore all 4 neighbors
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':     # found unvisited land → new island
                    islands += 1
                    dfs(r, c)             # flood-fill the whole island

        return islands
        