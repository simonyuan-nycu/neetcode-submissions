class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2  # 計算中間索引
            
            if nums[mid] == target:
                return mid             # 找到目標，回傳索引
            elif nums[mid] < target:
                left = mid + 1         # 目標在右半段，更新左邊界
            else:
                right = mid - 1        # 目標在左半段，更新右邊界
                
        return -1                      # 迴圈結束仍未找到，回傳 -1
        