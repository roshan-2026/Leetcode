class Solution:
    def specialArray(self, nums: list[int]) -> int:
        n = len(nums)
        counts = [0] * (n+1)
        for num in nums:
            counts[min(num,n)] += 1
        x = 0
        for i in range(n, 0, -1):
            x += counts[i]
            if x == i:
                return i
        return -1
