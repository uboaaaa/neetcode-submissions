import heapq

class MedianFinder:

    def __init__(self):
        self.lo = [] # maxheap [1, 2]
        self.hi = [] # minheap [3, 4]

    def addNum(self, num: int) -> None:
        if self.hi and self.hi[0] < num:
            heapq.heappush(self.hi, num)
        else:
            heapq.heappush(self.lo, -num)
        if len(self.lo) > len(self.hi) + 1:
            val = heapq.heappop(self.lo)
            heapq.heappush(self.hi, -val)
        if len(self.hi) > len(self.lo) + 1:
            val = heapq.heappop(self.hi)
            heapq.heappush(self.lo, -val)


    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return -self.lo[0]
        elif len(self.hi) > len(self.lo):
            return self.hi[0]
        return (-self.lo[0] + self.hi[0]) / 2.0

        
        