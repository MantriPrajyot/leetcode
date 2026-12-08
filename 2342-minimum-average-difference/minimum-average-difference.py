class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        b=[]
        b.append(nums[0])
        for i in range(1,len(nums)):
            b.append(nums[i]+b[i-1])
        x = 1000000
        a = -1
        for i in range(len(b)-1):
            y = abs(b[i]//(i+1)-(b[len(b)-1]-b[i])//(len(b)-i-1))
            if y < x:
                a = i
                x = y
        y1=abs(b[-1]//len(b))
        if y1<x:
            a=len(b)-1
        return a