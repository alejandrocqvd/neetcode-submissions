# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(h) - only go down one way
# SC: O(h) - recursive call stack
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # Perform binary search, node has to be in the min(p, q) and max(p, q)
        # If node is bigger than max -> search left
        # If node is smaller than min -> search right:
        # If node is p or q it is the LCA
        # Otherwise, keep track of best node so far -> check left/right subtrees
        # Return best so far

        mn = min(p.val, q.val)
        mx = max(p.val, q.val)

        # Perform binary search
        def binarySearch(root, mn, mx):
            if root.val == mn or root.val == mx:
                return root
            
            # If node bigger than max -> search right
            if root.val > mx:
                return binarySearch(root.left, mn, mx)
            if root.val < mn:
                return binarySearch(root.right, mn, mx)
            else:
                return root

        # Call binary search
        return binarySearch(root, mn, mx)

        