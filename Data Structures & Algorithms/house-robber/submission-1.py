class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return nums[0]
        n=len(nums)
        dp=[0]*(n+1)
        dp[1]=nums[0]
        dp[2]=nums[1]
        for i in range(3,n+1):
            dp[i]=dp[i-2]+nums[i-1]
        return max(dp[n],dp[n-1])