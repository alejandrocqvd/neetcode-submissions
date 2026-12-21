# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n) - visits every node in root once
# SC: O(h) - call stack goes down `h` height`, worst case O(n)
class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Base cases, order matters
        if not subRoot:
            return True
        if not root:
            return False

        # Check if root and subRoot are same tree
        if self.sameTree(root, subRoot):
            return True

        # Current node isn't same tree, try children
        return (
            self.isSubtree(root.left, subRoot) or
            self.isSubtree(root.right, subRoot)
        )
        

    def sameTree(self, p, q):
        # Base case: both are null
        if not p and not q:
            return True

        # Compare values if both defined, and compare subtrees
        if p and q and p.val == q.val:
            return (
                self.sameTree(p.left, q.left) and 
                self.sameTree(p.right, q.right)
            )

        # Current node values don't match
        return False
