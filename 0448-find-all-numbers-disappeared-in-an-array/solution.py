class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        missing = []
        seen = set(nums)
        for i in range(1,len(nums)+1):
            if i not in seen:
                missing.append(i)
        return missing
