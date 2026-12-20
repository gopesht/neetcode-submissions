# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def isValidBSTUtil(self, root: Optional[TreeNode], minimum: int, maximum: int) -> bool:
        if not root:
            return True
        if minimum < root.val < maximum:
            return self.isValidBSTUtil(root.left, minimum, root.val) and self.isValidBSTUtil(root.right, root.val, maximum)
        return False
    
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        MAX_INT = sys.maxsize
        MIN_INT = -sys.maxsize - 1
        return self.isValidBSTUtil(root, MIN_INT , MAX_INT)