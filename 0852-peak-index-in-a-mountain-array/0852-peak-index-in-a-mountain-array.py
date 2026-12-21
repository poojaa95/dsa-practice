class Solution(object):
    def peakIndexInMountainArray(self, arr):
        l,h=0,len(arr)-1
        while l<=h:
            m=l+(h-l)//2
            if arr[m]>arr[m+1]:
                h=m-1
            else:
                l=m+1
        return l
        