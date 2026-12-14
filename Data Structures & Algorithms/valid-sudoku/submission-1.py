class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for row in range(9):
            rowSeen = set()
            for i in range(len(board[row])):
                if board[row][i] in rowSeen and board[row][i] != ".":
                    return False
                else:
                    rowSeen.add(board[row][i])
        
        for col in range(9):
            columnSeen = set()
            for j in range(len(board)):
                if board[j][col] in columnSeen and board[j][col] != ".":
                    return False
                else:
                    columnSeen.add(board[j][col])

        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                seen = set()
                for r in range(row, row+3):
                    for c in range(col, col+3):
                        if board[r][c] in seen and board[r][c] != ".":
                            return False
                        else:
                            seen.add(board[r][c])

        return True
