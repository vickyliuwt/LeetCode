from collections import deque
class Solution:
    def minimumObstacles(self, grid: list[list[int]]) -> int:
        # return shortest path from (0,0) to (m-1, n-1)
        # we can think of this as a 0/1 weighted graph where an edge to a obstacle has a weight 1 and an edge to a empty cell has a weight 0
        # 0-1 BFS, find shortest path from source node to every other node in a graph
        # first time a node is found it will be added to the distance length and after that it won't because we would have already found the shortest path

        # O(V) time as in loop we may enque edge items as for each node once we explore all paths which is 4 directions at most adding each of those to the queue, thus O(E) time which is equal to O(V) since E <= 4V
        # O(V) space for distances 2d array to store shortest path to every node and q at most contains all edges which O(V) as E <= 4V

        q = deque()
        rows = len(grid)
        cols = len(grid[0])
        dirs = [[1,0],[-1,0],[0,1],[0,-1]]
        grid[0][0] = -1
        q.append((0, 0, 0))
        while q: # O(V)
            distance, r, c = q.popleft()
            if r == rows - 1 and c == cols - 1:
                return distance
            
            for d in dirs:
                rN, cN = r + d[0], c + d[1]
                if rN >= 0 and rN < rows and cN >= 0 and cN < cols and grid[rN][cN] != -1:
                    if grid[rN][cN] == 0:
                        q.appendleft((distance, rN, cN))
                    elif grid[rN][cN] == 1:
                        q.append((distance+1, rN, cN))
                    grid[rN][cN] = -1
