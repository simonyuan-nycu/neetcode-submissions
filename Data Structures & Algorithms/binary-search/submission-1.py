import bisect

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # bisect_left 會找出 target 如果要插入陣列，應該放哪個位置
        index = bisect.bisect_left(nums, target)
        
        # 檢查該位置是否超出邊界，且該位置的數字是否真的等於 target
        if index < len(nums) and nums[index] == target:
            return index
            
        return -1