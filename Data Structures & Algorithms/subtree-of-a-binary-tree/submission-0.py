# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        res = False

        def dfs(node):
            nonlocal res
            if res:
                return
            if not node:
                return
            if node.val == subRoot.val:
                res = self.sameTree(node, subRoot)
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return res

    def sameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.sameTree(p.left, q.left) and self.sameTree(p.right, q.right)

        