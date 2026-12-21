# Last updated: 12/21/2026, 8:54:25 AM
1class Solution:
2    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
3        adj = {}
4        for i in range(numCourses):
5            adj[i] = []
6        
7        for pair in prerequisites:
8            adj[pair[0]].append(pair[1])
9        print(adj)
10        
11        for course in range(numCourses):
12            print("*******")
13            print(course)
14            
15            visited = set()
16            def dfs(num):
17                if adj[num] == []:
18                    return True
19                for course in adj[num]:
20                    
21                    if course in visited:
22                        return False
23                    visited.add(course)
24                    if not dfs(course):
25                        return False
26
27                    visited.remove(course)
28                adj[num] = []
29                return True
30            if not dfs(course):
31                return False
32        return True
33            
34