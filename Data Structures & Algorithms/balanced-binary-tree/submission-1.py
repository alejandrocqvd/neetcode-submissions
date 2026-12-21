# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n), visits every node once
# SC: O(h), h := height of tree, because of call stack, worst case
# its a linked list and goes all the way to the bottom
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.res = True

        def dfs(root):
            if root is None:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)

            if abs(left - right) > 1:
                self.res = False

            return max(left, right) + 1

        dfs(root)
        return self.res
            