class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer = [0] * len(nums)
        answer[0] = nums[0]
        for i in range(1, len(nums)):
            answer[i] = answer[i-1] + nums[i]
        return answer