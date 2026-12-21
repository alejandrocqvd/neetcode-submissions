# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(min(n, m)), each tree visits each node once in worst case
# SC: O(min(h, k)), call stack on each height of each tree
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def doubleDfs(root1, root2):
            if root1 is None and root2:
                return False
            if root2 is None and root1:
                return False
            if root1 is None and root2 is None:
                return True
            if root1.val != root2.val:
                return False

            left = doubleDfs(root1.left, root2.left)
            right = doubleDfs(root1.right, root2.right)

            if not (left and right):
                return False
            
            return True

        return doubleDfs(p, q)
