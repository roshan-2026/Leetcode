class Solution:
    def replaceDigits(self, s: str) -> str:
        s1 = [x for x in s]
        for i in range(1,len(s),2):
            s1[i] = chr(ord(s[i-1]) + int(s[i]))
        return "".join(s1)
