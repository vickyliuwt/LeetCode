class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        if s1 == '1' and s2 == '0':
            return -1
        s = list(map(int, str(s1)))
        res = 0
        n = len(s1)
        for i in range(n):
            if s[i] == int(s2[i]):
                continue
            if s[i] == 0:
                res += 1
            elif i < n - 1:
                res += 1 if s[i + 1] else 2
                s[i + 1] = 0
            else:
                res += 2
        return res