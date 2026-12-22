class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store={}
        res=[]
        for word in strs:
            curr={}
            for char in word:
                if char in curr:
                    curr[char]+=1
                else:
                    curr[char]=1
            key=tuple(sorted(curr.items()))
            if key in store:
                res[store[key]].append(word)
            else:
                res.append([word])
                store[key]=len(res)-1
        return res       