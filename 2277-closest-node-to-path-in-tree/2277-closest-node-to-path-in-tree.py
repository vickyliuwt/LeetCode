class Solution:
    def closestNode(self, n: int, edges: list[list[int]], query: list[list[int]]) -> list[int]:
        # LCA with smaller depth diff
        orders = []
        tin = [0] * (n)
        graph = defaultdict(list)
        depths = [0] * n
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        parents = [-1] * n
        stack = [(0, 0)]
        while len(stack) > 0:
            cur, d = stack.pop()
            depths[cur] = d
            tin[cur] = len(orders)
            orders.append(cur)
            for nxt in graph[cur]:
                if parents[cur] != nxt:
                    parents[nxt] = cur
                    stack.append((nxt, d+1))
        parents = [[tin[parents[x]] for x in orders]]
        k = n.bit_length()
        for i in range(0, k):
            prev = parents[-1]
            cur = []
            for j in range(0, len(prev) - (1 << i)):
                cur.append(min(prev[j], prev[j + (1 << i)]))
            parents.append(cur)
        # print(parents)
        def lca(n1, n2):
            if n1 == n2:
                return tin[n1]
            i1, i2 = tin[n1], tin[n2]
            l = min(i1, i2) + 1
            r = max(i1, i2)
            length = (r - l) + 1
            lower = length.bit_length() - 1
            # print(n1, n2, length, lower, parents)
            return min(parents[lower][l], parents[lower][r - (1 << lower) + 1])
#            return min(parents[l:r])
        res = []
        for starti, endi, nodei in query:
            lca1 = lca(starti, nodei)
            lca2 = lca(endi, nodei)
            lca3 = lca(starti, endi)
            n = max([orders[lca1], orders[lca2], orders[lca3]], key=lambda x:depths[x])
            res.append(n)
        return res