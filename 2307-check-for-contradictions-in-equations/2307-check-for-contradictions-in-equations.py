class Solution:
    def checkContradictions(self, equations: list[list[str]], values: list[float]) -> bool:
        graph = defaultdict(list)
        for (start, end), weight in zip(equations, values):
            graph[start].append((end, 1 / weight))
            graph[end].append((start, weight))

        value = {}

        def dfs(x):
            for y, w in graph[x]:
                expected_y = value[x] * w
                if y in value:
                    if abs(value[y] - expected_y) >= 1e-5:
                        return True
                else:
                    value[y] = expected_y
                    if dfs(y):
                        return True
            return False

        for start in graph:
            if start not in value:
                value[start] = 1.0
                if dfs(start):
                    return True

        return False