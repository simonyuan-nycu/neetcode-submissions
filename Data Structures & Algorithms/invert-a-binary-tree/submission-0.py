# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # 1. 若節點為空，直接返回
        if not root:
            return None
        
        # 2. 交換左右子節點
        root.left, root.right = root.right, root.left
        
        # 3. 遞迴對左右子樹進行反轉
        self.invertTree(root.left)
        self.invertTree(root.right)
        
        return root
        