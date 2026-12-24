# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l=0
        r=n
        res=n
        while l<=r:
            middle=(l+r)//2
            bad=isBadVersion(middle)
            if bad:
                res=middle
                r=middle-1
            else:
                l=middle+1
        return res
