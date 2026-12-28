
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        curr = 0
        count = 0

        for i in range(n):
            curr += diff[i]

            if curr == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3

        return ans

