class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        set<int> hashset;
        for(int i=0;i<nums.size();i++){
            hashset.insert(nums[i]);
        }
        if(hashset.size()==nums.size()){
            return false;
        }else{
            return true;
        }
    }

};