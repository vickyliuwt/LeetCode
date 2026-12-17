class Solution:
    def minScore(self, grid: list[list[int]]) -> list[list[int]]:
        # I can assign min of the grid to 1 safely.
        # then, look at the next level other than min, if it doesn't touch 1, we can assign 1 as well.
        # otherwise, we have to asign 2.
        # To generalized. sort all grid from small to large.
        # if it is smaller than all its surrounding assign 1, otherwise, assign min of the neigbour +1

        n = len(grid)
        m = len(grid[0])
        pq= []
        for i in range(n):
            for j in range(m):
                pq.append((i,j))
        pq = sorted(pq, key= lambda x: grid[x[0]][x[1]])

        curRowMax = [0]*n
        curColMax = [0]*m
        for i, j in pq:
            value = max(curRowMax[i],curColMax[j])+1
            curRowMax[i] = value
            curColMax[j] = value
            grid[i][j] = value
        return grid