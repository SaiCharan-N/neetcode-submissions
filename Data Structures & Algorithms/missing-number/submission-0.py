class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        if 0 not in nums:
            return 0
        m=max(nums)

        diff=(m*(m+1)//2) -sum(nums)
        return diff if diff!=0 else m+1