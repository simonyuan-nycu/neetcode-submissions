class Solution:
    def isPalindrome(self, s: str) -> bool:
        # filter 會在 C 底層高速過濾英數字，組合後轉小寫，最後用切片反轉比較
        cleaned = "".join(filter(str.isalnum, s)).lower()
        return cleaned == cleaned[::-1]