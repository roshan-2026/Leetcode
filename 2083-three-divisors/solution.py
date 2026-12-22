class Solution:
    def isThree(self, n: int) -> bool:
        if n <= 3:
            return False
        div = 0
        for i in range(2,n//2+1):
            if div == 2:
                return False
            if n % i == 0:
                div += 1

        if div == 1:
            return True
        return False
