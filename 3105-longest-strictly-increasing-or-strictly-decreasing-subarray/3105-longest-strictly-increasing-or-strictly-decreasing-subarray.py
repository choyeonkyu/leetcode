class Solution(object):
    def longestMonotonicSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prev = None
        cur, answer = 1, 0
        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                if prev is None or prev == 'desc':
                    answer = max(answer, cur)
                    prev = 'asc'
                    cur = 2
                elif prev == 'asc':
                    cur += 1
            elif nums[i] < nums[i-1]:
                if prev is None or prev == 'asc':
                    answer = max(answer, cur)
                    prev = 'desc'
                    cur = 2
                elif prev == 'desc':
                    cur += 1
            else:
                answer = max(answer, cur)
                prev = None
                cur = 1
        return max(answer, cur)