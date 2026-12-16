class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        // vector<int> res;
        int maxy=-1;
        for(int i=arr.size()-1;i>=0;i--){
            int newmax=max(maxy,arr[i]);
            arr[i]=maxy;
            maxy=newmax;
        }
        return arr;
    }
};