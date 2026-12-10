class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        std::unordered_map <int,int> umap;

        for(int i=0;i<nums.size();i++){
            int temp=target-nums[i];
            if(umap.count(temp)){
                return vector<int> {umap[temp],i};
            }else{
                umap[nums[i]]=i;
            }
        }
    }
};
