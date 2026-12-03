class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n = len(digits)-1
        if digits.count(9)==len(digits):
            ans = [1] + [0]*(n+1)
            return ans
        while n>=0:
            if digits[n] == 9:
                digits[n] = 0
                n-=1
            else:
                digits[n] +=1
                break
        return digits
