class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        seen = set()
        dup = -1

        for x in nums:
            if x in seen:
                dup = x
            seen.add(x)

        missing = -1
        for i in range(1, n + 1):
            if i not in seen:
                missing = i
                break

        return [dup, missing]
