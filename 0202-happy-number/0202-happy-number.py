class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen = set()
        
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            while n > 0:
                last = n % 10
                n //= 10
                total += last ** 2
            n = total
            
        return n == 1
