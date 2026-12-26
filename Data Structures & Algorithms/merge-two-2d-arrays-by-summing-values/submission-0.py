class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        res=[]
        #ids appear in increasing order, so we can take one array as the 
        #constant array meaning it does not change and we traverse through the other one
        # if they are both equal then add the values and append id,value, if they are not equal take the lesser one and then add it ro result, then increment that arrays pointer,
        # do it until one is empty then traverse through the rest to get the pther ones
        p1=0
        p2=0
        while p1<len(nums1) and p2<len(nums2):
            if nums1[p1][0]==nums2[p2][0]:
                ptotal=nums1[p1][1]+nums2[p2][1]
                res.append([nums1[p1][0],ptotal])
                p1+=1
                p2+=1
            elif nums1[p1][0]<nums2[p2][0]:
                    res.append([nums1[p1][0],nums1[p1][1]])
                    p1+=1
            else:
                    res.append([nums2[p2][0],nums2[p2][1]])
                    p2+=1
        while p1<len(nums1):
            res.append([nums1[p1][0],nums1[p1][1]])
            p1+=1
        while p2<len(nums2):
            res.append([nums2[p2][0],nums2[p2][1]])
            p2+=1
        return res


                


        
