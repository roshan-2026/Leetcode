class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substring = set()
        length = 0
        left = 0
        for i in range(len(s)):
            while s[i] in substring:
                substring.remove(s[left])
                left += 1
            substring.add(s[i])
            length = max(length,i-left+1)
        return length
