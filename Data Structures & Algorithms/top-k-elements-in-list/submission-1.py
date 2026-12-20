class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h = {}
        ans = []

        for i in range(len(nums)):
            if nums[i] in h:
                h[nums[i]] += 1
            else:
                h[nums[i]] = 1

        while len(ans) < k:
            max_freq = 0
            max_key = 0

            for j in h:
                if h[j] > max_freq:
                    max_freq = h[j]
                    max_key = j

            ans.append(max_key)
            del h[max_key]

        return ans
            
                
            
