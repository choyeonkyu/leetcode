class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i = 0
        answer = 0
        while i < len(nums):
            temp = 0
            while i < len(nums) and nums[i] == 1:
                temp += 1
                i += 1
            answer = max(answer, temp)
            i += 1
        return answer