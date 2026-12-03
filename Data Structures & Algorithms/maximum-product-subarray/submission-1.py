class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=-float('inf')
        currMax=1
        currMin=1

        for i in nums:
            temp=currMax*i
            currMax=max(temp,i,currMin*i)
            currMin=min(i,currMin*i,temp)
            res=max(res,currMax)
        return res