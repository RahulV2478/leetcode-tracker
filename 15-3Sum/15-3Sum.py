# Last updated: 12/18/2026, 12:27:15 PM
1class Solution:
2    def threeSum(self, nums: list[int]) -> list[list[int]]:
3        result_set = set()
4        nums.sort()
5        result = []
6        for idx in range(len(nums)):
7            if (idx > 0 and nums[idx] == nums[idx - 1]):
8                idx += 1
9                continue
10            target = -nums[idx]
11            res = self.twoSum(nums[idx + 1:], target)
12            
13            if res:
14                for triple in res: 
15                    triple.append(nums[idx])
16                    result.append(triple)
17        return result
18    def twoSum(self, nums, target):
19        p1 = 0
20        p2 = len(nums) - 1
21        arr = []
22        while(p1 < p2):
23            if nums[p1] + nums[p2] == target:
24                arr.append([nums[p1], nums[p2]])
25                p2 -= 1
26                p1 += 1
27                while p1 < p2 and nums[p1] == nums[p1 - 1]:
28                    p1 += 1
29                
30                
31            elif nums[p1] + nums[p2] > target:
32                p2 -= 1
33            else:
34                p1 += 1
35        return arr
36        
37