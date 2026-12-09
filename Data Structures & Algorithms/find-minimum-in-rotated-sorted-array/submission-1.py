class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        
        while left < right:
            mid = (left + right) // 2
            
            # 如果中間的數字大於最右邊的數字，代表最小值一定在右半段
            if nums[mid] > nums[right]:
                left = mid + 1
            # 否則，最小值在左半段，或者是 mid 本身
            else:
                right = mid
                
        # 當 left == right 時，迴圈結束，這時找到的就是最小值
        return nums[left]