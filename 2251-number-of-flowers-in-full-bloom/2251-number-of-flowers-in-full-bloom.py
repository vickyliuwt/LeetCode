class Solution:
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        startTime = []
        endTime = []
        n = len(flowers)
        for start,end in flowers:
            startTime.append(start)
            endTime.append(end)
        startTime.sort()
        endTime.sort()
        flower = 0
        i = 0
        j = 0
        ans = []
        dic = {}
        for p in sorted(people):
            if p in dic:
                continue
            while i < n and startTime[i] <= p:
                i+=1
                flower+=1
            while j < n and endTime[j] < p:
                j+=1
                flower-=1
            dic[p] = flower
        return [dic[p] for p in people]