class Solution:
    def validSubarraySize(self, nums: list[int], threshold: int) -> int:
        a = nums + [0]
        st = []
        for i, x in enumerate(a):
            while st and a[st[-1]] >= x:
                h = a[st.pop()]
                left = st[-1] if st else -1
                w = i - left - 1
                if h * w > threshold:
                    return w
            st.append(i)
        return -1