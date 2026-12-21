# Last updated: 12/21/2026, 8:54:43 AM
1class Solution:
2    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
3        adj = {}
4        for i in range(numCourses):
5            adj[i] = []
6        
7        for pair in prerequisites:
8            adj[pair[0]].append(pair[1])
9        
10        for course in range(numCourses):
11
12            
13            visited = set()
14            def dfs(num):
15                if adj[num] == []:
16                    return True
17                for course in adj[num]:
18                    
19                    if course in visited:
20                        return False
21                    visited.add(course)
22                    if not dfs(course):
23                        return False
24
25                    visited.remove(course)
26                adj[num] = []
27                return True
28            if not dfs(course):
29                return False
30        return True
31            
32