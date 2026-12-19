# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rangeSumBST(self, root, low, high):
        def fun(root,low,high):
            if root==None:
                return 0
            if root.val>=low and root.val<=high:
                if root.right == None and root.left==None:
                    return root.val
                elif root.right==None:
                    return root.val+fun(root.left,low,high)
                elif root.left==None:
                    return root.val+fun(root.right,low,high)
                else:
                    return root.val +fun(root.right,low,high)+fun(root.left,low,high)
            else:
                return fun(root.right,low,high)+fun(root.left,low,high)
        return fun(root,low,high)
        