class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in arr:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        
        distinct = []
        for i,j in freq.items():
            if j == 1:
                distinct.append(i)
        if len(distinct)>=k:
            return distinct[k-1]
        else:
            return ""
