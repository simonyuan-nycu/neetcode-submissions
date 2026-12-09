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
    TreeNode* invertTree(TreeNode* root) {
        // 1. 基本情況：若節點為空，返回 nullptr
        if (root == nullptr) {
            return nullptr;
        }
        
        // 2. 交換左右子樹指標
        std::swap(root->left, root->right);
        
        // 3. 遞迴對左右子樹進行反轉
        invertTree(root->left);
        invertTree(root->right);
        
        return root;
    }
};
