
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g, reverse):
            dp = [row[:] for row in g]
            ans = 0

            rows = range(m - 2, -1, -1) if not reverse else range(1, m)

            for i in rows:
                for j in range(n):
                    if dp[i][j] == 1:
                        k = i + 1 if not reverse else i - 1
                        left = dp[k][j-1] if j > 0 else 0
                        right = dp[k][j+1] if j < n-1 else 0

                        dp[i][j] = 1 + min(left, dp[k][j], right)
                        ans += dp[i][j] - 1

            return ans

        return count(grid, False) + count(grid, True)
