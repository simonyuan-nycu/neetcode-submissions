class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        
        while True:  # 題目保證有解，直接用無窮迴圈省去判斷開銷
            s = numbers[l] + numbers[r]
            
            if s == target:
                return [l + 1, r + 1]
            elif s < target:
                l += 1
            else:
                r -= 1
        