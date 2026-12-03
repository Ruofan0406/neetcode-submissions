"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldToCopy = {None: None}
        
        def getCopy(node):
            if node not in oldToCopy:
                oldToCopy[node] = Node(node.val)
            return oldToCopy[node]

        curr = head

        while curr:
            copy = getCopy(curr)
            copy.next = getCopy(curr.next)
            copy.random = getCopy(curr.random)
            curr = curr.next

        return oldToCopy[head]