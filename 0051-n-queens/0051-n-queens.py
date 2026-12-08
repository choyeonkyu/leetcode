class Solution(object):
    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        answer = []
        def verify(x):
            for row, col in enumerate(x):
                for val_row, val_col in enumerate(x):
                    if row == val_row:
                        continue
                    if col == val_col or abs(row-val_row) == abs(col-val_col):
                        return False
            return True
        
        def execute(cur):
            judge = verify(cur)
            if len(cur) == n and judge:
                answer.append(cur)
                return 
            if judge:
                for j in range(n):
                    execute(cur+[j])
            else:
                return False
            
        st = "."*n
        coord = []
        for i in range(n):
            execute([i])
        if len(answer) == 0:
            return answer
        else:
            for i in answer:
                temp = []
                for j in i:
                    temp.append(st[:j] + "Q" + st[j+1:])
                coord.append(temp)
            return coord
        