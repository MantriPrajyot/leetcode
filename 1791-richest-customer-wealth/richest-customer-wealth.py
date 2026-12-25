class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        x=[]
        for i in accounts:
            x.append(sum(i))
        return max(x)

        