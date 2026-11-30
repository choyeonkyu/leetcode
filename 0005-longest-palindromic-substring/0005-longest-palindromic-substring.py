class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        best_l, best_r = 0, 0
        for i in range(len(s)):
            for l, r in [(i, i), (i, i+1)]:
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    l -= 1
                    r += 1
                if r-l-1 > best_r - best_l:
                    best_l, best_r = l+1, r-1
        return s[best_l:best_r+1]