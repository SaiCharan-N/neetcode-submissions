class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        ans=0

        for i in numset:
            if (i-1) not in numset:
                length=1
                while (i+length) in numset:
                    length+=1
                ans=max(ans,length)
        return ans 