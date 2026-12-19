# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sameTree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]):
        if not root and not subRoot:
            return True
        if root and subRoot:
            if root.val == subRoot.val:
                return self.sameTree(root.left, subRoot.left) and self.sameTree(root.right, subRoot.right)
        return False
        
    def checkTreeUtil(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return False
        if self.sameTree(root, subRoot):
            return True
        return self.checkTreeUtil(root.left, subRoot) or self.checkTreeUtil(root.right, subRoot)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        return self.checkTreeUtil(root, subRoot)


        