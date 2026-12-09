class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_area = 0
        
        while left < right:
            # 面積 = 寬度 (right - left) * 高度 (左右兩邊較短的那根柱子)
            current_area = (right - left) * min(heights[left], heights[right])
            
            # 更新目前找到的最大面積
            max_area = max(max_area, current_area)
            
            # 關鍵邏輯：移動比較矮的那根柱子
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
                
        return max_area

        
        