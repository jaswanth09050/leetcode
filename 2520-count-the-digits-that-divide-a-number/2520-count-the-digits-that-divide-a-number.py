class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        n=num
        count=0
        while n>0:
            last=n%10
            n//=10
            if num%last==0:
                count+=1
        return count

        