class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        vector <int> res;
        for(int i=0;i<arr.size();i++){
            res.push_back(-1);
            for(int j=i+1;j<arr.size();j++){
                if(arr[j]>res[i]){
                    res[i]=arr[j];
                }
            }
        }

        return res;
    }
};