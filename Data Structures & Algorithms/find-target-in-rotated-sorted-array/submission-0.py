class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2
            
            # 找到目標值，直接回傳索引
            if nums[mid] == target:
                return mid
                
            # 判斷「左半段」是否為正常遞增排序
            if nums[left] <= nums[mid]:
                # 檢查 target 是否落在這個左半段的範圍內
                if nums[left] <= target < nums[mid]:
                    right = mid - 1  # target 在左半段，捨棄右半段
                else:
                    left = mid + 1   # target 不在左半段，只能往右找
                    
            # 否則，「右半段」必定是正常遞增排序
            else:
                # 檢查 target 是否落在這個右半段的範圍內
                if nums[mid] < target <= nums[right]:
                    left = mid + 1   # target 在右半段，捨棄左半段
                else:
                    right = mid - 1  # target 不在右半段，只能往左找
                    
        # 迴圈結束都沒找到，回傳 -1
        return -1