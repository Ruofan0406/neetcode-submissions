# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = None

        def inorder(node):
            nonlocal res, k

            if not node or res is not None:
                return 
            
            inorder(node.left)

            if res is not None:
                return 

            k -= 1

            if k == 0:
                res = node.val
                return

            inorder(node.right)

        inorder(root)

        return res