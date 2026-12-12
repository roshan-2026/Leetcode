class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        
        max1 = max(
            abs(nums[-1] * nums[-2]),
            abs(nums[0] * nums[1]),
            abs(nums[0] * nums[-1]),
        )
        
        return max1 * (10 ** 5)
