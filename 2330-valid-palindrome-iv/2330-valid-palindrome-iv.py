class Solution:
    def makePalindrome(self, s: str) -> bool:
        n = len(s)
        x, y = s[:floor(n/2)], s[ceil(n/2):][::-1]
        a = 0
        for i in range(len(x)):
            if x[i] != y[i]:
                a += 1
            if a > 2:
                return False
        return True