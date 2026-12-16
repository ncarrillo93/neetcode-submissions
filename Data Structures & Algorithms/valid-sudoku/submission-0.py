class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        filas = defaultdict(set)
        cols = defaultdict(set)
        cajas = defaultdict(set)
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue           
                
                if(val in filas[r] or val in cols[c] or val in cajas[( r//3 , c//3 )]):
                    return False
                filas[r].add(val)
                cols[c].add(val)
                cajas[r//3,c//3].add(val)
        return True
