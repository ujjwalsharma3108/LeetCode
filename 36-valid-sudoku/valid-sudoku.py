class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue 

                if (not self.checkInRow(board, i,j, board[i][j]) or 
                    not self.checkInColumn(board,i,j, board[i][j]) or 
                    not self.checkInBox(board, i, j, board[i][j])):
                    return False
        return  True
                
    

    def checkInRow(self,arr,i,now,value):
        for j in range(9):
            if j != now and arr[i][j] == value:
                return False
        return True

    def checkInColumn(self,arr,now,j,value):
        for i in range(9):
            if i != now and arr[i][j] == value:
                return False
        return True

    def checkInBox(self, arr, r, c, value):
        start_row = (r // 3) * 3
        start_col = (c // 3) * 3
        
        for row in range(start_row, start_row + 3):
            for col in range(start_col, start_col + 3):
                if (row != r or col != c) and arr[row][col] == value:
                    return False
        return True
                

