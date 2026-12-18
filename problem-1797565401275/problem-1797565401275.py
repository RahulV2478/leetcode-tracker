# Last updated: 12/17/2026, 9:43:21 PM
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3        m = defaultdict(int)
4
5        for char in s:
6            m[char] += 1
7        
8        for char in t:
9            if char not in m:
10                return False
11            m[char] -= 1
12            if m[char] == 0:
13                m.pop(char)
14        return not m