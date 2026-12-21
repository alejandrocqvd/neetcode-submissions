# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n) - visits every node once
# SC: O(n) - worst case every node is in the queue
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        queue = deque([root]) 
        res = []
        level = 0

        while queue:
            levelNodes = []

            # Step 1: Pop all items
            currLen = len(queue)
            for i in range(currLen):
                node = queue.popleft()

                if node:
                    levelNodes.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)

            if levelNodes:
                res.append(levelNodes) 


        return res