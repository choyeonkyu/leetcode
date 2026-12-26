class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        M,N = len(grid), len(grid[0])
        rot = collections.deque()
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    rot.append([i,j])
        dr = [(0,1), (0,-1), (-1,0), (1,0)]
        answer = 0
        while rot:
            answer += 1
            length = len(rot)
            for i in range(length):
                x,y = rot.popleft()
                for dx, dy in dr:
                    if 0 <= x+dx < M and 0 <= y+dy < N and grid[x+dx][y+dy] == 1:
                        rot.append([x+dx, y+dy])
                        grid[x+dx][y+dy] = 2
        print(answer, grid)
        for i in range(M):
            for j in range(N):
                if grid[i][j] == 1:
                    return -1
        return answer-1 if answer > 0 else answer