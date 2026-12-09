class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        # 初始化左右指標與當前的左右最大高度
        left, right = 0, len(height) - 1
        left_max = height[left]
        right_max = height[right]
        water = 0

        # 當左右指標還沒相遇時持續計算
        while left < right:
            # 如果左邊的最高柱子比右邊的最高柱子矮，代表左邊是「瓶頸」
            if left_max < right_max:
                left += 1  # 移動左指標
                # 更新左邊的最高柱子（如果遇到更高的）
                left_max = max(left_max, height[left])
                # 計算目前格子的儲水量（如果這格本身很高，相減會是 0，不會變負數）
                water += left_max - height[left]
            
            # 反之，如果右邊的最高柱子比較矮，代表右邊是「瓶頸」
            else:
                right -= 1  # 移動右指標
                # 更新右邊的最高柱子
                right_max = max(right_max, height[right])
                # 計算目前格子的儲水量
                water += right_max - height[right]

        return water
        