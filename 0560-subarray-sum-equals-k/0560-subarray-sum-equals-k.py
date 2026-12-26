class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sub_sum = {0:1}
        total = count = 0
        for n in nums:
            total += n
            if total - k in sub_sum:
                count += sub_sum[total-k]
            sub_sum[total] = 1 + sub_sum.get(total,0)
        return count
