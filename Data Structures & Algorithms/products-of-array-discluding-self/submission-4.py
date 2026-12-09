class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # 初始化結果陣列，預設全為 1
        result = [1] * n
        
        # 第一遍遍歷：計算每個位置「左邊」所有數字的乘積
        left_product = 1
        for i in range(n):
            result[i] = left_product
            left_product *= nums[i]
            
        # 第二遍遍歷：從右到左，計算「右邊」的乘積並直接乘上原本的左邊乘積
        right_product = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right_product
            right_product *= nums[i]
            
        return result
        