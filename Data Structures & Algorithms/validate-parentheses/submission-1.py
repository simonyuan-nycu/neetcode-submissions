class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        # 右括號對應左括號的字典
        mapping = {")": "(", "}": "{", "]": "["}
        
        for char in s:
            # 如果字元是右括號
            if char in mapping:
                # 取得堆疊頂端的元素，如果堆疊空了就給一個預設值
                top_element = stack.pop() if stack else '#'
                
                # 檢查彈出的左括號是否和當前的右括號匹配
                if mapping[char] != top_element:
                    return False
            else:
                # 如果是左括號，推進堆疊
                stack.append(char)
                
        # 最後如果堆疊是空的，代表完全匹配
        return not stack

        