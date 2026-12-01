class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cache = {}

        def dfs(r, c):
            # Base case
            if r >= m or c >= n:
                return float("inf")
            if (r, c) == (m - 1, n - 1):
                return grid[m - 1][n - 1]
            if (r, c) in cache:
                return cache[(r, c)]
            
            res = grid[r][c] + min(dfs(r + 1, c), dfs(r, c + 1))
            cache[(r, c)] = res
            return res

        return dfs(0, 0)
