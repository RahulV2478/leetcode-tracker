# Last updated: 11/28/2026, 3:51:41 PM
1class Solution:
2    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
3        n = len(matrix) * len(matrix[0])
4
5        low = 0
6        high = n - 1
7
8        while(low <= high):
9            mid = (low + high) // 2
10            row = (mid) // len(matrix[0])
11            col = mid % len(matrix[0])
12            if(matrix[row][col] == target):
13                return True
14            
15            if(matrix[row][col] < target):
16                low = mid + 1
17            else:
18                high = mid - 1
19        return False
20