class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp={}
        def dfs(i,s):
            if i==len(nums) and s==0:
                return 1
            if  i==len(nums):
                return 0
            if (i,s) in dp:
                return dp[(i,s)]
            #present add or subtract 
            add=dfs(i+1,s-nums[i])
            sub=dfs(i+1,s+nums[i])
            dp[(i,s)]=add+sub
            return dp[(i,s)]
        dfs(0,target)
        return dp[(0,target)]