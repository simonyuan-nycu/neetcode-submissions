class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        # 1. 將陣列由小到大排序 (時間複雜度 O(n log n))
        nums.sort()

        for i, a in enumerate(nums):
            # 剪枝優化：因為陣列已排序，如果第一個數字大於 0，
            # 後面的數字一定也大於 0，相加絕對不可能等於 0，可以直接結束。
            if a > 0:
                break

            # 避免重複組合的第一道防線：
            # 如果目前的數字跟前一個檢查過的數字一樣，就跳過它。
            if i > 0 and a == nums[i - 1]:
                continue

            # 2. 退化成 Two Sum II 雙指標問題
            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = a + nums[l] + nums[r]
                
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    # 找到一組解！加進結果陣列中
                    res.append([a, nums[l], nums[r]])
                    # 左右指標同時往內縮
                    l += 1
                    r -= 1
                    
                    # 避免重複組合的第二道防線：
                    # 如果移動後的左指標數字跟上一個一樣，會產生重複的組合，必須繼續往右跳過
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                        
        return res