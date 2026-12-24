# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #traverse the linkedlist from start to end
        length=0
        dummy=head
        while(dummy!=None):
            length+=1
            dummy=dummy.next
        #we have counter, now go to index position
        i=0
        if(length==1):
            return None
        prev=ListNode(0,None)#previous node
        p1=head #first step
        p2=head.next #2 steps ahead
        rIndex=length-n
        if(rIndex==0):
            return head.next
        while(i<(length-1)):
            if(i==rIndex):
                prev.next=p2
                return head
            i+=1
            prev=p1
            p1=p1.next
            p2=p2.next
        if(i==rIndex):
            prev.next=p2
            return head
       