class Solution:
    def isPalindrome(self, x: int) -> bool:
        i = str(x)
        # a = x[::-1]
        # if a == x:
        #     return True
        # else:
        #     return False
        
        return i == i[::-1]
