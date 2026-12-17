class Solution:
    def countPaths(self, grid: list[list[int]]) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])
        g = [x for row in grid for x in row]
        total = m * n
        dp = [1] * total  # paths ending at each cell
        last = n - 1
        for u in sorted(range(total), key=g.__getitem__):
            gu = g[u]
            s = dp[u]
            c = u % n
            if u >= n and g[u - n] < gu:
                s += dp[u - n]
            if u + n < total and g[u + n] < gu:
                s += dp[u + n]
            if c and g[u - 1] < gu:
                s += dp[u - 1]
            if c != last and g[u + 1] < gu:
                s += dp[u + 1]
            dp[u] = s % MOD
        return sum(dp) % MOD