class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        t = 0
        while True:
            adults = min(numAdults, 4)
            numAdults -= adults
            child = 8 + (4 - adults)

            if child >= numChildren + 1:
                return t

            numChildren -= child
            t += 5
