class Solution:
    def romanToInt(self, s: str) -> int:
        ans = 0
        for i in range(len(s)):
            
            if s[i] == "M":
                ans+=1000
            elif s[i] == "D":
                ans+=500
            elif s[i] == "C":
                ans+=100
            elif s[i] == "L":
                ans+=50
            elif s[i] == "X":
                ans+=10
            elif s[i] == "V":
                ans+=5
            else:
                ans+=1
        for i in range(len(s)):
            if i>0 and s[i-1] == "I" and (s[i] == "V" or s[i] == "X"):
                ans-=2
            elif i>0 and s[i-1] == "X" and (s[i] == "L" or s[i] == "C"):
                ans-=20
            elif i>0 and s[i-1] == "C" and (s[i] == "D" or s[i] == "M"):
                ans-=200
        return ans
