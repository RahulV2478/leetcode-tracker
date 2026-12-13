# Last updated: 12/13/2026, 10:05:06 AM
1class Solution:
2    def findKthLargest(self, nums: list[int], k: int) -> int:
3        heap = []
4        for num in nums:
5            heapq.heappush(heap, num)
6
7            if len(heap) > k:
8                heapq.heappop(heap)
9        return heap[0]