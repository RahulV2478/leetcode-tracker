# Last updated: 12/18/2026, 12:28:02 PM
1class Solution:
2    def threeSum(self, nums: list[int]) -> list[list[int]]:
3        result_set = set()
4        nums.sort()
5        result = []
6        for idx in range(len(nums)):
7            if (idx > 0 and nums[idx] == nums[idx - 1]):
8                continue
9            target = -nums[idx]
10            res = self.twoSum(nums[idx + 1:], target)
11            
12            if res:
13                for triple in res: 
14                    triple.append(nums[idx])
15                    result.append(triple)
16        return result
17    def twoSum(self, nums, target):
18        p1 = 0
19        p2 = len(nums) - 1
20        arr = []
21        while(p1 < p2):
22            if nums[p1] + nums[p2] == target:
23                arr.append([nums[p1], nums[p2]])
24                p2 -= 1
25                p1 += 1
26                while p1 < p2 and nums[p1] == nums[p1 - 1]:
27                    p1 += 1
28                
29                
30            elif nums[p1] + nums[p2] > target:
31                p2 -= 1
32            else:
33                p1 += 1
34        return arr
35        
36