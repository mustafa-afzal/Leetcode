class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        region = set()
        def dfs(r, c):
            if ((r,c) in visit or r not in range(ROWS) or c 
                not in range(COLS) or board[r][c] != 'O'):
                return
            visit.add((r, c))
            region.add((r, c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)


        visit = set()
        ROWS, COLS = len(board), len(board[0])
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visit and board[r][c] == 'O':
                    isSurrounded = True
                    dfs(r, c)

                    for row, col in region:
                        if (row == ROWS - 1 or col == COLS - 1
                            or row == 0 or col == 0):
                            isSurrounded = False
                            break
                    
                    if isSurrounded:
                        for row, col in region:
                            board[row][col] = 'X'
                region = set()
                    
                    
        
        