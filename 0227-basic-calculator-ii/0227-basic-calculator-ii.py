class Solution(object):
    def calculate(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack = []
        ops = []
        for i in s:
            if i == ' ':
                continue
            elif i in ('+', '-', '*', '/'):
                ops.append(i)
            else:
                if len(stack) > len(ops):
                    stack[-1] =( int(stack[-1]) * 10) + int(i)
                else:
                    stack.append(int(i))
        i = 0
        while i < len(ops):
            if ops[i] in ('*'):
                stack[i] = stack[i] * stack[i+1]
                ops.pop(i)
                stack.pop(i+1)
            elif ops[i] in ('/'):
                stack[i] = stack[i] / stack[i+1]
                ops.pop(i)
                stack.pop(i+1)
            else:
                i += 1
        cur = stack[0]
        for i in range(len(ops)):
            if ops[i] == '+':
                cur += stack[i+1]
            elif ops[i] == '-':
                cur -= stack[i+1]
        return int(cur)
        # print(stack, ops)