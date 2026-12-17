class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        cou = {}
        for lis in grid:
            key = tuple(lis)
            cou[key] = cou.get(key,0)+1
        
        res = 0
        for col in zip(*grid):
            res += cou.get(col,0)
        return res