class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sum_numbers=0
        sums=[]
        for i,num in enumerate(nums):
            sum_numbers+=num
            sums.append(sum_numbers)
        
        return sums

        