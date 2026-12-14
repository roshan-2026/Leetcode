class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if n<k:
            return 0
        if k == 0:
            return n
        nums.sort()
        threshold = nums[n-k]

        count = 0

        for num in nums:
            if num < threshold:
                count += 1

        return count
#         counts = 0
#         element = 0
#         for i in range(n-1):
#             j = i+1
#             while element<=k and j<n:
#                 if nums[j]>nums[i]:
#                     element += 1
#                 j +=1
#             if element>=k:
#                 counts += 1
#             element = 0
#         return counts
