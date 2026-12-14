class Solution(object):
    def differenceOfSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sum_ = sum(nums)
        sum_1 = 0
        
        for num in nums:
            while num > 0:
                n = num % 10
                num //= 10
                sum_1 += n
                
        return abs(sum_ - sum_1)

