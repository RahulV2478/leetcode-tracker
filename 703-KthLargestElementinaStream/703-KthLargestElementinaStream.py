# Last updated: 12/13/2026, 7:43:53 AM
1class KthLargest:
2
3    def __init__(self, k: int, nums: list[int]):
4        self.heap = []
5        self.k = k
6        for num in nums:
7            heapq.heappush(self.heap, num)
8
9            if len(self.heap) > self.k:
10                heapq.heappop(self.heap)
11
12    def add(self, val: int) -> int:
13        heapq.heappush(self.heap, val)
14        
15        if len(self.heap) > self.k:
16            heapq.heappop(self.heap)
17        
18        return self.heap[0]
19
20# Your KthLargest object will be instantiated and called as such:
21# obj = KthLargest(k, nums)
22# param_1 = obj.add(val)