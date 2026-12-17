class Solution:
    def maximumBeauty(self, f: List[int], newFlowers: int, tar: int, full: int, partial: int) -> int:
        f = [min(tar, a) for a in f]
        if not f:
            return 0
        if min(f) == tar: return full * len(f)
        if newFlowers >= tar * len(f) - sum(f):
            return max(full*len(f), full*(len(f)-1) + partial*(tar-1))

        sortedF = sorted(f)
        costList = []
        prev = sortedF[0]
        cost = 0
        count = 0

        for i in range(len(f)):
            if sortedF[i] < tar:
                cost += (sortedF[i] - prev)*count
                costList.append(cost) 
                prev = sortedF[i]
                count += 1
            else:
                break
        
        remain = newFlowers
        res = 0
        gain = 0
        i = len(f)-1
        while i >=0 and remain >= 0:
            if sortedF[i] >= tar:
                gain += full
            else:
                index = min(bisect.bisect_right(costList, remain)-1, i)
                res = max(res, gain+partial*(sortedF[index]+ (remain-costList[index]) // (index+1)))

                remain -= tar - sortedF[i]
                if remain < 0:
                    break
                gain += full
            i-=1

        return res

        