class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        r = []
        for ch in nums1:
            if ch in nums2:
                r.append(ch)
                nums2.remove(ch)
        return r
