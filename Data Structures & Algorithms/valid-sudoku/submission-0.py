import collections
from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 建立 Hash Set 來記錄行、列、九宮格內出現過的數字
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        squares = collections.defaultdict(set)  # key 會是 (r // 3, c // 3)
        
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                
                # 如果是空格，直接跳過
                if val == ".":
                    continue
                
                # 如果數字已經出現在目前的行、列、或對應的九宮格內，代表不合法
                if (val in rows[r] or 
                    val in cols[c] or 
                    val in squares[(r // 3, c // 3)]):
                    return False
                
                # 將數字加入對應的 Hash Set 中
                rows[r].add(val)
                cols[c].add(val)
                squares[(r // 3, c // 3)].add(val)
                
        return True
        