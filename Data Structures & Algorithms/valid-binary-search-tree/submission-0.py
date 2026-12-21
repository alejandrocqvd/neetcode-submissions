# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n)
# SC: O(n) - recursive call stack
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        prev = float("-inf")

        def inOrder(node):
            nonlocal prev
            if not node:
                return True
            if not inOrder(node.left):
                return False
            if node.val <= prev:
                return False
            
            prev = node.val
            return inOrder(node.right)

        return inOrder(root)