# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        l,h=1,n
        while l<h:
            m=l+(h-l)//2
            if isBadVersion(m):
                h=m
            else:
                l=m+1
        return l
        