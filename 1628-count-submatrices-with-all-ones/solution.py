class Solution:
    def numSubmat(self, mat: list[list[int]]) -> int:
        m,n = len(mat), len(mat[0])
        height = [0] * n
        submat = 0
        
        for i in range(m):
            for j in range(n):
                height[j] = height[j] + 1 if mat[i][j] == 1 else 0
            
            stack = []
            rowsum = [0] * n
            for j in range(n):
                while stack and height[stack[-1]] >= height[j]:
                    stack.pop()
                if stack:
                    prev = stack[-1]
                    rowsum[j] = rowsum[prev] + height[j] * (j - prev)
                else:
                    rowsum[j] = height[j] * (j + 1)
                
                stack.append(j)
                submat += rowsum[j]
        return submat
