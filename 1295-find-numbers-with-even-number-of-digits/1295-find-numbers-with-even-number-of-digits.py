class Solution(object):
    def findNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        evencount=0
        for num in nums:
            count =0
            while num>0 :
                num//=10
                count+=1
            if count%2==0 :
                evencount+=1
        
        return evencount