class Solution:
    def pivotInteger(self, n: int) -> int:
        x=True
        for i in range(n+1):
            a=(i*(i+1))//2
            b=((n-i+1)*(i+n))//2
            if a==b:
                return i
        return -1

        