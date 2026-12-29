class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = ""
        for ch in s:
            if ch.isalnum():
                n += ch.lower()

        for i in range (len(n)//2):
            start = n[i]
            end = n[len(n)-1-i]
            if start != end:
                return False
            
        return True
