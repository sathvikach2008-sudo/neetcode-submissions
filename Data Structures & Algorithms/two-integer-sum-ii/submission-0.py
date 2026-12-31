class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = 0
        m = len(numbers)-1
        for i in range(len(numbers)-1):
            f = numbers[n]
            l = numbers[m]
            s = f+l
            if s == target:
                return [n+1,m+1]
            elif s<target:
                n+=1
            else:
                m-=1
        return[]    