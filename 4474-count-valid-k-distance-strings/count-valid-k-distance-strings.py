class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        total=(26**k) * (25**(n-k))
        return total % (1000000000+7)
            
            
        
        
        
        