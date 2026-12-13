class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        i = len(nums)-2
        while i >= 0 and nums[i] >= nums[i+1]: # 1단계) 내림차순이 끝나는 인덱스를 찾는다.
            i -= 1
        if i >= 0:
            j = len(nums)-1
            while j >= i and nums[i] >= nums[j]: # 2단계) 맨 뒤에서 재탐색하며, 1단계에서 찾은 값보다 큰 맨 뒤값을 찾는다.
                j -= 1
            nums[i], nums[j] = nums[j], nums[i] # i,j 값 교체
        left, right = i+1, len(nums)-1 # 3단계) i+1부터 뒤집기
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        