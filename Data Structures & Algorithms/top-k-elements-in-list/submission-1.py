import collections
import heapq
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. 建立雜湊表計算頻率
        count = collections.Counter(nums)
        
        # 2. 建立 Min-Heap，存放 tuple: (頻率, 數字)
        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            # 如果 heap 大小超過 k，就把頻率最小的 pop 掉
            if len(heap) > k:
                heapq.heappop(heap)
        
        # 3. 收集留在 heap 中的數字並回傳
        return [num for freq, num in heap]
        