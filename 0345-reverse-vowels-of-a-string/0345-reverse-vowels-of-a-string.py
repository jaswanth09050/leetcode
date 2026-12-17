class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s) 
        left = 0
        right = len(chars) - 1

        while left < right:
            if chars[left].lower() not in "aeiou":
                left += 1
            elif chars[right].lower() not in "aeiou":
                right -= 1
            else:
                temp = chars[left]
                chars[left] = chars[right]
                chars[right] = temp
                left += 1
                right -= 1

        return "".join(chars)  