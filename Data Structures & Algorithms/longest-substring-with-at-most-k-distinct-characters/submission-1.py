class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        res=0
        store={}
        l=0
        counter=0
        
        for char in s:
            if char not in store:
                store[char]=1
            else:
                store[char]+=1
            if len(store)>k:
                res=max(counter,res)
                store[s[l]]-=1
                if store[s[l]]==0:
                    del[store[s[l]]]
                l+=1
                counter-=1
            
            counter+=1
            res=max(counter,res)
        return res




