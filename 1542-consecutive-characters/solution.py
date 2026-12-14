class Solution:
    def maxPower(self, s: str) -> int:
        max1 = 1
        count = 1

        for i in range(len(s)-1):
            if s[i] == s[i+1]:
                count += 1
            else:
                max1 = max(max1, count)
                count = 1

        max1 = max(max1, count)

        return max1
