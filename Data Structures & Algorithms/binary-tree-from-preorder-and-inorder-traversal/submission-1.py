# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# TC: O(n) - every node visited once
# SC: O(n) - recursive call stack
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {val: idx for idx, val in enumerate(inorder)} # build a map[val] = idx

        self.preIdx = 0

        def dfs(l, r):
            if l > r:
                return None

            # Update the root val and index
            rootVal = preorder[self.preIdx]
            self.preIdx += 1
            root = TreeNode(rootVal)

            # Find mid in inorder array
            mid = indices[rootVal]

            # Create left and right subtrees
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(inorder) - 1)
