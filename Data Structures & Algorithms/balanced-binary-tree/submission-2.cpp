/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int dfs(TreeNode* root,bool &res){
        if(root==NULL){
            return 0;
        }
        int l=dfs(root->left,res);
        int r=dfs(root->right,res);
        if(abs(l-r)>1){res= false;}
        return max(l,r)+1;
    }
//res全域(or call by addr.)，用來存答案
//return在每個itr.回傳高度
    bool isBalanced(TreeNode* root) {
        bool res=true;
        dfs (root,res);
        return res;
    }
};
