class Solution:
    import math

    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        M = max(potions)
        freq = [0 for _ in range(M+1)] #frequency
        for potion in potions:
            freq[potion] += 1
        
        greater = [0 for _ in range(M+1)]
        suffixsum = 0
        for i in range(M, -1, -1):
            suffixsum += freq[i]
            greater[i] = suffixsum
        
        answer = []

        for spell in spells:
            threshold = math.ceil(success/spell)
            if threshold > M:
                answer.append(0)
            else:
                answer.append(greater[threshold])
        
        return answer