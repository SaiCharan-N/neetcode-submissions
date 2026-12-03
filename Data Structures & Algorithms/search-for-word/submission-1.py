class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def backtracking(i,j,s,visited):
            if s==len(word):
                return True
            neighbors=[(-1,0),(0,-1),(1,0),(0,1)]
            for dx,dy in neighbors:
                nx,ny=i+dx,j+dy
                if nx>=0 and nx<len(board) and ny>=0 and ny<len(board[0]):
                    if board[nx][ny]==word[s] and (nx,ny) not in visited:
                        visited.add((nx,ny))
                        if backtracking(nx,ny,s+1,visited):
                            return  True
                        visited.remove((nx,ny))
            return False

        start=[]
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==word[0]:
                    start.append([i,j])
        for i,j in start:
            if backtracking(i,j,1,set((i,j))):
                return True
        return False