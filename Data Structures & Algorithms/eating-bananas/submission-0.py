import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 最小速度為 1，最大速度為陣列中的最大值（每小時吃掉最大堆）
        left, right = 1, max(piles)
        res = right
        
        while left <= right:
            k = (left + right) // 2
            
            # 計算如果以速度 k 吃香蕉，總共需要多少小時
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(p / k)
                
            # 如果時間在 h 小時內，代表這個速度可行，但我們想試試看能不能更慢
            if totalTime <= h:
                res = k
                right = k - 1
            # 如果時間超過 h 小時，代表吃太慢了，需要加快速度
            else:
                left = k + 1
                
        return res
        