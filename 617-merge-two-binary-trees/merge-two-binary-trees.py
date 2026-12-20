# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def mergeTrees(self, root1, root2):
        def fun(r1,r2):
            if r1!=None and r2!=None:
                r1.val=r1.val+r2.val
                r1.left=fun(r1.left,r2.left)
                r1.right=fun(r1.right,r2.right)
                return r1
            elif r2==None and r1!=None:
                return r1
                
            elif r1==None and r2!=None:
                return r2
            

            else:
                return None

        return fun(root1,root2)
         