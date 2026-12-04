class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums)==1:
            return True
        n=len(nums)
        can=[False]*n

        for i in range(n-1,-1,-1):
            if nums[i]==0:
                continue
            if i+nums[i]>=n-1:
                can[i]=True
                continue
            for j in range(i+nums[i],-1,-1):
                if can[j]:
                    can[i]=True
                    break
        return can[0]