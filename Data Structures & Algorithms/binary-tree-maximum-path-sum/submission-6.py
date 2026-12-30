# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        maxSum = float('-inf')

        def dfs(node):
            nonlocal maxSum
            if not node:
                return 0
            leftPathSum = max(dfs(node.left), 0)
            rightPathSum = max(dfs(node.right), 0)
            maxSum = max(node.val + leftPathSum + rightPathSum, maxSum)
            return max(node.val + leftPathSum, node.val + rightPathSum)

        dfs(root)
        return maxSum


            


        