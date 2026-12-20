# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isUnivalTree(self, root):
        temp=root.val
        def fun(root):
            if root==None:
                return True
            
            elif root.val==temp:
                return fun(root.left) and fun(root.right)
            else:
                return False
        return fun(root)
        