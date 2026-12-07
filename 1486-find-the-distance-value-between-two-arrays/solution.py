class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        count = 0
        k = len(arr2)
        for i in arr1:
            n = 0
            for j in arr2:
                if abs(i-j)>d:
                    n += 1
            if n == k:
                count += 1
        return count 
