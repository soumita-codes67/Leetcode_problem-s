# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        n=0
        temp=head
        while temp!=None:
            n=n+1
            temp=temp.next
        temp2=head
        for i in range(n//2):
            temp2=temp2.next
        head=temp2
        return temp2