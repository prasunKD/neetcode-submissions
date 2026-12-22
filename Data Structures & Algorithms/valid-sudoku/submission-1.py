class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = [[] for _ in range(9)]
        columns = [[] for _ in range(9)]
        boxes = [[[] for _ in range(3)] for _ in range(3)]

        for i in range(9):
            for j in range(9):
                t = board[i][j]
                if t != '.':
                    rows[i].append(t)
                    boxes[i//3][j//3].append(t)
                    columns[j].append(t) 

        for i in rows:
            if len(i) != len(set(i)):
                return False                                 
        
        for i in columns:
            if len(i) != len(set(i)):
                return False       
                       
        l = []
        for i in boxes:
            l += i
        
        for i in l:
            if len(i) != len(set(i)):
                return False

        return True       