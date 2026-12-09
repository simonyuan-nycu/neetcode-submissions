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
    bool isSameTree(TreeNode* p, TreeNode* q) {
        // 1. 兩者皆為空，代表到底了且相同
        if (p == nullptr && q == nullptr) {
            return true;
        }
        
        // 2. 其中一個為空，或者兩者數值不同，代表不同
        if (p == nullptr || q == nullptr || p->val != q->val) {
            return false;
        }
        
        // 3. 遞迴檢查左子樹與右子樹是否都相同
        return isSameTree(p->left, q->left) && isSameTree(p->right, q->right);
    }
};
