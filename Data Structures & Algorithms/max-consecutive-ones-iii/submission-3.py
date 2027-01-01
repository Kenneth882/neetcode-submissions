class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        #proposed solution
        #keep a count of the window size and once its greater than k
        #take the differnce between the r and l, then from the l find the next time the value is 0 and stay there then increment the R as it has already been counted and processed as a "1"
        zero_count=0
        res=0
        l=0
        for i in range(len(nums)):
            if nums[i]==0:
                zero_count+=1
                if zero_count>k:
                    res=max(res,i-l)
                    while nums[l]!=0:
                        l+=1

                    l+=1
                    zero_count-=1

            res=max(res,i-l)
        return max(res,len(nums)-l)

                



        