class SmallestInfiniteSet:
    def __init__(self):
        self.x = 1
        self.heap = []
        heapq.heapify(self.heap)

    def popSmallest(self) -> int:
        if self.heap:
            return heapq.heappop(self.heap)
        else:
            self.x += 1
            return self.x - 1

    def addBack(self, num: int) -> None:
        if num < self.x and num not in self.heap:
            heapq.heappush(self.heap, num)
        


# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)