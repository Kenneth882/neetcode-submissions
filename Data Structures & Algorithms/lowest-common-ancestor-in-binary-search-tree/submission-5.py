# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(node):
            if not node:
                return 
            if node.val==p.val:
                return p
            elif node.val==q.val:
                return q
            elif p.val<node.val<q.val or q.val<node.val<p.val:
                return node
            elif p.val<q.val<node.val or q.val<p.val<node.val:
                res=dfs(node.left)
            elif node.val<p.val<q.val or node.val<q.val<p.val:
                res=dfs(node.right)
            return res
        return dfs(root)



        
