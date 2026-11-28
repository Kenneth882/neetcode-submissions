class Solution:
    def clearDigits(self, s: str) -> str:
        #only push characters, if value is a digit just pop, never add to stack
        ban={"0","1","2","3","4","5","6","7","8","9"}
        stack=[]
        for c in s:
            if c in ban:
                stack.pop()
            else:
                stack.append(c)
        res="".join(stack)
        return res

        
