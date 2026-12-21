class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""

        for i in range(len(strs)):
            ans += str(len(strs[i])) + "#" + strs[i]

        return ans

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0

        for j in range(len(s)):
            if j >= i:
                if s[j] == "#":
                    length = int(s[i:j])
                    word = s[j+1:j+1+length]
                    ans.append(word)
                    i = j + 1 + length

        return ans