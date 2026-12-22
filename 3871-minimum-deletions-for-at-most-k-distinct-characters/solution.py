class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        char = {}
        for i in s:
            if i not in char:
                char[i] = 1
            else:
                char[i] += 1

        if len(char) <= k:
            return 0
        else:
            freq = sorted(char.values())
            chars = 0
            for i in range(len(freq)-k):
                chars += freq[i]
            return chars
