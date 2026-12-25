# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # i want to implement this using bfs
        """
        Logic: i think that i should start with appending the root then while 
        queue is not empty pop it and if it is stop this loop
        inside that loop however i would like to append the left and right values
        i would also like a counter to represent the level of the array and append values if they are at the same level 

        """
        
        queue=deque()
        queue.append(root)
        res=[]
        
        while len(queue)>0:
            store=[]
            for i in range(len(queue)):
                curr=queue.popleft()
                if curr:
                        store.append(curr.val)
                        if curr.left:
                            queue.append(curr.left)
                        if curr.right:
                            queue.append(curr.right)
            if store:
                res.append(store)
        return res



