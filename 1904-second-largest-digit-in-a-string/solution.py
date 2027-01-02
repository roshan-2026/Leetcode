class Solution:
    def secondHighest(self, s: str) -> int:
        max1 = -1
        max2 = -1
        for i in s:
            if i.isdigit() and int(i) > max1:
                max2 = max1
                max1 = int(i)
            elif i.isdigit() and max2 < int(i) != max1:
                max2 = int(i)
        return max2

