class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        z=0
        x=1
        while n>0:
            s=n%10
            n=n//10
            z=z+s
            x=x*s
        return x-z


        