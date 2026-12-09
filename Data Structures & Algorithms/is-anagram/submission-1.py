from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 如果長度不等，絕對不可能是 Anagram
        if len(s) != len(t):
            return False
            
        return Counter(s) == Counter(t)
        