# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def preorderTraversal(self, root):
        res=[]
        def fun(root):
            if root:
                res.append(root.val)
                if root.left==None and root.right==None:
                    return
                elif root.left==None:
                    fun(root.right)
                elif root.right==None:
                    fun(root.left)
                else:
                    fun(root.left)
                    fun(root.right)
        fun(root)
        return res

        