class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        h = {}

        for word in strs:
            count = [0] * 26

            for ch in word:
                count[ord(ch) - 97] += 1

            key = tuple(count)

            if key not in h:
                h[key] = []

            h[key].append(word)

        return list(h.values()) 

        