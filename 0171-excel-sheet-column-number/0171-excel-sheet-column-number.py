class Solution(object):
    def titleToNumber(self, columnTitle):
        """
        :type columnTitle: str
        :rtype: int
        """
        sum_=0
        ch=list(columnTitle)
        for c in ch:
            val=ord(c)-ord('A') +1
            sum_= sum_*26 + val
        return sum_

        