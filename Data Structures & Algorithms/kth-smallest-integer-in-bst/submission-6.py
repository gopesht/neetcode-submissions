# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    result = None
    globalCounter = 0
    def kthSmallestUtil(self, root: Optional[TreeNode], k: int) -> None:
        if not root:
            return
        self.kthSmallestUtil(root.left, k)
        if Solution.globalCounter >= k:
            return
        Solution.globalCounter += 1
        if Solution.globalCounter == k:
            Solution.result = root.val
            return
        self.kthSmallestUtil(root.right, k)
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        Solution.result = None
        Solution.globalCounter = 0
        self.kthSmallestUtil(root, k)
        return Solution.result
