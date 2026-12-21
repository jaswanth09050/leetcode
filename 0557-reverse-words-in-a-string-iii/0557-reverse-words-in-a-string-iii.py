class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        i=0
        s=s.split()
        for ch in s:
            s[i]=ch[::-1]
            i+=1
        
        return join(s)
