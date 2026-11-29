class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        counts = []
        count = 0
        for i in nums:
            for j in nums:
                if j<i:
                    count+=1
            counts.append(count)
            count = 0
        return counts
