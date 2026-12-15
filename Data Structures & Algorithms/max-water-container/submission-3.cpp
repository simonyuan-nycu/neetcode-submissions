class Solution {
public:
    int maxArea(vector<int>& heights) {
        int l=0,r=heights.size()-1;
        int max=0;
        while(l<r){
            int curr=min(heights[l],heights[r])*(r-l);
            if(curr>max){max=curr;}

            if(heights[l]>heights[r]){
                r--;
            }else{
                l++;
            }
        }
        return max;
    }
};
