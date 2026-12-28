class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        longest = 0

        for n in s:
            count = 1

            if n - 1 not in s:
                while n + count in s:
                    count += 1

            longest = max(longest, count)

        return longest