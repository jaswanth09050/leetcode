class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        st = [1] * 26

        for i in range(len(sentence)):
            if st[ord(sentence[i]) - ord('a')]!=0:
                st[ord(sentence[i]) - ord('a')] -= 1
        
        return not any(st)


