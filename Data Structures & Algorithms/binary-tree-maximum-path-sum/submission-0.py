# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n)
# SC: O(n) - recursive call stack can include every node if tree is a linked list
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Base case: max path is just 1 node

        # Left best & Best left path
        # Right best & Best right path
        # Curr value alone

        # Check: max(leftBest, rightBest, curr + left + right)

        # Return that max
        # Return also max(curr, curr + left, curr + right)

        # In this func I return max([0][1]) (max in subtree or max at root)
        subtreeBest, rootBest = self.recMaxPathSum(root)
        
        return max(subtreeBest, rootBest)

    def recMaxPathSum(self, node) -> (int, int):
        # Base case: max path is just 1 node
        if not node:
            return (float("-inf"), float("-inf"))

        # Node defined -> check children
        leftBest, leftPath = self.recMaxPathSum(node.left)
        rightBest, rightPath = self.recMaxPathSum(node.right)

        curr = node.val
        nodeBest = max(curr, curr + leftPath, curr + rightPath)
        bestSoFar = max(nodeBest, leftBest, rightBest, curr + leftPath + rightPath)

        return (bestSoFar, nodeBest)
        