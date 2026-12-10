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
        priority_queue<P, vector<P>, greater<P>> minHeap;

        for (const auto& [key, val] : sort) {
            minHeap.push({val, key});
            if (minHeap.size() > k) {
                minHeap.pop();
            }
        }

        for(int i=0;i<k;i++){
            res[i]=minHeap.top().second;
            minHeap.pop();
        }

        //bucket sort
        // for(int i=0;i<nums.size();i++){
        //     if(res.size()>=k){

        //     }
        // }
        // for(int i=0;i<k;i++){
        //     res[k]=sort.top();
        //     sort.pop();
        // }
        return res;
    }
};
