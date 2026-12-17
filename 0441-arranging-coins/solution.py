class Solution:
    def arrangeCoins(self, n: int) -> int:
        for i in range(1,n+1):
            if i>n:
                return i-1
            if i==n:
                return i
            n -= i

