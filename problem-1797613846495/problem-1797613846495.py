# Last updated: 12/18/2026, 11:10:46 AM
1class Solution:
2    def longestConsecutive(self, nums: list[int]) -> int:
3        num_set = set(nums)
4        min_nums = set()
5        longest_streak = 0
6
7        for num in nums:
8            if (num - 1) not in num_set:
9                min_nums.add(num)
10
11        for min_num in min_nums:
12            curr = min_num
13            streak = 0
14            while(curr in num_set):
15                streak += 1
16                curr += 1
17            longest_streak = max(streak, longest_streak)
18        return longest_streak
19            
20