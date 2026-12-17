class Solution:
    def totalStrength(self, strength):
        mod = 10**9 + 7
        total = 0
        prefix_of_prefix = [0, 0]
        for value in strength:
            total += value
            prefix_of_prefix.append((prefix_of_prefix[-1] + total) % mod)
        result = 0
        stack = [-1]
        for r, value in enumerate(strength + [0]):
            while stack[-1] >= 0 and strength[stack[-1]] >= value:
                i = stack.pop()
                l = stack[-1]
                right_sum = prefix_of_prefix[r + 1] - prefix_of_prefix[i + 1]
                left_sum = prefix_of_prefix[i + 1] - prefix_of_prefix[l + 1]
                result += strength[i] * ((i - l) * right_sum - (r - i) * left_sum)
            stack.append(r)
        return result % mod