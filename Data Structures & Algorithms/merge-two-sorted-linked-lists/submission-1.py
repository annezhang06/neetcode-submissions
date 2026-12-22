# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        elif not list2:
            return list1
        curr1 = list1
        curr2 = list2
        head = None
        if curr1.val <= curr2.val:
            head = curr1
            curr1 = curr1.next
        else:
            head = curr2
            curr2 = curr2.next
        curr = head
        while True:
            if not curr1:
                curr.next = curr2
                return head
            elif not curr2:
                curr.next = curr1
                return head
            else:
                if curr1.val <= curr2.val:
                    curr.next = curr1
                    curr1 = curr1.next
                    curr = curr.next
                else:
                    curr.next = curr2
                    curr2 = curr2.next
                    curr = curr.next
