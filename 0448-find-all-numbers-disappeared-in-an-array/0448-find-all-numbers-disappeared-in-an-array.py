class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        og = list(range(1,len(nums)+1))
        return list(set(og)-set(nums))