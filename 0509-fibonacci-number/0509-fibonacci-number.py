class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n == 0:
            return 0
        if n == 1:
            return 1
        answer = [0]*(n+1)
        answer[0] = 0
        answer[1] = 1
        for i in range(2, n+1):
            answer[i] = answer[i-1] + answer[i-2]
        return answer[-1]