class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        j=0
        for i in nums:
            i=i*i
            nums[j]=i
            j=j+1
        nums = sorted(nums)
        return nums
        
        