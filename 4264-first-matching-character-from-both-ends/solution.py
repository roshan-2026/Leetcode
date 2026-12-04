class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        first = 0
        last = len(s)-1
        while first<=last:
            if s[first]==s[last]:
                return first
            else:
                first +=1
                last -= 1
        return -1
