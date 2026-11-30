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
        seen = {None:None}
        cur = head

        while cur: 
            node = Node(cur.val)
            seen[cur] = node
            cur = cur.next
        cur = head
        while cur: 
            copy_node = seen[cur]
            copy_node.next = seen[cur.next]
            copy_node.random = seen[cur.random]
            cur = cur.next
        return seen[head]