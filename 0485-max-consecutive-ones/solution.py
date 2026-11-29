class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = 0
        max1 = []
        for i in range(len(nums)):
            if nums[i]==1:
                n+=1
            else:
                max1.append(n)
                n = 0
            max1.append(n)
        return max(max1)
