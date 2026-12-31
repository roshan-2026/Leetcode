class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        cent = {}
        for i in edges:
            for j in i:
                if j in cent:
                    cent[j] += 1
                    continue
                else:
                    cent[j] = 1
        return max(cent, key=cent.get)
