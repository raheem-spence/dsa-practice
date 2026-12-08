# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # given: heads of two sorted linked lists list1 and list2
        # goal: merge the two lists into one sorted linked list and return the head of the new sorted linked list
        # approach: use a dummy node to start the new list, and a tail pointer to add to it

        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
                tail = tail.next
            else:
                tail.next = list2
                list2 = list2.next
                tail = tail.next
        
        tail.next = list1 if list1 else list2

        return dummy.next
        