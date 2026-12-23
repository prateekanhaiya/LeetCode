class Solution(object):
    def appealSum(self, s):
        n = len(s)
        last = [-1] * 26
        ans = 0

        for i, ch in enumerate(s):
            x = ord(ch) - ord('a')
            ans += (i - last[x]) * (n - i)
            last[x] = i

        return ans
