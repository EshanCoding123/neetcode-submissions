# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if(list1 is None and list2 is None):
            return list1
        elif(list1 is None):
            return list2
        elif(list2 is None):
            return list1    
        l1=[]
        l2=[]
        while(list1.next!=None):
            l1.append(list1.val)
            list1=list1.next
        l1.append(list1.val)
        while(list2.next!=None):
            l2.append(list2.val)
            list2=list2.next
        l2.append(list2.val)
        
        #two pointers 
        i=0
        j=0
        head=ListNode()
        result=head #this is the node you return
        while(len(l1)!=0 and len(l2)!=0):
            element1=l1[0]
            element2=l2[0]
            if(element1<=element2):
                head.val=element1
                l1.pop(0)
                head.next=ListNode()
                head=head.next
            else:
                head.val=element2
                l2.pop(0)
                head.next=ListNode()
                head=head.next
        #might be O(n^2) tho
        if(len(l1)==0):
            #add the rest of elements in l2
            for i in range(len(l2)):
                head.val=l2[i]
                if(i<len(l2)-1):
                    head.next=ListNode() #makes sure there isnt an extra l       istnode at the end
                else:
                    head.next=None
                head=head.next
            return result
        elif(len(l2)==0):
            for i in range(len(l1)):
                head.val=l1[i]
                if(i<len(l1)-1):
                    head.next=ListNode() #makes sure there isnt an extra l       istnode at the end
                else:
                    head.next=None
                head=head.next
            return result

        


        