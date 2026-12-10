class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # for i in operations:
        #     if i[0] in nums:
        #         j = nums.index(i[0])
        #         nums[j] = i[1]
        # return nums

        di = {}
        for i,j in enumerate(nums):
            di[j] = i
        for i,j in operations:
            indx = di.pop(i)
            nums[indx] = j
            di[j] = indx
        return nums
