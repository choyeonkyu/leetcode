class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        if 0 not in nums:
            return nums
        cnt = 0
        while 0 in nums:
            nums.remove(0)
            cnt += 1
        for _ in range(cnt):
            nums.append(0)
        return nums