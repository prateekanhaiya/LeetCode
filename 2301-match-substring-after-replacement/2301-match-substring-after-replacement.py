class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = set(map(tuple, mappings))
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                if sub[j] != s[i+j] and (sub[j], s[i+j]) not in mp:
                    break
            else:
                return True

        return False