# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def find(curr):
            if not curr:
                return True
            if curr.left and curr.val<=curr.left.val:
                return False
            if curr.right and curr.val>=curr.right.val:
                return False
            return find(curr.right) if curr.right else True and find(curr.left) if curr.left else True
        return find(root)