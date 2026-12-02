class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        totalsum=sum(nums)
        leftsum=0
        for i,num in enumerate(nums):
            if leftsum==(totalsum-leftsum-num):
                return i
                break
            leftsum+=num
        
        return -1

        