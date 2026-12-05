class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        import math
        # print(help(math))
        if h == len(piles):
            return max(piles)
        piles.sort()
        start, end = 0, piles[-1]
        while (end - start) > 1:
            mid = (start + end) // 2
            temp = 0
            for i in piles:
                temp += math.ceil(i/float(mid))
            if temp <= h:
                end = mid
            elif temp > h:
                start = mid
        return end