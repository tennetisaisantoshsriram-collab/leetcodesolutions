# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxDepth(self, root):
        def fun(root):
            if root==None:
                return 0
            if root.right==None and root.left==None:
                return 1
            if root.right==None:
                return 1+fun(root.left)
            if root.left==None:
                return 1+fun(root.right)
            else:
                return 1+max(fun(root.right),fun(root.left))
        return fun(root)
        