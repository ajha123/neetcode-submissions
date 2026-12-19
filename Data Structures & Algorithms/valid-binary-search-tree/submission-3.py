# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def isValid(node, lower, upper):
            if not node:
                return True
            
            if not (lower < node.val < upper):
                return False
            
            left = isValid(node.left,lower, node.val)
            right = isValid(node.right, node.val, upper)

            return (left and right)
        return isValid(root, float("-inf"), float("inf"))
