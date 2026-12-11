class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        p = len(s)
        q = len(t)
        if p>q:
            return False
        i = 0
        j = 0
        n = 0
        while n < q:
            if j < p and s[j] == t[n]:
                j += 1
            if i < p :
                j = max(j,i+1)
            if i < p and s[i] == t[n]:
                i += 1
            n += 1
        return j == p

