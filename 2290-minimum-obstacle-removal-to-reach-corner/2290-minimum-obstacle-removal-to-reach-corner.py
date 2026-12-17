

class Solution:
    def minimumObstacles(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])

        q = deque([(0, 0, 0)])
        visited = [[False] * m for _ in range(n)]

        while len(q) > 0:
            dist, row, col = q.popleft()

            if visited[row][col]:
                continue
            visited[row][col] = True

            if row == n - 1 and col == m - 1:
                return dist

            if row + 1 < n and not visited[row + 1][col]:
                if grid[row + 1][col] == 1:
                    q.append((dist + 1, row + 1, col))
                else:
                    q.appendleft((dist, row + 1, col))

            if row - 1 >= 0 and not visited[row - 1][col]:
                if grid[row - 1][col] == 1:
                    q.append((dist + 1, row - 1, col))
                else:
                    q.appendleft((dist, row - 1, col))

            if col + 1 < m and not visited[row][col + 1]:
                if grid[row][col + 1] == 1:
                    q.append((dist + 1, row, col + 1))
                else:
                    q.appendleft((dist, row, col + 1))

            if col - 1 >= 0 and not visited[row][col - 1]:
                if grid[row][col - 1] == 1:
                    q.append((dist + 1, row, col - 1))
                else:
                    q.appendleft((dist, row, col - 1))

        return 0
        






        