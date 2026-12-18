# Last updated: 12/18/2026, 11:27:37 AM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3        string = ""
4        for char in s:
5            if char.isalnum():
6                string += char.lower()
7        
8       
9        return string == string[::-1] 
10        