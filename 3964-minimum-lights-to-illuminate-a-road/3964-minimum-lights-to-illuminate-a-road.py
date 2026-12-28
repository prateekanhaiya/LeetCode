class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n, i + v + 1)
                diff[l] += 1
                diff[r] -= 1

        ans = 0
        active = 0
        extra_until = -1

        for i in range(n):
            active += diff[i]

            if active == 0 and i > extra_until:
                ans += 1
                extra_until = min(n - 1, i + 2)

        return ans