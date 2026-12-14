class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])
        count = 0

        dp = [row[:] for row in grid]

        # Normal pyramids
        for i in range(m-2, -1, -1):
            for j in range(1, n-1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(
                        dp[i+1][j-1],
                        dp[i+1][j],
                        dp[i+1][j+1]
                    )
                    count += dp[i][j]-1

        dp = [row[:] for row in grid]

        # Inverted pyramids
        for i in range(1, m):
            for j in range(1, n-1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(
                        dp[i-1][j-1],
                        dp[i-1][j],
                        dp[i-1][j+1]
                    )
                    count += dp[i][j]-1

        return count