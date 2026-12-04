class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        answer = ""
        strs.sort(key = lambda x: len(x))
        for idx, val in enumerate(strs[0]):
            for i in strs[1:]:
                if i[idx] != val:
                    return answer
            answer += val
        return answer
