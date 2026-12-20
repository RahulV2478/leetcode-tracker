# Last updated: 12/20/2026, 1:13:21 PM
1class Solution:
2    def numIslands(self, grid: List[List[str]]) -> int:
3        visited = set()
4        islands = 0
5        def dfs(row, col):
6            if (row, col) in visited or not 0 <= row < len(grid) or not 0 <= col < len(grid[0]):
7                return
8           
9            visited.add((row, col))
10            if grid[row][col] == "1":
11                dfs(row + 1, col)
12                dfs(row - 1, col)
13                dfs(row, col + 1)
14                dfs(row, col - 1)
15
16        for row in range(len(grid)):
17            for col in range(len(grid[0])):
18                if (row, col) in visited:
19                    continue
20                if grid[row][col] == "1":
21                    dfs(row, col)
22                    islands += 1
23                visited.add((row, col))
24        return islands
25
26
27