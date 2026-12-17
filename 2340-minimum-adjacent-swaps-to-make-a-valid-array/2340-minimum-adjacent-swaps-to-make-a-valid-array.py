class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        mn_idx = nums.index(min(nums))
        mx_idx = nums[::-1].index(max(nums))
        return mn_idx + mx_idx - int(len(nums) - 1 - mx_idx < mn_idx)