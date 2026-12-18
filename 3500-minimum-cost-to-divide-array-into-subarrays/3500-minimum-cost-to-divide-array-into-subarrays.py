
class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                extra = k * (c[n] - c[j]) if j > 0 else 0
                dp[i] = min(dp[i], dp[j] + p[i] * (c[i] - c[j]) + extra)

        return dp[n] + k * c[n]
