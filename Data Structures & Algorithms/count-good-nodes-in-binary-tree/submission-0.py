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

        res = 0

        def dfs(node, currPathMax):
            nonlocal res
            if not node:
                return None
            if node.val >= currPathMax:
                res += 1
                currPathMax = node.val
            dfs(node.left, currPathMax)
            dfs(node.right, currPathMax)

        dfs(root, root.val)
        return res
            
            
            
