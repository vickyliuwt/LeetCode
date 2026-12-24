class Solution:
    def minCost(self, source: str, target: str, rules: list[list[str]], costs: list[int]) -> int:
        n = len(source)
        if n != len(target):
            return -1

        INF = 10 ** 18
        dp = [INF] * (n + 1)
        dp[n] = 0

        pro = []
        for (pat, rep), c in zip(rules, costs):
            pro.append((pat, rep, len(pat), c + pat.count('*')))

        for i in range(n - 1, -1, -1):
            if source[i] == target[i]:
                dp[i] = dp[i + 1]

            for pat, rep, L, cost in pro:
                if i + L > n:
                    continue

                ok = True
                for k in range(L):
                    if pat[k] != '*' and pat[k] != source[i + k]:
                        ok = False
                        break
                if not ok:
                    continue

                for k in range(L):
                    if rep[k] != target[i + k]:
                        ok = False
                        break
                if not ok:
                    continue

                dp[i] = min(dp[i], cost + dp[i + L])

        return -1 if dp[0] == INF else dp[0]