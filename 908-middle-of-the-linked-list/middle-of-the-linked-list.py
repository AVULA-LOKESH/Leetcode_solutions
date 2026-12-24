# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp=head
        c=0
        while temp:
            c+=1
            temp=temp.next
        current=head
        for i in range(0,c//2):
            current=current.next
        return current    
