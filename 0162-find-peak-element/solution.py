class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        # i = 0
        # while i<len(nums)-2:
        #     if nums[i]<nums[i+1]>nums[i+2]:
        #         return i+1
        #     else:
        #         i+=1
        n = len(nums)
        if n==1:
            return 0
        if nums[0]>nums[1]:
            return 0
        if nums[-1]>nums[-2]:
            return n-1
        l = 0
        r = n-1
        while l<r:
            mid = l + (r-l)//2
            if nums[mid]>nums[mid+1]:
                r = mid
            elif nums[mid]<nums[mid+1]:
                l = mid + 1
        return l
