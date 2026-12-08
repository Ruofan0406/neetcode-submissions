# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxx):
            if not node:
                return 0
            good = 1 if node.val >= maxx else 0

            maxx = max(node.val, maxx)

            left = dfs(node.left, maxx)
            right = dfs(node.right, maxx)

            return good+left+right

        return dfs(root, float("-inf"))