class Solution:
    def maximumOr(self, A: List[int], k: int) -> int:
        res, left, n = 0, 0, len(A)
        right = [0] * n
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] | A[i + 1]
        for i in range(n):
            res = max(res, left | A[i] << k | right[i])
            left |= A[i]
        return res