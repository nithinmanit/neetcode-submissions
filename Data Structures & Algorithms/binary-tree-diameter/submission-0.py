# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        d = 0
        def h(node):
            nonlocal d
            if not node:
                return 0
            l = h(node.left)
            r = h(node.right)
            d=max(d, l+r)
            return 1+max(l, r)
        h(root)
        return d