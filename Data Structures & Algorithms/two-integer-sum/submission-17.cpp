class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        std::unordered_map <int,int> umap;

        for(int i=0;i<nums.size();i++){
            // int temp=target-nums[i];
            if(umap.count(target-nums[i])){
                return vector<int> {umap[target-nums[i]],i};
            }else{
                umap[nums[i]]=i;
            }
        }
    }
};
