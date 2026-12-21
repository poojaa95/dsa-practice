class Solution(object):
    def findMin(self, nums):
        l,h=0,len(nums)-1
        while l<h:
            m=l+(h-l)//2
            if nums[m]>nums[h]:
                l=m+1
            else:
                h=m
        return nums[l]
        