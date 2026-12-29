class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #array has been sorted then rotated n times
        #if sorted binary search can be used
        #if it was sorted before from the middle value
        #it is possible to tell if the right or left is sorted
        #Then with this i can narrow down the choices
        l=0
        r=len(nums)-1
        while l<=r:
            middle=(l+r)//2
            if nums[middle]==target:
                return middle
            if nums[middle]>=nums[l]:
                #this means left is sorted
                if nums[middle]<target or target<nums[l]:
                    l=middle+1
                else:
                    r=middle-1
            else: 
                if nums[middle]>target or target>nums[r]:
                    r=middle-1
                else:
                    l=middle+1

        return -1