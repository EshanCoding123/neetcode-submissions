# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #Uses a set to keep track of 
        nodeSet=set()
        # if(not head):
        #     return False
        while(head!=None):
            nodeSet.add(head)
            head=head.next
            if(head in nodeSet):
                return True
        return False