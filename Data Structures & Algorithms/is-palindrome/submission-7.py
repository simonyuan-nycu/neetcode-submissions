class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 過濾出所有英數字，並全部轉換為小寫，存成一個新的列表
        filtered_chars = [c.lower() for c in s if c.isalnum()]
        
        # 利用 Python 的切片 [::-1] 直接反轉列表並進行比較
        return filtered_chars == filtered_chars[::-1]