# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
        
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        # Create a dummy node and pointer
        dummy = ListNode(0)
        current = dummy
        carry = 0

        # Continue while either list has nodes or carry exists
        while l1 or l2 or carry:

            # Get the current node values
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # Add both values and carry
            total = val1 + val2 + carry

            # Calculate the digit and carry
            carry = total // 10
            digit = total % 10

            # Create and attach a new node
            current.next = ListNode(digit)

            # Move the result pointer forward
            current = current.next

            # Move the input pointers forward
            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        # Return the actual result, skipping dummy
        return dummy.next
