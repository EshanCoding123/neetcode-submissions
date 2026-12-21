# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.condition=True
        if(not root):
            return True
        #always consider edge cases!!!
        def recurse(root):
            if(not root.right and not root.left):
                return 0
            elif(root.right and root.left):
                leftHeight=1+recurse(root.left)
                rightHeight=1+recurse(root.right)
                if(not abs(rightHeight-leftHeight)<=1):
                    self.condition=False
                return max(leftHeight,rightHeight)
            elif(root.right):
                leftHeight=0
                rightHeight=1+recurse(root.right)
                if(not abs(rightHeight-leftHeight)<=1):
                    self.condition=False
                return rightHeight
            else:
                rightHeight=0
                leftHeight=1+recurse(root.left)
                if(not abs(rightHeight-leftHeight)<=1):
                    self.condition=False
                return leftHeight
        recurse(root)
        return self.condition