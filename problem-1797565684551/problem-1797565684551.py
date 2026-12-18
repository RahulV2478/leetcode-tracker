# Last updated: 12/17/2026, 9:48:04 PM
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        m = {}
4
5        for idx, num in enumerate(nums):
6
7            if num in m:
8                return [m[num], idx]
9            m[target - num] = idx
10        return None