from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rowMap = defaultdict(set)
        colMap = defaultdict(set)
        sqrMap = defaultdict(set)

        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                # print("cell", cell)
                if cell != ".":
                    if cell not in rowMap[i]:
                        rowMap[i].add(cell)  
                    else:
                        return False

                    if cell not in colMap[j]:
                        colMap[j].add(cell)  
                    else:
                        return False
                    
                    sqrIdx = (i // 3) * 3 + (j // 3)
                    if cell not in sqrMap[sqrIdx]:
                        sqrMap[sqrIdx].add(cell)  
                    else:
                        return False

                    # print(rowMap[i])
                    # print(colMap[j])
                    # print(sqrMap[sqrIdx])    

        return True 

