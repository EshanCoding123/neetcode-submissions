# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    maxD=0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #3 cases
        #the root is the leaf (has no left or right connection)
        #one left connection
        #one right connection
        #or both
        self.maxD=0
        def dfs(root: Optional[TreeNode]) -> int:
            if(not root.right and not root.left):
                return 0
            elif(root.right and root.left):
                leftHeight=1+dfs(root.left)
                rightHeight=1+dfs(root.right)
                currentD=leftHeight+rightHeight
                self.maxD=max(currentD,self.maxD)
                return max(leftHeight,rightHeight)
            elif(root.right):
                rightHeight=1+dfs(root.right)
                self.maxD=max(rightHeight,self.maxD)
                return rightHeight
            else:
                leftHeight=1+dfs(root.left)
                self.maxD=max(leftHeight,self.maxD)
                return leftHeight
        dfs(root)
        return self.maxD
        
    
