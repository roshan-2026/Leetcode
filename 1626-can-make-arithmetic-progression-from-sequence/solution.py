class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        result = True
        arr.sort()
        n = arr[1]-arr[0] 
        for i in range(0,len(arr)-1):
            if arr[i+1]-arr[i] != n:
                result = False
                break
        return result
