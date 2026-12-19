class Solution {
public:
    void go(int start,vector<int>& nums,vector<int>& curr,int target,vector<vector<int>> &res){
        if(target==0){
            res.push_back(curr);
            return ;
        }
        for(int i=start;i<nums.size();i++){
            if(target-nums[i]>=0){
                curr.push_back(nums[i]);
                go(i,nums,curr,target-nums[i],res);
                curr.pop_back();
            }
        }
    }
    vector<vector<int>> combinationSum(vector<int>& nums, int target) {
        vector<vector<int>> res;
        vector<int> curr;
        go(0,nums,curr,target,res);
        return res;
    }
};
