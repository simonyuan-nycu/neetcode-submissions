class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        //if sorted
        // int l=0; 
        // int r=nums.size()-1;
        // std::vector<int> ans;
        // while(l<r){
        //     if(nums[l]+nums[r]<target){
        //         l++;
        //     }else if(nums[l]+nums[r]>target){
        //         r--;
        //     }else{
        //         ans={l,r};
        //         break;
        //     }
        // }
        // return ans;
        unordered_map <int,int> seen;
        for(int i;i<nums.size();i++){
            int ob=target-nums[i];
            if(seen.count(ob)){
                return {seen[ob],i};
            }else{
                seen[nums[i]]=i;
            }
        } 

    }
};
