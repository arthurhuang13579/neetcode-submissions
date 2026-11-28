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
        exist = {None : None}

        curr = head
        while curr:
            exist[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            node = exist[curr]
            node.next = exist[curr.next]
            node.random = exist[curr.random]

            curr = curr.next

        return exist[head]

        
        
           

        
            
            