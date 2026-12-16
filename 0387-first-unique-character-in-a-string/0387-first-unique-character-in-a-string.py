class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        for i, ch in enumerate(s):
            if ch not in s[:i] and ch not in s[i+1:]:
                return i
        
        return -1