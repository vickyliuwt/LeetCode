class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # so im gonna store the prefixSums at certain numbers
        # so i do not need two hashtables
        # also because i dont yet add 
        pre = defaultdict(int)
        maxi = float('-inf')
        total = 0

        for n in nums:

            if n-k in pre:
                maxi = max(maxi, (total + n) - pre[n-k])
            
            if n+k in pre:
                maxi = max(maxi, (total+n) - pre[n+k])
            
            if n not in pre or pre[n] > total:
                pre[n] = total

            total += n


        return maxi if maxi != float('-inf') else 0