# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n) - every node visited once
# SC: O(n) - worst case every node is in the queue
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = collections.deque()
        queue.append(root)
        res = []

        while queue:
            queueLength = len(queue)
            for i in range(queueLength):
                node = queue.popleft()

                if node:
                    if node.left: queue.append(node.left)
                    if node.right: queue.append(node.right)

                    if i == queueLength - 1:
                        res.append(node.val)

        return res
        