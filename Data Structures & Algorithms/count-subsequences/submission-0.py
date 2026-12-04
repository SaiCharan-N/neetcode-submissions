class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n=len(s)
        m=len(t)
        dp={}
        def dfs(i,j):
            if j==m:
                return 1
            if i==n:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            w=0
            #chooose the current if matching ,or skip it
            if s[i]==t[j]:
                w+=dfs(i+1,j+1)
            w+=dfs(i+1,j)
            dp[(i,j)]=w
            return w
        dfs(0,0)
        return dp[(0,0)]