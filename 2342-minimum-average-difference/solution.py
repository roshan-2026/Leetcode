class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ans = []
        n = len(nums)
        sum1 = 0
        sum2 = sum(nums)
        for i in range(n):
            sum1 += nums[i]
            sum2 -= nums[i]
            if sum2 != 0:
                avg = abs(sum1//(i+1)-sum2//(n-i-1))
                ans.append(avg)
            else:
                avg = abs(sum1//(i+1))
                ans.append(avg)
        x = min(ans)
        return ans.index(x)
