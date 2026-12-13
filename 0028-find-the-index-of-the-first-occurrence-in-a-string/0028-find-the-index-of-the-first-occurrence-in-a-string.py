class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        n = len(needle)
        for idx, val in enumerate(haystack):
            if val == needle[0] and idx <= len(haystack) - n and haystack[idx:idx+n] == needle:
                return idx
        return -1