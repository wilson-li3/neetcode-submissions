# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        maxDiameter = 0

        def dfs(node):
            nonlocal maxDiameter

            if not node:
                return -1
            else:
                leftHeight = 1 + dfs(node.left)
                rightHeight = 1 + dfs(node.right)
                maxDiameter = max(leftHeight + rightHeight, maxDiameter)
                return max(leftHeight, rightHeight)

        dfs(root)
        return maxDiameter

