class Solution(object):
    def halvesAreAlike(self, s):
        """
        :type s: str
        :rtype: bool
        """
        count=0
        for ch in s[:len(s)/2]:
            if ch.lower() in "aeiou":
                count+=1
        for ch in s[len(s)/2 : ]:
            if ch.lower() in "aeiou":
                count-=1
        return not count