class Solution:
    def arrangeCoins(self, n: int) -> int:
        l=0
        r=n
        while r>=l:
            mid=l+(r-l)//2
            if  mid*(mid+1)//2==n:
                return mid
            elif mid*(mid+1)//2>n:
                r=mid-1
            else:
                l=mid+1
        return r
        