class Solution(object):
    def nextGreatestLetter(self, letters, target):
        l,h=0,len(letters)-1
        while l<=h:
            m=l+(h-l)//2
            if letters[m]>target:
                h=m-1
            else:
                l=m+1
        if l<0 or l==len(letters):
            return letters[0]
        return letters[l]
        