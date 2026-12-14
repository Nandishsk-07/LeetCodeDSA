class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        def count_upright(mat):
            dp = [row[:] for row in mat]
            total = 0
            for r in xrange(m - 2, -1, -1):
                for c in xrange(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                        total += dp[r][c] - 1
            return total
        return count_upright(grid) + count_upright(grid[::-1])
        