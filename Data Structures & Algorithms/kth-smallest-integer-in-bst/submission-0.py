# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n)
# SC: O(n)
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
       # In-order traversal
       # Reach leftmost leaf -> up count for every return
       # Stop when count == k

        count = 0

        def inOrder(node):
            nonlocal count
            if not node:
                return -1
            
            left = inOrder(node.left)
            if left != -1:
                return left
    
            count += 1
    
            if count == k:
                return node.val
    
            return inOrder(node.right)


        return inOrder(root)
