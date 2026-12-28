# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def twoSumBSTs(self, root1: Optional[TreeNode], root2: Optional[TreeNode], target: int) -> bool:
        store={}
        def dfs1(node):
            if not node:
                return
            curr=node.val
            if  curr in store:
                store[curr]+=1
            else:
                store[curr]=1
            dfs1(node.left)
            dfs1(node.right)
        dfs1(root1)
        def dfs2(node):
            if not node:
                return False
            res=target-node.val
            if res in store:
                return True 
            isInStore=(dfs2(node.left) or dfs2(node.right)
            )
            return isInStore
        return dfs2(root2)






        