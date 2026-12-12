class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        a = max(nums)
        b = min(nums)
        ans = []
        for i in range(b,a):
            if i not in nums:
                ans.append(i)
        return ans
