class Solution(object):
    def mySqrt(self, x):
        l,h=1,x
        while l<=h:
            m=l+(h-l)//2
            if m*m==x:
                return m
            elif m*m>x:
                h=m-1
            else:
                l=m+1
        return h