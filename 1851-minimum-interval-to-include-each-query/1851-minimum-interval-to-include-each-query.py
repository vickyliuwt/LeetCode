class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        intervals.sort()

        min_heap = []
        result = dict()
        i = 0

        for query in sorted(set(queries)):            
            # Consider fresher intervals
            while i < len(intervals) and intervals[i][0] <= query:
                left, right = intervals[i]
                heapq.heappush(min_heap, (right - left + 1, right))
                i += 1
                
            # Discard older intervals
            while min_heap and min_heap[0][1] < query:
                heapq.heappop(min_heap)

            result[query] = min_heap[0][0] if min_heap else -1
        
        return [result[query] for query in queries]