class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        li = list(map(str, s.split()))
        return len(li[-1])
