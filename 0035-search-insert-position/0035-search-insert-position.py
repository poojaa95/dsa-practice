class Solution(object):
    def searchInsert(self, nums, target):
        # n=len(nums)
        # for i in range(n):
        #     if nums[i]>=target:
        #         return i
        # return n
        l,h=0,len(nums)-1
        while l<=h:
            m=l+(h-l)//2
            if target==nums[m]:
                return m
            elif target<nums[m]:
                h=m-1
            else:
                l=m+1
        return l