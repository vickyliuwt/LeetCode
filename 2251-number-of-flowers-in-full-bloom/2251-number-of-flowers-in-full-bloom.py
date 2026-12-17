from sortedcontainers import SortedDict

class Solution:
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        
        answer = []
        starts = []
        ends = []

        for start, end in flowers:
            starts.append(start)
            ends.append(end + 1)
        
        starts.sort()
        ends.sort()
        
        # [1,3, 3, 3, 5]
        # [4, 4, 4, 4, 6]
        for person in people:
            startFlowers = bisect_right(starts, person)
            endFlowers = bisect_right(ends, person)
            answer.append(startFlowers - endFlowers)

        return answer