# Last updated: 12/17/2026, 9:39:16 PM
1class Solution:
2    def containsDuplicate(self, nums: list[int]) -> bool:
3        s = set()
4        for num in nums:
5            if num in s:
6                return True
7        
8            s.add(num)
9        return False
10