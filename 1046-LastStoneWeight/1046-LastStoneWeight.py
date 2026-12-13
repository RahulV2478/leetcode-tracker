# Last updated: 12/13/2026, 9:47:43 AM
1class Solution:
2    def lastStoneWeight(self, stones: list[int]) -> int:
3        heap = [-stone for stone in stones]
4        heapq.heapify(heap)
5
6        while len(heap) > 1:
7            stone1 = -heapq.heappop(heap)
8            stone2 = -heapq.heappop(heap)
9
10            if stone1 != stone2:
11                heapq.heappush(heap, -(stone1 - stone2))
12
13        return -heap[0] if heap else 0