class Solution:
    def largestInteger(self, nums: list[int], k: int) -> int:
        counts = {}
        for i in range(len(nums) - k + 1):
            for x in set(nums[i : i + k]):
                counts[x] = counts.get(x, 0) + 1
        missing = [k for k, v in counts.items() if v == 1]
        return max(missing) if missing else -1
