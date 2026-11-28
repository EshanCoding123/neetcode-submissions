# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #go to the last node, and then create a new list that links in the reverse order
        newHead=head
        if(head==None):
            return head
        valueList=[]
        while(head.next!=None):
            newHead=head
            valueList.append(head.val)
            head=head.next
        valueList.append(head.val)
        valueList.reverse()
        print(newHead)
        temp=newHead
        print(valueList)
        for i in range(len(valueList)):
            newHead.val=valueList[i]
            if(i<len(valueList)-1):
                newHead.next=ListNode()
            else:
                newHead.next=None
            newHead=newHead.next
        return temp
        
        
        