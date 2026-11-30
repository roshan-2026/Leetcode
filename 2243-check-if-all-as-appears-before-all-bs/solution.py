class Solution:
    def checkString(self, s: str) -> bool:
        if "a" not in s:
            return True
        result = True
        for i in range(len(s)-1):
            if s[i] == "b" and s[i+1] == "a":
                result = False
                break
        return result
