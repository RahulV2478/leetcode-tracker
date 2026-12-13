# Last updated: 12/13/2026, 10:03:28 AM
1class Solution:
2    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
3        heap = []
4
5        for point in points:
6            distance = math.sqrt(point[0] ** 2 + point[1] ** 2)
7            heapq.heappush(heap, (-distance, point))
8            if len(heap) > k:
9                heapq.heappop(heap)
10
11        return [item[1] for item in heap]
12
13            