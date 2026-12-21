# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.goodNodesRec(root, root.val)
        
    def goodNodesRec(self, node, maxSoFar):
        if node is None:
            return 0

        # Get new maxSoFar
        maxSoFar = max(node.val, maxSoFar)

        goodNodesLeft = self.goodNodesRec(node.left, maxSoFar)
        goodNodesRight = self.goodNodesRec(node.right, maxSoFar)

        selfSum = 1 if maxSoFar == node.val else 0
        return goodNodesLeft + goodNodesRight + selfSum
