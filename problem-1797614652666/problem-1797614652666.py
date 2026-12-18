# Last updated: 12/18/2026, 11:24:12 AM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        string = ""
4        for char in s:
5            if char.isalnum():
6                string += char.lower()
7        print(string)
8        
9        for idx, char in enumerate(string):
10            length = len(string)
11         
12            if len(string) % 2 == 1:
13                if string[:(length // 2)] != string[(length // 2) + 1 : ][:: -1]:
14                    return False
15            else:
16                if string[:(length // 2)] != string[(length // 2) : ][:: -1]:
17                    return False
18
19        return True