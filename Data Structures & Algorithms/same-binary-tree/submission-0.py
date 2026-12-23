# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        res = True
        def dfs(nodep, nodeq):
            nonlocal res
            if (not nodep and not nodeq) or not res:
                return None

            if (not nodep and nodeq) or (not nodeq and nodep):
                res = False
                return
            
            if nodep.val != nodeq.val:
                res = False
                return
            
            dfs(nodep.left, nodeq.left)
            dfs(nodep.right, nodeq.right)

        dfs(p, q)
        return res
            