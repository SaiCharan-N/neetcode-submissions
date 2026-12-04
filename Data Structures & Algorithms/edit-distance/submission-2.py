class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n=len(word1)
        m=len(word2)
        dp={}
        def dfs(i,j):
            if j>m or i>n:
                return float('inf')
            if j==m and i==n:
                return 0
            if i == n:
                return m - j
            if j == m:
                return n - i
            if (i,j) in dp:
                return dp[(i,j)]
            res=float('inf')
            if i<n and j<m and word1[i]==word2[j]:
                res=dfs(i+1,j+1)
            else:
                res=1+min(dfs(i,j+1),dfs(i+1,j),dfs(i+1,j+1))
            dp[(i,j)]=res
            return res
        return dfs(0,0)
        