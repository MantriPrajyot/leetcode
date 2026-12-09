class Solution:
    def totalMoney(self, n: int) -> int:
        add=0
        if n<=7:
            for i in range(1,n+1):
                add=add+i
            return add
        else:
            x=n//7
            z=n%7
            f=0
            for i in range(4,x+5):
                add=add+7*i
            for k in range((7+x),(x+z),-1):
                f=f+k
            return add-f
