# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findGoodNodes(self, root: TreeNode, greatestTillNow: int) -> int:
        if not root:
            return 0
        result = 0
        if root.val >= greatestTillNow:
            greatestTillNow = root.val
            result += 1
        return result + self.findGoodNodes(root.left, greatestTillNow) + self.findGoodNodes(root.right, greatestTillNow)
        

    def goodNodes(self, root: TreeNode) -> int:
        return self.findGoodNodes(root, root.val)