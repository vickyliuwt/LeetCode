from itertools import accumulate

class Solution:
    def totalStrength(self, strength: list[int]) -> int:
        prefix = list(accumulate(strength, initial = 0))
        prefix2 = list(accumulate(prefix, initial = 0))
        stack = []
        res = 0
        # find leftmost minimum => next smaller, strictly increasing stack, top >= current
        for i, x in enumerate(strength + [-1]):
            while stack and strength[stack[-1]] >= x:
                j = stack.pop()
                left = stack[-1] if stack else -1
                end_sum = prefix2[i + 1] - prefix2[j + 1]
                start_sum = prefix2[j + 1] - prefix2[left + 1]
                res += strength[j] * ((j - left) * end_sum - (i - j) * start_sum)
            stack.append(i)
        return res % (10**9 + 7)