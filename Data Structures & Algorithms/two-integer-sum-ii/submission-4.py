class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 設定左右兩個指標，分別指向陣列的頭與尾
        left = 0
        right = len(numbers) - 1
        
        while left < right:
            current_sum = numbers[left] + numbers[right]
            
            # 找到答案，回傳 1-based 索引 (各 + 1)
            if current_sum == target:
                return [left + 1, right + 1]
            
            # 如果總和小於 target，代表左邊的數字太小了，左指標往右移
            elif current_sum < target:
                left += 1
                
            # 如果總和大於 target，代表右邊的數字太大了，右指標往左移
            else:
                right -= 1
        