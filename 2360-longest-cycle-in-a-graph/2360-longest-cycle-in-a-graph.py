class Solution:
    def longestCycle(self, edges):
        n = len(edges)
        half = (n + 1) // 2
        clock = -2
        best = -1
        for node in range(n):
            nxt = edges[node]
            if nxt < 0:
                continue
            start = clock
            while nxt >= 0:
                edges[node] = clock
                clock -= 1
                node = nxt
                nxt = edges[node]
            if nxt <= start:
                length = nxt - clock
                if length > best:
                    best = length
                    if best >= half:
                        return best
        return best