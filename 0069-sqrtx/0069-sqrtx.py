class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        start, end = 0, x
        if x == 1:
            return 1
        while end - start > 1:
            mid = (start + end) // 2
            if mid * mid > x:
                end = mid
            else:
                start = mid
        return start