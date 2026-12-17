class Solution:
    def minimumTime(self, jobs: list[int], workers: list[int]) -> int:
        return max(math.ceil(x / y) for (x,y) in zip(sorted(jobs), sorted(workers)))