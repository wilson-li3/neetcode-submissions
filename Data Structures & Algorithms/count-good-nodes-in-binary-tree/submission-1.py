# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        if not root:
            return 0

        def dfs(node, currPathMax):
            if not node:
                return 0
            if node.val >= currPathMax:
                currPathMax = node.val
                return 1 + dfs(node.left, currPathMax) + dfs(node.right, currPathMax)
            return dfs(node.left, currPathMax) + dfs(node.right, currPathMax)

        return dfs(root, root.val)
            
            
            
