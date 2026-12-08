# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        q = deque([(root, float("-inf"))])
        res = 0

        while q:
            node, maxx = q.popleft()

            if node.val >= maxx:
                res += 1

            maxx = max(maxx, node.val)

            if node.left:
                q.append((node.left, maxx))

            if node.right:
                q.append((node.right, maxx))

        return res