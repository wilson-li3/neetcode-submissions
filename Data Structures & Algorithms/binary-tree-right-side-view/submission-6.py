# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        maxDepth = -1
        res = []

        def dfs(node, currDepth):
            nonlocal res
            nonlocal maxDepth
            if not node:
                return None
            if currDepth > maxDepth:
                res.append(node.val)
                maxDepth = currDepth
            dfs(node.right, currDepth + 1)
            dfs(node.left, currDepth + 1)

        dfs(root, 0)
        return res

            


