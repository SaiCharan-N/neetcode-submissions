class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2!=0:
            return False
        s=sum(nums)//2
        #find numbers such that they are used only once and add up to s
        n=len(nums)
        used=[False]*n
        def dfs(v):
            if v==0:
                return True
            for i in range(n):
                if not used[i] and nums[i]<=v:
                    used[i]=True
                    if dfs(v-nums[i]):
                        return True
                    used[i]=False
            return False

        for i in range(n):
            used[i]=True
            if nums[i]<=s and dfs(s-nums[i]):
                return True
            used[i]=False
        return False