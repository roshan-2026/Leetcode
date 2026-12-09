class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        a = len(nums)//2
        return nums[a]
