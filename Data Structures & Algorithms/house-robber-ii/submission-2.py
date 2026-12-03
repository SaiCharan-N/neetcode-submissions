class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return nums[0]
        def helper(nums:List[int])->int:
            rob1=0
            rob2=0
            for i in nums:
                temp=max(rob1+i,rob2)
                rob1=rob2
                rob2=temp
            return max(rob1,rob2)
        return max(helper(nums[0:len(nums)-1]),helper(nums[1:]))