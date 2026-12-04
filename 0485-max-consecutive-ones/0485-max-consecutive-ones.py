class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        countt =0
        maxx_count=0
        for i in nums:
            if (i==1):
                countt+=1
            else:
                countt=0
            if(countt>maxx_count):
                maxx_count=countt
        
        return maxx_count
