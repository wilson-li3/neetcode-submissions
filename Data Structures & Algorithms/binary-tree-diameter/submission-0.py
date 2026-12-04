# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        rightmost, leftmost = 0, 0
        def dfs(node, val):
            nonlocal leftmost
            nonlocal rightmost
            if not node:
                leftmost = min(leftmost, val + 1)
                rightmost = max(leftmost,val - 1)
                return
            else:
                dfs(node.left, val-1)
                dfs(node.right, val+1)
        
        dfs(root, 0)
        return rightmost - leftmost
