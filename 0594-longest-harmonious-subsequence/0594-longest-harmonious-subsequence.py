class Solution(object):
    def findLHS(self, nums):
        fre={}
        for i in nums:
            if i not in fre:
                fre[i]=1
            else:
                fre[i]+=1
        max=0
        for i in fre:
            if i+1 in fre:
                m=fre[i]+fre[i+1]
                if m>max:
                    max=m
        return max
        