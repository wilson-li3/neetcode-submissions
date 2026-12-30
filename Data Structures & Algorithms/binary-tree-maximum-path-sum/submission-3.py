# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # at a node, we should probably get the sum of the right and left subtree paths
        # one branch can be the sum of the right subtree, another path can be the sum of the left subtree
        # but im a bit stuck on if we go down a subtree, how do we know when to stop adding, like 3 -> 4 -> -5 we shouldnt include -5 
        # ok wait lets think about it from just one node, if the path under it is negative we shouldnt include it in our sum because that would only drag our running max down

        # ok wait we are getting somewhere. at each node we have 2 options, we can either take the max left path + current node + max right path
        # or we can take the maximum of the left or right path and add it to the parent path

        # this is kind of like the diameter question where we need to return the height of it but also calculate the width at that node

        maximumPathSum = float('-inf')

        def dfs(node):
            nonlocal maximumPathSum
            if not node:
                return 0

            leftPathSum = max(dfs(node.left), 0)
            rightPathSum = max(dfs(node.right), 0)

            maximumPathSum = max(maximumPathSum, node.val + leftPathSum + rightPathSum)
            return node.val + max(leftPathSum, rightPathSum)

        dfs(root)
        return maximumPathSum
            


        