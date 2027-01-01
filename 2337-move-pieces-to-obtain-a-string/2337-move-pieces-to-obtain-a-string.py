class Solution:
    def canChange(self, start: str, target: str) -> bool:
        i, j = 0, 0
        n = len(start)
        a, b = start.replace('_', ''), target.replace('_', '')
        if len(a) != len(b):
            return False
        while i < n or j < n:
            while i < n and start[i] == '_':
                i += 1
            while j < n and target[j] == '_':
                j += 1

            if i < n and j < n:
                if start[i] != target[j]:
                    return False
                if start[i] == 'L' and i < j:
                    return False
                if start[i] == 'R' and i > j:
                    return False
            i += 1
            j += 1
        return True
            