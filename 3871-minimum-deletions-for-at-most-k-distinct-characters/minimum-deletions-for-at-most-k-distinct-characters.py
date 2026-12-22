class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f={}
        for h in s:
            if h in f:
                f[h]=f[h]+1
            else:
                f[h] = 1
        
        c=sorted(f.values())

        
        d=0
        s=len(c)-k
        
        for i in range(s):
            d=d+c[i]
            
        return d
