# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse_linked_list(start_node: Optional[ListNode]) -> Optional[ListNode]:
            """
            Reverses a linked list and returns the new head.
          
            Args:
                start_node: Head of the linked list to reverse
              
            Returns:
                New head of the reversed linked list
            """
            dummy_head = ListNode()
            current = start_node
          
            # Reverse the linked list by inserting each node at the beginning
            while current:
                next_temp = current.next
                current.next = dummy_head.next
                dummy_head.next = current
                current = next_temp
              
            return dummy_head.next
      
        # Create dummy node to simplify edge cases
        dummy = ListNode(next=head)
        prev_group_tail = dummy
      
        while prev_group_tail:
            # Check if there are k nodes remaining
            current = prev_group_tail
            for _ in range(k):
                current = current.next
                if current is None:
                    # Less than k nodes remaining, return result
                    return dummy.next
          
            # Save pointers for group reversal
            group_head = prev_group_tail.next
            next_group_head = current.next
          
            # Disconnect current group from the rest of the list
            current.next = None
          
            # Reverse the current group and connect it back
            prev_group_tail.next = reverse_linked_list(group_head)
          
            # After reversal, original head becomes the tail
            group_head.next = next_group_head
          
            # Move to the next group
            prev_group_tail = group_head
          
        return dummy.next
