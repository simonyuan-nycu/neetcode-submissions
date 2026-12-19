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
    bool dfs(TreeNode* node,TreeNode* low,TreeNode* high) {
        if (!node) return true;

        if ((low && node->val <= low->val) || (high && node->val >= high->val)) {
            return false;
        }
        return dfs(node->left, low, node) &&
               dfs(node->right, node, high);
    }

    bool isValidBST(TreeNode* root) {
        return dfs(root, nullptr, nullptr);
    }
};
