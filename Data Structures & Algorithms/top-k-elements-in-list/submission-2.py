import collections
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Counter 直接計算頻率，most_common(k) 直接回傳前 k 高頻的 (元素, 頻率)
        return [num for num, count in collections.Counter(nums).most_common(k)]