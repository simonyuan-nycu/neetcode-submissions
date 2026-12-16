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
    int dfs(TreeNode* root,int &res){
        if (root == NULL)
        {
            return 0;
        }
        int left_h=dfs(root->left,res);
        int right_h=dfs(root->right,res);
        res=max(res,left_h+right_h);

        return max(left_h, right_h) + 1;
    }
    int diameterOfBinaryTree(TreeNode* root) {
        int res=0;
        dfs(root,res);
        return res;
    }
};
