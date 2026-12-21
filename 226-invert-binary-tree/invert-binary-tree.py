# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def invertTree(self, root):
        def fun(root):
            if root:
                if root.left==None and root.right==None:
                    return None
                elif root.left==None:
                    temp=None
                    root.left=root.right
                    root.right=temp
                    fun(root.left)

                elif root.right==None:
                    temp=None
                    root.right=root.left
                    root.left=None
                    fun(root.right)
                else:
                    temp=root.left
                    root.left=root.right
                    root.right=temp
                    fun(root.left)
                    fun(root.right)

        if root:
            fun(root)
        return root