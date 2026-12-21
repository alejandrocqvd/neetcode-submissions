# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n), visits every node once
# SC: O(h), h := height of tree, because of the call stack, in the worst
# case, the tree is a linked list and the call stack goes to the bottom
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        # Finds the height
        def dfs(root):
            if root is None:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)

            self.res = max(self.res, left + right)

            return max(left, right) + 1

        dfs(root)
        return self.res
