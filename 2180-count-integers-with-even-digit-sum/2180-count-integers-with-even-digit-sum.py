class Solution(object):
    def countEven(self, num):
        """
        :type num: int
        :rtype: int
        """
        sum_ = 0
        n = num
        
        while num > 0:
            sum_ += num % 10
            num //= 10  
        
        if sum_ % 2 != 0:
            return (n - 1) // 2
        else:
            return n // 2
