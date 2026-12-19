class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        MOD = 10**9 + 7
        cnt = [0] * 31
        for b in range(31):
            m = 1 << b
            cnt[b] = sum(1 for v in nums if v & m)
        ans = 0
        prev = 0
        for c in sorted(set(c for c in cnt if c > 0)):
            if prev >= k:
                break
            x = 0
            for b in range(31):
                if cnt[b] >= c:
                    x |= 1 << b
            nxt = min(c, k)
            ans += (nxt - prev) * x * x
            prev = nxt
        return ans % MOD