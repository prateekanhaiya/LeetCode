
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        left = [-1] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                left[i + 1] = j
                j += 1
            else:
                left[i + 1] = m

        right = [m] * (n + 1)
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                right[i] = j
                j -= 1
            else:
                right[i] = -1

        for i in range(n):
            if left[i] < right[i + 1] - 1:
                return True

        return False
