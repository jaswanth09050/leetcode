class Solution(object):
    def detectCapitalUse(self, word):
        """
        :type word: str
        :rtype: bool
        """
        if len(word) <= 1:
            return True

        if word[0].islower():
            for ch in word[1:]:
                if not ch.islower():
                    return False
        elif word[0].isupper() and word[1].islower():
            for ch in word[2:]:
                if not ch.islower():
                    return False
        elif word[0].isupper():
            for ch in word[1:]:
                if not ch.isupper():
                    return False
                    
        return True
