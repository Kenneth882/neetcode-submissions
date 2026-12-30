# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
        q=deque()
        q.append(root)
        level=0
        while q:
            store=[]
            for i in range(len(q)):
                curr=q.popleft()
                
                #even
                if level%2==0:
                    if curr.val%2==0:
                        return False
                    if not store:
                        store.append(curr.val)
                        if curr.left:
                            q.append(curr.left)
                        if curr.right:
                            q.append(curr.right)
                    else:
                        if curr.val<=store[-1]:
                            return False
                        else:
                            store.append(curr.val)
                            if curr.left:
                                q.append(curr.left)
                            if curr.right:
                                q.append(curr.right)
                if level%2==1:
                    if curr.val%2==1:
                        return False
                    if not store:
                        store.append(curr.val)
                        if curr.left:
                            q.append(curr.left)
                        if curr.right:
                            q.append(curr.right)
                    else:
                        if curr.val>=store[-1]:
                            return False
                        else:
                            store.append(curr.val)
                            if curr.left:
                                q.append(curr.left)
                            if curr.right:
                                q.append(curr.right)
            level+=1
        return True
                    
                