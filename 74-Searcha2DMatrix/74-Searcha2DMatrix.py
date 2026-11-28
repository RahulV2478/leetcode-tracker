# Last updated: 11/28/2026, 3:51:34 PM
1class Solution:
2    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
3        n = len(matrix) * len(matrix[0])
4
5        low = 0
6        high = n - 1
7
8        while(low <= high):
9            mid = (low + high) // 2
10            print(len(matrix[0]))
11            row = (mid) // len(matrix[0])
12            col = mid % len(matrix[0])
13            print(row, col)
14            if(matrix[row][col] == target):
15                return True
16            
17            if(matrix[row][col] < target):
18                low = mid + 1
19            else:
20                high = mid - 1
21        return False
22