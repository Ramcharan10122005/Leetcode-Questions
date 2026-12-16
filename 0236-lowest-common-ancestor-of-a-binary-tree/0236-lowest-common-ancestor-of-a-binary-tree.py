# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if root==None:
            return None
        ls=self.lowestCommonAncestor(root.left,p,q)
        rs=self.lowestCommonAncestor(root.right,p,q)
        if (root==p or root==q) or (ls and rs):
            return root
        if ls==None:
            return rs
        else:
            return ls
        