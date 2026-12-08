class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        result=[]
        max_=max(candies)
        for num in candies:
            sum=num+extraCandies
            if sum>=max_ :
                result.append(True)
            else :
                result.append(False)
        
        return result
        