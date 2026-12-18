# Last updated: 12/18/2026, 11:24:22 AM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        string = ""
4        for char in s:
5            if char.isalnum():
6                string += char.lower()
7        
8        for idx, char in enumerate(string):
9            length = len(string)
10         
11            if len(string) % 2 == 1:
12                if string[:(length // 2)] != string[(length // 2) + 1 : ][:: -1]:
13                    return False
14            else:
15                if string[:(length // 2)] != string[(length // 2) : ][:: -1]:
16                    return False
17
18        return True