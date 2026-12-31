class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res=""
        #use two pointers
        r=len(word1)
        l=len(word2)
        i=0
        while i<r and i<l:
            res+=word1[i]
            res+=word2[i]
            i+=1
        while i<r:
            res+=word1[i]
            i+=1
        while i<l:
             res+=word2[i]
             i+=1
        return res

