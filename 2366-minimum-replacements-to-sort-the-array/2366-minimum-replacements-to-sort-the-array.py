class Solution:
    def minimumReplacement(self, nums: list[int]) -> int:
        count = 0
        curr = nums[-1]
        for i in range(len(nums) - 1, -1, -1):
            v = nums[i]

            if v <= curr:
                curr = v
                continue
            
            if v % curr == 0:
                count += v // curr - 1
                v = curr
            else:
                d = v // curr + 1
                v = v // d
                count += d - 1
            
            curr = v
        print(count)
        return count