# Last updated: 11/28/2026, 3:15:45 PM
1class Solution:
2    def search(self, nums: List[int], target: int) -> int:
3        low = 0
4        high = len(nums) - 1
5
6        while low <= high:
7            mid = (low + high) // 2
8
9            if nums[mid] == target:
10                return mid
11
12            if nums[low] <= nums[mid]:
13                # Left half is sorted
14                if nums[low] <= target < nums[mid]:
15                    high = mid - 1
16                else:
17                    low = mid + 1
18            else:
19                # Right half is sorted
20                if nums[mid] < target <= nums[high]:
21                    low = mid + 1
22                else:
23                    high = mid - 1
24
25        return -1