# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        
        start = ListNode()
        result = start
        carry = 0

        while l1 or l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            summ = val1 + val2 + carry

            if summ >= 10:
                carry = 1
                summ = summ % 10
            else:
                carry = 0
            
            start.next = ListNode(summ)
            start = start.next 
            print('Node value: ' + str(start.val))
            print()
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        if carry:
            start.next = ListNode(1)
            start = start.next

        start.next = None

        print()
        print(start.val)
        print(start.next)

        return result.next
            





        