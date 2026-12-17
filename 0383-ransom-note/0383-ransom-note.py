class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        r=list(magazine)

        for ch in ransomNote:
            if ch not in r:
                return False
            r.remove(ch)
        return True