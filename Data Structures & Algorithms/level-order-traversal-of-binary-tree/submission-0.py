# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        # at each node, we should add our left then right child if not null
        # then we want to recursive call our left child and then our right child

        def bfs(node):
            if not node:
                return []
            res = []
            currLevel = []
            levelCount = 1

            queue = deque([node])
            
            while queue:
                node = queue.popleft()
                levelCount -= 1
                currLevel.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

                if levelCount == 0:
                    levelCount = len(queue)
                    res.append(currLevel)
                    currLevel = []
            
            return res

        return bfs(root)
                
            
