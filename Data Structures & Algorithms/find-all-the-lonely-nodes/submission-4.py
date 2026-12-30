# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getLonelyNodes(self, root: Optional[TreeNode]) -> List[int]:
        res=[]
        def dfs(root):
            if not root:
                return
            if not root.left and not root.right:
                return
            if not root.left and root.right:
                res.append(root.right.val)
            if not root.right and root.left:
                res.append(root.left.val) 
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        return res
