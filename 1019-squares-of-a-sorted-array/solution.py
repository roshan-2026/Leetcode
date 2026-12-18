class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l = 0
        r = len(nums)-1
        ans = []
        while l<=r:
            if (nums[l]**2) >= (nums[r]**2):
                ans.append(nums[l]**2)
                l += 1
            else:
                ans.append(nums[r]**2)
                r -= 1
        li = []
        for i in range(len(ans)-1,-1,-1):
            li.append(ans[i])

        return li
