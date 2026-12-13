# Last updated: 12/13/2026, 9:46:49 AM
1class Solution:
2    def lastStoneWeight(self, stones: list[int]) -> int:
3        heap = []
4
5        for stone in stones:
6            heapq.heappush(heap, -stone)
7
8        while len(heap) > 1:
9            stone1 = -heapq.heappop(heap)
10            stone2 = -heapq.heappop(heap)
11
12            if stone1 > stone2:
13                heapq.heappush(heap, -(stone1 - stone2))
14            elif stone2 > stone1:
15                heapq.heappush(heap, -(stone2 - stone1))
16        if heap:
17            return -heapq.heappop(heap)
18        return 0