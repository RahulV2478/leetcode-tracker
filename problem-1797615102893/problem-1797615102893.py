# Last updated: 12/18/2026, 11:31:42 AM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        p1 = 0
4        p2 = len(s) - 1
5
6        while p1 <= p2: 
7            if not s[p1].isalnum():
8                p1 += 1
9                continue
10            if not s[p2].isalnum():
11                p2 -= 1 
12                continue
13            
14            if s[p1].lower() != s[p2].lower():
15                return False
16            p1 += 1
17            p2 -= 1
18        return True
19            
20
21        