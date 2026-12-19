class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n < 10 or 19 <= n < 27 or 34 <= n < 40 or 45 <= n < 49:
            return False
        elif 10 <= n < 19 or 27 <= n < 34 or 40 <= n < 45 or 49 <= n:
            return True