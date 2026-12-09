class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 步驟 1：計算每個數字的出現頻率
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        # 步驟 2：建立頻率桶子 (索引代表頻率)
        freq = [[] for i in range(len(nums) + 1)]
        
        # 步驟 3：將數字依頻率放入桶子中
        for n, c in count.items():
            freq[c].append(n)
        
        # 步驟 4：從最高頻率往回找，收集前 k 個元素
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
        
        