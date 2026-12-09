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
    int count = 0;
    int maxDepth(TreeNode* root) {
        // 1. 基本情況：若節點為空，深度為 0
        if (root == nullptr) {
            return 0;
        }
        
        // 2. 分別遞迴計算左子樹與右子樹的最大深度
        int leftDepth = maxDepth(root->left);
        int rightDepth = maxDepth(root->right);
        
        // 3. 返回較深的那一邊，加上當前根節點本身（+1）
        return std::max(leftDepth, rightDepth) + 1;
    }
    
};
