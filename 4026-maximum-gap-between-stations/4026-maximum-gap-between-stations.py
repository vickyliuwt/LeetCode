class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n = len(skill)
        m = len(station)

        right = [0] * n
        left = [0] * n

        j = 0

        for i in range(n):
            while skill[i] != station[j]:
                j += 1

            left[i] = j
            j += 1

        j = m - 1

        for i in range(n - 1, -1, -1):
            while skill[i] != station[j]:
                j -= 1

            right[i] = j
            j -= 1

        res = 0

        for i in range(n - 1):
            res = max(res, right[i + 1] - left[i])

        return res