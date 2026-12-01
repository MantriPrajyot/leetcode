class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        y=0
        z=0
        for i in nums:
            y=y+i
            while i>0:
                s=i%10
                i=i//10
                z=z+s
        return abs(y-z)


        