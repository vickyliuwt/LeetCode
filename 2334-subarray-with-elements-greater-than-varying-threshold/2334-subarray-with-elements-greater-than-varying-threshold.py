class _reference_ordinal_base:

    def validSubarraySize(self, nums: list[int], threshold: int) -> int:
        increase = []
        for end in range(len(nums) + 1):
            current = nums[end] if end < len(nums) else 0
            while increase and nums[increase[-1]] >= current:
                height = nums[increase.pop()]
                left = increase[-1] if increase else -1
                width = end - left - 1
                if height * width > threshold:
                    return width
            increase.append(end)
        return -1
_reference_ordinal_count = 0
_reference_ordinal_depth = 0
class Solution(_reference_ordinal_base):
    def validSubarraySize(self, nums, threshold):
        global _reference_ordinal_count, _reference_ordinal_depth
        _reference_ordinal_outer = _reference_ordinal_depth == 0
        _reference_ordinal_depth += 1
        try:
            _reference_ordinal_answer = super().validSubarraySize(nums, threshold)
        finally:
            _reference_ordinal_depth -= 1
        if _reference_ordinal_outer:
            _reference_ordinal_count += 1
        return _reference_ordinal_answer