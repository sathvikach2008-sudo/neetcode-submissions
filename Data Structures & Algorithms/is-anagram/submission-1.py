class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h = {}
        for i in range(len(s)):
            if s[i] not in h:
                h[s[i]] = 0
            h[s[i]] += 1
        for i in range(len(t)):
            if t[i] not in h:
                return False
            h[t[i]]-=1
        for x in h:
            if h[x] != 0:
                return False
        return True 