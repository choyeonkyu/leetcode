class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # print(help(nums))
        idx = {}
        for i, val in enumerate(nums):
            idx[val] = i
        for x, y in operations:
            i = idx[x]
            nums.insert(i, y)
            nums.pop(i+1)
            del idx[x]
            idx[y] = i
        return nums