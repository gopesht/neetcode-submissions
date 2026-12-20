# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        result = None
        globalCounter = 0
        def dfs(root):
            nonlocal result, globalCounter
            if not root:
                return
            dfs(root.left)
            if globalCounter >= k:
                return
            globalCounter += 1
            if globalCounter == k:
                result = root.val
                return
            dfs(root.right)
        dfs(root)
        return result
