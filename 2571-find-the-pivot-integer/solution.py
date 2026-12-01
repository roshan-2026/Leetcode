class Solution:
    def pivotInteger(self, n: int) -> int:
        count = 0
        sums = 0
        for i in range(1,n+1):
            count+=i
            for j in range(i,n+1):
                sums+=j
            if count == sums:
                return i
            sums = 0
        return -1
        
        
