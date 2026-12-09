class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        
        # 改用 while 迴圈，當左指標小於右指標時持續檢查
        while i < j:
            # 如果左邊遇到非英數字元，指標往右移跳過它
            while i < j and not s[i].isalnum():
                i += 1
            # 如果右邊遇到非英數字元，指標往左移跳過它
            while i < j and not s[j].isalnum():
                j -= 1
                
            # 將兩邊的字元都轉成小寫後進行比較
            if s[i].lower() != s[j].lower():
                return False
            
            # 比較通過，指標向中間移動
            i += 1
            j -= 1
            
        return True



        
        