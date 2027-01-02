class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first = {0:-1}
        total, answer = 0, 0
        for idx, val in enumerate(nums):
            total += 1 if val == 1 else -1
            if total in first:
                answer = max(answer, idx-first[total])
            else:
                first[total] = idx
        return answer