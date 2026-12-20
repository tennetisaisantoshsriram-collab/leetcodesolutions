# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def postorderTraversal(self, root):
        res=[]
        def fun(root):
            if root:
                if root.left==None and root.right==None:
                    res.append(root.val)
                elif root.left==None:
                    fun(root.right)
                    res.append(root.val)
                elif root.right==None:
                    fun(root.left)
                    res.append(root.val)
                else:
                    fun(root.left)
                    fun(root.right)
                    res.append(root.val)
        fun(root)
        return res