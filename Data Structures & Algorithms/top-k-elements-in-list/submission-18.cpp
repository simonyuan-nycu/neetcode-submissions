class Solution {

public:

    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map <int,int> sort;
        vector <int> res(k);
    
        for(int i=0;i<nums.size();i++){
            if(sort.count(nums[i])){
                sort[nums[i]]++;
            }else{
                sort[nums[i]]=1;
            }
        }
        //min heap
        using P = pair<int, int>;
        priority_queue<P, vector<P>, greater<P>> minHeap;//plz figure this out

        for (const auto& [key, val] : sort) {//and this
            minHeap.push({val, key});
            if (minHeap.size() > k) {
                minHeap.pop();
            }
        }

        for(int i=0;i<k;i++){
            res[i]=minHeap.top().second;
            minHeap.pop();
        }

        // // bucket sort
        // vector<vector<int>> buckets(nums.size() + 1);
        // for (auto& it : sort) {
        //     buckets[it.second].push_back(it.first);
        // }

        // // 1. 補上外層迴圈定義 i，從最後一個桶子往前掃
        // for (int i = buckets.size() - 1; i >= 1; i--) {
        //     for (int num : buckets[i]) {
        //         res.push_back(num);
        //         if (res.size() == k) {
        //             return res;
        //         }
        //     }
        // }
        return res;

    }
};
