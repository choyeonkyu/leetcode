class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        x = str(x)
        l, r = 0, len(x)-1
        while l < r:
            if x[l] == x[r]:
                l += 1
                r -= 1
            else:
                return False
        return True