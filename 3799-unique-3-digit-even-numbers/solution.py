
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        counts = {}
        
        for d in digits:
            counts[d] = counts.get(d, 0) + 1

        ans = 0

        for even in [0, 2, 4, 6, 8]:
            if counts.get(even, 0) == 0:
                continue

            counts[even] -= 1

            for first in range(1, 10):
                if counts.get(first, 0) == 0:
                    continue

                counts[first] -= 1

                for middle in range(10):
                    if counts.get(middle, 0) > 0:
                        ans += 1

                counts[first] += 1

            counts[even] += 1

        return ans

