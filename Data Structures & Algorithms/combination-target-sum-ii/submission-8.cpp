class Solution {
public:
    void go(int i,vector<vector<int>>&res,vector<int>& candidates,vector<int>& curr,int target){
        if(target==0){
            res.push_back(curr);
            return;
        }
        if (i == candidates.size() || target < 0) {
            return;
        }
        curr.push_back(candidates[i]);
        go(i + 1, res, candidates, curr, target - candidates[i]);
        curr.pop_back();

        // 選擇 2：不選 candidates[i]（拿掉 else，並跳過所有重複的數字）
        while (i + 1 < candidates.size() && candidates[i] == candidates[i + 1]) {
            i++;
        }
        go(i + 1, res, candidates, curr, target);
    }
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        vector<int> curr;
        vector<vector<int>> res;
        sort(candidates.begin(), candidates.end());
        go(0,res,candidates,curr,target);
        return res;
    }
};
