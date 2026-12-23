
class Solution:
    def recoverArray(self, nums: list[int]) -> list[int]:
        nums.sort()
        n = len(nums)

        for i in range(1, n):
            diff = nums[i] - nums[0]

            if diff == 0 or diff % 2 != 0:
                continue

            k = diff // 2

            freq = {}
            for x in nums:
                freq[x] = freq.get(x, 0) + 1

            ans = []

            for x in nums:
                if freq.get(x, 0) == 0:
                    continue

                if freq.get(x + 2 * k, 0) == 0:
                    break

                freq[x] -= 1
                freq[x + 2 * k] -= 1

                ans.append(x + k)

            if len(ans) == n // 2:
                return ans

        return []

