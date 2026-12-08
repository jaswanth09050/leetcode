class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        result=1
        sum_=0
        while n>0:
            last=n%10
            n=n//10
            result*=last
            sum_ += last
        
        return result-sum_
        