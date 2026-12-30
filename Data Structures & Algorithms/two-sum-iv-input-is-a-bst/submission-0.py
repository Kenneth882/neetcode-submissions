# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        store={}
        def dfs(node):
            if not node:
                return False
            curr=node.val
            if curr in store:
                return True
            else:
                res=k-node.val
                store[res]=1
            val=(dfs(node.left) or
                dfs(node.right))
            return val
        return dfs(root)
