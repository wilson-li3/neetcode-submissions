# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        maximum = 0
        def dfs(node):
            nonlocal maximum
            if not node:
                return -1
            
            leftside = 1 + dfs(node.left)
            rightside = 1 + dfs(node.right)
            maximum = max(maximum, leftside + rightside)
            return max(leftside, rightside)

        dfs(root)
        return maximum

        
