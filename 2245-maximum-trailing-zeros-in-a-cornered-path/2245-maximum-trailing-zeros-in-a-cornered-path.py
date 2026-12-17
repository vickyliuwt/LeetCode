import numpy as np

class Solution:
    def maxTrailingZeros(self, grid: list[list[int]]) -> int:
        grid = np.array(grid)

        def corners(p):  # the power of p in each of the four paths that turn at each cell
            cells = sum(grid % p ** k == 0 for k in range(1, 10))  # how many times p divides each cell
            left, right = cells.cumsum(1), cells[:, ::-1].cumsum(1)[:, ::-1]
            up, down = cells.cumsum(0), cells[::-1].cumsum(0)[::-1]
            return [vertical + horizontal - cells for vertical in (up, down) for horizontal in (left, right)]

        return int(max(map(np.max, map(np.minimum, corners(2), corners(5)))))