class Solution(object):
    def sortArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if len(nums) == 2:
            return [nums[0], nums[1]] if nums[0] <= nums[1] else [nums[1], nums[0]]
        elif len(nums) == 1:
            return nums
        else:
            left = self.sortArray(nums[:len(nums)//2])
            right = self.sortArray(nums[len(nums)//2:])
            l,r = 0, 0
            c = []
            while l < len(left) or r < len(right):
                if l == len(left):
                    c += right[r:]
                    break
                elif r == len(right):
                    c += left[l:]
                    break
                else:
                    if left[l] <= right[r]:
                        c.append(left[l])
                        l += 1
                    else:
                        c.append(right[r])
                        r += 1
            return c