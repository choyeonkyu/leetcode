class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        rec = {}
        for i in nums:
            rec[i] = rec.get(i, 0) + 1
            if rec[i] >= 2:
                return True
        return False