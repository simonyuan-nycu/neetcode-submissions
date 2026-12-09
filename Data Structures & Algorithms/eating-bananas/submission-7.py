class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        out = r
        while l <= r :
            rate = (l+r) // 2
            time = 0
            
            for b in piles:
                time += math.ceil(b/rate) 

            if time <= h:
                out = rate
                r = rate-1
            else :
                l= rate+1
        return out                


            