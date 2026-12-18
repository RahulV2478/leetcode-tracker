# Last updated: 12/18/2026, 11:36:06 AM
1class Solution:
2    def twoSum(self, numbers: list[int], target: int) -> list[int]:
3        p1 = 0
4        p2 = len(numbers) - 1
5        
6        while(p1 < p2):
7
8            total = numbers[p1] + numbers[p2]
9            if total == target:
10                return[p1 + 1, p2 + 1]
11            elif total > target:
12                p2 -= 1
13            else:
14                p1 += 1
15        return [-1, -1]
16            
17
18
19       